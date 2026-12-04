// The franchise in the browser (M3 step 3.1 tasks 2-4, Session 45; moved from the title page's temporary box, M2 step 2.4):
// the league and season in memory, loading and saving through B3.store, autosave, the sim in slices with Stop, a new
// franchise, Export, Import, Delete and Restore backup. The pages draw it; this file never draws.
//
//   B3.franchise.get()             { league, season } or null
//   B3.franchise.busy()            true while loading, saving a new franchise, importing or simming
//   B3.franchise.simming()         true while a sim runs
//   B3.franchise.loadError         the message when the save in the slot couldn't be loaded (else null)
//   B3.franchise.on(fn)            fn(kind) after a change: 'load', 'change' (a new, imported, deleted or restored franchise),
//                                  'busy', 'day' (a slice of a sim played), 'simEnd'
//   B3.franchise.load()            Promise: the slot's save (an upgrade keeps the old one as the backup)
//   B3.franchise.start(teamId, opts)  Promise: a new league and season with your team; the old save becomes the backup.
//                                  opts.seed: the league's seed (the browser checks use it; by default a fresh one)
//   B3.franchise.sim(to)           Promise of { stopped }: plays every day before day `to` (Infinity: to the end), in slices
//   B3.franchise.stop()            ends the sim after the current day
//   B3.franchise.saveNow()         Promise: saves into the slot
//   B3.franchise.exportFile()      Promise of { name, size }: saves, then hands the Export file to the browser
//   B3.franchise.readImport(file)  Promise of { save, what }: a checked save from a file and a line describing it
//   B3.franchise.useImport(save)   Promise of { upgraded }: replaces the franchise (the current one becomes the backup)
//   B3.franchise.remove()          Promise: deletes the franchise (kept as the backup)
//   B3.franchise.restore()         Promise: the backup and the slot swap places
//   B3.franchise.backup()          Promise of the backup's summary or null
//   B3.franchise.dayOf(summary)    the day a save summary shows (1-based, capped at the season's days)
//
// Claude's defaults: a slice is SLICE_MS of play, then the page draws; autosave at most every AUTOSAVE_MS during a long sim,
// after every sim, and when the page is hidden (as the box did).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const AUTOSAVE_MS = 4000;
  const SLICE_MS = 100;

  let F = null;
  let busy = false, simming = false, stopSim = false, dirty = false, lastSave = 0;
  const subs = [];
  const fr = { loadError: null };

  function emit(kind) { for (const fn of subs.slice()) { try { fn(kind); } catch (e) { setTimeout(() => { throw e; }); } } }
  function setBusy(b) { busy = b; emit('busy'); }

  fr.get = () => F;
  fr.busy = () => busy;
  fr.simming = () => simming;
  fr.on = (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; };
  fr.dayOf = (s) => Math.min(s.day + 1, s.days);

  fr.saveNow = function () {
    if (!F) return Promise.resolve();
    dirty = false;
    lastSave = Date.now();
    // A failed write leaves the franchise unsaved, so the next chance (the page hidden) tries again.
    return B3.store.write(B3.save.pack(F.league, F.season)).catch((e) => { dirty = true; throw e; });
  };

  fr.load = function () {
    setBusy(true);
    return B3.store.load().then((got) => {
      F = got ? { league: got.league, season: got.season } : null;
      fr.loadError = null;
      setBusy(false);
      emit('load');
      return got;
    }, (e) => {
      F = null;
      fr.loadError = (e && e.message ? e.message : String(e)) + ' Your save is untouched; Import it again or start a new franchise.';
      setBusy(false);
      emit('load');
      return null;
    });
  };

  fr.start = function (teamId, opts) {
    if (busy) return Promise.reject(new Error('Busy: wait for the current task to finish.'));
    setBusy(true);
    return new Promise((resolve) => setTimeout(resolve, 20)).then(() => {
      const seed = opts && opts.seed !== undefined ? String(opts.seed) : String(Date.now() % 1e9) + '-' + Math.floor(Math.random() * 1e6);
      const L = B3.league.create(seed);
      const S = B3.season.create(L, { user: teamId });
      // The save in the slot (also one that couldn't be loaded) becomes the backup first.
      return B3.store.keepBackup().then(() => { F = { league: L, season: S }; fr.loadError = null; return fr.saveNow(); });
    }).then(() => { setBusy(false); emit('change'); }, (e) => { setBusy(false); throw e; });
  };

  fr.sim = function (to) {
    if (!F || busy) return Promise.resolve({ stopped: false, skipped: true });
    simming = true; stopSim = false;
    setBusy(true);
    const L = F.league, S = F.season;
    return new Promise((resolve, reject) => {
      const step = () => {
        try {
          const t0 = Date.now();
          while (S.phase !== 'done' && S.day < to && !stopSim && Date.now() - t0 < SLICE_MS) {
            B3.season.playDay(L, S);
            dirty = true;
            // An off season's end with no tiebreakers finishes inside playDay without moving the day on.
            if (S.phase === 'done') break;
          }
          const done = S.phase === 'done' || S.day >= to || stopSim;
          emit('day');
          const timeToSave = Date.now() - lastSave > AUTOSAVE_MS;
          (done || timeToSave ? fr.saveNow() : Promise.resolve()).then(() => {
            if (!done) { setTimeout(step, 0); return; }
            simming = false;
            const stopped = stopSim;
            stopSim = false;
            setBusy(false);
            emit('simEnd');
            resolve({ stopped: stopped });
          }, fail);
        } catch (e) { fail(e); }
      };
      const fail = (e) => { simming = false; stopSim = false; setBusy(false); emit('simEnd'); reject(e); };
      setTimeout(step, 0);
    });
  };
  fr.stop = () => { if (simming) stopSim = true; };

  fr.exportFile = function () {
    if (!F) return Promise.reject(new Error('There is no franchise to export.'));
    return fr.saveNow().then(() => B3.store.exportBlob(B3.save.pack(F.league, F.season))).then((x) => {
      B3.store.download(x.blob, x.name);
      return { name: x.name, size: x.blob.size };
    });
  };

  fr.readImport = function (file) {
    return B3.store.readFile(file).then((save) => {
      const s = B3.save.summary(save);
      return { save: save, what: (s.team || 'a franchise') + ', ' + (s.record ? s.record + ', ' : '') + 'day ' + fr.dayOf(s) };
    });
  };

  // Busy from the start (review fix, Session 41), so no sim can run on the old franchise while the import writes.
  fr.useImport = function (save) {
    if (busy) return Promise.reject(new Error('Busy: wait for the current task to finish.'));
    setBusy(true);
    let got;
    return Promise.resolve().then(() => {
      got = B3.save.unpack(save);
      return B3.store.keepBackup().then(() => B3.store.write(got.save));
    }).then(() => {
      F = { league: got.league, season: got.season };
      fr.loadError = null;
      dirty = false;
      setBusy(false);
      emit('change');
      return { upgraded: got.upgraded };
    }, (e) => { setBusy(false); throw e; });
  };

  fr.remove = function () {
    if (!F || busy) return Promise.reject(new Error('There is no franchise to delete.'));
    return B3.store.remove().then(() => { F = null; dirty = false; emit('change'); });
  };

  fr.restore = function () {
    if (busy) return Promise.reject(new Error('Busy: wait for the current task to finish.'));
    setBusy(true);
    return B3.store.restore().then(() => B3.store.load()).then((got) => {
      F = got ? { league: got.league, season: got.season } : null;
      fr.loadError = null;
      dirty = false;
      setBusy(false);
      emit('change');
    }, (e) => {
      setBusy(false);
      throw new Error('The backup can\'t be restored: ' + (e && e.message ? e.message : String(e)) + ' Nothing was changed.');
    });
  };

  fr.backup = () => B3.store.hasBackup();

  // Autosave when the page is hidden (a phone switching apps, a closed tab).
  if (root.document) {
    root.document.addEventListener('visibilitychange', () => {
      if (root.document.visibilityState === 'hidden' && dirty) fr.saveNow().catch(() => {});
    });
  }

  B3.franchise = fr;
})(typeof globalThis !== 'undefined' ? globalThis : this);
