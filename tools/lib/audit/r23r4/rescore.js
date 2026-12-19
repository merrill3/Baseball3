// R2.3r4 (c): an independent re-scoring of a half-inning's runs by Official Scoring Rule 9.16(a) (state.md 314; phase2-r23.md 6.3 item 1k).
//
// METHOD, written before any engine number was read, from the rule's text and not from js/core/game.js (a grep for "earned" surfaced three
// comment lines of game.js while I set up, which say the engine tracks outs lost to errors, makes the placed runner's run unearned and gives
// a reliever no benefit from earlier errors; I read no code and no `er` flag, and the table below was written afterwards).
//
// The rule (9.16(a), (c), (d), (g), paraphrased): an earned run is one the pitcher is held accountable for. The scorer reconstructs the
// inning WITHOUT the errors (catcher's interference included) and passed balls, giving the benefit of the doubt to the pitcher in deciding
// which bases the runners would have reached. A run is unearned if (c) the runner reached first base on an error that prevented an out
// (the batter reaches on a fielding error, would have been out), or (d) the runner's advance was aided by an error, a passed ball or an
// error on a pickoff throw and the run would not have scored without that help; and a run that scores after the third out of the
// reconstructed inning (the three outs the defense would have made but for the errors) is unearned. No run scores on the play that
// makes the third out when that out is the batter's, or a force out. (g) The runner placed on second in extra innings is treated as one
// who reached on an error: his run is unearned. Wild pitches and balks are not errors. (i), the reliever's clause (a reliever gets no
// benefit from errors made before he came in), moves earned runs between pitchers; it isn't built here, and the report gives the
// disagreement for all half-innings and for those with one pitcher.
//
// The log has no counterfactual, so the reconstruction is a replay of the actual log events with these conventions (each is the one that
// reads the rule's "benefit of the doubt" most directly; the two I'm least sure of get a sensitivity variant, run beside the primary):
//  1. A runner in the reconstruction ("R") has a position = his actual base minus the bases an error, passed ball or pickoff-throw error
//     gave him (his "aid"). Every actual advance, steal, wild-pitch or balk move applies to R unchanged. A run is earned iff the runner is in R
//     and his R position reaches home, R's third out hasn't been made before the play, and the play isn't a third-out play that voids runs.
//  2. A batter who reaches on a fielding error (res 'E') is not in R: he is an out in R (R outs + 1). PRIMARY: every other runner keeps his
//     actual advance on that play (the benefit of the doubt to the pitcher). VARIANT "strict": every runner's advance on that play counts as
//     error aid (nobody advances in R).
//  3. A play with `err` (an error that gave runners extra bases on a hit or an out): each runner in err.r gets err.bases of aid (the batter's
//     base too). Runners in R can't share a base: a runner behind who would land on or past the runner ahead is held one base behind him (aid).
//  4. Passed ball and pickoff-throw error: every runner who moves gets aid equal to his move. Wild pitch and balk: no aid.
//  5. A dropped third strike the batter reaches on (res K with k3): PRIMARY, a wild pitch (no error, the batter is on first, the pitcher's
//     responsibility: benefit of the doubt). VARIANT "k3pb": a passed ball (the batter is an out in R).
//  6. The placed runner is not in R (his run is unearned), and an out made on him is not an R out. Likewise a runner who reached on an error.
//  7. An actual out of a runner who is in R is an R out (a caught stealing, a force, a double play's second out, a tag on a hit).
//     An actual out of a runner who isn't in R is not.
//  8. R's third out: every run afterwards in the half-inning is unearned ("after3"). On the play that makes R's third out, its runs are void
//     (unearned) if the out is the batter's or a force; if a runner was tagged out on a hit, a walk or a steal the runs before the out count.
//  VARIANT "lenient" (convention 1 relaxed): an aided runner whose actual run scored on a hit counts as scoring in R if he was on 2nd or 3rd in R, and on an out
//     if he was on 3rd (he would have scored anyway); a home run scores every runner (all variants).
//  9. Sources of an unearned run, in this order (so they sum): "placed" / "roe" (the runner isn't in R), "after3", "pb" / "poe" / "adv"
//     (aided by that kind; the kind of the last aid), "held" (held back by a runner ahead who was aided).
//
// REVISION (after the first run's aggregate was seen; bugs, disclosed): (1) a walk-off hit leaves the batter off the bases in the log, and the
// first version scored that batter as out: a batter is out only when `res` is an out result (GO FO LO PO SF SH DP, or K without k3).
// (2) A runner who scored in the actual world but not in R stayed on a base in R and blocked later runners ("held" was 2,518 runs): R-runners
// are now pushed ahead instead (a trailing runner's R position can't reach the base of the runner ahead; the runner ahead moves up and may score
// in R). (3) Because who scores can swap between the two worlds, the comparison is by earned-run COUNT on each play and half-inning
// (earned = the runs R scores, capped at the actual runs), not run by run; the per-run reasons are labelled afterwards. The conventions 1-9
// are unchanged. (The "benefit of the doubt to the pitcher" of 9.16(a) favours UNEARNED when a run is in doubt; strict ROE and the delta
// model of convention 1 read it that way, the primary's ROE play reads it the other way: both are run, the report gives both.)
//
// rescore(events, opts) takes the log's events of ONE half-inning (the pa, wp, pb, bk, poe, sb, cs and placed events in order; pitch, sub
// and half events are ignored) and returns a list { i, r, earned, why } with one entry per run, i the event's index in `events`, r the
// runner. It reads only: e.e, b, res, out, sc[].r, bs, to, from, r, base, err.{bases,r}, k3. It never reads sc[].er.
'use strict';

