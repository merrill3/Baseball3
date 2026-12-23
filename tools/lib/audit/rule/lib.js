// The shared judge's parts (R2.4 step 1b; how to use it: rule.js). Pure functions on a rule file and stored seasons; git, scripts
// and the engine are only touched by the callers in rule.js.
//
// A RULE FILE (JSON), one a step:
// { "schema": "b3-rule/1", "step": "r24-03", "title": "...",
//   "levers":  { "TYPE.ST.reach": "sweeper whiffs" },          a path in B3.tune (or "GEN.x" in B3.players.GEN); one the step will build: { "new": true, "for": "..." }
//   "seeds":   { "fit": "104-148", "judge": "173-184", "reserved": "185-196" },
//   "seasons": { "dir": "tools/lib/audit/r24-03/out/seasons",  ARM-SEED.json files, from the repo's root
//                "fit": { "head": "head", "build": "b2" }, "judge": { "head": "jhead", "build": "jbuild" } },
//   "reader":  "python3 tools/.../x.py",                       optional: works out the lines that are not plain means (READERS below)
//   "sums":    [{ "of": ["types/FF/usage", ...], "is": 100 }],  optional: reads that must add up, for lint's "can't both hold"
//   "lines":   [ LINE, ... ] }
// LINE: { "id", "kind": "gate" | "guard" | "read", "what": "in words", "digits": 2,
//   "read": "types/ST|same/whiff - types/ST|opp/whiff"          a path in a season's JSON ("/" between keys), or paths joined by " - " / " + "; "reader": the reader gives it
//   "seasons": "judge"                                          over which seasons (the mean of the season's values, unless a reader says otherwise)
//   "band": BAND, "lever": "TYPE.ST.reach" (or a list), or "reason": "why it stays put, measured",
//   "mlb": { "value": 31.66, "seasons": [2024, 2025, 2026], "interval": [30.46, 32.86] },
//   "off": 2                                                    a step off MLB's value that a good rule must catch (chance)
//   a guard not read from seasons: "script": "node tools/gametest.js 1000 7", "smoke": "node tools/gametest.js 10 7" (what lint runs) }
// BAND, one of:
//   [lo, hi]                                      numbers; null leaves a side open
//   { "head": W }                                 build less head within +- W
//   { "mlb": M, "no_farther": W, "or_within": X } the build's distance from M (a number or [lo, hi]) at most the head's + W, or at most X.
//                                                 "head_read" and "head_mlb": another read of the head, and its own M (a new type against its parent)
//   { "in": [lo, hi], "mlb": m, "if_head_outside": w }  inside, or, where the head is more than w from m, no farther from m than the head
//   W is a number, or { "se": 2, "at": 6, "min": 0.5, "fixed": 0.651 }: that many standard errors of the paired difference at so
//   many seasons, never under min. "at": "judge" narrows as the judge gets longer: lint stops on it. "fixed" is the number
//   chance --freeze writes from the fitting seasons; the judge reads only that.
//
// READERS: the program gets { dir, head, build, seeds, sets: [[times each season is in the set], ...] } as JSON on stdin and
// prints { lineId: { build: [a value a set], head: [...] } }.
'use strict';
const fs = require('fs');
const path = require('path');
const fin = Number.isFinite;

// "104-148", "1-9,58", [104, 105] or 104 -> numbers
function seeds(x) {
  if (x === undefined || x === null || x === '') return [];
  if (Array.isArray(x)) return [].concat(...x.map(seeds));
  if (typeof x === 'number') return [x];
  return [].concat(...String(x).split(',').map((p) => {
    const m = /^\s*(\d+)(?:\s*-\s*(\d+))?\s*$/.exec(p);
    if (!m || (m[2] !== undefined && +m[2] < +m[1])) throw new Error('not a seed range: "' + p + '"');
    return Array.from({ length: (m[2] === undefined ? 0 : m[2] - m[1]) + 1 }, (_, i) => +m[1] + i);
  }));
}
// numbers -> "104-148, 160"
function ranges(a) {
  const s = [...new Set(a)].sort((x, y) => x - y), o = [];
  for (let i = 0; i < s.length;) { let j = i; while (s[j + 1] === s[j] + 1) j++; o.push(i === j ? '' + s[i] : s[i] + '-' + s[j]); i = j + 1; }
  return o.join(', ');
}

