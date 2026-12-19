// R2.3r6 (ii): the answer key v2 (state.md 337; phase2-r23.md 6.3 item 1p with r6's fixes (a)-(i)). r4's rescore.js
// (tools/lib/audit/r23r4/rescore.js, its header and conventions 1-9 kept) corrected to rule 9.16's text as the architect ruled
// in state.md 335, each change marked "v2" in the code:
//  v2.1 The strict reading is the default (335 ruling 1; r6 fix (e), Claude's default to keep it flat): on a play where the
//       batter reaches on an error, every other runner's advance on that play is the error's (they hold their bases in R).
//       opts.primaryROE gives r4's old primary back (runners keep their moves), for comparison only.
//  v2.2 Catcher's interference (res 'CI', r6 fix (c), (d)) is treated as the batter reaching on an error: the batter is an out
//       in R (toward R's third out) and is not in R; the other runners hold (9.16(b): "because of interference").
//  v2.3 A walk-off (opts.walkoff, the half ended the game on its last event; 335 ruling 3): the log clears the bases, but the
//       runners left on base on that last play were not put out, so they are not outs in R.
//  v2.4 A runner who reached on an error (or interference) is never earned (335 ruling 4; 9.16(b)): a play's earned count goes
//       only to scorers in R. Keyed on the plate appearance (r6 fix (d)): a batter up again in the half starts afresh.
//  v2.5 A steal throw that gets away (event 'sbe', R2.3r6 (iv)) helps every runner it moves by the whole move, like a
//       pickoff throw that gets away (convention 4).
//  The count is TEAM-LEVEL: the key has no pitcher, so it never applies 9.16(i)'s reliever clause; that is B-Ref's team ER
//  (r6 fix (h), tools/lib/audit/r23r6/bref-check.md). Written from the rule's text and 335's rulings, not from game.js.
// --- r4's header follows ---
'use strict';

