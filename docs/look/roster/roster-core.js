// A draft of roster player development's logic (M3's planning session (d4), Session 55): what M6 would build into js/core/
// beside the (d2) growth function. Logic only (no DOM), so the career check (career.js) and the sample (sample.html) both
// run it. It uses the (d2) growth draft (../develop/growth.js, B3.growthDraft) and, for the young, the (d3) outlook
// (../prospects/prospects-core.js, B3.prospectsDraft). Every number, name and rule here is Claude's default (notes.md
// explains each), for the owner to keep or change.
//
//   B3.rosterDraft.VET                      the veterans' lasting changes: the cliff, steps forward and back (a year's rates)
//   B3.rosterDraft.vetEvent(p, rng, share)  one chance at a veteran's lasting change over a share of a year; returns a note
//                                           or null (moves the ratings through the same put as the growth function)
//   B3.rosterDraft.RETIRE                   the retirement chances by age, value, injuries and a job
//   B3.rosterDraft.retireChance(p, c)       his chance to retire at the season's end (c: { ovr, job, hurt, signed })
//   B3.rosterDraft.decide(p, rng, c)        'retire', 'final' (one more season, announced) or 'stay'
//   B3.rosterDraft.retireWord(p, c)         what people see: { k, text } ('final', 'maybe', 'later')
//   B3.rosterDraft.LASTING                  injuries' lasting costs (the season-ending kinds only)
//   B3.rosterDraft.injuryCost(p, rng, name) applies an injury's lasting cost on his return: { changes, rust, note } or null
//   B3.rosterDraft.asks(p, team)            what you can ask of him: [{ kind, ... , now, then, staff }] (position for good,
//                                           to the bullpen or the rotation, rest more); team: { pos: [his team's needs] }
//   B3.rosterDraft.apply(p, ask)            does it (the main position or role changes; the cost is paid, half learned back)
//   B3.rosterDraft.learn(p, share, games)   a moved player learns his new position back (half the cost over about 100 games)
//   B3.rosterDraft.project(p, rng, years, runs)   his overall over the next years: [{ age, lo, mid, hi }]
//   B3.rosterDraft.groups(p)                each of his rating groups' yearly change at his age (the veteran block's lines)
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const G = B3.growthDraft;

  const isP = (p) => p.pos === 'P';
  const ovr = (p, o) => B3.overall.of(p, o);
  const clip = (v) => Math.max(20, Math.min(99, Math.round(v)));
  const get = (p, k) => (k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k]);
  function put(p, k, v) { if (k[0] === '@') p.arsenal[k.slice(1)].grade = clip(v); else p.ratings[k] = clip(v); }
  function clone(p) { return JSON.parse(JSON.stringify(p)); }

  // ---- The veterans' lasting changes (DESIGN.md section 8: small steps forward or back; the (d2) breakouts and busts stay).
  // A year's rates; in season M6.2 triggers them from long hot or cold form (form picks who and when, the rates stay).
  //   cliff: from 32, a sudden loss of 4-8 on 2-3 body or power ratings ("lost a step", "the fastball is gone"), and he ages
  //          15% faster after it: baseball's "fell off a cliff". 1.5% at 32, +1% a year, at most 10%.
  //   step forward: 28-34, +2-4 on 1-2 eye or skill ratings ("found something": a new approach, a better grip).
  //   step back: 28 and older, -2-4 on 1-2 ratings of any kind (a bad habit, a nagging injury that lingers).
  const VET = {
    cliff: { from: 32, p: 0.015, perYear: 0.01, max: 0.10, size: [4, 8], n: [2, 3], ageAfter: 1.15 },
    forward: { from: 28, to: 34, p: 0.01, size: [2, 4], n: [1, 2] },
    back: { from: 28, p: 0.015, late: 32, lateP: 0.025, size: [2, 4], n: [1, 2] }
  };
  const CLIFF_KEYS = { hitter: ['speed', 'range', 'arm', 'rawPower'], pitcher: ['velocity', 'stamina', '*grades'] };
  const FWD_KEYS = { hitter: ['recognition', 'discipline', 'contact', 'timing', 'launch'], pitcher: ['command', 'deception', '*grades'] };

  function pool(p, list) {
    const out = [];
    for (const k of list) {
      if (k === '*grades') { if (isP(p)) for (const t of p.pitches) out.push('@' + t); }
      else if (p.ratings[k] !== undefined && !(k === 'stamina' && p.role !== 'SP')) out.push(k);
    }
    return out;
  }
  function hit(p, rng, keys, size, n, sign) {
    const ks = keys.slice(), parts = [], ch = {};
    const m = n[0] + rng.int(n[1] - n[0] + 1);
    for (let i = 0; i < m && ks.length; i++) {
      const k = ks.splice(rng.int(ks.length), 1)[0], before = get(p, k);
      put(p, k, before + sign * Math.round(rng.range(size[0], size[1])));
      const d = get(p, k) - before;
      if (d) { ch[k] = d; parts.push((d > 0 ? '+' : '') + d + ' ' + G.label(k)); }
    }
    return { ch: ch, text: parts.join(', ') };
  }
  function vetEvent(p, rng, share) {
    const a = p.age, kind = isP(p) ? 'pitcher' : 'hitter';
    const cliffP = a >= VET.cliff.from ? Math.min(VET.cliff.max, VET.cliff.p + VET.cliff.perYear * (a - VET.cliff.from)) : 0;
    const fwdP = a >= VET.forward.from && a <= VET.forward.to ? VET.forward.p : 0;
    const backP = a >= VET.back.late ? VET.back.lateP : a >= VET.back.from ? VET.back.p : 0;
    let r = null;
    if (cliffP && rng.chance(cliffP * share)) {
      r = hit(p, rng, pool(p, CLIFF_KEYS[kind]), VET.cliff.size, VET.cliff.n, -1);
      p.dev.age = Math.round(Math.min(2, p.dev.age * VET.cliff.ageAfter) * 100) / 100;
      r.kind = 'cliff'; r.text = (isP(p) ? 'Lost life on his stuff: ' : 'Lost a step: ') + r.text;
    } else if (fwdP && rng.chance(fwdP * share)) {
      r = hit(p, rng, pool(p, FWD_KEYS[kind]), VET.forward.size, VET.forward.n, +1);
      r.kind = 'step'; r.text = 'Step forward: ' + r.text;
    } else if (backP && rng.chance(backP * share)) {
      r = hit(p, rng, G.keys(p), VET.back.size, VET.back.n, -1);
      r.kind = 'back'; r.text = 'Step back: ' + r.text;
    }
    if (!r || !r.text.replace(/^[^:]+: /, '')) return null;
    const note = { kind: r.kind, text: r.text, age: a, changes: r.ch };
    if (p.dev) p.dev.log.push({ age: a, kind: r.kind, text: r.text });
    return note;
  }

  // ---- Retirements: at the season's end (after the last out of the postseason), each player decides. Chance by age, times how
  // good he still is (stars play on), a serious injury late in a career, and whether anyone wants him (a job: on a 40 or,
  // from M7, a contract for next year). A player 34+ who decides to go while still useful (overall 45+, with a job) may
  // instead announce one final season (a farewell: he plays it, then retires whatever happens). Before free agency (M7) a
  // player let go at 30+ who isn't signed by Opening Day retires.
  const RETIRE = {
    age: { 30: 0.005, 31: 0.015, 32: 0.03, 33: 0.05, 34: 0.08, 35: 0.12, 36: 0.18, 37: 0.26, 38: 0.36, 39: 0.48, 40: 0.6, 41: 0.72, 42: 0.85 },
    value: [[70, 0.35], [60, 0.55], [50, 0.8], [40, 1.1], [0, 1.6]],   // [overall from, x]
    hurt: 1.6,        // a season-ending injury this year, at 32+
    noJob: 3,         // not on a 40 (and, from M7, no contract): x3
    signed: 0.4,      // under contract for next year (M7)
    final: { age: 34, ovr: 45, p: 0.5 },  // ... deciding to go, he announces one more, final season instead
    max: 0.95
  };
  function retireChance(p, c) {
    const a = Math.min(42, p.age);
    let x = a < 30 ? 0 : RETIRE.age[a];
    if (!x) return 0;
    const v = c.ovr !== undefined ? c.ovr : ovr(p);
    for (const [from, m] of RETIRE.value) if (v >= from) { x *= m; break; }
    if (c.hurt && p.age >= 32) x *= RETIRE.hurt;
    if (c.job === false) x *= RETIRE.noJob;
    if (c.signed) x *= RETIRE.signed;
    return Math.min(RETIRE.max, x);
  }
  function decide(p, rng, c) {
    if (p.finalSeason) return 'retire';
    if (!rng.chance(retireChance(p, c))) return 'stay';
    const v = c.ovr !== undefined ? c.ovr : ovr(p), F = RETIRE.final;
    if (p.age >= F.age && v >= F.ovr && c.job !== false && rng.chance(F.p)) return 'final';
    return 'retire';
  }
  // What people see (no number: a chance would read as a promise): his announced final season, "could retire" when the chance
  // this winter is a quarter or more, "plays on" otherwise (nothing shown under 33).
  function retireWord(p, c) {
    if (p.finalSeason) return { k: 'final', text: 'Final season: he has said he will retire after it' };
    const x = retireChance(p, c);
    if (x >= 0.25) return { k: 'maybe', text: 'Could retire after the season' };
    if (p.age >= 33) return { k: 'later', text: 'Plans to play on' };
    return null;
  }

  // ---- Injuries' lasting costs (Claude's default: the light version; deeper injuries stay after the release). Only the
  // season-ending kinds leave a mark, applied when he returns, through the growth function's ratings (a note on his page);
  // larger at 32+ (x1.5) and smaller at 25 and under (x0.7). Rust: he comes back cold (his form starts at -rust and fades as
  // form does, half in about 12 days: DESIGN.md section 8), so his first weeks back look worse than his ratings.
  const LASTING = {
    'UCL tear (Tommy John surgery)': { p: { velocity: [0, 3], command: [0, 2] }, rust: 4 },
    'torn labrum': { p: { velocity: [2, 6], '*grades': [0, 3] }, h: { arm: [1, 4], rawPower: [0, 3] }, rust: 4 },
    'torn ACL': { h: { speed: [2, 6], range: [1, 4] }, rust: 3 },
    'torn Achilles tendon': { h: { speed: [3, 8], range: [2, 5], rawPower: [0, 2] }, rust: 3 }
  };
  const SHORT = { 'UCL tear (Tommy John surgery)': 'Tommy John surgery', 'torn labrum': 'torn labrum', 'torn ACL': 'torn ACL', 'torn Achilles tendon': 'torn Achilles' };
  function injuryCost(p, rng, name) {
    const L = LASTING[name];
    if (!L) return null;
    const t = isP(p) ? L.p : L.h;
    if (!t) return null;
    const scale = p.age >= 32 ? 1.5 : p.age <= 25 ? 0.7 : 1, ch = {}, parts = [];
    for (const key in t) {
      const ks = key === '*grades' ? p.pitches.map((x) => '@' + x) : [key];
      const loss = Math.round(rng.range(t[key][0], t[key][1]) * scale);
      for (const k of ks) {
        if (get(p, k) === undefined || !loss) continue;
        const before = get(p, k);
        put(p, k, before - loss);
        if (get(p, k) !== before) ch[k] = get(p, k) - before;
      }
      if (loss) parts.push('-' + loss + ' ' + (key === '*grades' ? 'every pitch' : G.label(key)));
    }
    const text = 'After the ' + SHORT[name] + ': ' + (parts.length ? parts.join(', ') : 'back as he was');
    if (p.dev) p.dev.log.push({ age: p.age, kind: 'injury', text: text });
    return { changes: ch, rust: L.rust, note: { kind: 'injury', text: text } };
  }

  // ---- What you can ask of a player (beside the (d2) focus). Each is permanent until you ask again; the CPU's staffs ask the
  // same things by the same rule ('staff': true when the staff would ask it now). A proud veteran may refuse (below).
  //   move: his main position for good, along the built ladder (SS -> 2B or 3B -> 1B, 2B <-> 3B, outfield spots, C -> 1B,
  //         anyone -> DH; never back up). He pays the move's cost in Range, Hands and Arm at once (as he would playing there a
  //         day), and learns half of it back over about 100 games at the new spot. The staff asks when his glove no longer
  //         plays where he is (fielding about 8+ runs a season worse than an average big-leaguer's there: aging legs at
  //         shortstop), moving him to the hardest spot where he would be within 3 runs of average after the cost (the
  //         difficulty order is FanGraphs' position adjustments, as WAR uses them), or else where he saves the most if that
  //         is 5+ runs; only from 27 (a young player's glove may still grow), a catcher from 30. Never DH for good by the staff (the lineup's DH is Manage Team's daily choice;
  //         you may ask it). The overall isn't compared across positions: it is measured against each
  //         position's own average, so a center fielder reads higher in left without being worth more.
  //   pen: a starter to the bullpen for good: short outings add 2 Velocity (MLB: about 1-2 mph in relief), his Stamina no
  //        longer counts, his overall is on the relievers' scale. The staff asks at 30+ when his Stamina is under 40 or his
  //        reliever's overall beats his starter's by 6+.
  //   rotation: a reliever to the rotation (27 and under): -2 Velocity, his Stamina starts at 40 and grows on the stamina
  //             curve; the staff asks when his starter's overall would beat the rotation's weakest.
  //   rest: more planned days off (about one start in 8 instead of one in 22) for a regular 31 or older: his injury chance's
  //         age part is halved; it doesn't slow his aging.
  const ASK = { floor: -8, fits: -3, save: 5, learn: 0.5, learnGames: 100, pen: { age: 30, stamina: 40, gain: 6, velo: 2 }, rot: { age: 27, stamina: 40, velo: -2 },
    rest: { age: 31, starts: 0.875, injury: 0.5 }, moveAge: 27, catcherAge: 30 };
  const HARD = { C: 12.5, SS: 7.5, '2B': 2.5, '3B': 2.5, CF: 2.5, RF: -7.5, LF: -7.5, '1B': -12.5, DH: -17.5 };
  const LADDER = ['SS', '2B', '3B', '1B'];
  function places(p) {
    const out = [];
    for (const pos of ['2B', '3B', '1B', 'LF', 'CF', 'RF', 'DH']) {
      if (pos === p.pos) continue;
      const c = B3.staff.moveCost(p, pos);
      if (c === null) continue;
      out.push({ pos: pos, cost: c });
    }
    return out;
  }
  function asOther(p, pos, cost) {
    const q = clone(p);
    for (const k of ['range', 'hands', 'arm']) if (q.ratings[k] !== undefined) q.ratings[k] = clip(q.ratings[k] - cost);
    q.pos = pos;
    return q;
  }
  // His fielding runs a season at pos against an average big-leaguer's there (the overall's own parts: Range, Hands, Arm,
  // Framing, and the fielding share of his Speed).
  function fielding(p, pos) {
    if (pos === 'DH') return 0;
    const a = B3.overall.detail(p, { pos: pos }).parts, d = B3.overall.detail(p, { pos: 'DH' }).parts;
    return Math.round((a.range || 0) + (a.hands || 0) + (a.arm || 0) + (a.framing || 0) + (a.speed || 0) - (d.speed || 0));
  }
  function asks(p, team) {
    const out = [], now = ovr(p);
    if (!isP(p)) {
      const here = p.pos === 'DH' ? 0 : fielding(p, p.pos);
      const opts = places(p).map((x) => {
        const q = asOther(p, x.pos, x.cost), ql = asOther(p, x.pos, Math.round(x.cost * (1 - ASK.learn)));
        return { kind: 'move', pos: x.pos, cost: x.cost, now: now, then: ovr(q), learned: ovr(ql), here: here, there: fielding(q, x.pos), thereLearned: fielding(ql, x.pos) };
      });
      const weak = p.pos !== 'DH' && here <= ASK.floor && p.age >= (p.pos === 'C' ? ASK.catcherAge : ASK.moveAge);
      const need = team && team.need;
      let pick = null;
      for (const o of opts) if (o.pos !== 'DH' && o.there >= ASK.fits && HARD[o.pos] < HARD[p.pos] && (!pick || HARD[o.pos] > HARD[pick.pos])) pick = o;
      // None fits: the spot that saves the most, if it saves 5+ runs (never DH: the lineup's DH is Manage Team's daily choice).
      if (weak && !pick) for (const o of opts) if (o.pos !== 'DH' && HARD[o.pos] < HARD[p.pos] && o.there - here >= ASK.save && (!pick || o.there > pick.there)) pick = o;
      for (const o of opts) { o.staff = (weak && o === pick) || !!(need && need.indexOf(o.pos) >= 0 && o.there >= ASK.fits); out.push(o); }
      if (p.age >= ASK.rest.age) out.push({ kind: 'rest', now: now, then: now, staff: p.age >= 34 || (p.pos === 'C' && p.age >= 32) });
    } else if (p.role === 'SP') {
      const q = clone(p); q.role = 'MR'; q.ratings.velocity = clip(q.ratings.velocity + ASK.pen.velo);
      const then = ovr(q, { role: 'RP' });
      out.push({ kind: 'pen', now: now, then: then, staff: p.age >= ASK.pen.age && (p.ratings.stamina < ASK.pen.stamina || then >= now + ASK.pen.gain) });
    } else if (p.age <= ASK.rot.age) {
      const q = clone(p); q.role = 'SP'; q.ratings.stamina = Math.max(q.ratings.stamina || 0, ASK.rot.stamina); q.ratings.velocity = clip(q.ratings.velocity + ASK.rot.velo);
      const then = ovr(q, { role: 'SP' });
      out.push({ kind: 'rotation', now: now, then: then, staff: !!(team && team.rotationLow !== undefined && then > team.rotationLow + 2) });
    }
    return out;
  }
  // ---- Players may refuse (owner's choice, Session 55; the rule is Claude's default, with no morale system: that stays after
  // the release). Only veterans 30+ say no, the likelier the better he still is at what he does now (an established star
  // won't leave shortstop or the rotation lightly): (overall - 55) / 30, at most 0.8; less when his decline is plain (the staff
  // would ask it: x0.6), half for more rest. A refusal stands until the next season: the same ask can't be made again before
  // the rollover (his decline usually makes the case by then). The CPU's staffs get the same answers.
  const REFUSE = { age: 30, from: 55, span: 30, max: 0.8, plain: 0.6, rest: 0.5 };
  function refuseChance(p, a) {
    if (p.age < REFUSE.age) return 0;
    let x = Math.max(0, Math.min(REFUSE.max, (a.now - REFUSE.from) / REFUSE.span));
    if (a.staff) x *= REFUSE.plain;
    if (a.kind === 'rest') x *= REFUSE.rest;
    return x;
  }
  function answer(p, a, rng, year) {
    if (p.refused && p.refused[a.kind + (a.pos || '')] === year) return 'no';
    if (rng.chance(refuseChance(p, a))) { p.refused = p.refused || {}; p.refused[a.kind + (a.pos || '')] = year; return 'no'; }
    apply(p, a);
    return 'yes';
  }
  function apply(p, a) {
    if (a.kind === 'move') {
      for (const k of ['range', 'hands', 'arm']) if (p.ratings[k] !== undefined) p.ratings[k] = clip(p.ratings[k] - a.cost);
      p.moved = { from: p.pos, to: a.pos, owed: Math.round(a.cost * ASK.learn * 10) / 10, games: 0 };
      p.pos = a.pos;
      return 'Moved to ' + a.pos + ' for good';
    }
    if (a.kind === 'pen') { p.role = 'MR'; p.ratings.velocity = clip(p.ratings.velocity + ASK.pen.velo); return 'Moved to the bullpen'; }
    if (a.kind === 'rotation') { p.role = 'SP'; p.ratings.stamina = Math.max(p.ratings.stamina || 0, ASK.rot.stamina); p.ratings.velocity = clip(p.ratings.velocity + ASK.rot.velo); return 'Moved to the rotation'; }
    if (a.kind === 'rest') { p.rest = true; return 'Rests more'; }
    return '';
  }
  // Learning the new position back: games played there pay back the owed points in step (whole points as they add up).
  function learn(p, games) {
    const m = p.moved;
    if (!m || m.owed <= 0) return 0;
    const before = m.owed, give = Math.min(m.owed, m.owed / Math.max(1, ASK.learnGames - m.games) * games);
    m.games += games; m.owed = Math.round((m.owed - give) * 100) / 100;
    const whole = Math.floor(before) - Math.floor(m.owed);
    if (whole > 0) for (const k of ['range', 'hands', 'arm']) if (p.ratings[k] !== undefined) p.ratings[k] = clip(p.ratings[k] + whole);
    if (m.owed <= 0.01) delete p.moved;
    return whole;
  }

  // ---- His next years, as a range: the growth function run forward many times on a copy (luck, the lasting changes and the
  // league's yearly shift included). lo-hi: the 5th to the 95th of his futures, which held about eight in ten of real seasons
  // in the career check (the futures miss some of the league's churn: the yearly pull back to its level, teams' changes).
  const RANGE = { lo: 0.05, hi: 0.95 };
  function project(p, rng, years, runs) {
    runs = runs || 60;
    const rows = [];
    for (let y = 1; y <= years; y++) rows.push([]);
    for (let r = 0; r < runs; r++) {
      const q = clone(p);
      for (let y = 1; y <= years; y++) {
        G.step(q, rng, { share: 1, reps: 0.8, drift: true, offseason: true });
        vetEvent(q, rng, 1);
        q.age++;
        rows[y - 1].push(ovr(q));
      }
    }
    const qt = (xs, f) => { const v = xs.slice().sort((a, b) => a - b); return v[Math.min(v.length - 1, Math.floor(f * v.length))]; };
    return rows.map((xs, i) => ({ age: p.age + i + 1, lo: qt(xs, RANGE.lo), mid: qt(xs, 0.5), hi: qt(xs, RANGE.hi) }));
  }

  // ---- Each group's yearly change at his age (the curve, his aging or growth speed, his group share), for the block's lines.
  const GROUP_NAME = { hitter: { body: 'Legs and arm', power: 'Power', skill: 'Bat and glove skill', eye: 'The eye' },
    pitcher: { body: 'Velocity', skill: 'Pitches and deception', eye: 'Command', stamina: 'Stamina' } };
  function groups(p) {
    const kind = isP(p) ? 'pitcher' : 'hitter', out = [];
    for (const g in GROUP_NAME[kind]) {
      if (g === 'stamina' && p.role !== 'SP') continue;
      const base = G.CURVES[g][Math.max(0, Math.min(27, p.age - 18))], d = p.dev || { grow: 1, age: 1, mix: {} };
      let v = base > 0 ? base * d.grow * ((d.mix && d.mix[g]) || 1) : base * d.age;
      v -= G.DRIFT;
      out.push({ g: g, name: GROUP_NAME[kind][g], perYear: Math.round(v * 10) / 10 });
    }
    return out;
  }

  B3.rosterDraft = { VET: VET, vetEvent: vetEvent, RETIRE: RETIRE, retireChance: retireChance, decide: decide, retireWord: retireWord,
    LASTING: LASTING, injuryCost: injuryCost, REFUSE: REFUSE, refuseChance: refuseChance, answer: answer, ASK: ASK, HARD: HARD, asks: asks, fielding: fielding, apply: apply, learn: learn, project: project, groups: groups, LADDER: LADDER };
})(typeof globalThis !== 'undefined' ? globalThis : this);