// "a/b - c/d" -> [{ sign, path }]
function terms(read) {
  const parts = String(read).trim().split(/\s+([+-])\s+/), o = [{ sign: 1, path: parts[0] }];
  for (let i = 1; i < parts.length; i += 2) o.push({ sign: parts[i] === '-' ? -1 : 1, path: parts[i + 1] });
  return o;
}
function at(season, p) { let v = season; for (const k of p.split('/')) v = v === null || v === undefined ? undefined : v[k]; return v; }
function value(season, read) { let s = 0; for (const t of terms(read)) { const v = at(season, t.path); if (!fin(v)) return NaN; s += t.sign * v; } return s; }

function loadSeasons(dir, arm, list) {
  return list.map((s) => {
    const f = path.join(dir, arm + '-' + s + '.json');
    if (!fs.existsSync(f)) throw new Error('no season ' + f);
    const j = JSON.parse(fs.readFileSync(f, 'utf8'));
    if (String(j.seed) !== String(s) || j.align !== 0) throw new Error(f + ': another seed, or its pitches and log do not line up');
    return j;
  });
}

const bandReads = (l) => (l.band && !Array.isArray(l.band) && l.band.head_read ? [l.band.head_read] : []);
const seBands = (l) => { const b = l.band; if (!b || Array.isArray(b)) return []; return ['head', 'no_farther'].filter((k) => b[k] && typeof b[k] === 'object').map((k) => b[k]); };
const usesHead = (l) => !!l.band && !Array.isArray(l.band);
const seasonLines = (rule) => rule.lines.filter((l) => l.read && l.band);

const mean = (v) => v.reduce((a, b) => a + b, 0) / v.length;
const sd = (v) => { const m = mean(v); return Math.sqrt(v.reduce((a, x) => a + (x - m) ** 2, 0) / (v.length - 1)); };

// Per line the season-by-season numbers: { id: { b, h, r } }, r the head's other read where the band names one (else h).
function columns(rule, H, B) {
  const o = {};
  for (const l of seasonLines(rule)) {
    if (l.read === 'reader') continue;
    const get = (js, r) => js.map((j) => value(j, r)), hr = bandReads(l)[0];
    o[l.id] = { b: get(B, l.read), h: get(H, l.read) };
    o[l.id].r = hr ? get(H, hr) : o[l.id].h;
  }
  return o;
}

// The width W of a band at a judge of m seasons; col: the line's columns (needed only where nothing is fixed yet).
function width(W, col, m) {
  if (typeof W === 'number') return W;
  if (fin(W.fixed)) return W.fixed;
  if (!col) throw new Error('a band in standard errors has no fixed number yet: run chance --freeze on the fitting seasons');
  const e = W.se * sd(col.b.map((x, i) => x - col.r[i])) / Math.sqrt(W.at === 'judge' ? m : W.at);
  return Math.max(W.min || 0, e);
}
const far = (x, M) => (Array.isArray(M) ? Math.max(0, M[0] - x, x - M[1]) : Math.abs(x - M));

// One line at one set: b, h, r means. -> [lo, hi] and whether b is inside. A build with no value never passes.
function check(l, b, h, r, w) {
  const B = l.band; let lo, hi, ok;
  if (Array.isArray(B)) { lo = B[0] === null ? -Infinity : B[0]; hi = B[1] === null ? Infinity : B[1]; ok = b >= lo && b <= hi; }
  else if (B.head !== undefined) { lo = h - w; hi = h + w; ok = Math.abs(b - h) <= w; }
  else if (B.no_farther !== undefined) {
    const d = Math.max(far(r, B.head_mlb || B.mlb) + w, B.or_within || 0), M = Array.isArray(B.mlb) ? B.mlb : [B.mlb, B.mlb];
    lo = M[0] - d; hi = M[1] + d; ok = far(b, B.mlb) <= d;
  } else if (B.in) {
    [lo, hi] = B.in; ok = b >= lo && b <= hi;
    const dh = Math.abs(h - B.mlb);
    if (!ok && dh > B.if_head_outside && Math.abs(b - B.mlb) <= dh) { ok = true; lo = B.mlb - dh; hi = B.mlb + dh; }
  } else throw new Error(l.id + ': a band of no known kind');
  return { ok: !!ok, lo, hi };
}
const widthOf = (l, col, m) => { const B = l.band; return Array.isArray(B) || B.in ? 0 : width(B.head !== undefined ? B.head : B.no_farther, col, m); };

