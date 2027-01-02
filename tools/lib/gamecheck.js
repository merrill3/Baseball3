// Checks a finished game against the rules, reading its log on its own (not trusting the engine's
// counters). Returns { problems: [text], seen: {scenario: count} }. Node only.
'use strict';

function check(g, B3) {
  const problems = [];
  const seen = {};
  const bad = (msg) => problems.push(msg);
  const saw = (k) => { seen[k] = (seen[k] || 0) + 1; };
  const R = g.rules, N = R.innings;
  const log = g.log;

  if (!g.over || !g.result) bad('the game is not over');
  const ends = log.filter((e) => e.e === 'end');
  if (ends.length !== 1 || log[log.length - 1].e !== 'end') bad('the log must end with exactly one end event');

  // Walk the log half by half.
  const score = [0, 0];
  const spot = [0, 0]; // next batter index per team
  const pitcher = [g.teams[0].used[0], g.teams[1].used[0]];
  const usedSeq = [[pitcher[0]], [pitcher[1]]];
  const live = {}; // pitcher id -> { pitches, outs, runs }
  const L = (id) => (live[id] = live[id] || { pitches: 0, outs: 0, runs: 0 });
  const halves = [];
  let cur = null;
  let balls = 0, strikes = 0;
  let bases = [null, null, null]; // R2.3r3: the runners as the log shows them (from each PA's bs, steals and moves between pitches)
  const startHalf = (e) => {
    cur = { i: e.i, h: e.h, outs: 0, runs: 0, events: 0, placed: null, firstBatter: null, scoreBefore: score.slice() };
    balls = 0; strikes = 0; bases = [null, null, null];
  };

  for (let k = 0; k < log.length; k++) {
    const e = log[k];
    if (e.e === 'end') break;
    if (!cur) startHalf(e);
    if (e.i !== cur.i || e.h !== cur.h) bad('event ' + k + ' is in inning ' + e.i + '.' + e.h + ' before half ' + cur.i + '.' + cur.h + ' closed');
    const bt = e.h, ft = 1 - e.h;
    cur.events++;
    switch (e.e) {
      case 'placed':
        if (cur.events !== 1) bad('a placed runner after the half began');
        cur.placed = e;
        bases[e.base - 1] = e.r;
        break;
      case 'sub':
        if (e.side !== ft) bad('a pitching change by the batting team');
        if (e.out !== pitcher[ft]) bad('sub removes ' + e.out + ', not the pitcher ' + pitcher[ft]);
        if (usedSeq[ft].indexOf(e.in) >= 0) bad('pitcher ' + e.in + ' returns after leaving');
        pitcher[ft] = e.in;
        usedSeq[ft].push(e.in);
        saw('pitching change');
        break;
      case 'pitch': {
        if (e.p !== pitcher[ft]) bad('pitch by ' + e.p + ', but ' + pitcher[ft] + ' is pitching');
        const due = g.teams[bt].lineup[spot[bt]];
        if (e.b !== due) bad('pitch to ' + e.b + ', but ' + due + ' is due up');
        if (e.c !== balls + '-' + strikes) bad('pitch count ' + e.c + ', expected ' + balls + '-' + strikes);
        L(e.p).pitches++;
        if (e.fe) { // state.md 517: a foul fly dropped: a foul, charged to a fielder
          if (e.r !== 'F') bad('a foul fly dropped on a pitch that is ' + e.r);
          if (['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'].indexOf(e.fe) < 0) bad('a dropped foul fly charged to ' + e.fe);
          saw('foul fly dropped');
        }
        if (e.r === 'B') balls++;
        else if (e.r === 'C' || e.r === 'S') strikes++;
        else if (e.r === 'F') { if (strikes < 2) strikes++; }
        else if (e.r === 'H') { if (e.tm !== undefined) bad('a batter hit by a pitch he swung at'); } // Session 37
        else if (e.r === 'I') { if (e.tm === undefined) bad('catcher\'s interference without a swing'); } // R2.3r6
        else if (e.r !== 'X') bad('unknown pitch result ' + e.r);
        if (balls > 4 || strikes > 3) bad('count went past 4 balls or 3 strikes');
        break;
      }
      case 'pa': {
        const due = g.teams[bt].lineup[spot[bt]];
        if (e.b !== due) bad('PA by ' + e.b + ', but ' + due + ' was due up');
        if (cur.firstBatter === null) cur.firstBatter = spot[bt];
        const last = log[k - 1];
        if (!last || last.e !== 'pitch' || last.b !== e.b) bad('a PA that does not follow its last pitch');
        else {
          if (e.res === 'BB' && !(last.r === 'B' && balls === 4)) bad('a walk without ball four');
          if (e.k3) { // R2.3r3: a dropped third strike: the batter on first, no out; first was open or there were two out
            if (e.out !== 0 || e.bs[0] !== e.b) bad('a dropped third strike without the batter on first, or with an out');
            if (bases[0] && cur.outs < 2) bad('a dropped third strike with first taken and fewer than two out');
            if ((last.z - 1.7208) >= -1) bad('a dropped third strike on a pitch not in the dirt');
            saw('dropped third strike');
          }
          if (e.res === 'K' && !((last.r === 'C' || last.r === 'S') && strikes === 3)) bad('a strikeout without strike three');
          if ((e.res === 'HBP') !== (last.r === 'H')) bad('a hit batter and the pitch that hit him disagree');
          if ((e.res === 'CI') !== (last.r === 'I')) bad('catcher\'s interference and its pitch disagree'); // R2.3r6
          if (e.res !== 'BB' && e.res !== 'K' && e.res !== 'HBP' && e.res !== 'CI' && last.r !== 'X') bad('a ball-in-play result after a pitch not in play');
          if ((e.res === 'BB') !== (balls === 4) || (e.res === 'K') !== (strikes === 3)) bad('count and result disagree');
        }
        // A walk or a hit batter (Session 37): the batter on first, only forced runners move up, no outs, a run only with the
        // bases loaded (the runners before it: the last base state the log shows, after any steals since).
        if (e.res === 'BB' || e.res === 'HBP' || e.res === 'CI') { // R2.3r6: catcher's interference the same way
          if (e.out !== 0) bad('a ' + e.res + ' with an out');
          if (e.bs[0] !== e.b) bad('a ' + e.res + ' without the batter on first');
          if (e.res === 'CI') { if (e.fl !== 'C' || e.err) bad('catcher\'s interference not charged to the catcher alone'); saw('catcher\'s interference'); }
          if (e.res === 'CI' && e.sc.length) saw('catcher\'s interference with the bases loaded');
          if (e.res === 'HBP') saw('hit by pitch');
          if (e.res === 'HBP' && e.sc.length) saw('hit by pitch with the bases loaded');
        }
        spot[bt] = (spot[bt] + 1) % 9;
        balls = 0; strikes = 0;
        cur.outs += e.out;
        L(e.p).outs += e.out;
        if (cur.outs !== e.o) bad('PA says ' + e.o + ' outs after, the log adds to ' + cur.outs);
        for (const s of e.sc) {
          score[bt]++; cur.runs++;
          L(s.p).runs++;
          if (usedSeq[ft].indexOf(s.p) < 0) bad('a run charged to ' + s.p + ', who has not pitched');
        }
        const wasOn = bases;
        bases = e.bs.slice();
        const onBase = e.bs.filter((x) => x !== null);
        if (new Set(onBase).size !== onBase.length) bad('a runner on two bases');
        for (const id of onBase) if (g.teams[bt].lineup.indexOf(id) < 0) bad('runner ' + id + ' is not on the batting team');
        if (e.res === 'DP') saw('double play');
        if (e.res === 'SF') saw('sac fly');
        if (e.res === 'FC') saw("fielder's choice");
        if (e.res === 'E') saw('reached on error');
        // Step 7b2y3c: an error the batter reaches on lost an out (a fumble, a throw thrown away or not held, a drop): nobody is out and the batter is on base, or home.
        if (e.res === 'E' && (e.out !== 0 || (e.bs.indexOf(e.b) < 0 && !e.sc.some((x) => x.r === e.b) && !(g.result && g.result.reason === 'walkoff' && !log.slice(k + 1).some((x) => x.e === 'pa'))))) bad('an error that lost no out: the batter is not safe');
        // R2.3r2: an error that only gives the runners a base keeps the play's code (a hit, or a force play's relay: FC).
        // The batter takes one base past the hit's (or second on the relay); the charged fielder is on the field.
        if (e.err) {
          const POS = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
          if (POS.indexOf(e.err.pos) < 0 || (e.err.pos !== 'P' && !g.teams[ft].byPos[e.err.pos])) bad('an error charged to no fielder on the field');
          const HB = { '1B': 1, '2B': 2, '3B': 3 };
          const N = e.err.n; // ERR.onHit (step 7b2y3b): each one's own bases, one to three
          if (N ? !HB[e.res] || N.length !== (e.err.r || []).length || N.some((x) => !(x >= 1 && x <= 3)) || e.err.bases !== Math.max.apply(null, N) : e.err.bases !== 1) bad('an advance-only error of ' + e.err.bases + ' bases');
          if (!Array.isArray(e.err.r) || !e.err.r.length) bad('an advance-only error that moved no one');
          if (HB[e.res]) {
            if (!N && ['LF', 'CF', 'RF'].indexOf(e.err.pos) < 0) bad('an error on a hit charged to an infielder');
            const at = e.bs.indexOf(e.b) + 1, scored = e.sc.some((x) => x.r === e.b);
            const walkoff = g.result && g.result.reason === 'walkoff' && !log.slice(k + 1).some((x) => x.e === 'pa'); // bases not kept
            if (N) { // the batter where the hit and the error say; each runner moved at least what the error gave; nobody out
              const own = e.err.r.indexOf(e.b) < 0 ? 0 : N[e.err.r.indexOf(e.b)], to = HB[e.res] + own;
              if (!walkoff && !(at === to || (to === 4 && scored))) bad('a ' + e.res + ' with an error, the batter not where the hit and the error leave off');
              if (!walkoff) e.err.r.forEach((id, i) => {
                const was = wasOn.indexOf(id) + 1, now = e.sc.some((x) => x.r === id) ? 4 : e.bs.indexOf(id) + 1;
                if (id !== e.b && (!was || now - was < N[i])) bad('an error gave a runner bases the runner did not take');
              });
              saw(['LF', 'CF', 'RF'].indexOf(e.err.pos) < 0 ? 'error on an infield hit, runners advance' : 'outfielder\'s ' + e.err.k + ' on a hit, runners advance');
              if (Math.max.apply(null, N) > 1) saw('error on a hit gives two bases or more');
            } else if (e.err.r.indexOf(e.b) < 0 || (!walkoff && !(at === HB[e.res] + 1 || (HB[e.res] === 3 && scored)))) bad('a ' + e.res + ' with an error, the batter not one base past it');
            saw('error on a hit, runners advance');
          } else if (e.res === 'FC') {
            if (e.out !== 1 && e.out !== 0) bad('an error on a relay with ' + e.out + ' outs');
            saw('error on a relay, runners advance');
          } else bad('an advance-only error on a ' + e.res);
          for (const id of e.err.r) if (id !== e.b && g.teams[bt].lineup.indexOf(id) < 0) bad('an error advanced a runner not on the batting team');
        }
        if (e.res === 'HR') saw('home run');
        if (e.tag) saw(e.tag.ok ? 'tag-up safe' : 'tag-up out');
        if (e.res === 'DP' && e.o === 3) saw('inning-ending double play');
        break;
      }
      case 'sb':
        if (e.p !== pitcher[ft]) bad('stolen base charged to the wrong pitcher');
        if (bases[e.from - 1] !== e.r) bad('a stolen base by a runner not on base ' + e.from);
        if (e.from < 3) bases[e.from] = e.r;
        bases[e.from - 1] = null;
        saw('stolen base');
        break;
      // R2.3r3: a wild pitch, passed ball, balk or pickoff throw that gets away. Every runner moves exactly one base (third
      // scores); the charged pitcher is on the mound (the passed ball's catcher is the fielding team's); the runs match.
      case 'wp': case 'pb': case 'bk': case 'poe': {
        if (e.p !== pitcher[ft]) bad(e.e + ' charged to ' + e.p + ', but ' + pitcher[ft] + ' is pitching');
        if (e.e === 'pb' && e.c !== g.teams[ft].byPos.C) bad('a passed ball charged to ' + e.c + ', not the catcher');
        if (!Array.isArray(e.bs) || e.bs.join() !== bases.join()) bad(e.e + ': bases ' + JSON.stringify(e.bs) + ', the log has ' + JSON.stringify(bases));
        if (!bases.some((x) => x)) bad(e.e + ' with nobody on');
        const want = [null, bases[0], bases[1]];
        if (!Array.isArray(e.to) || e.to.join() !== want.join()) bad(e.e + ' moves the runners other than one base each');
        const home = bases[2] ? [bases[2]] : [];
        if (e.sc.map((x) => x.r).join() !== home.join()) bad(e.e + ' scores ' + JSON.stringify(e.sc) + ', expected the runner on third');
        if (e.e === 'pb' || e.e === 'poe') { if (e.sc.some((x) => x.er)) bad('an earned run on a ' + e.e); }
        const prev = log[k - 1];
        if (e.e === 'wp' || e.e === 'pb') { if (!prev || prev.e !== 'pitch' || ['B', 'C', 'S'].indexOf(prev.r) < 0) bad(e.e + ' not right after a ball or strike'); }
        for (const s of e.sc) {
          score[bt]++; cur.runs++;
          L(s.p).runs++;
          if (usedSeq[ft].indexOf(s.p) < 0) bad('a run charged to ' + s.p + ', who has not pitched');
        }
        bases = e.to.slice();
        saw({ wp: 'wild pitch', pb: 'passed ball', bk: 'balk', poe: 'pickoff throw error' }[e.e]);
        if (e.sc.length) saw('run scores between pitches');
        break;
      }
      // R2.3r6: the catcher's throw on a stolen base gets away, right after that steal: the runner thrown at takes exactly one
      // more base, the runners on the bases ahead of it (in a row) one each, nobody else moves; E-2 on the fielding team's
      // catcher; its runs are never earned on the play (the earned-run rule takes the help away).
      case 'sbe': {
        let j0 = k - 1; // the steals of this pitch (a double steal logs the lead runner first), right before it
        while (j0 >= 0 && log[j0].e === 'sb' && log[j0].r !== e.r) j0--;
        if (j0 < 0 || log[j0].e !== 'sb' || log[j0].r !== e.r) bad('a steal throw error not right after that runner\'s steal');
        if (e.p !== pitcher[ft]) bad('sbe charged to ' + e.p + ', but ' + pitcher[ft] + ' is pitching');
        // Step 7b2y3d (ERR.steal: the event has n and pos): MLB also charges the fielder covering or the pitcher, the runner may take two bases, or stay while a runner on third scores.
        const own = e.n !== undefined;
        if (own && ['C', 'P', '2B', '3B', 'SS'].indexOf(e.pos) < 0) bad('a steal throw error charged to position ' + e.pos + ', which MLB never charges'); // step 7b2y3d2: MLB's counts, pickoff breaks out
        if (own ? e.c !== (e.pos === 'P' ? pitcher[ft] : g.teams[ft].byPos[e.pos]) : e.c !== g.teams[ft].byPos.C) bad('a steal throw error charged to ' + e.c + ', not ' + (own ? 'the fielder at ' + e.pos : 'the catcher'));
        if (!Array.isArray(e.bs) || e.bs.join() !== bases.join()) bad('sbe: bases ' + JSON.stringify(e.bs) + ', the log has ' + JSON.stringify(bases));
        const at = bases.indexOf(e.r), want = bases.slice(), home = [];
        if (at < 0) bad('a steal throw error on a runner not on base');
        else if (own) {
          const on3 = at === 1 && bases[2];
          if (!(e.n >= 0 && e.n <= 3 - at && e.n <= 2) || (!e.n && !on3)) bad('a steal throw error of ' + e.n + ' bases');
          if (on3) { home.push(bases[2]); want[2] = null; }
          if (e.n) { want[at] = null; if (at + e.n >= 3) home.push(e.r); else want[at + e.n] = e.r; }
        }
        else {
          let j = at;
          while (j + 1 <= 2 && bases[j + 1]) j++;
          for (let m = j; m >= at; m--) { if (m === 2) home.push(bases[2]); else want[m + 1] = want[m]; want[m] = null; }
        }
        if (!Array.isArray(e.to) || e.to.join() !== want.join()) bad('sbe moves the runners other than one base each from the runner thrown at');
        if (e.sc.map((x) => x.r).join() !== home.join()) bad('sbe scores ' + JSON.stringify(e.sc) + ', expected ' + JSON.stringify(home));
        if (e.sc.some((x) => x.er || x.te)) bad('an earned run on a steal throw error');
        for (const s of e.sc) {
          score[bt]++; cur.runs++;
          L(s.p).runs++;
          if (usedSeq[ft].indexOf(s.p) < 0) bad('a run charged to ' + s.p + ', who has not pitched');
        }
        bases = e.to.slice();
        saw('steal throw error');
        if (e.sc.length) saw('run scores on a steal throw error');
        break;
      }
      case 'cs':
        if (bases[e.from - 1] !== e.r) bad('caught stealing a runner not on base ' + e.from);
        bases[e.from - 1] = null;
        cur.outs++;
        L(e.p).outs++;
        if (e.o !== cur.outs) bad('caught stealing says ' + e.o + ' outs, the log adds to ' + cur.outs);
        saw('caught stealing');
        if (cur.outs === 3) saw('caught stealing ends the inning');
        break;
      case 'adv':
        bases[e.to - 1] = bases[e.from - 1]; bases[e.from - 1] = null;
        saw('double steal, lead runner out');
        break;
      case 'half': {
        if (e.runs !== cur.runs) bad('half ' + e.i + '.' + e.h + ' says ' + e.runs + ' runs, the log adds to ' + cur.runs);
        if (e.outs !== cur.outs) bad('half ' + e.i + '.' + e.h + ' says ' + e.outs + ' outs, the log adds to ' + cur.outs);
        cur.lob = e.lob;
        halves.push(cur);
        cur = null;
        break;
      }
      default:
        bad('unknown event ' + e.e);
    }
  }
  if (cur) bad('the last half never closed');

  // Halves come in order: 1 top, 1 bottom, 2 top, ...
  halves.forEach((h, n) => {
    const i = Math.floor(n / 2) + 1, hh = n % 2;
    if (h.i !== i || h.h !== hh) bad('half ' + n + ' is ' + h.i + '.' + h.h + ', expected ' + i + '.' + hh);
  });
  const res = g.result || {};
  const last = halves[halves.length - 1];
  if (!last) return { problems: problems.concat('no halves'), seen: seen };

  // Score, line score.
  for (const t of [0, 1]) {
    if (score[t] !== g.score[t]) bad('team ' + t + ': the log has ' + score[t] + ' runs, the score ' + g.score[t]);
    const line = g.line[t].reduce((a, b) => a + b, 0);
    if (line !== g.score[t]) bad('team ' + t + ': the line score adds to ' + line);
    if (g.line[t].length !== halves.filter((h) => h.h === t).length) bad('team ' + t + ': the line score has the wrong number of innings');
  }
  if (res.score && (res.score[0] !== g.score[0] || res.score[1] !== g.score[1])) bad('the result score differs from the game score');

  // Every half has 3 outs except a final half that ends early (walk-off, or the mercy rule while home bats).
  halves.forEach((h, n) => {
    const isLast = n === halves.length - 1;
    const early = isLast && h.h === 1 && (res.reason === 'walkoff' || res.reason === 'mercy');
    if (early ? h.outs > 3 : h.outs !== 3) bad('half ' + h.i + '.' + h.h + ' has ' + h.outs + ' outs');
  });

  // How it ended.
  const s = g.score;
  const lastScore = (h) => h.scoreBefore.map((x, t) => x + (t === h.h ? h.runs : 0));
  if (R.type !== 'quick' && res.winner === null) bad('a league game ended in a tie');
  if (res.winner !== (s[0] > s[1] ? 0 : s[1] > s[0] ? 1 : null)) bad('the winner does not match the score');
  if (res.reason === 'final') {
    if (last.i < N) bad('a final before inning ' + N);
    if (s[0] === s[1]) bad('a final in a tie');
    if (last.h === 0 && !(s[1] > s[0])) bad('the game ended after a top half without home ahead');
    if (last.h === 1 && last.scoreBefore[1] > last.scoreBefore[0]) bad('home batted in the last inning while ahead');
    if (last.h === 0) saw('home skips the last bottom half');
  }
  // In innings N and later, home never bats while already ahead, and nobody bats once a team won.
  for (const h of halves) {
    if (h.i >= N && h.h === 1 && h.scoreBefore[1] > h.scoreBefore[0]) bad('home batted in inning ' + h.i + ' while ahead');
    if (h !== last) {
      const after = lastScore(h);
      if (h.i >= N && h.h === 1 && after[0] !== after[1]) bad('the game went on after a decided inning ' + h.i);
      if (h.i >= N && h.h === 0 && after[1] > after[0]) bad('home batted after leading after the top of ' + h.i);
    }
  }
  if (res.reason === 'walkoff') {
    if (last.h !== 1 || last.i < N) bad('a walk-off outside the bottom of inning ' + N + ' or later');
    if (!(last.scoreBefore[1] <= last.scoreBefore[0] && s[1] > s[0])) bad('a walk-off where home did not take the lead');
    const lastPA = [...log].reverse().find((e) => e.e === 'pa');
    if (lastPA.res !== 'HR' && s[1] - s[0] !== 1) bad('a walk-off without a home run won by more than 1');
    if (lastPA.res === 'HR' && s[1] - s[0] > 4) bad('a walk-off home run won by more than 4');
    saw('walk-off');
    if (lastPA.res === 'HR') saw('walk-off home run');
    if (lastPA.res === 'BB') saw('walk-off walk');
    if (lastPA.res === 'HBP') saw('walk-off hit by pitch');
  }
  if (res.reason === 'tie') {
    if (R.type !== 'quick') bad('a tie in a ' + R.type + ' game');
    if (s[0] !== s[1]) bad('a tie with different scores');
    if (last.i !== R.lastInning || last.h !== 1) bad('a tie that did not end after inning ' + R.lastInning);
    saw('tie');
  }
  if (R.lastInning !== null && last.i > R.lastInning) bad('the game went past inning ' + R.lastInning);
  if (res.reason === 'mercy') {
    if (!R.mercy) bad('the mercy rule in a game without it');
    else {
      const lead = Math.abs(s[0] - s[1]);
      const trailing = s[0] > s[1] ? 1 : 0;
      const done = halves.filter((h) => h.h === trailing && (h.outs === 3 || h !== last)).length;
      if (lead < R.mercy.runs) bad('the mercy rule with a lead of ' + lead);
      if (done < R.mercy.innings) bad('the mercy rule before the trailing team batted ' + R.mercy.innings + ' times');
    }
    saw('mercy rule');
  }
  if (['final', 'walkoff', 'mercy', 'tie'].indexOf(res.reason) < 0) bad('unknown end reason ' + res.reason);

  // Extra innings: a runner on second to start each extra half where the rules say so, nowhere else.
  for (const h of halves) {
    const extra = h.i > N;
    if (extra && R.placedRunner) {
      if (!h.placed) bad('no runner on second to start ' + h.i + '.' + h.h);
      else {
        if (h.placed.base !== 2) bad('the placed runner is not on second');
        const lineup = g.teams[h.h].lineup;
        // He is the batter before this half's leadoff hitter.
        const lead = h.firstBatter === null ? null : h.firstBatter;
        if (lead !== null && h.placed.r !== lineup[(lead + 8) % 9]) bad('the wrong placed runner in ' + h.i + '.' + h.h);
      }
      saw('extra innings, runner on second');
    } else if (h.placed) {
      bad('a placed runner in ' + h.i + '.' + h.h + ' (' + R.type + ')');
    }
    if (extra && !R.placedRunner) saw('extra innings, no runner on second');
  }

  // R2.3r6: the team-level earned flag (no reliever clause) never marks a run the pitchers' count leaves unearned.
  for (const e of log) for (const x of e.sc || []) if (x.te && !x.er) bad('a run earned for the team but not for its pitcher');

  // The engine's own counters agree with the log.
  for (const t of [0, 1]) {
    const used = g.teams[t].used;
    if (used.join() !== usedSeq[t].join()) bad('team ' + t + ': pitchers used ' + used.join() + ', the log says ' + usedSeq[t].join());
    for (const id of used) {
      const a = g.teams[t].live[id], b = L(id);
      if (a.pitches !== b.pitches || a.outs !== b.outs || a.runs !== b.runs) bad('pitcher ' + id + ': live counters differ from the log');
    }
  }
  if (B3) decisionChecks(B3, g, bad, saw);
  return { problems: problems, seen: seen };
}