function rescore(events, opts) {
  opts = opts || {};
  const strictROE = !opts.primaryROE, k3AsPB = !!opts.k3AsPB; // v2.1: strict by default
  const walkoff = !!opts.walkoff, lastIdx = events.length - 1;
  const runs = [];
  let act = [null, null, null];          // actual bases (ids)
  const rp = new Map();                  // R position (1..3) of every runner in R
  const lastAid = new Map();             // runner -> the kind of the last aid ('adv' | 'pb' | 'poe' | 'held')
  const absent = new Map();              // a runner not in R -> 'placed' | 'roe'
  let ro = 0, done = false;
  const abase = new Map();               // actual base of every runner after the last event (0 = gone), the tie-break for the order in R
  const setAct = (bs, scored) => { for (const k of [...abase.keys()]) abase.set(k, scored.has(k) ? 4 : 0); bs.forEach((id, k) => { if (id) abase.set(id, k + 1); }); };

  // actual destination (0 out, 1..3 base, 4 home) of every runner and batter after an event, from `after` (ids on the bases) and `scoredIds`
  let woLast = false; // v2.3: on a walk-off's last play, a runner missing from the bases and not scored was left on base, not out
  const destOf = (id, after, scored) => (scored.has(id) ? 4 : (after.indexOf(id) >= 0 ? after.indexOf(id) + 1 : (woLast ? -1 : 0)));

  // move runners in R by their actual move; aid[id] = bases of help; returns the ids that scored in R and the R outs among the runners
  function move(before, after, scored, aid, e) {
    const out = { scoredR: new Set(), runnerOuts: 0, ids: [] };
    for (let k = 0; k < 3; k++) {
      const id = before[k]; if (!id) continue;
      const d = destOf(id, after, scored), from = k + 1;
      if (!rp.has(id)) continue;                         // not in R: moves in the actual world only
      if (d === -1) continue;                            // v2.3: left on base by a walk-off
      if (d === 0) { rp.delete(id); out.runnerOuts++; continue; }
      const a = aid[id] || 0;
      if (a) lastAid.set(id, aid.kind || 'adv');
      let np = rp.get(id) + (d - from) - a;
      if (e && e.res === 'HR') np = 4;                    // a home run scores every runner, aided or not (the run is earned)
      else if (opts.lenient && d === 4 && e && e.e === 'pa' && np < 4) {   // VARIANT "lenient": the aided runner would have scored anyway from 2nd on a hit, from 3rd on an out
        const hit = /^(1B|2B|3B)$/.test(e.res), r0 = rp.get(id);
        if ((hit && r0 >= 2) || (!hit && r0 >= 3)) np = 4;
      }
      if (np < 1) np = 1;
      rp.set(id, np);
    }
    return out;
  }
  const settle = (scoredR) => {                           // runners at 4+ score in R; a runner ahead is pushed up by one behind him
    const ord = () => [...rp.keys()].sort((x, y) => (rp.get(y) - rp.get(x)) || ((abase.get(y) || 0) - (abase.get(x) || 0)));
    let ids = ord();
    for (let k = ids.length - 1; k >= 1; k--) if (rp.get(ids[k]) >= rp.get(ids[k - 1])) rp.set(ids[k - 1], rp.get(ids[k]) + 1);
    for (const id of ord()) if (rp.get(id) >= 4) { scoredR.add(id); rp.delete(id); }
  };

  // one play's runs: the earned count is what R scored (nothing after R's third out or on a voiding play), capped at the actual runs;
  // each actual scorer gets a label by identity first (absent / unknown / after3 / aided), then the earned flags go to as many as R's count
  function emit(idx, e, sR, wasDone, voidPlay, before) {
    const sc = e.sc || []; if (!sc.length) return;
    const noEarned = wasDone || voidPlay;
    const labelled = sc.map((s) => {
      let why = null;
      if (absent.has(s.r)) why = absent.get(s.r);
      else if (s.r !== e.b && before.indexOf(s.r) < 0) why = 'unknown';
      else if (noEarned) why = 'after3';
      else if (!sR.has(s.r)) why = lastAid.get(s.r) || (e.e === 'pa' ? 'adv' : e.e);
      return { r: s.r, why };
    });
    const inR = labelled.filter((x) => x.why !== 'roe' && x.why !== 'placed' && x.why !== 'unknown').length; // v2.4
    let nE = noEarned ? 0 : Math.min(sR.size, sc.length, inR);
    // earned flags to the scorers that have no reason first
    const order = labelled.map((x, n) => n).sort((a, b) => (labelled[a].why ? 1 : 0) - (labelled[b].why ? 1 : 0));
    const earned = new Set(order.slice(0, nE));
    labelled.forEach((x, n) => { const ok = earned.has(n); runs.push({ i: idx, r: x.r, earned: ok, why: ok ? null : (x.why || (lastAid.get(x.r)) || (e.e === 'pa' ? 'adv' : e.e)) }); });
  }

  events.forEach((e, idx) => {
    if (e.e === 'placed') { act[e.base - 1] = e.r; absent.set(e.r, 'placed'); abase.set(e.r, e.base); return; }
    if (e.e === 'sb') {
      if (rp.has(e.r)) rp.set(e.r, Math.min(3, rp.get(e.r) + 1));
      if (e.from < 3) { act[e.from] = e.r; abase.set(e.r, e.from + 1); } else abase.set(e.r, 4); act[e.from - 1] = null;
      const lead = rp.get(e.r); if (lead !== undefined) settle(new Set());
      return;
    }
    if (e.e === 'cs') {
      if (rp.has(e.r)) { rp.delete(e.r); ro++; if (ro >= 3) done = true; }
      act[e.from - 1] = null; abase.set(e.r, 0); return;
    }
    if (e.e === 'wp' || e.e === 'bk' || e.e === 'pb' || e.e === 'poe' || e.e === 'sbe') { // v2.5: sbe
      const before = e.bs, after = e.to, scored = new Set((e.sc || []).map((s) => s.r));
      const aid = { kind: e.e };
      if (e.e === 'pb' || e.e === 'poe' || e.e === 'sbe') for (let k = 0; k < 3; k++) { const id = before[k]; if (!id) continue; aid[id] = destOf(id, after, scored) - (k + 1); }
      const wasDone = done;
      const m = move(before, after, scored, aid, e);
      if (m.runnerOuts) { ro += m.runnerOuts; if (ro >= 3) done = true; }
      const sR = new Set(); setAct(after, scored); settle(sR);
      emit(idx, e, sR, wasDone, false, before);
      setAct(after, scored);
      act = after.slice(); return;
    }
    if (e.e !== 'pa') return;

    // a plate appearance: who was where before, who is where after
    absent.delete(e.b); rp.delete(e.b);                   // v2.4: a batter up again in the half starts afresh
    woLast = walkoff && idx === lastIdx;                  // v2.3
    const before = act.slice(), after = e.bs.slice(), scored = new Set((e.sc || []).map((s) => s.r));
    const wasDone = done;
    const aid = { kind: 'adv' };
    const roePlay = e.res === 'E' || e.res === 'CI';       // v2.2
    const k3Play = !!e.k3 && e.res === 'K';
    const batterIsOutInR = roePlay || (k3Play && k3AsPB);
    if (roePlay && strictROE) { aid.kind = 'roe'; for (let k = 0; k < 3; k++) { const id = before[k]; if (id && destOf(id, after, scored) > 0) aid[id] = destOf(id, after, scored) - (k + 1); } }
    if (e.err) for (const id of e.err.r || []) if (id !== e.b) aid[id] = (aid[id] || 0) + (e.err.bases || 1);
    const m = move(before, after, scored, aid, e);
    // the batter
    const bd = destOf(e.b, after, scored);
    let batterOutR = false;
    if (batterIsOutInR) { batterOutR = true; absent.set(e.b, 'roe'); }
    else if (bd <= 0 && /^(GO|FO|LO|PO|SF|SH|DP|K)$/.test(e.res)) batterOutR = true;   // put out in the actual world (v2.3: also on a walk-off's last play)
    else if (bd <= 0) rp.set(e.b, 1);                     // a walk-off hit: the log clears the bases
    else if (bd >= 1) {
      const a = (e.err && (e.err.r || []).indexOf(e.b) >= 0) ? (e.err.bases || 1) : 0;
      if (a) lastAid.set(e.b, 'adv');
      rp.set(e.b, Math.max(1, bd - a));
    }
    // outs in R: the R runners put out + the batter (an out in R)
    let rOuts = m.runnerOuts + (batterOutR ? 1 : 0);
    // the actual-world outs beyond these were made on runners not in R (ignored)
    const voidPlay = (ro + rOuts >= 3) && (batterOutR || e.res === 'DP' || e.res === 'FC' || (m.runnerOuts > 0 && !/^(1B|2B|3B|HR|BB|HBP)$/.test(e.res)));
    ro += rOuts; if (ro >= 3) done = true;
    const sR = new Set(); setAct(after, scored); settle(sR);
    emit(idx, e, sR, wasDone, voidPlay, before);
    setAct(after, scored);
    act = after;
    woLast = false;
  });
  return runs;
}

module.exports = { rescore };
