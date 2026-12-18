// Saving (M2 step 2.4, Session 40; DESIGN.md section 5, ARCHITECTURE.md "Saving", docs/plan.md "Step 2.4"): the franchise
// (the league and its season) as one plain save, the checks a save must pass, and the upgrade steps that bring an older
// save to the current version. Logic file: no DOM. Storing it (IndexedDB), the backup copy, autosave and the Export /
// Import files are js/ui/store.js's.
//
//   B3.save.VERSION                 the current save version (4, from R2.3k3; 3 from R2.3k2a; 2 from the ratings overhaul's R2.0b)
//   B3.save.pack(L, S)              the save: { app, kind, saveVersion, gameVersion, savedAt, league, season } (plain data)
//   B3.save.unpack(save)            checks and upgrades a save (a copy; the argument is not changed) and returns
//                                   { league, season, upgraded: [from versions] }: a league that plays on (byId rebuilt)
//   B3.save.check(save)             throws a B3.save.Refused (its .code and a plain .message) if the save can't be read
//   B3.save.upgrade(save, steps)    runs the upgrade steps in order, from save.saveVersion up to the current one (steps:
//                                   B3.save.STEPS unless given; tests pass their own); returns the versions it upgraded from
//   B3.save.parse(text)             a save from a file's text (JSON), or a Refused
//   B3.save.text(save)              the save as JSON text
//   B3.save.summary(save)           a line for the title page: { team, day, days, phase, savedAt, record }
//   B3.save.STEPS                   { n: function (save) }: turns a version-n save into version n + 1, in place
//
// Every rule here is Claude's default (the owner's choices are in DESIGN.md section 5):
// - The save holds the league itself (its teams, every player, the schedule), not only its seed, so a later change to
//   player generation or the schedule can't change an old save under it. The season is B3.season's plain data as it is.
// - Refusals, each with a plain message: not a save at all ('notSave'), a Baseball1 save ('baseball1'), a save from a newer
//   version of the game ('newer'), a damaged save ('broken': missing or wrong parts), a save from before the ratings
//   overhaul ('preOverhaul': version 1; the charter's clean reset, owner's choice: no converter, Part 1 item 7).
// - Upgrade steps start after the overhaul. STEPS[2] (R2.3k2a) turns a version-2 save into version 3: every catcher gets Game
//   Calling, drawn from the player's id (B3.players.gameCallingOf), the same value a new league would give that player.
//   STEPS[3] (R2.3k3) turns a version-3 save into version 4: Craftiness, scratched as a rating (owner's choice, Dec 18), is deleted
//   from every player that has it (pitchers; nothing else changes).
// - An upgrade step changes only what its version changed, and the next version's checks run after the last step.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const VERSION = 4;
  const FIRST = 2; // the oldest version that loads: version 1 is from before the ratings overhaul (R2.0b)
  // The oldest version with today's shape (checkCurrent): version 3 only added a rating (R2.3k2a) and version 4 only took one away
  // (R2.3k3), so a damaged version-2 or version-3 save is refused when it is read (B3.save.parse, an Import's summary), as before, not only after its upgrade.
  const SHAPE = 2;
  const APP = 'baseball3';

  function Refused(code, message) {
    const e = new Error(message);
    e.name = 'Refused';
    e.code = code;
    e.refused = true;
    return e;
  }

  const MSG = {
    notSave: 'This file is not a Diamond Dash save.',
    baseball1: 'This is a save from the older Diamond Dash (Baseball1). It can\'t be loaded here: the two games are separate.',
    newer: 'This save comes from a newer version of the game than this one. Open the newest version of the game to load it.',
    broken: 'This save is damaged and can\'t be loaded.',
    preOverhaul: 'This franchise was saved before the ratings overhaul and can\'t be opened. Start a new franchise.'
  };
  function refuse(code, detail) { return Refused(code, MSG[code] + (detail && code === 'broken' ? ' (' + detail + ')' : '')); }

  function isObj(x) { return x !== null && typeof x === 'object' && !Array.isArray(x); }

  // Baseball1's saves: its own key names, and its franchise shape (a league with a season, no 'app' field).
  function looksLikeBaseball1(x) {
    if (!isObj(x)) return false;
    if (x.app === 'diamond-dash' || x.key === 'diamond-dash-franchise') return true;
    return x.app === undefined && (x.userTeamId !== undefined || x.version !== undefined || x.franchise !== undefined || x.saveVersion !== undefined) && x.kind === undefined;
  }

  function pack(L, S) {
    if (!L || !Array.isArray(L.teams) || !L.schedule) throw new Error('B3.save: pack needs a league with its teams and schedule');
    if (!S || S.days === undefined) throw new Error('B3.save: pack needs a season (B3.season.create)');
    return {
      app: APP, kind: 'franchise', saveVersion: VERSION, gameVersion: B3.VERSION, savedAt: new Date().toISOString(),
      league: { seed: L.seed, teams: L.teams, schedule: L.schedule },
      season: S
    };
  }

  // The current version's shape.
  function checkCurrent(x) {
    const L = x.league, S = x.season;
    if (!isObj(L) || !Array.isArray(L.teams) || L.teams.length < 2) throw refuse('broken', 'no teams');
    if (!isObj(L.schedule) || !Array.isArray(L.schedule.games) || typeof L.schedule.days !== 'number') throw refuse('broken', 'no schedule');
    const ids = {};
    for (const t of L.teams) {
      if (!isObj(t) || typeof t.id !== 'string' || !isObj(t.org)) throw refuse('broken', 'a team');
      // What the pages draw from a team (the M3 review, Session 60): a code of letters and digits, its names as text and
      // its colors as #rrggbb, so a damaged or crafted file can't put markup into a page or break a Home style.
      if (!/^[A-Za-z0-9]{1,8}$/.test(t.id) || ['city', 'name', 'full'].some((k) => typeof t[k] !== 'string')) throw refuse('broken', 'a team');
      if (!Array.isArray(t.colors) || t.colors.length < 2 || t.colors.some((c) => typeof c !== 'string' || !/^#[0-9a-fA-F]{6}$/.test(c))) throw refuse('broken', 'a team\'s colors');
      ids[t.id] = true;
    }
    for (const g of L.schedule.games) if (!ids[g.away] || !ids[g.home]) throw refuse('broken', 'a game of the schedule');
    if (!isObj(S) || typeof S.day !== 'number' || !isObj(S.teams) || !isObj(S.org)) throw refuse('broken', 'no season');
    for (const id in S.teams) if (!ids[id]) throw refuse('broken', 'a team of the season');
    if (S.user !== null && S.user !== undefined && !ids[S.user]) throw refuse('broken', 'your team');
  }

  function check(x) {
    if (looksLikeBaseball1(x)) throw refuse('baseball1');
    if (!isObj(x) || x.app !== APP) throw refuse('notSave');
    if (x.kind !== 'franchise') throw refuse('notSave');
    const v = x.saveVersion;
    if (typeof v !== 'number' || v < 1 || Math.floor(v) !== v) throw refuse('broken', 'no save version');
    if (v > VERSION) throw refuse('newer');
    if (v < FIRST) throw refuse('preOverhaul');
    if (v >= SHAPE) checkCurrent(x);
  }

  // The upgrade steps: STEPS[n] turns a version-n save into version n + 1 (version 2 is the first that loads).
  const LISTS = ['regulars', 'bench', 'starters', 'relievers', 'reserves'];
  const STEPS = {
    // 2 -> 3 (R2.3k2a): Game Calling for every catcher that lacks it. A damaged league is left for checkCurrent to refuse.
    2: function (x) {
      const teams = isObj(x.league) && Array.isArray(x.league.teams) ? x.league.teams : [];
      for (const t of teams) {
        if (!isObj(t) || !isObj(t.org)) continue;
        for (const k of LISTS) {
          for (const p of Array.isArray(t.org[k]) ? t.org[k] : []) {
            if (isObj(p) && p.pos === 'C' && isObj(p.ratings) && p.ratings.gameCalling === undefined) p.ratings.gameCalling = B3.players.gameCallingOf(p);
          }
        }
      }
    },
    // 3 -> 4 (R2.3k3): Craftiness is scratched (owner's choice, Dec 18; state.md 274), so it leaves every player that carries it. Only
    // pitchers were ever given it; the step checks every player in the five lists alike (Claude's default), so none is missed.
    3: function (x) {
      const teams = isObj(x.league) && Array.isArray(x.league.teams) ? x.league.teams : [];
      for (const t of teams) {
        if (!isObj(t) || !isObj(t.org)) continue;
        for (const k of LISTS) {
          for (const p of Array.isArray(t.org[k]) ? t.org[k] : []) {
            if (isObj(p) && isObj(p.ratings) && Object.prototype.hasOwnProperty.call(p.ratings, 'craftiness')) delete p.ratings.craftiness;
          }
        }
      }
    }
  };

  function upgrade(x, steps) {
    steps = steps || STEPS;
    let top = VERSION;
    for (const k in steps) top = Math.max(top, Number(k) + 1);
    const from = [];
    while (x.saveVersion < top) {
      const step = steps[x.saveVersion];
      if (!step) throw refuse('broken', 'no upgrade from version ' + x.saveVersion);
      from.push(x.saveVersion);
      step(x);
      x.saveVersion += 1;
    }
    return from;
  }

  function attach(data) {
    const by = {};
    for (const t of data.teams) by[t.id] = t;
    return { seed: data.seed, teams: data.teams, byId: (id) => by[id] || null, schedule: data.schedule };
  }

  function unpack(save, steps) {
    check(save);
    const x = JSON.parse(JSON.stringify(save));
    const upgraded = upgrade(x, steps);
    if (upgraded.length && !steps) checkCurrent(x);
    return { league: attach(x.league), season: x.season, upgraded: upgraded, save: x };
  }

  function parse(text) {
    if (typeof text !== 'string') throw refuse('notSave');
    let x;
    try { x = JSON.parse(text); } catch (e) { throw refuse(/^\s*\{/.test(text) ? 'broken' : 'notSave', 'not complete'); }
    check(x);
    return x;
  }

  function text(save) { return JSON.stringify(save); }

  function summary(save) {
    const S = save.season, L = save.league;
    const t = S.user ? L.teams.find((x) => x.id === S.user) : null;
    const r = S.user ? S.teams[S.user] : null;
    return {
      team: t ? t.full : null, day: S.day, days: S.days, phase: S.phase, savedAt: save.savedAt,
      record: r ? r.W + '-' + r.L : null
    };
  }

  B3.save = { VERSION: VERSION, STEPS: STEPS, MSG: MSG, pack: pack, unpack: unpack, check: check, upgrade: upgrade,
    parse: parse, text: text, summary: summary, Refused: Refused };
})(typeof globalThis !== 'undefined' ? globalThis : this);
