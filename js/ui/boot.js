// Starts the page: the title screen, and (M2 step 2.4, Session 40, owner's choice) a small, plain, temporary franchise box
// for trying the save before M3's screens replace it: start a test franchise, sim a day, a week or to the end, Export,
// Import, Delete and Restore backup. The layout and wording are Claude's defaults.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const AUTOSAVE_MS = 4000; // during a long sim, save at most this often (Claude's default)

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined) e.textContent = text;
    return e;
  }
  function button(text, act, onClick) {
    const b = el('button', 'btn', text);
    b.type = 'button';
    b.dataset.act = act;
    b.addEventListener('click', onClick);
    return b;
  }

  // The franchise in memory: { league, season } or null.
  let F = null;
  let busy = false;
  let simming = false;
  let stopSim = false;
  let lastSave = 0;
  let dirty = false;
  let box, msgEl;

  function say(text, bad) {
    msgEl.textContent = text || '';
    msgEl.classList.toggle('bad', !!bad);
  }
  function fail(e) { busy = false; simming = false; say(e && e.message ? e.message : String(e), true); render(); }

  function saveNow() {
    if (!F) return Promise.resolve();
    dirty = false;
    lastSave = Date.now();
    // A failed write leaves the franchise unsaved, so the next chance (the page hidden) tries again.
    return B3.store.write(B3.save.pack(F.league, F.season)).catch((e) => { dirty = true; throw e; });
  }
  function dayOf(s) { return Math.min(s.day + 1, s.days); } // a save summary's day, as the status line counts it

  function place(L, S) {
    if (!S.user || !S.teams[S.user].games) return '';
    const st = B3.season.standings(L, S);
    for (const lg of st.leagues) for (const d of lg.divisions) {
      const i = d.teams.findIndex((r) => r.id === S.user);
      if (i >= 0) return (i === 0 ? '1st' : i === 1 ? '2nd' : i === 2 ? '3rd' : (i + 1) + 'th') + ' in the ' + d.name + (d.teams[i].GB ? ', ' + d.teams[i].GB + ' GB' : '');
    }
    return '';
  }

  function dayText(S) {
    if (S.phase === 'done') return 'The regular season is over.';
    if (S.phase === 'tiebreak') return 'Tiebreaker games.';
    return 'Day ' + (S.day + 1) + ' of ' + S.days + '.';
  }

  // Simulates days in small slices so the page stays responsive; autosaves now and then and at the end.
  function sim(days) {
    if (!F || busy) return;
    busy = true;
    simming = true;
    stopSim = false;
    render();
    const L = F.league, S = F.season;
    let left = days;
    const step = () => {
      try {
        const t0 = Date.now();
        while (left > 0 && S.phase !== 'done' && !stopSim && Date.now() - t0 < 120) {
          B3.season.playDay(L, S);
          left--;
          dirty = true;
        }
        const done = left <= 0 || S.phase === 'done' || stopSim;
        const timeToSave = Date.now() - lastSave > AUTOSAVE_MS;
        say(done ? '' : 'Simulating… ' + dayText(S));
        (done || timeToSave ? saveNow() : Promise.resolve()).then(() => {
          if (done) { busy = false; simming = false; say(stopSim ? 'Stopped. Saved.' : 'Saved.'); render(); } else { renderStatus(); setTimeout(step, 0); }
        }, fail);
      } catch (e) { fail(e); }
    };
    setTimeout(step, 0);
  }

  function start(teamId) {
    if (busy) return;
    busy = true;
    say('Making a new league…');
    setTimeout(() => {
      try {
        const seed = String(Date.now() % 1e9) + '-' + Math.floor(Math.random() * 1e6);
        const L = B3.league.create(seed);
        const S = B3.season.create(L, { user: teamId });
        F = { league: L, season: S };
        // A save still in the slot (one that couldn't be loaded) is kept as the backup first.
        B3.store.keepBackup().then(saveNow).then(() => { busy = false; say('New franchise started and saved.'); render(); }, fail);
      } catch (e) { fail(e); }
    }, 20);
  }

  function doExport() {
    if (!F) return;
    saveNow().then(() => B3.store.exportBlob(B3.save.pack(F.league, F.season))).then((x) => {
      B3.store.download(x.blob, x.name);
      say('Exported ' + x.name + ' (' + Math.round(x.blob.size / 1024) + ' KB).');
    }, fail);
  }

  // Busy from the start (review fix, Session 41), so no sim can run on the old franchise while the import writes.
  function doImport(file) {
    if (!file || busy) return;
    busy = true;
    render();
    B3.store.readFile(file).then((save) => {
      const s = B3.save.summary(save);
      const what = (s.team || 'a franchise') + ', ' + (s.record ? s.record + ', ' : '') + 'day ' + dayOf(s);
      if (F && !root.confirm('Replace your franchise with the imported one (' + what + ')? Your current save is kept as the backup.')) {
        say('Import cancelled.');
        return null;
      }
      const got = B3.save.unpack(save);
      return B3.store.keepBackup().then(() => B3.store.write(got.save)).then(() => {
        F = { league: got.league, season: got.season };
        dirty = false;
        say('Imported ' + what + '.' + (got.upgraded.length ? ' It was upgraded from an older version.' : ''));
      });
    }).then(() => { busy = false; render(); }, fail);
  }

  function doDelete() {
    if (!F || busy) return;
    if (!root.confirm('Delete this franchise? It is kept as the backup until another backup replaces it.')) return;
    B3.store.remove().then(() => { F = null; say('Deleted. "Restore backup" brings it back.'); render(); }, fail);
  }

  function doRestore() {
    if (busy) return;
    if (F && !root.confirm('Restore the backup? Your current franchise becomes the backup.')) return;
    busy = true;
    B3.store.restore().then(() => B3.store.load()).then((got) => {
      F = got ? { league: got.league, season: got.season } : null;
      dirty = false;
      busy = false;
      say('Backup restored.');
      render();
    }, (e) => fail(new Error('The backup can\'t be restored: ' + (e && e.message ? e.message : String(e)) + ' Nothing was changed.')));
  }

  let statusEl = null;
  function renderStatus() {
    if (!statusEl || !F) return;
    const L = F.league, S = F.season;
    const t = L.byId(S.user);
    const r = S.teams[S.user];
    const where = place(L, S);
    statusEl.textContent = (t ? t.full : 'No team') + (r ? ': ' + r.W + '-' + r.L : '') + '. ' + (where ? where + '. ' : '') + dayText(S);
  }

  function render() {
    box.replaceChildren();
    box.append(el('h2', null, 'Test franchise'), el('p', 'note', 'A temporary box for trying saves until the real screens come.'));
    statusEl = null;
    if (F) {
      statusEl = el('p', 'fr-status');
      box.append(statusEl);
      renderStatus();
      const row = el('div', 'row');
      const over = F.season.phase === 'done';
      if (busy) {
        if (simming) row.append(button('Stop', 'stop', () => { stopSim = true; }));
      } else {
        if (!over) row.append(button('Sim a day', 'day', () => sim(1)), button('Sim a week', 'week', () => sim(7)), button('Sim to the end', 'end', () => sim(1e6)));
        row.append(button('Export', 'export', doExport));
      }
      box.append(row);
    } else {
      const pick = el('select', 'team-pick');
      pick.setAttribute('aria-label', 'Your team');
      for (const t of B3.teams.list) { const o = el('option', null, t.full); o.value = t.id; pick.append(o); }
      const row = el('div', 'row');
      row.append(pick, button('Start a test franchise', 'start', () => start(pick.value)));
      box.append(row);
    }
    const row2 = el('div', 'row');
    const file = el('input');
    file.type = 'file';
    file.accept = '.json,.gz,application/json,application/gzip';
    file.hidden = true;
    file.addEventListener('change', () => { doImport(file.files[0]); file.value = ''; });
    if (!busy) {
      row2.append(file, button('Import', 'import', () => file.click()));
      if (F) row2.append(button('Delete', 'delete', doDelete));
    }
    box.append(row2);
    if (!busy) {
      B3.store.hasBackup().then((b) => {
        if (!b || busy) return;
        const r = el('div', 'row');
        r.append(button('Restore backup', 'restore', doRestore));
        r.append(el('span', 'note', b.broken ? 'damaged' : (b.team || 'franchise') + (b.record ? ', ' + b.record : '') + ', day ' + dayOf(b)));
        box.append(r);
      }, () => {});
    }
    if (B3.store.kind === 'memory') box.append(el('p', 'note', 'This browser window can\'t keep saves: they last until the page closes. Use Export.'));
    box.append(msgEl);
  }

  B3.boot = function () {
    const app = document.getElementById('app');
    const wrap = el('main', 'title-screen');
    const h1 = el('h1', null, B3.NAME);
    const status = el('p', 'status', 'A browser baseball game, in development. Nothing is playable yet.');
    const version = el('p', 'version', 'Baseball3 · version ' + B3.VERSION);
    box = el('section', 'franchise-box');
    box.setAttribute('aria-label', 'Test franchise');
    msgEl = el('p', 'msg');
    msgEl.setAttribute('role', 'status');
    wrap.append(h1, status, box, version);
    app.replaceChildren(wrap);
    busy = true;
    render();
    say('Loading…');
    B3.store.load().then((got) => {
      busy = false;
      if (got) {
        F = { league: got.league, season: got.season };
        say(got.upgraded.length ? 'Your save was upgraded from an older version; the old one is kept as the backup.' : '');
      } else say('');
      render();
    }, (e) => {
      busy = false;
      say((e && e.message ? e.message : String(e)) + ' Your save is untouched; Import or start a new franchise.', true);
      render();
    });
    // Autosave when the page is hidden (a phone switching apps, a closed tab).
    document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden' && dirty) saveNow().catch(() => {}); });
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', B3.boot);
  } else {
    B3.boot();
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
