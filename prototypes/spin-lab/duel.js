// Spin lab: the at-bat duel and the scout. Toy rules for fun, not the Diamond Dash engine.
// A pitch in: where it crossed (feet, catcher's view), its grade and whiff base, and how it looked next to the one before.
(function (root) {
  'use strict';
  const ZONE = { hw: 0.83, lo: 1.6, hi: 3.5 };
  const edge = (x, z) => Math.max(Math.abs(x) - ZONE.hw, ZONE.lo - z, z - ZONE.hi); // feet, plus is outside
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  // Invented hitters. power, contact and eye run 0 to 1.
  const BATTERS = [
    { id: 'marlowe', name: 'Dex Marlowe', bats: 'R', pos: 'LF', power: 0.85, contact: 0.42, eye: 0.32, note: 'swings big and loves to chase breaking balls away' },
    { id: 'calloway', name: 'Ozzie Calloway', bats: 'L', pos: '2B', power: 0.3, contact: 0.85, eye: 0.6, note: 'slaps the ball anywhere and almost never strikes out' },
    { id: 'thorne', name: 'Benji Thorne', bats: 'R', pos: 'C', power: 0.6, contact: 0.6, eye: 0.82, note: 'waits patiently for something in the middle' },
    { id: 'ferro', name: 'Luca Ferro-Banks', bats: 'L', pos: '1B', power: 0.78, contact: 0.55, eye: 0.55, note: 'sits on fastballs and punishes mistakes' }
  ];

  const FIRST = ['Cal', 'Rowan', 'Teddy', 'Mack', 'Ezra', 'Jonah', 'Arlo', 'Kenji', 'Beau', 'Silas', 'Nico', 'Hollis', 'Wade', 'Dario'];
  const LAST = ['Vantreese', 'Holloway', 'Quill', 'Lindqvist', 'Marchetti', 'Brannigan', 'Tasker', 'Abernathy', 'Delacroix', 'Oyelaran', 'Pruett', 'Castellane', 'Whitlock', 'Szabo'];
  const pitcherName = r => FIRST[Math.floor(r() * FIRST.length)] + ' ' + LAST[Math.floor(r() * LAST.length)];

  // How much the pitch fooled him, 0 to 1, from the pitch before: same look at the decision point, apart at the plate,
  // a speed gap, and a penalty for showing him the same pitch again.
  function deception(cur, prev, streak) {
    if (!prev) return 0.22;
    const dec = cur.decSep, plate = cur.plateSep;
    const tunnel = clamp((plate - dec) / 20, 0, 1) * clamp(1 - dec / 12, 0, 1);
    const gap = clamp(cur.dv / 12, 0, 1);
    return clamp(0.12 + 0.55 * tunnel + 0.35 * gap - 0.22 * streak, 0, 1);
  }

  // One pitch. p: { x, z, grade, whiff (%), dec (0-1), fastball (bool), knuck }. s: { balls, strikes }. Returns the event.
  function resolve(p, b, s, r) {
    const e = edge(p.x, p.z), inZ = e <= 0, ein = Math.max(0, e * 12);
    const g = (p.grade - 50) / 30;
    const sit = b.id === 'ferro' && p.fastball ? 0.18 : 0;       // he sits on fastballs
    let pSwing = inZ ? 0.56 + 0.15 * (1 - b.eye) + (s.strikes === 2 ? 0.17 : 0) - (s.balls === 3 && s.strikes < 2 ? 0.12 : 0)
                     : (0.44 * (1 - b.eye) + 0.25 * p.dec + (s.strikes === 2 ? 0.14 : 0)) * Math.exp(-ein / 5);
    if (s.balls === 0 && s.strikes === 0 && b.eye > 0.7) pSwing *= 0.6;
    pSwing = clamp(pSwing, 0.01, 0.97);
    const ev = { inZ, e, swing: r() < pSwing };
    if (!ev.swing) {
      if (inZ) ev.kind = e > -0.07 && r() < 0.28 ? 'ball' : 'called';
      else ev.kind = e < 0.07 && r() < 0.3 ? 'called' : 'ball';
      return ev;
    }
    let pWhiff = (p.whiff / 100) * (0.75 + 1.2 * p.dec + 0.35 * g) * (1.3 - 0.62 * b.contact) * (inZ ? 0.8 : 1.45) * (ein > 6 ? 1.3 : 1) * (1 - sit);
    if (p.knuck) pWhiff *= 1.25;
    pWhiff = clamp(pWhiff, 0.03, 0.88);
    if (r() < pWhiff) { ev.kind = 'whiff'; ev.under = r() < 0.5; return ev; }
    // contact: how square
    const c = clamp(1 - Math.hypot(p.x / 0.95, (p.z - 2.55) / 1.1), 0, 1);
    const q = clamp(0.3 + 0.42 * c + 0.22 * b.contact - 0.32 * p.dec - 0.14 * g + sit + (r() - 0.5) * 0.62 - (inZ ? 0 : 0.22), 0, 1);
    if (r() < clamp(0.52 - 0.38 * q, 0.14, 0.52)) { ev.kind = 'foul'; ev.q = q; return ev; }
    const EV = Math.round(clamp(66 + 44 * q * (0.62 + 0.5 * b.power) + (r() - 0.5) * 8, 52, 118));
    const LA = Math.round(q > 0.55 ? 6 + r() * 34 : -22 + r() * 85);
    const spray = Math.round((b.bats === 'R' ? -1 : 1) * (r() * 50 - 12)); // degrees, minus toward left field
    let res = 'out', how;
    if (LA < 10) { how = 'grounder'; if ((EV > 96 && r() < 0.5) || r() < 0.16) res = '1B'; }
    else if (LA < 25) { how = 'liner'; if (r() < clamp(0.48 + (EV - 92) / 35, 0.15, 0.85)) res = EV > 99 && r() < 0.4 ? (r() < 0.12 ? '3B' : '2B') : '1B'; }
    else if (LA < 46) {
      how = 'fly ball';
      if (EV >= 100 && LA <= 38 && r() < clamp((EV - 99) / 9 * (0.5 + b.power), 0, 0.95)) res = 'HR';
      else if (EV > 94 && r() < 0.28) res = '2B';
    } else how = 'pop-up';
    Object.assign(ev, { kind: 'play', res, how, EV, LA, spray });
    return ev;
  }

  const FIELD = s => s < -28 ? 'left' : s < -10 ? 'left-center' : s <= 10 ? 'center' : s <= 28 ? 'right-center' : 'right';
  const INF = s => s < -20 ? 'third' : s < -2 ? 'short' : s < 14 ? 'second' : 'first';
  function playText(ev) {
    const f = FIELD(ev.spray);
    if (ev.res === 'HR') return `Gone. A ${ev.EV} mph homer to ${f}`;
    if (ev.res === '3B') return `Triple into the ${f} gap`;
    if (ev.res === '2B') return `Double to ${f}, ${ev.EV} mph off the bat`;
    if (ev.res === '1B') return ev.how === 'grounder' ? `Grounder through the hole, a single` : `Line-drive single to ${f}`;
    if (ev.how === 'grounder') return `Grounder to ${INF(ev.spray)}, thrown out`;
    if (ev.how === 'pop-up') return `Popped up, an easy out`;
    if (ev.how === 'liner') return `Lined right at the ${f === 'center' ? 'center fielder' : f.includes('left') ? 'left fielder' : 'right fielder'}`;
    return `Fly ball to ${f}, caught`;
  }

  // Move the runners. bases: [first, second, third] true/false. Returns runs scored.
  function advance(bases, res) {
    let runs = 0;
    if (res === 'BB') { if (bases[0]) { if (bases[1]) { if (bases[2]) runs++; bases[2] = true; } bases[1] = true; } bases[0] = true; return runs; }
    const n = { '1B': 1, '2B': 2, '3B': 3, HR: 4 }[res];
    if (!n) return 0;
    const extra = res === '1B' ? 1 : 0; // a single scores the runner from second
    const next = [false, false, false];
    for (let i = 2; i >= 0; i--) if (bases[i]) { const to = i + n + (i === 1 ? extra : 0); if (to >= 3) runs++; else next[to] = true; }
    if (n >= 4) runs++; else next[n - 1] = true;
    bases[0] = next[0]; bases[1] = next[1]; bases[2] = next[2];
    return runs;
  }

  // The scout. pitches: [{ name, sub, grade, velo, color }], pairs: [{ a, b, dec, plate }], line: the tryout's results or null.
  function scout(pitches, pairs, line, pname, hand) {
    if (!pitches.length) return null;
    const gs = pitches.map(p => p.grade).sort((a, b) => b - a);
    const best = pairs.slice().sort((a, b) => (b.plate - b.dec * 2.5) - (a.plate - a.dec * 2.5))[0] || null;
    const tunnelBonus = best ? clamp((best.plate - best.dec * 2.5) / 6, -2, 4) : 0;
    let fv = 40 + 0.55 * (gs[0] - 50) + 0.35 * ((gs[1] ?? 40) - 50) + 0.2 * ((gs[2] ?? 40) - 50) + 2.5 * (pitches.length - 2) + tunnelBonus;
    fv = clamp(Math.round(fv / 5) * 5, 20, 80);
    const role = pitches.length >= 3 && fv >= 50 ? 'Starter' : fv >= 55 ? 'High-leverage reliever' : pitches.length >= 3 ? 'Back-end starter' : 'Middle reliever';
    const top = pitches.slice().sort((a, b) => b.grade - a.grade)[0], low = pitches.slice().sort((a, b) => a.grade - b.grade)[0];
    const H = hand === 'L' ? 'lefty' : 'righty';
    const lines = [];
    if (top.grade >= 65) lines.push(`The ${top.name.toLowerCase()} is a real weapon`);
    else if (top.grade >= 55) lines.push(`The ${top.name.toLowerCase()} is his best pitch`);
    else lines.push(`Nothing here grades out as plus yet`);
    if (best && best.dec < 4.5 && best.plate > 14) lines.push(`and the ${best.a.toLowerCase()} and ${best.b.toLowerCase()} look like twins until it's too late`);
    else if (best && best.dec < 7) lines.push(`and the ${best.a.toLowerCase()} plays off the ${best.b.toLowerCase()}`);
    else lines.push(`but his pitches split early, so good hitters will read him`);
    let quote = lines.join(', ') + '.';
    if (low !== top && low.grade < 45) quote += ` Fix the ${low.name.toLowerCase()} or shelve it.`;
    if (pitches.length < 3) quote += ` He needs a third pitch to go through a lineup twice.`;
    if (line && line.bf) {
      if (line.r === 0 && line.k >= 2) quote += ` Carved up the tryout inning.`;
      else if (line.r >= 3) quote += ` The tryout got away from him.`;
    }
    return { fv, role, quote, best, title: `${pname}, ${H}` };
  }

  root.DUEL = { BATTERS, pitcherName, deception, resolve, playText, advance, scout, edge, ZONE };
})(typeof window !== 'undefined' ? window : globalThis);