// Every season-read line on the plain mean of the seasons given. extern: a reader's answer for one set.
function verdict(rule, H, B, extern) {
  const C = columns(rule, H, B), n = B.length;
  return seasonLines(rule).map((l) => {
    const x = l.read === 'reader' ? { b: extern[l.id].build[0], h: extern[l.id].head[0], r: extern[l.id].head[0] } : { b: mean(C[l.id].b), h: mean(C[l.id].h), r: mean(C[l.id].r) };
    const c = check(l, x.b, x.h, x.r, widthOf(l, C[l.id], n));
    return { id: l.id, kind: l.kind, digits: l.digits === undefined ? 2 : l.digits, b: x.b, h: bandReads(l).length ? x.r : x.h, lo: c.lo, hi: c.hi, ok: c.ok };
  });
}

// A small seeded generator (mulberry32), so a chance reads the same twice.
function rng(a) { return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// Sets of m seasons out of n. two-stage: the n are drawn again first, so the few stored seasons' own luck counts; direct: drawn as stored.
function draw(n, m, trials, twoStage, rand) {
  const W = [];
  for (let t = 0; t < trials; t++) {
    const w = new Uint8Array(n), pool = twoStage ? Array.from({ length: n }, () => Math.floor(rand() * n)) : null;
    for (let i = 0; i < m; i++) { const k = Math.floor(rand() * n); w[pool ? pool[k] : k]++; }
    W.push(w);
  }
  return W;
}

// The chance that every line passes, and each alone, over the sets W. shift: { id: added to the build's value }.
function chance(rule, C, W, m, extern, shift) {
  const L = seasonLines(rule), all = new Uint8Array(W.length).fill(1), alone = {};
  for (const l of L) {
    const c = C[l.id], w = widthOf(l, c, m), add = (shift && shift[l.id]) || 0; let n = 0;
    for (let t = 0; t < W.length; t++) {
      let b = 0, h = 0, r = 0;
      if (l.read === 'reader') { b = extern[l.id].build[t]; r = h = extern[l.id].head[t]; }
      else { const q = W[t]; for (let i = 0; i < q.length; i++) if (q[i]) { b += q[i] * c.b[i]; h += q[i] * c.h[i]; r += q[i] * c.r[i]; } b /= m; h /= m; r /= m; }
      if (check(l, b + add, h, r, w).ok) n++; else all[t] = 0;
    }
    alone[l.id] = 100 * n / W.length;
  }
  return { all: 100 * all.reduce((a, b) => a + b, 0) / W.length, alone, pass: all };
}

// Where a line should sit: MLB's value, else the middle of its band, else the head.
function aim(l, h) {
  if (l.mlb && fin(l.mlb.value)) return l.mlb.value;
  const B = l.band, I = Array.isArray(B) ? B : B.in;
  if (I && fin(I[0]) && fin(I[1])) return (I[0] + I[1]) / 2;
  if (B.mlb !== undefined) return Array.isArray(B.mlb) ? mean(B.mlb) : B.mlb;
  return h;
}

// The band as plain numbers on the head's stored seasons, for "can't both hold".
function flat(l, col) {
  const h = col ? mean(col.h) : NaN, r = col ? mean(col.r) : NaN;
  if (Array.isArray(l.band) || l.band.in) { const c = check(l, NaN, h, r, 0); return [c.lo, c.hi]; }
  if (!fin(r)) return null;
  const c = check(l, NaN, h, r, widthOf(l, col, 24)); return [c.lo, c.hi];
}

module.exports = { seeds, ranges, terms, at, value, loadSeasons, bandReads, seBands, usesHead, seasonLines, mean, sd, columns, width, widthOf, check, verdict, rng, draw, chance, aim, flat, fin };