// R2.4 step 4e (state.md 519), for games the CPU managed: nobody starts a plate appearance past the limit (B3.tune.CPU.pull.last) while
// an arm is left, a tired one (resting) too once the bullpen is empty; and no tired arm comes in while the bullpen has anyone. Read from the log.
function limitCheck(g, B3) {
  const P = B3.tune.CPU.pull.last, out = [], n = {};
  const left = g.teams.map((t) => t.bullpen.length + t.resting.length + t.used.length - 1), fresh = g.teams.map((t) => t.bullpen.length + t.used.length - 1 - t.called.length);
  for (const e of g.log) {
    const s = 1 - e.h, t = g.teams[s];
    if (e.e === 'sub') {
      left[s]--;
      if (t.called.indexOf(e.in) < 0) fresh[s]--;
      else if (fresh[s] > 0) out.push('tired ' + e.in + ' came in with ' + fresh[s] + ' in the bullpen');
    } else if (e.e === 'pitch') {
      const k = n[e.p] || 0, x = k / t.inp[e.p].pit.stamina, called = t.called.indexOf(e.p) >= 0;
      if (e.c === '0-0' && left[s] > 0 && (called ? x >= P.called : x >= P.load || (e.p !== t.used[0] && k >= P.pitches))) out.push(e.p + ' went on after ' + k + ' pitches with ' + left[s] + ' arms left');
      n[e.p] = k + 1;
    }
  }
  return out;
}