function rescore(events, opts) {
  opts = opts || {};
  const strictROE = !!opts.strictROE, k3AsPB = !!opts.k3AsPB;
  const runs = [];
  let act = [null, null, null];          // actual bases (ids)
  const rp = new Map();                  // R position (1..3) of every runner in R
  const lastAid = new Map();             // runner -> the kind of the last aid ('adv' | 'pb' | 'poe' | 'held')
  const absent = new Map();              // a runner not in R -> 'placed' | 'roe'
  let ro = 0, done = false;
  const abase = new Map();               // actual base of every runner after the last event (0 = gone), the tie-break for the order in R
  const setAct = (bs, scored) => { for (const k of [...abase.keys()]) abase.set(k, scored.has(k) ? 4 : 0); bs.forEach((id, k) => { if (id) abase.set(id, k + 1); }); };

  // actual destination (0 out, 1..3 base, 4 home) of every runner and batter after an event, from `after` (ids on the bases) and `scoredIds`
  const destOf = (id, after, scored) => (scored.has(id) ? 4 : (after.indexOf(id) >= 0 ? after.indexOf(id) + 1 : 0));

  // move runners in R by their actual move; aid[id] = bases of help; returns the ids that scored in R and the R outs among the runners
  function move(before, after, scored, aid, e) {
    const out = { scoredR: new Set(), runnerOuts: 0, ids: [] };
    for (let k = 0; k < 3; k++) {
      const id = before[k]; if (!id) continue;
      const d = destOf(id, after, scored), from = k + 1;
      if (!rp.has(id)) continue;                         // not in R: moves in the actual world only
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
    let nE = noEarned ? 0 : Math.min(sR.size, sc.length);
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
    if (e.e === 'wp' || e.e === 'bk' || e.e === 'pb' || e.e === 'poe') {
      const before = e.bs, after = e.to, scored = new Set((e.sc || []).map((s) => s.r));
      const aid = { kind: e.e };
      if (e.e === 'pb' || e.e === 'poe') for (let k = 0; k < 3; k++) { const id = before[k]; if (!id) continue; aid[id] = destOf(id, after, scored) - (k + 1); }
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
    const before = act.slice(), after = e.bs.slice(), scored = new Set((e.sc || []).map((s) => s.r));
    const wasDone = done;
    const aid = { kind: 'adv' };
    const roePlay = e.res === 'E';
    const k3Play = !!e.k3 && e.res === 'K';
    const batterIsOutInR = roePlay || (k3Play && k3AsPB);
    if (roePlay && strictROE) { aid.kind = 'roe'; for (let k = 0; k < 3; k++) { const id = before[k]; if (id) aid[id] = destOf(id, after, scored) - (k + 1); } }
    if (e.err) for (const id of e.err.r || []) if (id !== e.b) aid[id] = (aid[id] || 0) + (e.err.bases || 1);
    const m = move(before, after, scored, aid, e);
    // the batter
    const bd = destOf(e.b, after, scored);
    let batterOutR = false;
    if (batterIsOutInR) { batterOutR = true; absent.set(e.b, 'roe'); }
    else if (bd === 0 && /^(GO|FO|LO|PO|SF|SH|DP|K)$/.test(e.res)) batterOutR = true;   // put out in the actual world
    else if (bd === 0) rp.set(e.b, 1);                    // a walk-off hit: the log clears the bases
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
  });
  return runs;
}

module.exports = { rescore };
