// The browser side of saving (M2 step 2.4, Session 40; ARCHITECTURE.md "Saving"): the franchise slot and its one backup
// copy in IndexedDB, the Export file (compressed) and Import. B3.save (js/core/save.js) packs, checks and upgrades.
//
//   B3.store.load()          Promise of { save, upgraded } or null: the slot's save, checked and upgraded (an upgrade keeps
//                            the old save as the backup first, owner's choice); a refused save rejects with a B3.save.Refused
//   B3.store.write(save)     Promise: saves into the slot
//   B3.store.hasBackup()     Promise of the backup's summary (B3.save.summary) or null
//   B3.store.keepBackup()    Promise: copies the slot to the backup (before an import overwrites it)
//   B3.store.restore()       Promise: the backup and the slot swap places (so a restore can be undone the same way); a
//                            backup that can't be loaded is refused and left in place
//   B3.store.remove()        Promise: empties the slot; the save becomes the backup
//   B3.store.exportBlob(save) Promise of { blob, name }: the save as a gzip file (plain JSON where the browser can't compress)
//   B3.store.download(blob, name)  hands the file to the browser (works from file://)
//   B3.store.readFile(file)  Promise of a save from an Import file: gzip or plain JSON, checked (B3.save.parse)
//   B3.store.kind            'indexeddb' or 'memory' (no IndexedDB here: saves last until the page closes)
//
// Claude's defaults: the save is stored as JSON text (one string clones fastest); the backup sits in the same store under
// the key 'backup'; Delete keeps the deleted save as the backup; the Export file is named after the team and the day.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const N = B3.SAVE;
  const BACKUP = 'backup';

  let dbp = null;
  const memory = {};
  const store = { kind: root.indexedDB ? 'indexeddb' : 'memory' };

  function db() {
    if (store.kind !== 'indexeddb') return Promise.resolve(null);
    if (!dbp) {
      dbp = new Promise((resolve) => {
        let req;
        try { req = root.indexedDB.open(N.idb, 1); } catch (e) { store.kind = 'memory'; resolve(null); return; }
        req.onupgradeneeded = () => { if (!req.result.objectStoreNames.contains(N.store)) req.result.createObjectStore(N.store); };
        req.onsuccess = () => resolve(req.result);
        req.onerror = () => { store.kind = 'memory'; resolve(null); };
        req.onblocked = () => { store.kind = 'memory'; resolve(null); };
      });
    }
    return dbp;
  }

  function get(key) {
    return db().then((d) => {
      if (!d) return memory[key] === undefined ? null : memory[key];
      return new Promise((resolve, reject) => {
        const r = d.transaction(N.store, 'readonly').objectStore(N.store).get(key);
        r.onsuccess = () => resolve(r.result === undefined ? null : r.result);
        r.onerror = () => reject(r.error);
      });
    });
  }

  // Writes several keys in one transaction (value null deletes the key).
  function put(pairs) {
    return db().then((d) => {
      if (!d) { for (const k in pairs) { if (pairs[k] === null) delete memory[k]; else memory[k] = pairs[k]; } return; }
      return new Promise((resolve, reject) => {
        const tx = d.transaction(N.store, 'readwrite');
        const os = tx.objectStore(N.store);
        for (const k in pairs) { if (pairs[k] === null) os.delete(k); else os.put(pairs[k], k); }
        tx.oncomplete = () => resolve();
        tx.onerror = () => reject(tx.error);
        tx.onabort = () => reject(tx.error || new Error('The save could not be written (the browser may be out of space).'));
      });
    });
  }

  store.load = function () {
    return get(N.franchiseKey).then((text) => {
      if (text === null) return null;
      const save = B3.save.parse(text);
      const got = B3.save.unpack(save);
      if (!got.upgraded.length) return { save: save, league: got.league, season: got.season, upgraded: [] };
      // An upgrade: the old save becomes the backup, the upgraded one goes into the slot.
      return put({ [BACKUP]: text, [N.franchiseKey]: B3.save.text(got.save) })
        .then(() => ({ save: got.save, league: got.league, season: got.season, upgraded: got.upgraded }));
    });
  };

  store.write = function (save) { return put({ [N.franchiseKey]: B3.save.text(save) }); };

  store.hasBackup = function () {
    return get(BACKUP).then((text) => {
      if (text === null) return null;
      try { return B3.save.summary(JSON.parse(text)); } catch (e) { return { team: null, broken: true }; }
    });
  };

  store.keepBackup = function () {
    return get(N.franchiseKey).then((text) => (text === null ? undefined : put({ [BACKUP]: text })));
  };

  store.restore = function () {
    return Promise.all([get(N.franchiseKey), get(BACKUP)]).then(([cur, bak]) => {
      if (bak === null) throw new Error('There is no backup to restore.');
      // Checked first, so a backup the game can't load stays where it is and the franchise is untouched; an older one goes
      // into the slot upgraded, so the current save stays the backup (review fix, Session 41).
      const got = B3.save.unpack(B3.save.parse(bak));
      return put({ [N.franchiseKey]: got.upgraded.length ? B3.save.text(got.save) : bak, [BACKUP]: cur });
    });
  };

  store.remove = function () {
    return get(N.franchiseKey).then((text) => (text === null ? undefined : put({ [BACKUP]: text, [N.franchiseKey]: null })));
  };

  // Export and Import ------------------------------------------------------------------------------------------------
  const canZip = typeof root.CompressionStream === 'function' && typeof root.DecompressionStream === 'function';

  function fileName(save, ext) {
    const s = B3.save.summary(save);
    const team = (s.team || 'franchise').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
    return 'diamond-dash-' + team + '-day-' + Math.min(s.day + 1, s.days) + ext; // the day shown on the page
  }

  store.exportBlob = function (save) {
    const text = B3.save.text(save);
    if (!canZip) return Promise.resolve({ blob: new Blob([text], { type: 'application/json' }), name: fileName(save, '.json') });
    const stream = new Blob([text]).stream().pipeThrough(new root.CompressionStream('gzip'));
    return new Response(stream).blob().then((b) => ({ blob: new Blob([b], { type: 'application/gzip' }), name: fileName(save, '.json.gz') }));
  };

  store.download = function (blob, name) {
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = name;
    a.style.display = 'none';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 60000);
  };

  store.readFile = function (file) {
    return file.arrayBuffer().then((buf) => {
      const head = new Uint8Array(buf, 0, Math.min(2, buf.byteLength));
      if (head[0] === 0x1f && head[1] === 0x8b) {
        if (!canZip) throw new Error('This browser can\'t open compressed saves. Try a newer browser.');
        const stream = new Blob([buf]).stream().pipeThrough(new root.DecompressionStream('gzip'));
        return new Response(stream).text().catch(() => { throw B3.save.Refused('broken', B3.save.MSG.broken); });
      }
      return new TextDecoder().decode(buf);
    }).then((text) => B3.save.parse(text));
  };

  store.canZip = canZip;
  B3.store = store;
})(typeof globalThis !== 'undefined' ? globalThis : this);