// Session 38 (M2 step 2.2): the box score's decisions and fielding lines. A decided game has one win on the winners and
// one loss on the losers; a save, holds and blown saves only on relievers; the winner never also saves; a tie has
// none. Each team's putouts equal the outs it made in the field; assists and errors only on the fielding side.
function decisionChecks(B3, g, bad, saw) {
  if (!g.result) return;
  const b = B3.box.build(g);
  const tie = g.score[0] === g.score[1];
  const count = (k) => b.teams.map((t) => t.pitching.reduce((s, p) => s + p[k], 0));
  const W = count('W'), L = count('L'), SV = count('SV');
  if (tie) {
    if (W[0] + W[1] + L[0] + L[1] + SV[0] + SV[1]) bad('a tie with decisions');
  } else {
    const win = g.score[0] > g.score[1] ? 0 : 1;
    if (W[win] !== 1 || W[1 - win] !== 0) bad('wins ' + W.join('/') + ' for a game won by side ' + win);
    if (L[1 - win] !== 1 || L[win] !== 0) bad('losses ' + L.join('/') + ' for a game won by side ' + win);
    if (SV[1 - win] || SV[win] > 1) bad('saves ' + SV.join('/'));
    if (SV[win]) saw('a save');
  }
  b.teams.forEach((t, side) => {
    t.pitching.forEach((p, i) => {
      if (p.W && p.SV) bad('pitcher ' + p.id + ' has the win and the save');
      if (i === 0 && (p.SV || p.HLD || p.BS)) bad('the starter ' + p.id + ' has a save, hold or blown save');
      if (p.HLD && p.GF) bad('pitcher ' + p.id + ' holds and finishes');
      if (p.BS) saw('a blown save');
      if (p.HLD) saw('a hold');
    });
    // R2.3r2: the box's errors are the log's: every reached on error plus every advance-only error, on the fielding side.
    // R2.3r3: plus every pickoff throw that got away (E-1); the box's WP, BK and PB are the log's too.
    // R2.3r6: plus catcher's interference and steal throws that got away (E-2)
    // state.md 517: plus a foul fly dropped, on its pitch (fe)
    const errs = g.log.filter((e) => e.h === 1 - side && e.fe).length + g.log.filter((e) => e.h === 1 - side && (e.e === 'pa' || e.e === 'poe' || e.e === 'sbe')).reduce((a, e) => a + (e.e !== 'pa' ? 1 : (e.res === 'E' || e.res === 'CI' ? 1 : 0) + (e.err ? 1 : 0)), 0);
    const n = (k) => g.log.filter((e) => e.e === k && e.h === 1 - side).length;
    const sum = (rows, k) => rows.reduce((a, r) => a + (r[k] || 0), 0);
    if (sum(t.pitching, 'WP') !== n('wp') || sum(t.pitching, 'BK') !== n('bk') || sum(t.fielding, 'PB') !== n('pb')) bad('team ' + side + ': the box WP / BK / PB differ from the log');
    for (const e of g.log) if (e.e === 'pb' && e.h === 1 - side && !t.fielding.some((f) => f.id === e.c && f.pos === 'C')) bad('a passed ball charged to ' + e.c + ', not on the fielding line as catcher');
    if (t.E !== errs) bad('team ' + side + ': the box has ' + t.E + ' errors, the log ' + errs);
    let fe = 0;
    for (const f of t.fielding) fe += f.E;
    if (fe !== errs) bad('team ' + side + ': the fielding lines have ' + fe + ' errors, the log ' + errs);
    let outs = 0, po = 0;
    for (const p of t.pitching) outs += p.outs;
    for (const f of t.fielding) po += f.PO;
    if (po !== outs) bad('team ' + side + ': ' + po + ' putouts for ' + outs + ' outs');
  });
}

module.exports = { check, limitCheck };
