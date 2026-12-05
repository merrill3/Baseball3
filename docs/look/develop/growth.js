// A draft of the one growth function (M3's planning session (d2), Session 53): what M6 would build as js/core/growth.js.
// Logic only (no DOM), so Node's prototype (proto.js) and the sample (sample.html) both run it. It is a planning draft:
// every number, name and rule here is Claude's default (notes.md explains each), for the owner to keep or change.
//
//   B3.growthDraft.CURVES                 each group's yearly change by age (rating points a year, from age a to a + 1)
//   B3.growthDraft.GROUP                  which group each rating belongs to (pitch grades: 'skill')
//   B3.growthDraft.setup(p, rng)          gives a player his hidden development numbers from his hidden potential (once)
//   B3.growthDraft.expected(p, years)     each rating's expected change over the next `years` (no luck), with his levers
//   B3.growthDraft.step(p, rng, opts)     one development step: a share of a year (opts.share: 0.5 the offseason's half,
//                                         0.1 a month in season), with opts.reps (playing time 0-1), opts.focus; returns
//                                         { changes: { rating: points }, note } and moves the ratings
//   B3.growthDraft.outlook(p)             what people see: { now, potential, low, high, phase, next } on the overall's scale
//   B3.growthDraft.FOCUS                  the development focuses and the ratings each one leans toward
//
// The shape: every rating follows its group's age curve (bodies peak first, judgment last), scaled by the player's own
// growth number while he is rising and his own aging number once he is fading; luck each year; the levers (playing time,
// the focus, later coaches) move the speed, never the destination by much. The league keeps its level (proto.js measures
// it): the growth function moves players against each other, so the calibration (60 = an average big-leaguer) holds.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // ---- The age curves: the mean change a year at each age, from 18 to 45 (index = age - 18) ----
  // body: Speed, Velocity, Range, Arm (raw physical: first to peak, first to fade); power: Raw Power (bat speed);
  // skill: Contact, Timing, Launch, Hands, Baserunning, Deception, Framing and every pitch grade; eye: Recognition,
  // Discipline, Command (judgment: last to peak, slowest to fade); stamina: a starter's Stamina (a reliever's is his role's).
  function curve(points) {
    const out = [];
    for (let a = 18; a <= 45; a++) {
      let v = points[points.length - 1][1];
      for (let i = 0; i < points.length; i++) if (a <= points[i][0]) { v = points[i][1]; break; }
      out.push(v);
    }
    return out;
  }
  const CURVES = {
    body:    curve([[23, 1.6], [24, 1.0], [25, 0.5], [27, 0], [29, -0.6], [32, -1.0], [35, -1.5], [45, -2.0]]),
    power:   curve([[24, 1.6], [25, 1.0], [26, 0.5], [29, 0], [31, -0.6], [34, -1.0], [45, -1.5]]),
    skill:   curve([[24, 1.8], [25, 1.2], [26, 0.6], [29, 0], [31, -0.6], [34, -1.0], [45, -1.5]]),
    eye:     curve([[25, 1.4], [27, 0.9], [28, 0.4], [31, 0], [33, -0.5], [45, -0.9]]),
    stamina: curve([[25, 1.5], [26, 0.5], [31, 0], [34, -0.8], [45, -1.2]])
  };
  const GROUP = {
    speed: 'body', velocity: 'body', range: 'body', arm: 'body',
    rawPower: 'power',
    contact: 'skill', timing: 'skill', launch: 'skill', hands: 'skill', baserunning: 'skill', deception: 'skill', framing: 'skill',
    recognition: 'eye', discipline: 'eye', command: 'eye',
    stamina: 'stamina'
  };
  const at = (g, age) => CURVES[g][Math.max(0, Math.min(27, Math.round(age) - 18))];

  // ---- The focuses (training, the owner's later "training"; zero-sum: the focus's ratings grow 1.5x, the rest 0.85x, and
  // for a fading player the focus's ratings fade 0.6x, the rest 1.1x) ----
  const FOCUS = {
    hitter: {
      balanced: { name: 'Balanced', r: [] },
      contact: { name: 'Contact', r: ['contact', 'timing'] },
      power: { name: 'Power', r: ['rawPower', 'launch'] },
      eye: { name: 'The eye', r: ['recognition', 'discipline'] },
      glove: { name: 'Defense', r: ['range', 'hands', 'arm', 'framing'] },
      legs: { name: 'Running', r: ['speed', 'baserunning'] }
    },
    pitcher: {
      balanced: { name: 'Balanced', r: [] },
      stuff: { name: 'Stuff', r: ['velocity', '*grades'] },
      command: { name: 'Command', r: ['command'] },
      deception: { name: 'Deception', r: ['deception'] },
      stamina: { name: 'Stamina', r: ['stamina'] },
      pitch: { name: 'One pitch', r: ['*best'] }
    }
  };
  // The league's yearly level shift (proto.js: keeping the league at its level takes about 0.5 a rating a year off everyone,
  // since the young grow faster than the old fade). Growth is relative to the league, so what a player can expect counts it.
  const DRIFT = 0.5;
  const LEVER = { focusUp: 1.5, otherUp: 0.85, focusDown: 0.6, otherDown: 1.1, reps: 0.15, repsAge: 26 };

  // ---- Luck and the lasting changes (sizes for a whole year; a step takes its share) ----
  const LUCK = { rating: 0.8, year: 0.2, group: 0.5, common: 0.5 };
  const EVENTS = {
    breakout: { p: 0.006, maxAge: 27, late: 31, lateP: 0.0015, size: [5, 10], n: [2, 3] },
    bust: { p: 0.01, maxAge: 24, size: [5, 10], n: [2, 3] },
    newPitch: { p: 0.04, grade: [35, 50] }
  };
  const PITCH_TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];

  const isPitcher = (p) => p.pos === 'P';
  function keys(p) {
    const out = Object.keys(p.ratings).filter((k) => GROUP[k] && !(k === 'stamina' && p.role !== 'SP'));
    if (isPitcher(p)) for (const t of p.pitches) out.push('@' + t);
    return out;
  }
  const groupOf = (k) => (k[0] === '@' ? 'skill' : GROUP[k]);
  const get = (p, k) => (k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k]);
  function put(p, k, v) {
    v = Math.max(20, Math.min(99, v));
    if (k[0] === '@') p.arsenal[k.slice(1)].grade = v; else p.ratings[k] = v;
  }

  // His focus's ratings (the '*grades' and '*best' shorthands opened up).
  function focusSet(p, focus) {
    const F = FOCUS[isPitcher(p) ? 'pitcher' : 'hitter'][focus || 'balanced'] || { r: [] };
    const set = {};
    for (const r of F.r) {
      if (r === '*grades') for (const t of p.pitches) set['@' + t] = true;
      else if (r === '*best') { let b = p.pitches[0]; for (const t of p.pitches) if (p.arsenal[t].grade > p.arsenal[b].grade) b = t; set['@' + b] = true; }
      else set[r] = true;
    }
    return set;
  }

  // The mean change a year at his age over his ratings (unweighted), before his own numbers.
  function meanCurve(p, age) {
    const ks = keys(p);
    return ks.reduce((s, k) => s + at(groupOf(k), age), 0) / ks.length;
  }
  // The rise still ahead of him on the curves alone: the sum of the positive mean years from his age on.
  function riseAhead(p) {
    let t = 0;
    for (let a = p.age; a < 40; a++) { const m = meanCurve(p, a); if (m <= 0) break; t += m; }
    return t;
  }

  // His hidden development numbers, from the hidden potential M2 already drew (owner's choice, Session 25): grow (his speed
  // of growth, from the potential: a 21-year-old with +10 to go and a curve that gives +9.6 grows at 1.04x), age (how well
  // he ages: 1 +- 0.3, hidden), err (the scouts' error on the potential, kept and shrunk each year), focus, log.
  function setup(p, rng) {
    if (p.dev) return p.dev;
    const ahead = riseAhead(p), hid = (p.potential && p.potential.hidden) || 0, shown = (p.potential && p.potential.shown) || 0;
    const grow = ahead >= 2 ? Math.max(0.2, Math.min(2.5, 1 + LUCK.common * (Math.max(0, hid) / ahead - 1))) : Math.max(0.4, Math.min(1.8, rng.normal(1, 0.3)));
    // Each group's own share of his growth (a toolsy kid whose eye never comes; a slap hitter who learns the zone): his
    // ratings rise apart, so a star stays a specialist with holes (DESIGN.md section 10.4).
    const mix = {};
    for (const g in CURVES) mix[g] = Math.round(Math.exp(rng.normal(0, LUCK.group) - LUCK.group * LUCK.group / 2) * 100) / 100;
    p.dev = { grow: Math.round(grow * 100) / 100, mix: mix, age: Math.round(Math.max(0.4, Math.min(1.8, rng.normal(1, 0.3))) * 100) / 100,
      err: Math.round((shown - hid) * 10) / 10, focus: 'balanced', log: [] };
    return p.dev;
  }

  // One rating's mean change over a share of a year at an age, with the levers.
  function meanChange(p, k, age, share, o) {
    return change(p, k, age, share, o) - (o.drift ? share * DRIFT : 0);
  }
  function change(p, k, age, share, o) {
    const base = at(groupOf(k), age), d = p.dev, f = o.fset || {};
    const any = Object.keys(f).length > 0;
    if (base > 0) {
      const reps = age <= LEVER.repsAge ? 1 + LEVER.reps * (o.reps || 0) : 1;
      return share * base * d.grow * ((d.mix && d.mix[groupOf(k)]) || 1) * reps * (any ? (f[k] ? LEVER.focusUp : LEVER.otherUp) : 1) * (o.coach || 1);
    }
    return share * base * d.age * (any ? (f[k] ? LEVER.focusDown : LEVER.otherDown) : 1) / (o.coach || 1);
  }

  function expected(p, years, opts) {
    const o = Object.assign({ reps: 0.5, drift: true }, opts || {});
    o.fset = focusSet(p, o.focus || (p.dev && p.dev.focus));
    const out = {};
    for (const k of keys(p)) {
      let t = 0;
      for (let y = 0; y < years; y++) t += meanChange(p, k, p.age + y, 1, o);
      out[k] = t;
    }
    return out;
  }

  // One step. Ratings are whole numbers in the game, so each keeps its fraction in dev.frac until it adds to a point.
  function step(p, rng, opts) {
    const o = Object.assign({ share: 1, reps: 0 }, opts || {});
    o.fset = focusSet(p, o.focus || p.dev.focus);
    const d = p.dev, ch = {};
    d.frac = d.frac || {};
    const yearLuck = rng.normal(0, LUCK.year) * Math.sqrt(o.share);
    for (const k of keys(p)) {
      const m = meanChange(p, k, p.age, o.share, o) + yearLuck + rng.normal(0, LUCK.rating) * Math.sqrt(o.share);
      const x = (d.frac[k] || 0) + m, whole = Math.trunc(x);
      d.frac[k] = x - whole;
      if (whole) { const before = get(p, k); put(p, k, before + whole); if (get(p, k) !== before) ch[k] = get(p, k) - before; }
    }
    let note = null;
    // The lasting changes (DESIGN.md section 8: breakouts mostly 27 and under, a rare late bloomer to about 31; busts of
    // young players with room to grow, which also lower the potential). In season M6 triggers them from hot and cold form;
    // here (the prototype's offseason) they come by chance at the year's rates.
    if (o.events !== false) {
      const E = EVENTS, ahead = riseAhead(p) * d.grow;
      const bo = p.age <= E.breakout.maxAge ? E.breakout.p : p.age <= E.breakout.late ? E.breakout.lateP : 0;
      if (rng.chance(bo * o.share)) note = lasting(p, rng, +1, ch, o);
      else if (p.age <= E.bust.maxAge && ahead >= 3 && rng.chance(E.bust.p * o.share)) note = lasting(p, rng, -1, ch, o);
      if (isPitcher(p) && o.offseason && (p.age <= 27 || p.pitches.length <= 3) && p.pitches.length < 6 && rng.chance(E.newPitch.p * (p.age <= 27 ? 1.3 : 0.8))) {
        const free = PITCH_TYPES.filter((t) => p.pitches.indexOf(t) < 0);
        const t = free[rng.int(free.length)];
        p.pitches.push(t);
        p.arsenal[t] = { grade: Math.round(rng.range(E.newPitch.grade[0], E.newPitch.grade[1])), shape: Math.round(rng.normal(0, 0.35) * 10) / 10 };
        ch['@' + t] = 'new';
        note = note || { kind: 'pitch', text: 'Learned a ' + t + ' (grade ' + p.arsenal[t].grade + ')' };
      }
    }
    if (note) d.log.push(Object.assign({ age: p.age }, note));
    return { changes: ch, note: note };
  }

  function lasting(p, rng, sign, ch, o) {
    const E = sign > 0 ? EVENTS.breakout : EVENTS.bust;
    const ks = keys(p).filter((k) => k[0] !== '@' || sign < 0 || true);
    const n = E.n[0] + rng.int(E.n[1] - E.n[0] + 1), parts = [];
    const pool = ks.slice();
    for (let i = 0; i < n && pool.length; i++) {
      const k = pool.splice(rng.int(pool.length), 1)[0], size = Math.round(rng.range(E.size[0], E.size[1])) * sign;
      const before = get(p, k);
      put(p, k, before + size);
      ch[k] = (typeof ch[k] === 'number' ? ch[k] : 0) + get(p, k) - before;
      parts.push((sign > 0 ? '+' : '') + (get(p, k) - before) + ' ' + label(k));
    }
    // A breakout raises his growth (the potential rises to match, so later growth doesn't pull him back); a bust cuts it.
    p.dev.grow = Math.round(Math.max(0.2, p.dev.grow * (sign > 0 ? 1.15 : 0.55)) * 100) / 100;
    return { kind: sign > 0 ? 'breakout' : 'bust', text: (sign > 0 ? 'Breakout: ' : 'Bust: ') + parts.join(', ') };
  }

  const LABEL = { contact: 'Contact', timing: 'Timing', launch: 'Launch', rawPower: 'Raw Power', recognition: 'Recognition',
    discipline: 'Discipline', range: 'Range', hands: 'Hands', arm: 'Arm', framing: 'Framing', speed: 'Speed',
    baserunning: 'Baserunning', velocity: 'Velocity', command: 'Command', deception: 'Deception', stamina: 'Stamina' };
  function label(k) { return k[0] === '@' ? k.slice(1) + ' grade' : LABEL[k] || k; }

  // ---- What people see: the outlook on the overall's scale (the one shared look) ----
  // potential: his overall if his ratings reach their expected best (the curves to the peak, his growth number as the scouts
  // read it); low and high: the scouts' range (wider for the young); phase: rising (potential 3+ above now), peak, fading
  // (next year's expected change -3 or worse); next: next year's expected change of his overall.
  function overallWith(p, delta) {
    const q = Object.assign({}, p, { ratings: Object.assign({}, p.ratings) });
    if (isPitcher(p)) { q.arsenal = {}; for (const t of p.pitches) q.arsenal[t] = Object.assign({}, p.arsenal[t]); }
    for (const k in delta) put(q, k, Math.round(get(q, k) + delta[k]));
    return B3.overall.of(q);
  }
  function outlook(p) {
    const d = p.dev, now = B3.overall.of(p);
    const seenGrow = d.grow * (1 + (d.err || 0) / Math.max(4, riseAhead(p) * d.grow + 4));
    const save = d.grow;
    d.grow = Math.max(0.2, seenGrow);
    const peakDelta = {}, one = expected(p, 1);
    for (const k of keys(p)) {
      let t = 0;
      for (let a = p.age; a < 40; a++) { if (meanCurve(p, a) - DRIFT <= 0) break; t += meanChange(p, k, a, 1, { fset: {}, reps: 0.5, drift: true }); }
      peakDelta[k] = t;
    }
    const pot = Math.max(now, overallWith(p, peakDelta));
    d.grow = save;
    const next = overallWith(p, one) - now;
    const spread = p.age <= 22 ? 6 : p.age <= 24 ? 5 : p.age <= 26 ? 3 : 0;
    const phase = pot >= now + 3 ? 'rising' : next <= -3 ? 'fading' : 'peak';
    return { now: now, potential: phase === 'rising' ? Math.min(99, pot) : now, low: Math.max(now, Math.min(99, pot) - spread), high: Math.min(99, pot + spread), phase: phase, next: next };
  }

  B3.growthDraft = { DRIFT: DRIFT, CURVES: CURVES, GROUP: GROUP, FOCUS: FOCUS, LEVER: LEVER, LUCK: LUCK, EVENTS: EVENTS,
    setup: setup, expected: expected, step: step, outlook: outlook, keys: keys, label: label, riseAhead: riseAhead, meanCurve: meanCurve };
})(typeof globalThis !== 'undefined' ? globalThis : this);
