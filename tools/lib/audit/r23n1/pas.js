'use strict';
// R2.3n1: plate appearances from an audit cache (MLB's cache v2 or an engine cache), read as runledger.js reads them: the
// base-out state at the PA's last pitch (s = outs x 8 + bases bits), the end state (the next PA's first pitch in the same
// half-inning, else 24 = three outs), the runs on the play, and the batted ball. Calls fn(pa) for each PA with an event.
const path = require('path');
const cache = require(path.join(__dirname, '..', 'cache'));
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'outs_when_up', 'on_1b', 'on_2b', 'on_3b',
  'events', 'bb_type', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'stand', 'bunt', 'description', 'home_team', 'hit_distance_sc'];
const OUTS_ON = { strikeout: 1, strikeout_double_play: 2, field_out: 1, force_out: 1, fielders_choice_out: 1, sac_fly: 1, sac_bunt: 1,
  grounded_into_double_play: 2, double_play: 2, triple_play: 3, sac_fly_double_play: 2 };
const state = (o, b1, b2, b3) => o * 8 + (b1 ? 1 : 0) + (b2 ? 2 : 0) + (b3 ? 4 : 0);
const runners = (s) => (s & 1) + ((s >> 1) & 1) + ((s >> 2) & 1);
async function each(dir, fn, opts) {
  opts = opts || {};
  const man = cache.manifest(dir);
  const has = (c) => man.columns.some((x) => x.name === c);
  const cols = COLS.filter((c) => has(c)).concat(has('spray') ? ['spray'] : []);
  let games = 0;
  for (const f of cache.files(dir, opts.years ? { years: opts.years } : {})) {
    const G = new Map();
    await cache.each(dir, (r) => { let g = G.get(r.game_pk); if (!g) G.set(r.game_pk, g = []); g.push(r); }, { months: [f.month], cols });
    for (const [, rows] of G) {
      games++;
      rows.sort((a, b) => a.at_bat_number - b.at_bat_number || a.pitch_number - b.pitch_number);
      const pas = []; let cur = null;
      for (const r of rows) { if (!cur || cur.ab !== r.at_bat_number) { cur = { ab: r.at_bat_number, first: r, last: r }; pas.push(cur); } else cur.last = r; }
      for (let i = 0; i < pas.length; i++) {
        const L = pas[i].last; if (!L.events) continue;
        const key = L.inning + L.inning_topbot, nx = pas[i + 1];
        const s = state(L.outs_when_up, L.on_1b, L.on_2b, L.on_3b);
        const same = nx && nx.first.inning + nx.first.inning_topbot === key;
        const s1 = same ? state(nx.first.outs_when_up, nx.first.on_1b, nx.first.on_2b, nx.first.on_3b) : 24;
        let runs;
        if (same) runs = runners(s) + 1 - runners(s1) - (Math.floor(s1 / 8) - Math.floor(s / 8));
        else runs = L.outs_when_up + (OUTS_ON[L.events] || 0) >= 3 ? 0 : L.events === 'home_run' ? runners(s) + 1 : 1;
        let sp = null;
        if (L.hc_x !== null && L.hc_x !== undefined && L.hc_y !== null) sp = Math.atan2(L.hc_x - 125.42, 198.27 - L.hc_y) * 180 / Math.PI;
        else if (L.spray !== null && L.spray !== undefined) sp = L.spray;
        fn({ s, s1, runs: Math.max(0, runs), ev: L.events, bb: L.bb_type, bunt: !!L.bunt || L.events === 'sac_bunt', ls: L.launch_speed, la: L.launch_angle,
          sp, stand: L.stand, home: L.home_team, dist: L.hit_distance_sc, year: Number(String(L.game_date || '').slice(0, 4)) || null, row: L });
      }
    }
  }
  return games;
}
module.exports = { each, state, runners, OUTS_ON };
