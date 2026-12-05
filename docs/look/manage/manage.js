// Manage Team's main page (the overview): a sample for M3's planning session (b) (Session 50). It runs inside the real shell
// (the top bar, the tabs, Settings, each Home style's header band) on the Library sample's real season (../library/data.js:
// seed 1, the New York Bodegas on Sunday, July 4, 2027) and draws only the overview; every other Manage Team address shows
// its entry in the page map (notes.md). Nothing in the game's code changes. Every wording, number and layout here is
// Claude's default, for the owner to keep or change; step 3.3 rewrites it for the game (the figures in js/core/manage.js).
(function (root) {
  'use strict';
  const B3 = root.B3;
  const { el, link, h, button } = B3.dom;

  // ---- The page map (notes.md has every page) ----
  const PAGES = [
    { k: '', name: 'Overview', line: 'How your team is doing, what it needs, and today\'s game.' },
    { k: 'roster', name: 'Roster', line: 'The 26, the injured list and the reserves: call-ups and send-downs.' },
    { k: 'lineup', name: 'Lineup', line: 'The batting order and positions against right- and left-handed starters, and the bench.' },
    { k: 'pitching', name: 'Pitching', line: 'The rotation\'s order and the bullpen\'s roles, with who is rested today.' },
    { k: 'injuries', name: 'Injuries', line: 'Your injured players, who fills in for each, and when they\'re due back.' }
  ];
  // Auto-manage's three parts (the open question 2's recommendation): each is the staff's (auto) or yours.
  const PARTS = [
    { k: 'lineup', name: 'Lineup', staff: 'The staff sets the order and positions by ability, and gives the regulars their days off.' },
    { k: 'pitching', name: 'Pitching', staff: 'The staff orders the rotation ace first and the bullpen by ability.' },
    { k: 'roster', name: 'Roster moves', staff: 'The staff calls up and sends down: fill-ins for the injured, the bullpen shuttle, a better reserve now and then.' }
  ];

  // ---- Small helpers ----
  const ord = (n) => B3.home.ord(n);
  const f2 = (x) => x.toFixed(2);
  const sign = (x) => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(Math.round(x));
  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }
  let BY = null;
  function byId(L) {
    if (!BY) { BY = {}; for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p; }
    return BY;
  }
  const pl = (L, id) => byId(L)[id];
  const plink = (L, id, cls) => link(pl(L, id).name, '#/library/players/' + id, cls || 'mt-p');
  const art = (n) => (/^(8|11|18)/.test(String(n)) ? 'an' : 'a');

  // ---- The figures (step 3.3 moves them to js/core/manage.js, with Node tests) ----
  // Each area of the game, ranked among the 30 twice: by this season's results and on paper (the players' ratings as the
  // depth chart stands today). Results: hitting by wRC+ (park-adjusted), running and defense by their runs in WAR, the
  // rotation and the bullpen by ERA (FIP shown beside it). On paper: the regulars' hitting, running and fielding runs, the
  // rotation's and the bullpen's wins above replacement, all from B3.overall.detail.
  const AREAS = [
    { k: 'hit', name: 'Hitting', page: 'lineup' },
    { k: 'run', name: 'Running', page: 'lineup' },
    { k: 'fld', name: 'Defense', page: 'lineup' },
    { k: 'sp', name: 'Rotation', page: 'pitching' },
    { k: 'rp', name: 'Bullpen', page: 'pitching' }
  ];
  function figures(L, S) {
    const C = B3.stats.constants(L, S), T = B3.stats.teams(L, S), W = B3.war.season(L, S);
    const team = {}, where = {};
    for (const t of L.teams) {
      const o = S.org[t.id];
      for (const id of o.active.concat(o.reserves, o.il)) where[id] = t.id;
      const tr = T.find((x) => x.id === t.id);
      team[t.id] = { res: { hit: tr.batRate.wRCplus, run: 0, fld: 0 }, paper: { hit: 0, run: 0, fld: 0, sp: 0, rp: 0 },
        pit: { sp: { outs: 0, ER: 0, f: 0 }, rp: { outs: 0, ER: 0, f: 0 } } };
      for (const pos in o.reg) {
        const d = B3.overall.detail(pl(L, o.reg[pos]), { pos: pos }).parts, P = team[t.id].paper;
        P.hit += d.contact + d.timing + d.launch + d.rawPower + d.recognition + d.discipline;
        P.run += d.speed + d.baserunning;
        if (pos !== 'DH') P.fld += d.range + d.hands + d.arm + (d.framing || 0);
      }
      team[t.id].paper.sp = o.rot.reduce((s, id) => s + B3.overall.detail(pl(L, id), { role: 'SP' }).war, 0);
      team[t.id].paper.rp = o.pen.reduce((s, id) => s + B3.overall.detail(pl(L, id), { role: 'RP' }).war, 0);
    }
    for (const r of Object.values(W.bat)) { const x = team[r.team]; if (x) { x.res.run += r.bsr; x.res.fld += r.fld + r.frame; } }
    for (const id in S.pit) {
      const ln = S.pit[id], tid = where[id];
      if (!tid || !ln.outs) continue;
      const g = team[tid].pit[ln.GS >= ln.G / 2 ? 'sp' : 'rp'];
      g.outs += ln.outs; g.ER += ln.ER; g.f += 13 * ln.HR + 3 * (ln.BB + ln.HBP) - 2 * ln.K;
    }
    for (const id in team) for (const k of ['sp', 'rp']) {
      const g = team[id].pit[k], ip = g.outs / 3;
      g.ERA = g.ER * 9 / ip; g.FIP = g.f / ip + C.FIP;
      team[id].res[k] = -g.ERA;
    }
    const rank = (side, k, id) => Object.keys(team).sort((a, b) => team[b][side][k] - team[a][side][k]).indexOf(id) + 1;
    const fig = (id) => {
      const out = {};
      for (const a of AREAS) out[a.k] = { res: rank('res', a.k, id), paper: rank('paper', a.k, id) };
      out.fip = { sp: rank2(team, 'sp', id), rp: rank2(team, 'rp', id) };
      return out;
    };
    return { team: team, fig: fig, C: C, W: W };
  }
  function rank2(team, k, id) { return Object.keys(team).sort((a, b) => team[a].pit[k].FIP - team[b].pit[k].FIP).indexOf(id) + 1; }

  // The record against the runs: Pythagorean wins (exponent 1.83, Baseball-Reference's) and the one-run games.
  function verdict(L, S, C) {
    const id = S.user, r = C.record;
    let w1 = 0, l1 = 0, xw = 0;
    for (const g of L.schedule.games) {
      const x = S.results[g.id];
      if (!x || (g.away !== id && g.home !== id)) continue;
      const mine = g.home === id ? x[1] : x[0], theirs = g.home === id ? x[0] : x[1];
      if (Math.abs(mine - theirs) === 1) { if (mine > theirs) w1++; else l1++; }
    }
    const n = r.W + r.L, e = 1.83, p = Math.pow(r.RS, e) / (Math.pow(r.RS, e) + Math.pow(r.RA, e));
    xw = Math.round(p * n);
    return { xw: xw, xl: n - xw, luck: r.W - xw, one: [w1, l1] };
  }

  // Strengths and needs: plain sentences with their evidence and where to act. Step 3.3 writes the full rules; the sample's:
  // an area ranked in the top 8 is a strength and in the bottom 10 a need; results far from the ratings (8+ places) say so;
  // a regular 8+ overall points under someone on hand at his position is a need with the fix; the two best players by WAR.
  function assess(L, S, F, me, V) {
    const o = S.org[S.user], x = F.team[S.user], strong = [], need = [];
    const P = (id) => pl(L, id);
    // The positions: anyone on the 26 who'd be clearly better there.
    const better = [];
    for (const pos in o.reg) {
      if (pos === 'DH') continue;
      const id = o.reg[pos], now = B3.overall.of(P(id), { pos: pos });
      let best = null;
      for (const b of o.active) {
        if (b === id || P(b).pos === 'P' || o.il.indexOf(b) >= 0 || B3.staff.moveCost(P(b), pos) === null) continue;
        const v = B3.overall.of(P(b), { pos: pos });
        if (v >= now + 8 && (!best || v > best.v)) best = { id: b, v: v };
      }
      if (best) better.push({ pos: pos, id: id, now: now, b: best });
    }
    better.sort((a, b) => (b.b.v - b.now) - (a.b.v - a.now));
    for (const g of better.slice(0, 2)) {
      need.push({ head: posName(g.pos) + ': a better player is on your bench',
        body: [plink(L, g.id), ' (' + g.now + ' there) starts; ', plink(L, g.b.id), ' would be a ' + g.b.v + '.'], act: ['Lineup', 'lineup'] });
    }
    // The areas.
    for (const a of AREAS) {
      const r = me[a.k];
      if (r.res <= 8) strong.push({ head: a.name + ': ' + ord(r.res) + ' of 30', body: areaLine(a.k, x, me, L, S, F), act: [a.page === 'lineup' ? 'Lineup' : 'Pitching', a.page] });
      else if (r.res >= 21) need.push({ head: a.name + ': ' + ord(r.res) + ' of 30', body: areaLine(a.k, x, me, L, S, F), act: [a.page === 'lineup' ? 'Lineup' : 'Pitching', a.page] });
    }
    // Luck: the bullpen's ERA against its FIP (the runs it has allowed against what its strikeouts, walks and homers predict).
    if (me.fip.rp - me.rp.res >= 8) {
      need.push({ head: 'The bullpen has been lucky', body: ['Its ERA is ' + ord(me.rp.res) + ', but its FIP is ' + ord(me.fip.rp) + ' (' + f2(x.pit.rp.FIP) + '): expect more runs from it.'], act: ['Pitching', 'pitching'] });
    }
    // (The record against the runs is the card above's sentence, so it isn't repeated here.)
    // The two most valuable players.
    const war = [].concat(Object.values(F.W.bat), Object.values(F.W.pit)).filter((r) => r.team === S.user).sort((a, b) => b.war - a.war).slice(0, 2);
    if (war.length === 2) strong.push({ head: 'Your best: ' + P(war[0].id).name.split(' ').pop() + ' and ' + P(war[1].id).name.split(' ').pop(),
      body: [plink(L, war[0].id), ' ' + war[0].war.toFixed(1) + ' WAR, ', plink(L, war[1].id), ' ' + war[1].war.toFixed(1) + '.'], act: null });
    return { strong: strong.slice(0, 4), need: need.slice(0, 4) };
  }
  function posName(p) { return ({ C: 'Catcher', '1B': 'First base', '2B': 'Second base', '3B': 'Third base', SS: 'Shortstop', LF: 'Left field', CF: 'Center field', RF: 'Right field', DH: 'Designated hitter' })[p]; }
  function areaLine(k, x, me, L, S, F) {
    const r = me[k];
    const paper = r.paper === r.res ? '' : ' (' + ord(r.paper) + ' on paper)';
    switch (k) {
      case 'hit': return ['A ' + Math.round(x.res.hit) + ' wRC+' + paper + '.'];
      case 'run': return [sign(x.res.run) + ' runs on the bases' + paper + '.'];
      case 'fld': return [sign(x.res.fld) + ' runs in the field' + paper + '.'];
      case 'sp': {
        const top = S.org[S.user].rot.slice(0, 2).map((id) => pl(L, id));
        return ['A ' + f2(x.pit.sp.ERA) + ' ERA' + paper + ', led by ', plink(L, top[0].id), ' and ', plink(L, top[1].id), '.'];
      }
      case 'rp': return ['A ' + f2(x.pit.rp.ERA) + ' ERA' + paper + '.'];
    }
    return [];
  }

  // ---- The parts of the page ----
  // The ladder: 30 places, 1st at the left; your chip at this season's rank, a ring at the rank on paper.
  function ladder(a, r, x, colors) {
    const row = el('div', 'mt-area');
    const name = link('', '#/manage/' + a.page, 'mt-area-name');
    name.append(el('span', null, a.name), el('b', 'mt-area-rank', ord(r.res)));
    const track = el('div', 'mt-track');
    track.setAttribute('role', 'img');
    track.setAttribute('aria-label', a.name + ': ' + ord(r.res) + ' of 30 this season, ' + ord(r.paper) + ' on paper');
    const at = (n) => ((n - 1) / 29 * 100) + '%';
    const lo = Math.min(r.res, r.paper), hi = Math.max(r.res, r.paper);
    const span = el('span', 'mt-gap' + (r.res < r.paper ? ' over' : r.res > r.paper ? ' under' : ''));
    span.style.left = at(lo); span.style.width = 'calc(' + at(hi) + ' - ' + at(lo) + ')';
    const ring = el('span', 'mt-ring'); ring.style.left = at(r.paper);
    const dot = chip(colors, 'mt-dot'); dot.style.left = at(r.res);
    track.append(el('span', 'mt-zone top'), el('span', 'mt-zone low'), span, ring, dot);
    row.append(name, track, el('span', 'mt-area-val', areaFig(a.k, x)));
    return row;
  }
  function areaFig(k, x) {
    switch (k) {
      case 'hit': return Math.round(x.res.hit) + ' wRC+';
      case 'run': return sign(x.res.run) + ' runs';
      case 'fld': return sign(x.res.fld) + ' runs';
      case 'sp': return f2(x.pit.sp.ERA) + ' ERA';
      case 'rp': return f2(x.pit.rp.ERA) + ' ERA';
    }
    return '';
  }

  function standCard(L, S, C, F, me, V) {
    const c = el('section', 'card mt-stand');
    c.append(el('h2', 'card-title', 'Where you stand'));
    const r = C.record;
    const big = el('div', 'mt-big');
    big.append(
      h('div', { class: 'mt-fig' }, el('b', null, r.W + '-' + r.L), el('span', null, C.place.ord + ', ' + (C.place.gb ? C.place.gb + ' back' : 'in first'))),
      h('div', { class: 'mt-fig' }, el('b', null, sign(r.diff)), el('span', null, 'run difference (' + r.RS + '–' + r.RA + ')')),
      h('div', { class: 'mt-fig' }, el('b', null, V.xw + '-' + V.xl), el('span', null, 'what the runs are worth')));
    c.append(big);
    const luck = V.luck, w = Math.abs(luck);
    c.append(el('p', 'mt-say', luck <= -2 ? 'You\'ve played like a better team than your record: ' + w + ' wins short of what your runs are worth, with ' + art(V.one[0]) + ' ' + V.one[0] + '-' + V.one[1] + ' record in one-run games.'
      : luck >= 2 ? 'Your record is ' + w + ' wins better than your runs: close games have gone your way (' + V.one[0] + '-' + V.one[1] + ' in one-run games).'
        : 'Your record matches your runs.'));
    // The ladders.
    const lad = el('div', 'mt-ladders');
    lad.append(h('div', { class: 'mt-ladder-key', 'aria-hidden': 'true' },
      el('span', null, '1st'), h('span', { class: 'mt-key' }, chip(C.team.colors, 'mt-dot k'), 'this season', el('span', 'mt-ring k'), 'on paper'), el('span', null, '30th')));
    for (const a of AREAS) lad.append(ladder(a, me[a.k], F.team[S.user], C.team.colors));
    c.append(lad);
    return c;
  }

  function assessCard(L, S, A) {
    const c = el('section', 'card mt-assess');
    const cols = el('div', 'mt-cols');
    for (const [k, title, list] of [['strong', 'Strengths', A.strong], ['need', 'Needs', A.need]]) {
      const col = el('div', 'mt-col ' + k);
      col.append(el('h2', 'card-title', title));
      const ul = el('ul', 'list mt-items');
      for (const it of list) {
        const li = el('li', 'mt-item');
        li.append(el('strong', 'mt-item-head', it.head));
        const p = el('p', 'mt-item-body'); p.append.apply(p, it.body); li.append(p);
        if (it.act) li.append(link(it.act[0] + ' ›', '#/manage/' + it.act[1], 'mt-act'));
        ul.append(li);
      }
      if (!list.length) ul.append(h('li', { class: 'muted' }, k === 'strong' ? 'Nothing stands out yet.' : 'Nothing pressing.'));
      col.append(ul);
      cols.append(col);
    }
    c.append(cols);
    c.append(el('p', 'note mt-foot', 'Trades and signings to fill a need live in Improve Team (M7).'));
    return c;
  }

  // Today's game: the lineup card the staff has set, tonight's starter, and the bullpen's rest.
  function todayCard(L, S, C) {
    const c = el('section', 'card mt-today');
    const T = C.today;
    c.append(el('h2', 'card-title', 'Today\'s game'));
    if (T.kind !== 'game' || !T.game) { c.append(el('p', null, T.text)); return c; }
    const g = T.game, opp = L.byId(g.opp);
    c.append(h('p', { class: 'mt-game' }, chip(opp.colors), el('strong', null, (g.home ? 'vs ' : 'at ') + g.oppName), el('span', 'muted', g.oppRecord + ' · ' + g.time)));
    const me = B3.staff.gameTeam(L, S, S.user, S.day), them = B3.staff.gameTeam(L, S, g.opp, S.day);
    const sp = pl(L, me.pitcher), osp = pl(L, them.pitcher);
    const ln = (id) => { const x = S.pit[id]; return x ? (x.W + '-' + x.L + ', ' + B3.stats.pit(x, B3.stats.constants(L, S), 1).ERA.toFixed(2)) : ''; };
    c.append(h('p', { class: 'mt-duel' }, el('span', 'label', 'Starters'), ' ', plink(L, sp.id), el('span', 'muted', ' (' + sp.throws + ', ' + ln(sp.id) + ')'), ' vs ', plink(L, osp.id), el('span', 'muted', ' (' + osp.throws + ', ' + ln(osp.id) + ')')));
    // The card.
    const ol = el('ol', 'mt-card');
    me.lineup.forEach((x) => {
      const p = pl(L, x.id), sub = me.info.subs.find((s) => s.id === x.id);
      ol.append(h('li', null, el('span', 'mt-pos', x.pos), plink(L, x.id), el('span', 'mt-bt', p.bats), sub ? el('span', 'mt-tag', 'in for ' + pl(L, me.info.sat[0]).name.split(' ').pop()) : ''));
    });
    c.append(h('div', { class: 'mt-card-head' }, el('span', 'label', 'The lineup card vs a ' + (osp.throws === 'L' ? 'left' : 'right') + '-hander'), link('Lineup ›', '#/manage/lineup', 'mt-act')), ol);
    if (me.info.sat.length) c.append(el('p', 'note mt-rest', me.info.sat.map((id) => pl(L, id).name).join(' and ') + ' rests today (a planned day off).'));
    // The bullpen.
    const pen = el('ul', 'mt-pen');
    const roleName = { CL: 'Closer', SU: 'Setup', MR: 'Middle', LR: 'Long' };
    for (const id of S.org[S.user].pen) {
      const p = pl(L, id), ok = B3.staff.ready(S, id, S.day), use = (S.use[id] || []).filter((u) => u[0] >= S.day - 3);
      const last = use.length ? use.map((u) => u[1]).join('+') + ' pitches' : 'rested';
      pen.append(h('li', { class: ok ? 'ok' : 'tired' }, el('span', 'mt-role', roleName[me.roles[id]] || (ok ? roleName[p.role] || '' : 'Rest')),
        plink(L, id), el('span', 'mt-last', ok ? last : 'resting · ' + last)));
    }
    c.append(h('div', { class: 'mt-card-head' }, el('span', 'label', 'The bullpen today'), link('Pitching ›', '#/manage/pitching', 'mt-act')), pen);
    return c;
  }

  function alertsCard(L, S) {
    const list = B3.home.alerts(L, S);
    const c = el('section', 'card mt-alerts');
    c.append(h('h2', { class: 'card-title' }, 'Alerts', list.length ? el('span', 'mt-count', String(list.length)) : ''));
    if (!list.length) { c.append(el('p', 'muted', 'Nothing needs your attention.')); return c; }
    const ul = el('ul', 'list alert-list');
    for (const a of list) {
      if (a.kind === 'injury') ul.append(h('li', { class: 'alert-injury' }, plink(L, a.id), ': ' + a.text + (/out for the season/.test(a.text) ? '' : ' · ' + a.backLabel)));
      else ul.append(h('li', { class: 'alert-move' }, el('span', 'when', B3.calendar.label(a.day, 'md')), ' ', a.text));
    }
    c.append(ul, link('Injuries ›', '#/manage/injuries', 'more'));
    return c;
  }

  // The page bar (every Manage Team page) and Auto-manage beside it.
  let auto = { lineup: true, pitching: true, roster: true };
  function bar(cur) {
    const wrap = el('div', 'mt-top');
    const nav = el('nav', 'lib-bar mt-bar');
    nav.setAttribute('aria-label', 'Manage Team');
    for (const p of PAGES) {
      const a = link(p.name, '#/manage' + (p.k ? '/' + p.k : ''), 'lib-bar-a');
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const on = PARTS.filter((p) => auto[p.k]).length;
    const btn = button('', 'auto', openAuto, 'mt-auto' + (on ? ' on' : ''));
    btn.append(el('span', 'mt-auto-k', 'Auto-manage'), el('span', 'mt-auto-v', on === 3 ? 'On' : on === 0 ? 'Off' : on + ' of 3'),
      el('span', 'mt-switch' + (on === 3 ? ' on' : on ? ' part' : ''), ''));
    btn.title = 'Who runs the lineup, the pitching and the roster moves';
    wrap.append(nav, btn);
    return wrap;
  }
  function openAuto() {
    B3.popup.open({
      title: 'Auto-manage',
      build: (body, pop) => {
        body.append(el('p', 'note', 'Your staff runs each part the way the CPU teams run theirs. Take over any part and it stays as you set it; change a part by hand and it becomes yours. Injuries are always covered: if a part of yours can\'t field a team, the staff fills the gap and tells you.'));
        const ul = el('ul', 'list mt-parts');
        for (const p of PARTS) {
          const li = el('li');
          const seg = el('div', 'mt-seg');
          for (const [v, label] of [[true, 'Staff'], [false, 'Mine']]) {
            const b = button(label, 'auto-' + p.k + '-' + (v ? 'staff' : 'mine'), () => { auto[p.k] = v; pop.close(); B3.router.refresh(); }, auto[p.k] === v ? 'on' : '');
            b.setAttribute('aria-pressed', String(auto[p.k] === v));
            seg.append(b);
          }
          li.append(h('div', { class: 'mt-part-head' }, el('strong', null, p.name), seg), el('p', 'note', auto[p.k] ? p.staff : 'Yours: it stays as you set it.'));
          ul.append(li);
        }
        body.append(ul, el('p', 'note', 'A sample: the choice lasts until the page reloads.'));
      }
    });
  }

  // ---- The overview ----
  function mainPage(view, Fr) {
    const L = Fr.league, S = Fr.season;
    const C = B3.home.content(L, S);
    const body = B3.mtSample.paperPage(view, 'Manage Team', 'The ' + C.team.full + ': how you\'re doing, what you need, and today\'s game.');
    body.classList.add('mt');
    body.append(bar(''));
    const F = figures(L, S);
    F.C0 = C;
    const me = F.fig(S.user), V = verdict(L, S, C);
    const A = assess(L, S, F, me, V);
    const grid = el('div', 'mt-grid');
    const main = el('div', 'mt-main'), side = el('div', 'mt-side');
    main.append(standCard(L, S, C, F, me, V), assessCard(L, S, A));
    side.append(todayCard(L, S, C), alertsCard(L, S));
    grid.append(main, side);
    body.append(grid);
  }

  // Any other Manage Team address: its entry in the page map, so the sample can be clicked through.
  function mapPage(view, route) {
    const k = route.parts[0];
    const p = PAGES.find((x) => x.k === k) || { name: k, line: '' };
    const body = B3.mtSample.paperPage(view, p.name, p.line, true);
    body.classList.add('mt');
    body.append(bar(k));
    const c = el('section', 'card');
    c.append(el('h2', 'card-title', 'A sample'), el('p', null, 'This page is planned (docs/look/manage/notes.md, "The page map") and comes in step 3.3. Address: ' + route.path));
    body.append(c);
  }

  B3.mtSample = { PAGES: PAGES, PARTS: PARTS, mainPage: mainPage, mapPage: mapPage, figures: figures };
})(typeof globalThis !== 'undefined' ? globalThis : this);
