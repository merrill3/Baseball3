// The staff (M2 step 2.3, Session 39): position moves, the rotation by rest, bullpen rest (DESIGN.md section 8), the day's
// roles, planned days off and plain data.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const L = B3.league.create('staff-test');

  t('staff: position moves follow DESIGN.md section 5 (down the ladder, 2B <-> 3B, outfield swaps, catchers only catch)', () => {
    const M = B3.staff.MOVE, c = (pos, to, cross) => B3.staff.moveCost({ pos: pos, cross: cross }, to);
    assert.strictEqual(c('SS', 'SS'), 0);
    assert.strictEqual(c('SS', '2B'), M.step);
    assert.strictEqual(c('SS', '3B'), M.step);
    assert.strictEqual(c('SS', '1B'), 2 * M.step);
    assert.strictEqual(c('2B', '3B'), M.step);
    assert.strictEqual(c('3B', '2B'), M.step);
    assert.strictEqual(c('2B', '1B'), M.step);
    assert.strictEqual(c('1B', '3B'), null, 'never up the ladder');
    assert.strictEqual(c('2B', 'SS'), null);
    assert.strictEqual(c('LF', 'CF'), M.outfield);
    assert.strictEqual(c('SS', 'CF'), null, 'infield to outfield only with a cross position');
    assert.strictEqual(c('SS', 'CF', 'CF'), M.cross);
    assert.strictEqual(c('C', '1B'), M.step);
    assert.strictEqual(c('1B', 'C'), null, 'only catchers catch');
    assert.strictEqual(c('DH', 'LF'), null);
    assert.strictEqual(c('CF', 'DH'), 0, 'anyone can DH');
  });

  t('staff: 30 days keep the rest rules (no reliever 3 days in a row, rest after long outings, starters 4 days apart), valid lineups', () => {
    const S = B3.season.create(L, { keepDays: 40 });
    B3.season.sim(L, S, { days: 30 });
    const R = B3.staff.REST, outings = {}, starts = {};
    let emergency = 0;
    for (const day of S.boxes) for (const gm of day.games) for (const tm of gm.box.teams) {
      tm.pitching.forEach((p, i) => {
        if (i === 0) (starts[p.id] = starts[p.id] || []).push(day.day);
        else (outings[p.id] = outings[p.id] || []).push([day.day, p.P]);
      });
      // A lineup: nine different players at the nine positions (no in-game substitutions yet).
      const pos = {}, ids = {};
      for (const b of tm.batting) { pos[b.pos] = true; ids[b.id] = true; }
      assert.strictEqual(Object.keys(pos).length, 9, 'nine positions');
      assert.strictEqual(Object.keys(ids).length, 9, 'nine players');
    }
    for (const id in outings) {
      const o = outings[id];
      for (let i = 2; i < o.length; i++) assert.ok(!(o[i][0] === o[i - 1][0] + 1 && o[i - 1][0] === o[i - 2][0] + 1), id + ' pitched 3 days in a row');
      for (let i = 1; i < o.length; i++) {
        let need = 0;
        for (const r of R.pen) if (o[i - 1][1] > r[0]) { need = r[1]; break; }
        if (o[i][0] <= o[i - 1][0] + need) emergency++;
      }
    }
    assert.ok(emergency <= S.notes.shortRest, 'short rest only in the noted emergencies (' + emergency + ' > ' + S.notes.shortRest + ')');
    for (const id in starts) {
      const s = starts[id];
      for (let i = 1; i < s.length; i++) assert.ok(s[i] - s[i - 1] >= R.starter, id + ' started on ' + (s[i] - s[i - 1] - 1) + ' days\' rest');
    }
    assert.ok(S.notes.sat > 0 && S.notes.subs >= S.notes.sat, 'regulars rest and the bench plays');
  });

  t('staff: the day\'s roles come from the rested arms; catchers rest most', () => {
    const S = B3.season.create(L);
    B3.season.sim(L, S, { days: 20 });
    const tid = L.teams[0].id, o = S.org[tid];
    const gt = B3.staff.gameTeam(L, S, tid, S.day);
    const cl = Object.keys(gt.roles).filter((id) => gt.roles[id] === 'CL');
    assert.ok(cl.length <= 1, 'one closer a day');
    for (const id of gt.bullpen) assert.ok(B3.staff.ready(S, id, S.day) || gt.info.shortRest > 0, id + ' is rested');
    if (cl.length) {
      const first = o.pen.find((id) => gt.bullpen.indexOf(id) >= 0 && B3.staff.player(L, id).role !== 'LR');
      assert.strictEqual(cl[0], first, 'the closer is the first rested arm in the bullpen\'s order');
    }
    // Over 20 days a catcher starts a smaller share of his team's games than the other regulars.
    let cG = 0, cN = 0, oG = 0, oN = 0;
    for (const t0 of L.teams) {
      const og = S.org[t0.id];
      for (const pos in og.reg) {
        const l = S.bat[og.reg[pos]];
        if (!l) continue;
        if (pos === 'C') { cG += l.G; cN++; } else { oG += l.G; oN++; }
      }
    }
    assert.ok(cG / cN < oG / oN, 'catchers ' + (cG / cN).toFixed(1) + ' games, others ' + (oG / oN).toFixed(1));
  });

  t('staff: a team short of healthy pitchers signs replacements within the 40-man roster, and releases them when the 60-day list empties (Session 44)', () => {
    const L2 = B3.league.create('staff-sign-test');
    const S = B3.season.create(L2);
    B3.season.sim(L2, S, { days: 3 });
    const tid = L2.teams[0].id, o = S.org[tid], P = (id) => B3.staff.player(L2, id);
    const isP = (id) => !!P(id).pitches;
    const forty = () => o.active.length + o.reserves.length - o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length;
    // Every pitcher of the organization hurt: twelve on the 60-day list, the rest on the 15-day list.
    const pits = o.active.concat(o.reserves).filter(isP);
    pits.forEach((id, i) => {
      const long = i < 12, back = S.day + (long ? 80 : 20);
      S.inj[id] = { name: 'test', list: long ? 'IL60' : 'IL15', days: back - S.day, day: S.day, back: back, team: tid };
      if (o.active.indexOf(id) < 0) { o.reserves.splice(o.reserves.indexOf(id), 1); o.active.push(id); o.il.push(id); } // hurt reserves join the list
    });
    const day = S.day;
    B3.staff.startDay(L2, S, day);
    const signed = S.moves.filter((m) => m.day === day && m.team === tid && m.kind === 'sign').map((m) => m.id);
    // Twelve spots from the 60-day list, and a thirteenth made by releasing a spare reserve hitter.
    assert.strictEqual(signed.length, 13, 'thirteen signings (' + signed.length + ')');
    const room = S.moves.filter((m) => m.day === day && m.team === tid && m.kind === 'release' && m.room);
    assert.ok(room.length === 1 && !isP(room[0].id), 'one reserve hitter released for room');
    assert.ok(forty() <= 40, 'the 40-man roster holds 40 at most');
    for (const id of signed) assert.ok(P(id) && P(id).signed === day && isP(id) && L2.teams[0].org.reserves.indexOf(P(id)) >= 0, id + ' joins the league');
    const here = o.active.filter((id) => o.il.indexOf(id) < 0);
    assert.strictEqual(here.filter(isP).length, 13, 'the signed pitchers come up for the injured');
    const gt = B3.staff.gameTeam(L2, S, tid, day);
    assert.ok(signed.indexOf(gt.pitcher) >= 0, 'a signed pitcher starts');
    // The 60-day list empties: the 40-man roster is over 40, so the weakest signed players go.
    for (const id of pits.slice(0, 12)) delete S.inj[id];
    B3.staff.startDay(L2, S, day + 1);
    const gone = S.moves.filter((m) => m.day === day + 1 && m.team === tid && m.kind === 'release').map((m) => m.id);
    assert.strictEqual(gone.length, 12, 'twelve released (' + gone.length + ')');
    assert.ok(forty() === 40 && o.active.length + o.reserves.length === 40, 'back to 40');
    for (const id of gone) assert.ok(P(id).released === day + 1 && P(id).signed !== undefined, id + ' marked released');
    // The save keeps the signed players, and a new season leaves the released ones out.
    const back2 = B3.save.unpack(JSON.parse(B3.save.text(B3.save.pack(L2, S))));
    assert.ok(back2.league.teams[0].org.reserves.some((p) => p.id === signed[0]), 'the save holds the signed players');
    const S2 = B3.season.create(L2);
    for (const id of gone) assert.ok(S2.org[tid].reserves.indexOf(id) < 0 && S2.org[tid].active.indexOf(id) < 0, id + ' not in a new season');
  });

  t('staff: back from the 60-day list with every signed player hurt, the 40-man roster still holds 40 (R2.3g, seasontest seed 8 ORL)', () => {
    const L2 = B3.league.create('staff-sign-test');
    const S = B3.season.create(L2);
    B3.season.sim(L2, S, { days: 3 });
    const tid = L2.teams[0].id, o = S.org[tid], P = (id) => B3.staff.player(L2, id);
    const isP = (id) => !!P(id).pitches;
    const forty = () => o.active.length + o.reserves.length - o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length;
    const hurt = (id, list, days) => {
      S.inj[id] = { name: 'test', list: list, days: days, day: S.day, back: S.day + days, team: tid };
      if (o.active.indexOf(id) < 0) { o.reserves.splice(o.reserves.indexOf(id), 1); o.active.push(id); }
      if (o.il.indexOf(id) < 0) o.il.push(id);
    };
    // As in the Session 44 test: twelve pitchers on the 60-day list and the rest on the 15-day list bring thirteen signings.
    const pits = o.active.concat(o.reserves).filter(isP);
    pits.forEach((id, i) => hurt(id, i < 12 ? 'IL60' : 'IL15', i < 12 ? 80 : 20));
    const day = S.day;
    B3.staff.startDay(L2, S, day);
    const signed = S.moves.filter((m) => m.day === day && m.team === tid && m.kind === 'sign').map((m) => m.id);
    assert.strictEqual(signed.length, 13, 'thirteen signings (' + signed.length + ')');
    // Then every signed player goes on the 10-day list, and the 60-day list empties the next morning.
    for (const id of signed) hurt(id, 'IL10', 10);
    for (const id of pits.slice(0, 12)) delete S.inj[id];
    B3.staff.startDay(L2, S, day + 1);
    // (A release for room, m.room, is the signings' own: twelve pitchers still hurt leave the staff short, so one more signs.)
    const gone = S.moves.filter((m) => m.day === day + 1 && m.team === tid && m.kind === 'release' && m.roster).map((m) => m.id);
    assert.ok(forty() <= 40, 'the 40-man roster holds 40 at most (' + forty() + ')');
    assert.strictEqual(gone.length, 12, 'twelve hurt signed players released (' + gone.length + ')');
    for (const id of gone) {
      assert.ok(signed.indexOf(id) >= 0 && P(id).released === day + 1, id + ' is a signed player, marked released');
      assert.ok(o.il.indexOf(id) < 0 && o.active.indexOf(id) < 0 && o.reserves.indexOf(id) < 0, id + ' off the lists');
      for (const f in o.fill) assert.notStrictEqual(o.fill[f], id, f + ' no longer fills in for ' + id);
    }
    // The next mornings stay at 40, and the one signed player kept comes back from the list as usual.
    for (let d = day + 2; d <= day + 12; d++) { B3.staff.startDay(L2, S, d); assert.ok(forty() <= 40, 'day ' + d + ': ' + forty()); }
  });

  // ---- Step 3.3: Auto-manage's parts, your lineup cards and order, moves by hand, the weekly job check ----
  t('staff: the preview of a game team changes nothing in the season', () => {
    const L3 = B3.league.create('staff-mine'), S = B3.season.create(L3, { user: L3.teams[0].id });
    B3.season.sim(L3, S, { days: 12 });
    const before = JSON.stringify(S);
    for (const tm of L3.teams) for (const h of ['R', 'L']) B3.staff.gameTeam(L3, S, tm.id, S.day, { preview: true, hand: h });
    assert.strictEqual(JSON.stringify(S), before);
  });

  t('staff: the resting arms (R2.4 step 4e): the tired who may still pitch, the least tired first; a tired arm called in rests a day more; the shuttle saves its trips', () => {
    const S = B3.season.create(L), day = 20, tid = L.teams[2].id, o = S.org[tid], [a, b, c, d] = o.pen;
    S.day = day;
    S.use[a] = [[day - 1, 40]]; S.use[b] = [[day - 1, 25]]; S.use[c] = [[day - 2, 10], [day - 1, 10]]; S.use[d] = [[day - 1, 10]];
    const gt = B3.staff.gameTeam(L, S, tid, day);
    assert.strictEqual(gt.resting.join(), [b, a].join(), 'the third day in a row never');
    assert.ok(gt.bullpen.indexOf(d) >= 0 && gt.bullpen.indexOf(b) < 0);
    const live = {}; live[gt.pitcher] = { pitches: 80 }; live[b] = { pitches: 25 }; live[d] = { pitches: 25 };
    B3.staff.afterGame(L, S, { teams: [{ id: tid, used: [gt.pitcher, d, b], called: [b], live: live, lineup: gt.lineup.map((x) => x.id) }] }, day);
    assert.ok(B3.staff.readyDay(S, d) === day + 2 && B3.staff.readyDay(S, b) === day + 3, 'a day more for the tired arm');
    // One worn arm in a rested bullpen: no trip. Several: up to MOVES.short.shuttles trips that morning.
    const trips = (n) => { const T = B3.season.create(L), q = T.org[tid]; T.day = day; q.pen.slice(3, 3 + n).forEach((id) => { T.use[id] = [[day - 1, 60]]; }); B3.staff.startDay(L, T, day); return T.moves.filter((m) => m.team === tid && m.shuttle && m.kind === 'option').length; };
    assert.strictEqual(trips(1), 0, 'enough arms: the trip is saved');
    assert.ok(trips(4) >= 1, 'short of arms: trips');
  });

  t('staff: the weekly job check leaves no bench player 8+ points better at a regular\'s position', () => {
    const L3 = B3.league.create('staff-job'), S = B3.season.create(L3);
    B3.staff.startDay(L3, S, 0);
    const M = B3.staff.MOVES.job;
    for (const tm of L3.teams) {
      const o = S.org[tm.id];
      for (const pos in o.reg) {
        const P = (id) => B3.staff.player(L3, id), r = o.reg[pos], cr = B3.staff.moveCost(P(r), pos);
        if (pos === 'DH') { // step 4e: the DH's job is open too, by hitting value (a backup shortstop or center fielder may be kept back)
          for (const b of o.bench) if (!S.inj[b] && ['C', '1B', 'LF', 'RF', 'DH'].indexOf(P(b).pos) >= 0) assert.ok(B3.staff.hitValue(L3, P(b)) < B3.staff.hitValue(L3, P(r)) + B3.staff.MOVES.dh, tm.id + ' DH: ' + b + ' should bat');
          continue;
        }
        const vr = B3.staff.overallAt(L3, P(r), pos, cr);
        for (const b of o.bench) {
          const cb = B3.staff.moveCost(P(b), pos);
          if (cb !== null && !S.inj[b]) assert.ok(B3.staff.overallAt(L3, P(b), pos, cb) < vr + M, tm.id + ' ' + pos + ': ' + b + ' should start');
        }
      }
    }
    for (const m of S.moves.filter((x) => x.kind === 'job')) assert.ok(S.org[m.team].reg[m.pos] === m.id || S.moves.some((y) => y.kind === 'job' && y.over === m.id), 'job move kept');
  });

  t('staff: your lineup cards by the starter\'s hand, your bench order for a sub, and the staff\'s cover when a man is hurt', () => {
    const L3 = B3.league.create('staff-cards'), S = B3.season.create(L3), tid = L3.teams[0].id, o = S.org[tid];
    B3.season.sim(L3, S, { days: 3 });
    assert.ok(B3.staff.setMine(L3, S, tid, 'lineup', true).ok);
    const R = o.cards.R.slice(), Lc = R.slice().reverse();
    assert.ok(B3.staff.setCard(L3, S, tid, 'L', Lc).ok);
    for (const x of R) S.debt[x.id] = 0; // nobody owes rest today
    const day = S.day;
    const gR = B3.staff.gameTeam(L3, S, tid, day, { hand: 'R', preview: true }), gL = B3.staff.gameTeam(L3, S, tid, day, { hand: 'L', preview: true });
    const healthy = R.every((x) => !B3.staff.out(S, x.id, day));
    if (healthy) {
      assert.deepStrictEqual(gR.lineup.map((x) => x.id), R.map((x) => x.id), 'card R in order');
      assert.deepStrictEqual(gL.lineup.map((x) => x.id), Lc.map((x) => x.id), 'card L in order');
    }
    // A bad card is refused with a reason.
    const bad = R.slice(); bad[1] = { id: R[0].id, pos: R[1].pos };
    const res = B3.staff.setCard(L3, S, tid, 'R', bad);
    assert.ok(!res.ok && /twice/.test(res.why), res.why);
    // Hurt the first man: the first on your bench who can play his position takes his spot in the batting order.
    const x0 = R.find((x) => x.pos !== 'DH' && x.pos !== 'C');
    S.inj[x0.id] = { name: 'test', list: 'DTD', days: 3, day: day, back: day + 3, team: tid };
    const benchFirst = o.bench.find((id) => !B3.staff.out(S, id, day) && B3.staff.moveCost(B3.staff.player(L3, id), x0.pos) !== null);
    const g2 = B3.staff.gameTeam(L3, S, tid, day, { hand: 'R', preview: true });
    const k = R.indexOf(x0);
    if (benchFirst) assert.strictEqual(g2.lineup[k].id, benchFirst, 'the first on the bench who can play ' + x0.pos);
    assert.strictEqual(g2.lineup[k].pos, x0.pos);
    delete S.inj[x0.id];
    // The bench order is yours too.
    const rev = o.bench.slice().reverse();
    assert.ok(B3.staff.setBench(L3, S, tid, rev).ok);
    assert.deepStrictEqual(o.bench, rev);
    // Handing it back: the staff's lineup again.
    assert.ok(B3.staff.setMine(L3, S, tid, 'lineup', false).ok);
    assert.ok(!o.cards && !B3.staff.mine(S, tid).lineup);
  });

  t('staff: your rotation and bullpen order stay yours; an injured starter\'s turn is covered and his spot kept', () => {
    const L3 = B3.league.create('staff-pitching'), S = B3.season.create(L3);
    B3.season.sim(L3, S, { days: 2 });
    // A team whose five starters are all healthy (R2.0b: with the new league one team's starter got a real injury in these days).
    const tid = L3.teams.map((t) => t.id).find((id) => S.org[id].rot.every((p) => !S.inj[p] || S.inj[p].back <= S.day)), o = S.org[tid];
    const rot = o.rot.slice().reverse(), pen = o.pen.slice().reverse();
    assert.ok(B3.staff.setRotation(L3, S, tid, rot).ok);
    assert.ok(B3.staff.setPen(L3, S, tid, pen).ok);
    assert.deepStrictEqual(o.rot, rot); assert.deepStrictEqual(o.pen, pen);
    assert.ok(!B3.staff.setRotation(L3, S, tid, rot.slice(0, 4)).ok, 'five starters');
    // He goes on the injured list: the staff covers his spot; when he's back, he has it again.
    const hurt = rot[2], day = S.day;
    S.inj[hurt] = { name: 'test', list: 'IL15', days: 15, day: day, back: day + 15, team: tid };
    B3.staff.startDay(L3, S, day);
    assert.strictEqual(o.rot.length, 5, 'five starters');
    assert.ok(o.rot.indexOf(hurt) < 0);
    assert.deepStrictEqual(o.rot.filter((id) => rot.indexOf(id) >= 0), rot.filter((id) => id !== hurt), 'your order kept');
    delete S.inj[hurt];
    B3.staff.startDay(L3, S, day + 1);
    assert.deepStrictEqual(o.rot, rot, 'back in his spot');
  });

  t('staff: moves by hand keep the rules (26, 13 pitchers, the option clock, two catchers) and make Roster moves yours', () => {
    const L3 = B3.league.create('staff-hand'), S = B3.season.create(L3), tid = L3.teams[2].id, o = S.org[tid];
    B3.season.sim(L3, S, { days: 2 });
    const day = S.day, P = (id) => B3.staff.player(L3, id), isP = (id) => !!P(id).pitches;
    const here = () => o.active.filter((id) => o.il.indexOf(id) < 0);
    const res = o.reserves.filter((id) => !S.inj[id]);
    // 26 on hand: a call-up alone is refused, a send-down alone too.
    assert.strictEqual(here().length, 26, 'the test needs 26 on hand');
    {
      const r = B3.staff.callUp(L3, S, tid, res[0], day);
      assert.ok(!r.ok && /26/.test(r.why), r.why);
      const d = B3.staff.sendDown(L3, S, tid, here().find((id) => !isP(id) && P(id).pos !== 'C'), day);
      assert.ok(!d.ok && /fewer than 26/.test(d.why), d.why);
    }
    // A swap: a reserve hitter for an active one.
    const upH = res.find((id) => !isP(id) && o.down[id] === undefined), downH = here().find((id) => !isP(id) && P(id).pos !== 'C' && o.bench.indexOf(id) >= 0);
    const ok = B3.staff.swap(L3, S, tid, upH, downH, day);
    assert.ok(ok.ok, ok.why);
    assert.ok(here().indexOf(upH) >= 0 && o.reserves.indexOf(downH) >= 0 && o.down[downH] === day);
    assert.ok(B3.staff.mine(S, tid).roster, 'Roster moves are yours now');
    // The option clock: he can't come straight back.
    const other = here().find((id) => !isP(id) && P(id).pos !== 'C' && id !== upH && o.bench.indexOf(id) >= 0);
    const back = B3.staff.swap(L3, S, tid, downH, other, day);
    assert.ok(!back.ok && /option clock/.test(back.why), back.why);
    // Two catchers kept.
    // Two catchers kept (a third goes down first, for a reserve hitter).
    for (const c of here().filter((id) => P(id).pos === 'C').slice(2)) {
      const upC = o.reserves.find((id) => !isP(id) && P(id).pos !== 'C' && !S.inj[id] && o.down[id] === undefined);
      assert.ok(B3.staff.swap(L3, S, tid, upC, c, day).ok, 'a third catcher goes down');
    }
    const cs = here().filter((id) => P(id).pos === 'C');
    assert.strictEqual(cs.length, 2, 'the test needs two catchers on hand');
    {
      const upX = res.find((id) => !isP(id) && P(id).pos !== 'C' && id !== upH && o.reserves.indexOf(id) >= 0);
      const c = B3.staff.swap(L3, S, tid, upX, cs[0], day);
      assert.ok(!c.ok && /two catchers/.test(c.why), c.why);
    }
    // 13 pitchers at most: a pitcher up for a hitter is refused when there are 13.
    assert.strictEqual(here().filter(isP).length, 13, 'the test needs 13 pitchers on hand');
    {
      const upP = o.reserves.find((id) => isP(id) && !S.inj[id] && o.down[id] === undefined);
      const c = B3.staff.swap(L3, S, tid, upP, other, day);
      assert.ok(!c.ok && /13 pitchers/.test(c.why), c.why);
      assert.strictEqual(B3.staff.canMove(L3, S, tid, 'swap', upP, other, day), c.why);
    }
    // With Roster moves yours, the staff makes no optional moves (no shuttle, no weekly better reserve) for 30 days.
    const n0 = S.moves.length;
    B3.season.sim(L3, S, { days: 30 });
    const mineMoves = S.moves.slice(n0).filter((m) => m.team === tid);
    assert.ok(!mineMoves.some((m) => m.shuttle || m.better), 'no optional moves: ' + JSON.stringify(mineMoves.filter((m) => m.shuttle || m.better)));
  });

  t('staff: a starter back in the rotation as the staff\'s cover can trade jobs again (each man once; the games play on)', () => {
    // The M3 review's case (Session 60): A goes to the bullpen; a starter goes down, so the staff's cover puts A back in the
    // rotation; A trading jobs again listed him twice in the bullpen, and no game could be played after it.
    // R2.4 step 3: the first of five leagues where the cover calls A back (another starter may be better: about 1 league in 10).
    const tid = 'NYB';
    let L3, S, o, A;
    const once = () => { const both = o.rot.concat(o.pen); assert.strictEqual(new Set(both).size, both.length, 'each pitcher once: ' + both.join(',')); };
    for (let k = 1, back = false; !back; k++) {
      assert.ok(k <= 5, 'the staff\'s cover calls the starter back in none of five leagues');
      L3 = B3.league.create('dup-' + k); S = B3.season.create(L3); o = S.org[tid];
      const P = (id) => B3.staff.player(L3, id);
      B3.season.sim(L3, S, { days: 5 });
      A = o.rot[4];
      assert.ok(B3.staff.swapJobs(L3, S, tid, A, o.pen[5]).ok);
      assert.ok(o.pen.indexOf(A) >= 0 && o.rot.indexOf(A) < 0);
      const B = o.rot[2], up = o.reserves.find((id) => P(id).role !== 'SP' && B3.staff.canMove(L3, S, tid, 'swap', id, B, S.day) === null);
      assert.ok(B3.staff.swap(L3, S, tid, up, B, S.day).ok);
      once();
      back = o.rot.indexOf(A) >= 0;
    }
    const rot = o.rot.slice(); rot[rot.indexOf(A)] = o.pen[0];
    assert.ok(B3.staff.setRotation(L3, S, tid, rot).ok);
    once();
    B3.season.sim(L3, S, { days: 2 });
    assert.ok(B3.staff.swapJobs(L3, S, tid, o.rot[0], o.pen[1]).ok);
    once();
    B3.season.sim(L3, S, { days: 2 });
  });

  t('staff: with Roster moves yours, a fill-in for the injured never takes the roster past 26 (14 hitters stay)', () => {
    // The M3 review's case (Session 60): 14 hitters by your hand and an injured pitcher without a fill-in; the morning's
    // top-up called a pitcher up, making 27.
    const L3 = B3.league.create('staff-27'), S = B3.season.create(L3), tid = L3.teams[6].id, o = S.org[tid];
    const P = (id) => B3.staff.player(L3, id), isP = (id) => !!P(id).pitches, here = () => o.active.filter((id) => o.il.indexOf(id) < 0);
    B3.season.sim(L3, S, { days: 2 });
    const X = o.pen[o.pen.length - 1];
    S.inj[X] = { name: 'test', list: 'IL15', days: 15, day: S.day, back: S.day + 15, team: tid };
    B3.staff.startDay(L3, S, S.day);
    const F = Object.keys(o.fill).find((f) => o.fill[f] === X);
    assert.ok(F, 'a fill-in came up');
    delete o.fill[F]; // as when his fill-in was himself hurt: the injured man has none
    const up = o.reserves.find((id) => !isP(id) && !S.inj[id] && o.down[id] === undefined);
    assert.ok(B3.staff.swap(L3, S, tid, up, F, S.day).ok);
    assert.strictEqual(here().length, 26);
    assert.strictEqual(here().filter(isP).length, 12);
    B3.staff.startDay(L3, S, S.day + 1);
    assert.strictEqual(here().length, 26, '26 on hand');
    assert.strictEqual(here().filter((id) => !isP(id)).length, 14, 'your 14 hitters stay');
  });

  // The M3 review (Session 60): a starter and a reliever trading jobs after the staff's cover listed a pitcher twice in the
  // bullpen (no game could be played after it), and a fill-in could take a roster of 14 hitters to 27. Every part yours, a
  // month of random hand moves (the pages' calls) with a starter hurt now and then; each move and each day keeps the rules,
  // every day plays, and the save keeps your team as it is.
  t('staff: a month of random hand moves with every part yours plays on and keeps the rules (each man once, 26, 13 pitchers)', () => {
    const L3 = B3.league.create('staff-fuzz'), S = B3.season.create(L3), tid = L3.teams[4].id, o = S.org[tid];
    const P = (id) => B3.staff.player(L3, id), isP = (id) => !!P(id).pitches;
    let seed = 12345;
    const rnd = () => { seed = (Math.imul(seed, 1103515245) + 12345) >>> 0; return seed / 4294967296; };
    const pick = (a) => a[Math.floor(rnd() * a.length)];
    const here = () => o.active.filter((id) => o.il.indexOf(id) < 0);
    const ok = {};
    function rules(tag) {
      const h = here(), all = o.active.concat(o.reserves);
      assert.ok(h.length <= 26, tag + ': ' + h.length + ' on hand');
      assert.ok(h.filter(isP).length <= 13, tag + ': more than 13 pitchers');
      assert.strictEqual(new Set(all).size, all.length, tag + ': a player twice in the organization');
      assert.strictEqual(new Set(o.rot.concat(o.pen)).size, o.rot.length + o.pen.length, tag + ': a pitcher twice in the rotation and bullpen');
      for (const id of o.rot.concat(o.pen)) assert.ok(h.indexOf(id) >= 0 && isP(id), tag + ': ' + id + ' pitching but not a pitcher on hand');
      assert.deepStrictEqual(o.rot.concat(o.pen).slice().sort(), h.filter(isP).sort(), tag + ': every pitcher on hand has one job');
    }
    for (const part of B3.staff.PARTS) B3.staff.setMine(L3, S, tid, part, true);
    for (let d = 0; d < 30; d++) {
      if (d % 4 === 1) { // a starter (or a hitter on the card) is hurt: the staff covers him
        const id = d % 8 === 1 ? pick(o.rot) : pick(o.cards.R).id;
        if (!S.inj[id]) S.inj[id] = { name: 'test', list: 'IL15', days: 10, day: S.day, back: S.day + 10, team: tid };
      }
      for (let k = 0; k < 6; k++) {
        const kind = pick(['jobs', 'jobs', 'rot', 'pen', 'card', 'bench', 'swap', 'swap', 'up', 'down']);
        const h = here(), pit = h.filter(isP);
        let r;
        if (kind === 'jobs') r = o.rot.length && o.pen.length ? B3.staff.swapJobs(L3, S, tid, pick(o.rot), pick(o.pen)) : null;
        else if (kind === 'rot') { const x = o.rot.slice(); x[Math.floor(rnd() * x.length)] = pick(pit); r = B3.staff.setRotation(L3, S, tid, x); }
        else if (kind === 'pen') { const x = o.pen.slice(), i = Math.floor(rnd() * x.length), j = Math.floor(rnd() * x.length); [x[i], x[j]] = [x[j], x[i]]; r = B3.staff.setPen(L3, S, tid, x); }
        else if (kind === 'card') {
          const hand = pick(['R', 'L']), x = o.cards[hand].map((c) => Object.assign({}, c)), i = Math.floor(rnd() * 9), j = Math.floor(rnd() * 9);
          [x[i], x[j]] = [x[j], x[i]];
          r = B3.staff.setCard(L3, S, tid, hand, x);
        } else if (kind === 'bench') r = B3.staff.setBench(L3, S, tid, o.bench.slice().reverse());
        else if (kind === 'swap') {
          const up = pick(o.reserves), down = pick(h), why = B3.staff.canMove(L3, S, tid, 'swap', up, down, S.day);
          r = B3.staff.swap(L3, S, tid, up, down, S.day);
          assert.strictEqual(r.ok, !why, 'canMove agrees with the swap: ' + why + ' / ' + r.why);
        } else if (kind === 'up') r = B3.staff.callUp(L3, S, tid, pick(o.reserves), S.day);
        else r = B3.staff.sendDown(L3, S, tid, pick(h), S.day);
        if (r && r.ok) ok[kind] = (ok[kind] || 0) + 1;
        rules('day ' + S.day + ' after ' + kind);
      }
      B3.season.playDay(L3, S);
      rules('day ' + S.day + ' after the games');
      if (d % 10 === 9) {
        const back = B3.save.unpack(JSON.parse(B3.save.text(B3.save.pack(L3, S))));
        assert.strictEqual(JSON.stringify(back.season.org[tid]), JSON.stringify(o), 'saved as played');
      }
    }
    for (const k of ['jobs', 'rot', 'pen', 'card', 'bench', 'swap']) assert.ok(ok[k] > 3, 'the month made ' + k + ' moves: ' + JSON.stringify(ok));
  });

  // ---- R2.4s: a season never stops for want of a hitter ----
  // Opening Day with nobody hurt, and one team whose healthy hitters on hand are only the regulars but the shortstop.
  const L4 = B3.league.create('staff-short'), tid = L4.teams[0].id, P = (id) => B3.staff.player(L4, id), isP = (id) => !!P(id).pitches;
  function short(yours) {
    const S = B3.season.create(L4, { user: tid });
    B3.staff.startDay(L4, S, 0);
    S.inj = {};
    const o = S.org[tid];
    assert.strictEqual(o.il.length, 0, 'the test needs nobody on an injured list');
    if (yours) for (const part of B3.staff.PARTS) B3.staff.setMine(L4, S, tid, part, true);
    for (const id in S.debt) S.debt[id] = 0;
    const open = o.reg.SS, fit = Object.keys(o.reg).filter((pos) => pos !== 'SS').map((pos) => o.reg[pos]);
    const hurt = (id, list) => { S.inj[id] = { name: 'test', list: list || 'DTD', days: 3, day: -1, back: 3, team: tid }; };
    for (const id of o.active) if (!isP(id) && fit.indexOf(id) < 0) hurt(id);
    const reserves = o.reserves.filter((id) => !isP(id));
    const canSS = reserves.filter((id) => B3.staff.moveCost(P(id), 'SS') !== null);
    assert.ok(canSS.length > 0 && canSS.length < reserves.length, 'the test needs reserves who can and cannot play short');
    const best = (ids, cost) => {
      const v = (id) => B3.staff.overallAt(L4, P(id), 'SS', cost === undefined ? B3.staff.moveCost(P(id), 'SS') : cost);
      return ids.slice().sort((a, b) => v(b) - v(a))[0];
    };
    return { S: S, o: o, open: open, fit: fit, hurt: hurt, reserves: reserves, canSS: canSS, best: best };
  }
  const at = (gt, pos) => gt.lineup.find((x) => x.pos === pos).id;
  const legal = (g) => B3.game.create({ away: g, home: B3.league.gameTeam(L4.teams[1], 0), type: 'regular', rng: B3.rng.create('short') });

  t('staff: with too many day-to-day hitters the best reserve who can play the spot is recalled, past the option clock', () => {
    const x = short(), up = x.best(x.canSS);
    x.o.down[up] = -1; // sent down yesterday
    const g = B3.staff.gameTeam(L4, x.S, tid, 0);
    assert.strictEqual(at(g, 'SS'), up);
    assert.ok(x.o.active.indexOf(up) >= 0 && x.o.reserves.indexOf(up) < 0, 'moved to the active roster');
    assert.strictEqual(JSON.stringify(x.S.moves.filter((m) => m.emergency)), JSON.stringify([{ day: 0, team: tid, kind: 'recall', id: up, emergency: true }]));
    assert.strictEqual(g.info.outOfPos, 0);
    assert.strictEqual(g.info.sore, 0);
    legal(g);
  });

  t('staff: with no healthy reserve who can play the spot, the best of the rest comes up at the emergency cost', () => {
    const x = short();
    for (const id of x.canSS) x.hurt(id);
    const rest = x.reserves.filter((id) => x.canSS.indexOf(id) < 0), up = x.best(rest, B3.staff.MOVE.emergency);
    const g = B3.staff.gameTeam(L4, x.S, tid, 0);
    assert.strictEqual(at(g, 'SS'), up);
    assert.strictEqual(g.info.subs.find((s) => s.pos === 'SS').cost, B3.staff.MOVE.emergency);
    assert.strictEqual(g.info.outOfPos, 1);
    assert.ok(x.S.moves.some((m) => m.emergency && m.id === up));
    legal(g);
  });

  t('staff: the preview names the emergency recall and changes nothing', () => {
    const x = short(), up = x.best(x.canSS), before = JSON.stringify(x.S);
    assert.strictEqual(at(B3.staff.gameTeam(L4, x.S, tid, 0, { preview: true }), 'SS'), up);
    assert.strictEqual(JSON.stringify(x.S), before);
  });

  t('staff: with no healthy reserve a day-to-day hitter plays (never one on an injured list); only then the season stops', () => {
    const x = short();
    for (const id of x.reserves) x.hurt(id);
    const knocked = x.o.active.filter((id) => !isP(id) && x.fit.indexOf(id) < 0);
    const listed = x.best(knocked.filter((id) => B3.staff.moveCost(P(id), 'SS') !== null));
    x.hurt(listed, 'IL10'); x.o.il.push(listed);
    const left = knocked.filter((id) => id !== listed), can = left.filter((id) => B3.staff.moveCost(P(id), 'SS') !== null);
    const g = B3.staff.gameTeam(L4, x.S, tid, 0);
    assert.strictEqual(at(g, 'SS'), can.length ? x.best(can) : x.best(left, B3.staff.MOVE.emergency));
    assert.strictEqual(g.info.sore, 1);
    assert.strictEqual(x.S.moves.filter((m) => m.emergency).length, 0);
    legal(g);
    for (const id of left) { x.hurt(id, 'IL10'); x.o.il.push(id); }
    assert.throws(() => B3.staff.gameTeam(L4, x.S, tid, 0), /nobody to play/);
  });

  t('staff: the emergency recall works with your card and your roster moves, and the next morning\'s roster is legal', () => {
    for (const yours of [false, true]) {
      const x = short(yours), up = x.best(x.canSS);
      const g = B3.staff.gameTeam(L4, x.S, tid, 0, { hand: 'R' });
      assert.strictEqual(at(g, 'SS'), up);
      assert.strictEqual(new Set(g.lineup.map((s) => s.id)).size, 9);
      legal(g);
      B3.staff.startDay(L4, x.S, 1);
      const here = x.o.active.filter((id) => x.o.il.indexOf(id) < 0);
      assert.strictEqual(here.length, 26, (yours ? 'yours: ' : '') + here.length + ' on hand');
      assert.strictEqual(here.filter(isP).length, 13);
      legal(B3.staff.gameTeam(L4, x.S, tid, 1, { hand: 'R' }));
    }
  });
};
