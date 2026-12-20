// R2.4c2 step 1's reader (fork.md 3), one reader for both sides: MLB's audit-cache-v2 (labelled by year) or c2's one-season engine
// caches (labelled by seed; joined with run.js's parts side file). Reads only.
// Returns { bs: [batter-seasons], n, cols: { k: Float64Array } } with one entry per ball in play (type X, not a bunt, EV and LA):
//   s (batter-season index), bat, rel, pt (index in PT, -1 other), ev, la, comp (1: from a competitive swing, fork.md 3), and, for the
//   engine, the parts (top, fOff, fOff0, fBar, fTime, fLoc, dLoss, nEv). bat / rel are NaN where the cache has none.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const cache = require('../cache');
const fin = Number.isFinite;
const PT = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS', 'ST', 'SV', 'KC'];
const PARTS = ['top', 'fOff', 'fOff0', 'fBar', 'fTime', 'fLoc', 'dLoss', 'nEv'];

function readParts(dir) {
  const m = new Map(), f = path.join(dir, 'parts-2027.tsv.gz');
  if (!fs.existsSync(f)) return null;
  const lines = zlib.gunzipSync(fs.readFileSync(f)).toString().split('\n'), h = lines[0].split('\t'), ix = Object.fromEntries(h.map((c, i) => [c, i]));
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i]) continue; const v = lines[i].split('\t');
    m.set(v[ix.game_pk] + '|' + v[ix.at_bat_number] + '|' + v[ix.pitch_number], PARTS.map((k) => +v[ix[k]]));
  }
  return m;
}

async function read(dirs) {
  const bs = [], bsIx = new Map(), B = { s: [], bat: [], rel: [], pt: [], ev: [], la: [], swingI: [] };
  const P = PARTS.map(() => []);
  const sw = []; // per batter-season: swings' bat speeds
  let engine = false, noPart = 0;
  for (const dir of dirs) {
    const man = cache.manifest(dir), eng = man.source === 'engine';
    if (eng) engine = true;
    const label = {}; if (eng) for (const y in man.seasons) label[y] = 's' + man.seasons[y].seed;
    const parts = eng ? readParts(dir) : null;
    const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'batter', 'type', 'bunt', 'events', 'description',
      'launch_speed', 'launch_angle', 'bat_speed', 'release_speed', 'pitch_type', 'swing'];
    await cache.each(dir, (r) => {
      const y = String(r.game_date).slice(0, 4), lab = label[y] || y, key = lab + '|' + r.batter;
      let si = bsIx.get(key); if (si === undefined) { si = bs.length; bsIx.set(key, si); bs.push({ label: lab, id: r.batter, pa: 0 }); sw.push([]); }
      const b = bs[si], ev = r.events;
      if (ev && !/truncated/.test(ev)) b.pa++;
      const isBunt = r.bunt || /bunt/.test(ev || '');
      if (r.swing && fin(r.bat_speed) && !isBunt) sw[si].push(r.bat_speed);
      if (r.type !== 'X' || isBunt || !fin(r.launch_speed) || !fin(r.launch_angle)) return;
      B.s.push(si); B.bat.push(fin(r.bat_speed) ? r.bat_speed : NaN); B.rel.push(fin(r.release_speed) ? r.release_speed : NaN);
      B.pt.push(PT.indexOf(r.pitch_type)); B.ev.push(r.launch_speed); B.la.push(r.launch_angle);
      if (eng) {
        const p = parts.get(r.game_pk + '|' + r.at_bat_number + '|' + r.pitch_number);
        if (!p) { noPart++; PARTS.forEach((k, j) => P[j].push(NaN)); } else p.forEach((x, j) => P[j].push(x));
      }
    }, { cols: COLS });
  }
  // the competitive cut per batter-season (c1b balls.js: the 10th percentile of its swings' bat speeds)
  const cut = sw.map((q) => { if (!q.length) return Infinity; q.sort((a, b) => a - b); return q[Math.floor(0.1 * (q.length - 1))]; });
  const n = B.s.length, cols = {};
  for (const k of ['s', 'bat', 'rel', 'pt', 'ev', 'la']) cols[k] = Float64Array.from(B[k]);
  cols.comp = new Float64Array(n);
  for (let i = 0; i < n; i++) { const bat = cols.bat[i]; cols.comp[i] = fin(bat) && (bat >= cut[cols.s[i]] || (bat >= 60 && cols.ev[i] >= 90)) ? 1 : 0; }
  if (engine) PARTS.forEach((k, j) => { cols[k] = Float64Array.from(P[j]); });
  return { bs, n, cols, engine, noPart };
}
module.exports = { read, PT, PARTS };
