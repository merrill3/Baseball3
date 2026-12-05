// Manage Team's figures (M3 step 3.3, Session 58; the page map and the overview's decisions are docs/look/manage/notes.md,
// planned in Session 50). Logic file: no DOM. Every rule here is Claude's default unless marked (the owner's choices: the
// overview's parts, assessment-first, and Auto-manage's three parts, DESIGN.md section 9).
//
//   B3.manage.figures(L, S)          every team's five areas, this season and on paper, cached for the day:
//                                    { team: { id: { res, paper, pit } }, rank(side, k, id), fip(k, id), W (B3.war.season) }
//   B3.manage.ranks(L, S, id)        your five areas: { hit: { res, paper }, run, fld, sp, rp, fip: { sp, rp }, games }
//                                    (res null before a game)
//   B3.manage.record(L, S, id)       the record against the runs: { W, L, RS, RA, diff, xw, xl, luck, one: [W, L] }
//   B3.manage.assess(L, S, id)       strengths and needs: { strong: [item], need: [item] }, at most four each; an item is
//                                    { k, head, body: [text | { player: id }], act: a Manage Team page or null }
//   B3.manage.today(L, S, id)        today's game as the staff (or you) has set it, without changing the season:
//                                    { game (B3.home's), me, them (B3.staff.gameTeam previews), hand, pen: [{ id, role, ok,
//                                    recent: [pitches], back }], covers: [{ id, for, part, pos }] } or { game: null, text }
//   B3.manage.alerts(L, S, id)       Manage Team's alerts: B3.home.alerts with the staff's covers for your parts first
//   B3.manage.AREAS, B3.manage.NEED  the areas and the rules' numbers
//
// - Results: hitting by wRC+ (park-adjusted), running and defense by their runs in WAR (BsR; fielding plus framing), the
//   rotation and the bullpen by ERA (FIP beside it). A pitcher counts as a starter when half or more of his games were starts.
// - On paper: the regulars' hitting, running and fielding runs and the rotation's and the bullpen's wins above replacement,
//   all from B3.overall.detail, as the depth chart stands today.
// - Strengths and needs (NEED below): an area in the top 8 is a strength, in the bottom 10 a need; the bullpen or rotation
//   "has been lucky" when its FIP ranks 8+ places below its ERA (unlucky the other way); a regular 8+ overall points under
//   someone on hand at his position; no backup catcher; a thin bench (no backup for shortstop or center field, or under 3
//   healthy); a tired bullpen (under 4 relievers rested today); today's starter on short rest or a bullpen game; an injured
//   regular whose fill-in is 8+ points worse; the two most valuable players by WAR.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const AREAS = [
    { k: 'hit', name: 'Hitting', page: 'lineup' },
    { k: 'run', name: 'Running', page: 'lineup' },
    { k: 'fld', name: 'Defense', page: 'lineup' },
    { k: 'sp', name: 'Rotation', page: 'pitching' },
    { k: 'rp', name: 'Bullpen', page: 'pitching' }
  ];
  const NEED = { top: 8, low: 21, luck: 8, better: 8, rested: 4, bench: 3, max: 4, pyth: 1.83 };
  const POS = { C: 'Catcher', '1B': 'First base', '2B': 'Second base', '3B': 'Third base', SS: 'Shortstop', LF: 'Left field',
    CF: 'Center field', RF: 'Right field', DH: 'Designated hitter' };

  function fail(msg) { throw new Error('B3.manage: ' + msg); }
  const P = (L, id) => B3.staff.player(L, id);
  const ord = (n) => B3.home.ord(n);

  // ---- Cached for the day (a game, a move or a hand change starts over) ----
  const cache = new WeakMap();
  function stamp(S) {
    let n = 0;
    for (const k in S.results) n++; // eslint-disable-line no-unused-vars
    return S.day + '|' + n + '|' + (S.moves ? S.moves.length : 0) + '|' + JSON.stringify(S.org[S.user] ? [S.org[S.user].mine, S.org[S.user].rot, S.org[S.user].pen, S.org[S.user].reg, S.org[S.user].bench, S.org[S.user].cards, S.org[S.user].plan] : 0);
  }
  function memo(S) {
    const st = stamp(S);
    let m = cache.get(S);
    if (!m || m.st !== st) { m = { st: st }; cache.set(S, m); }
    return m;
  }

  // ---- The five areas ----
  function figures(L, S) {
    const m = memo(S);
    if (m.F) return m.F;
    const C = B3.stats.constants(L, S), T = B3.stats.teams(L, S, C), W = B3.war.season(L, S);
    const team = {}, where = {};
    let games = 0;
    for (const id in S.teams) games += S.teams[id].games || 0;
    for (const t of L.teams) {
      const o = S.org[t.id];
      for (const id of o.active.concat(o.reserves, o.il)) where[id] = t.id;
      const tr = T.find((x) => x.id === t.id);
      const x = team[t.id] = { res: { hit: tr.batRate.wRCplus, run: 0, fld: 0, sp: null, rp: null }, paper: { hit: 0, run: 0, fld: 0, sp: 0, rp: 0 },
        pit: { sp: { outs: 0, ER: 0, f: 0 }, rp: { outs: 0, ER: 0, f: 0 } } };
      for (const pos in o.reg) {
        const d = B3.overall.detail(P(L, o.reg[pos]), { pos: pos }).parts;
        x.paper.hit += (d.contact || 0) + (d.timing || 0) + (d.launch || 0) + (d.rawPower || 0) + (d.recognition || 0) + (d.discipline || 0);
        x.paper.run += (d.speed || 0) + (d.baserunning || 0);
        if (pos !== 'DH') x.paper.fld += (d.range || 0) + (d.hands || 0) + (d.arm || 0) + (d.framing || 0);
      }
      x.paper.sp = o.rot.reduce((s, id) => s + B3.overall.detail(P(L, id), { role: 'SP' }).war, 0);
      x.paper.rp = o.pen.reduce((s, id) => s + B3.overall.detail(P(L, id), { role: 'RP' }).war, 0);
    }
    for (const id in W.bat) { const r = W.bat[id], x = team[r.team]; if (x) { x.res.run += r.bsr || 0; x.res.fld += (r.fld || 0) + (r.frame || 0); } }
    for (const id in S.pit) {
      const ln = S.pit[id], tid = ln.team || where[id];
      if (!team[tid] || !ln.outs) continue;
      const g = team[tid].pit[ln.GS >= ln.G / 2 ? 'sp' : 'rp'];
      g.outs += ln.outs; g.ER += ln.ER; g.f += 13 * ln.HR + 3 * (ln.BB + ln.HBP) - 2 * ln.K;
    }
    for (const id in team) for (const k of ['sp', 'rp']) {
      const g = team[id].pit[k], ip = g.outs / 3;
      g.ERA = ip ? g.ER * 9 / ip : null; g.FIP = ip ? g.f / ip + C.FIP : null;
      team[id].res[k] = g.ERA === null ? null : -g.ERA;
    }
    const ids = Object.keys(team);
    const sorted = {};
    const rank = (side, k, id) => {
      const key = side + k;
      if (!sorted[key]) sorted[key] = ids.slice().sort((a, b) => num(team[b][side][k]) - num(team[a][side][k]) || (a < b ? -1 : 1));
      return sorted[key].indexOf(id) + 1;
    };
    const fip = (k, id) => {
      const key = 'fip' + k;
      if (!sorted[key]) sorted[key] = ids.slice().sort((a, b) => num(-team[b].pit[k].FIP) - num(-team[a].pit[k].FIP) || (a < b ? -1 : 1));
      return sorted[key].indexOf(id) + 1;
    };
    m.F = { team: team, rank: rank, fip: fip, W: W, C: C, games: games };
    return m.F;
  }
  function num(x) { return x === null || x === undefined || isNaN(x) ? -Infinity : x; }

  function ranks(L, S, id) {
    id = id || S.user;
    const F = figures(L, S), played = (S.teams[id] && S.teams[id].games) || 0, out = { games: played };
    for (const a of AREAS) out[a.k] = { res: played ? F.rank('res', a.k, id) : null, paper: F.rank('paper', a.k, id) };
    out.fip = { sp: played ? F.fip('sp', id) : null, rp: played ? F.fip('rp', id) : null };
    return out;
  }

  // ---- The record against the runs: Pythagorean wins (exponent 1.83, Baseball-Reference's) and the one-run games ----
  function record(L, S, id) {
    id = id || S.user;
    const t = S.teams[id];
    if (!t) fail('unknown team ' + id);
    let w1 = 0, l1 = 0;
    const all = L.schedule.games.concat(S.extra || []);
    for (const g of all) {
      const x = S.results[g.id];
      if (!x || (g.away !== id && g.home !== id)) continue;
      const mine = g.home === id ? x[1] : x[0], theirs = g.home === id ? x[0] : x[1];
      if (Math.abs(mine - theirs) === 1) { if (mine > theirs) w1++; else l1++; }
    }
    const n = t.W + t.L, e = NEED.pyth;
    const p = t.RS + t.RA ? Math.pow(t.RS, e) / (Math.pow(t.RS, e) + Math.pow(t.RA, e)) : 0.5;
    const xw = Math.round(p * n);
    return { W: t.W, L: t.L, RS: t.RS, RA: t.RA, diff: t.RS - t.RA, xw: xw, xl: n - xw, luck: t.W - xw, one: [w1, l1] };
  }

  // ---- Today's game (a preview: B3.staff.gameTeam with preview, so nothing changes) ----
  const ROLE = { CL: 'Closer', SU: 'Setup', MR: 'Middle', LR: 'Long', SP: 'Starter' };
  function today(L, S, id) {
    id = id || S.user;
    const m = memo(S);
    if (m.T && m.T.id === id) return m.T;
    const C = B3.home.content(L, S, id), T = C.today;
    if (!T || T.kind !== 'game' || !T.game) return (m.T = { id: id, game: null, text: (T && T.text) || 'No game today.', covers: covers(L, S, id, null) });
    const g = T.game, day = S.day;
    const themHand = B3.staff.starterHand(L, S, g.opp, day);
    const me = B3.staff.gameTeam(L, S, id, day, { preview: true, hand: themHand });
    const them = B3.staff.gameTeam(L, S, g.opp, day, { preview: true, hand: P(L, me.pitcher).throws === 'L' ? 'L' : 'R' });
    const o = S.org[id], pen = [];
    for (const pid of o.pen) {
      const ok = B3.staff.ready(S, pid, day) && !B3.staff.out(S, pid, day);
      const recent = (S.use[pid] || []).filter((u) => u[0] >= day - 3).map((u) => u[1]);
      const back = ok ? day : Math.max(day + 1, B3.staff.readyDay(S, pid));
      pen.push({ id: pid, role: me.roles[pid] || null, usual: P(L, pid).role, ok: ok, recent: recent, back: back, hurt: B3.staff.out(S, pid, day) });
    }
    m.T = { id: id, game: g, me: me, them: them, hand: themHand, pen: pen, covers: covers(L, S, id, me) };
    return m.T;
  }
  // The staff's covers for the parts that are yours (owner's choice, Session 50: the staff always covers injuries and says so):
  // a man on your card who can't play (hurt or gone) and who plays in his spot; a starter of your rotation who is out.
  function covers(L, S, id, me) {
    const o = S.org[id], mine = B3.staff.mine(S, id), out = [];
    if (mine.lineup && me && me.info.hand && o.cards) {
      const card = o.cards[me.info.hand];
      for (const s of me.info.subs) {
        if (!s.for) continue;
        const gone = o.active.indexOf(s.for) < 0 || o.il.indexOf(s.for) >= 0, hurt = B3.staff.out(S, s.for, S.day);
        if (gone || hurt) out.push({ part: 'lineup', id: s.id, for: s.for, pos: s.pos, why: hurt ? 'hurt' : 'gone' });
      }
      void card;
    }
    if (mine.pitching && o.plan && o.plan.rot) {
      for (const pid of o.rot) if (o.plan.rot.indexOf(pid) < 0) {
        const was = o.plan.rot.find((x) => o.rot.indexOf(x) < 0);
        out.push({ part: 'pitching', id: pid, for: was || null, pos: 'SP', why: was && B3.staff.out(S, was, S.day) ? 'hurt' : 'gone' });
      }
    }
    return out;
  }
  function alerts(L, S, id) {
    id = id || S.user;
    const T = today(L, S, id), out = [];
    for (const c of T.covers) {
      out.push({ kind: 'cover', id: c.id, for: c.for, part: c.part,
        text: c.part === 'lineup' ? P(L, c.id).name + ' plays ' + c.pos + ' for ' + P(L, c.for).name + (c.why === 'hurt' ? ' (hurt)' : ' (not on the active roster)') + ': the staff\'s cover on your lineup card'
          : P(L, c.id).name + ' takes ' + (c.for ? P(L, c.for).name + '\'s' : 'an open') + ' turn in your rotation: the staff\'s cover' });
    }
    return out.concat(B3.home.alerts(L, S, id));
  }

  // ---- Strengths and needs ----
  function assess(L, S, id) {
    id = id || S.user;
    const m = memo(S);
    if (m.A && m.A.id === id) return m.A;
    const F = figures(L, S), R = ranks(L, S, id), x = F.team[id], o = S.org[id], strong = [], need = [];
    const day = S.day, healthy = (pid) => !B3.staff.out(S, pid, day);
    const here = o.active.filter((pid) => o.il.indexOf(pid) < 0);
    const hit = here.filter((pid) => !P(L, pid).pitches);
    const at = (pid, pos) => { const c = B3.staff.moveCost(P(L, pid), pos); return c === null ? null : B3.staff.overallAt(L, P(L, pid), pos, c); };
    // A better player on hand at a regular's position.
    const better = [], filling = {};
    for (const pid in o.home) if (S.inj[pid]) filling[o.home[pid]] = true; // a fill-in's spot: the injured need says it
    for (const pos in o.reg) {
      if (pos === 'DH' || filling[pos]) continue;
      const rid = o.reg[pos], now = at(rid, pos);
      let best = null;
      for (const b of hit) {
        if (b === rid || !healthy(b)) continue;
        const v = at(b, pos);
        if (v !== null && v >= now + NEED.better && (!best || v > best.v)) best = { id: b, v: v };
      }
      if (best) better.push({ pos: pos, id: rid, now: now, b: best });
    }
    better.sort((a, b) => (b.b.v - b.now) - (a.b.v - a.now));
    const named = {};
    for (const g of better.filter((g) => !named[g.b.id] && (named[g.b.id] = true)).slice(0, 2)) {
      need.push({ k: 'better', head: POS[g.pos] + ': a better player is on your roster',
        body: [{ player: g.id }, ' (' + g.now + ' there) starts; ', { player: g.b.id }, ' would be a ' + g.b.v + '.'], act: 'lineup' });
    }
    // An injured regular whose fill-in is clearly worse.
    const T = today(L, S, id);
    for (const pid in o.home) {
      const pos = o.home[pid], now = o.reg[pos];
      if (!now || !S.inj[pid]) continue;
      const v0 = at(pid, pos), v1 = at(now, pos);
      if (v0 !== null && v1 !== null && v0 - v1 >= NEED.better) {
        need.push({ k: 'injured', head: POS[pos] + ': ' + P(L, pid).name + ' is hurt',
          body: [{ player: now }, ' (' + v1 + ' there) fills in for ', { player: pid }, ' (' + v0 + '), ' + (S.inj[pid].season ? 'out for the season.' : 'due back ' + B3.calendar.label(S.inj[pid].back, 'md') + '.')], act: 'injuries' });
      }
    }
    // The bench: a backup catcher, a backup shortstop and center fielder, enough healthy men.
    const bench = o.bench.filter((pid) => hit.indexOf(pid) >= 0);
    if (!bench.some((pid) => P(L, pid).pos === 'C' && healthy(pid))) need.push({ k: 'catcher', head: 'No backup catcher', body: ['Nobody on the bench can catch: if ', { player: o.reg.C }, ' is hurt or rests, someone plays out of position.'], act: 'roster' });
    const cover = ['SS', 'CF'].filter((pos) => !bench.some((pid) => healthy(pid) && B3.staff.moveCost(P(L, pid), pos) !== null));
    const healthyBench = bench.filter(healthy).length;
    if (cover.length || healthyBench < NEED.bench) {
      need.push({ k: 'bench', head: 'A thin bench', body: [healthyBench + ' healthy on the bench' + (cover.length ? ', nobody to back up ' + cover.map((p) => POS[p].toLowerCase()).join(' or ') : '') + '.'], act: 'roster' });
    }
    // The bullpen's and the rotation's rest today.
    if (T.game) {
      const rested = T.pen.filter((r) => r.ok).length;
      if (rested < NEED.rested) need.push({ k: 'tired', head: 'A tired bullpen', body: ['Only ' + rested + ' of ' + T.pen.length + ' relievers are rested today.'], act: 'pitching' });
      if (T.me.info.spot) need.push({ k: 'short', head: T.me.info.shortStart ? 'A starter on short rest today' : 'A bullpen game today',
        body: ['Nobody in your rotation is rested: ', { player: T.me.pitcher }, ' starts.'], act: 'pitching' });
    }
    // The areas, and luck.
    for (const a of AREAS) {
      const r = R[a.k];
      if (r.res === null) continue;
      const item = { k: 'area', area: a.k, head: a.name + ': ' + ord(r.res) + ' of 30', body: areaLine(L, S, id, a.k, x, r), act: a.page };
      if (r.res <= NEED.top) strong.push(item);
      else if (r.res >= NEED.low) need.push(item);
    }
    for (const k of ['rp', 'sp']) {
      const r = R[k], f = R.fip[k], nm = k === 'rp' ? 'The bullpen' : 'The rotation';
      if (r.res === null || f === null) continue;
      if (f - r.res >= NEED.luck) need.push({ k: 'luck', head: nm + ' has been lucky', body: ['Its ERA is ' + ord(r.res) + ', but its FIP is ' + ord(f) + ' (' + x.pit[k].FIP.toFixed(2) + '): expect more runs from it.'], act: 'pitching' });
      else if (r.res - f >= NEED.luck) strong.push({ k: 'luck', head: nm + ' is better than its ERA', body: ['Its FIP is ' + ord(f) + ' (' + x.pit[k].FIP.toFixed(2) + '), its ERA only ' + ord(r.res) + ': the runs should come down.'], act: 'pitching' });
    }
    // The two most valuable players.
    const war = [].concat(Object.values(F.W.bat), Object.values(F.W.pit)).filter((r) => r.team === id && r.war !== undefined)
      .sort((a, b) => b.war - a.war || (a.id < b.id ? -1 : 1)).slice(0, 2);
    if (war.length === 2 && R.games) {
      strong.push({ k: 'best', head: 'Your best: ' + P(L, war[0].id).last + ' and ' + P(L, war[1].id).last,
        body: [{ player: war[0].id }, ' ' + war[0].war.toFixed(1) + ' WAR, ', { player: war[1].id }, ' ' + war[1].war.toFixed(1) + '.'], act: null });
    }
    m.A = { id: id, strong: strong.slice(0, NEED.max), need: need.slice(0, NEED.max) };
    return m.A;
  }
  function areaLine(L, S, id, k, x, r) {
    const paper = r.paper === r.res ? '' : ' (' + ord(r.paper) + ' on paper)';
    const sign = (v) => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(Math.round(v));
    switch (k) {
      case 'hit': return ['A ' + Math.round(x.res.hit) + ' wRC+' + paper + '.'];
      case 'run': return [sign(x.res.run) + ' runs on the bases' + paper + '.'];
      case 'fld': return [sign(x.res.fld) + ' runs in the field' + paper + '.'];
      case 'sp': {
        const top = S.org[id].rot.slice(0, 2);
        return top.length === 2 ? ['A ' + x.pit.sp.ERA.toFixed(2) + ' ERA' + paper + ', led by ', { player: top[0] }, ' and ', { player: top[1] }, '.'] : ['A ' + x.pit.sp.ERA.toFixed(2) + ' ERA' + paper + '.'];
      }
      case 'rp': return ['A ' + x.pit.rp.ERA.toFixed(2) + ' ERA' + paper + '.'];
    }
    return [];
  }

  B3.manage = { figures: figures, ranks: ranks, record: record, today: today, assess: assess, alerts: alerts,
    AREAS: AREAS, NEED: NEED, POS: POS, ROLE: ROLE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
