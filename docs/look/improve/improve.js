// The Front Office's main page (the overview; the area was named Improve Team until the owner renamed it in Session 52): a sample for M3's planning session (d) (Session 52). It runs inside the real shell
// (the top bar, the tabs, Settings, each Home style's header band) on the Library sample's real season (../library/data.js:
// seed 1, the New York Bodegas on Sunday, July 4, 2027) and draws only the overview; every other Front Office address shows
// its entry in the page map (notes.md). Nothing in the game's code changes. Every wording, number and layout here is
// Claude's default, for the owner to keep or change.
//
// Two things here are invented, since the game has neither yet: **contracts** (M7 builds them: salary, years, team control;
// the sample draws a stand-in from each player's id, age and overall) and **the winter** (?phase=winter shows the same page on
// a made-up offseason day, Monday, November 22, 2027, with the same rosters, the free agents standing in for the market).
(function (root) {
  'use strict';
  const B3 = root.B3;
  const { el, link, h, button } = B3.dom;

  // ---- The page map (notes.md has every page) ----
  const PAGES = [
    { k: '', name: 'Overview', line: 'Which way to go, what you need from outside, who is out there, and the dates that matter.' },
    { k: 'trades', name: 'Trades', line: 'The trade desk: build a deal with any team, see their answer and why; offers made to you; your trade block. Built in M7.' },
    { k: 'free-agency', name: 'Free agency', line: 'The market: every free agent with his asking price, your offers and the other teams\' interest, day by day through the winter. Built in M7.' },
    { k: 'draft', name: 'Draft', line: 'The draft class with your scouts\' rankings, your picks and the draft room. Built in M7.' },
    { k: 'development', name: 'Development', line: 'Your prospects and your players\' growth. Planned in the development planning sessions (owner\'s choice, Session 52).' }
  ];
  const WINTER = /[?&]phase=winter/.test(location.search);
  const POS_NAME = { C: 'Catcher', '1B': 'First base', '2B': 'Second base', '3B': 'Third base', SS: 'Shortstop', LF: 'Left field',
    CF: 'Center field', RF: 'Right field', DH: 'Designated hitter', SP: 'Rotation', RP: 'Bullpen' };
  const POS_ONE = { C: 'a catcher', '1B': 'a first baseman', '2B': 'a second baseman', '3B': 'a third baseman', SS: 'a shortstop',
    LF: 'a left fielder', CF: 'a center fielder', RF: 'a right fielder', DH: 'a hitter', SP: 'a starter', RP: 'a reliever' };
  const SLOTS = ['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'SP', 'RP'];

  // ---- Small helpers ----
  const ord = (n) => B3.home.ord(n);
  const half = (x) => (Math.abs(x) % 1 ? Math.floor(Math.abs(x)) + '½' : String(Math.abs(x)));
  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }
  let BY = null, TEAM_OF = null;
  function index(L, S) {
    if (BY) return;
    BY = {}; TEAM_OF = {};
    for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p;
    for (const t of L.teams) { const o = S.org[t.id]; for (const id of o.active.concat(o.reserves, o.il)) TEAM_OF[id] = t.id; }
  }
  const pl = (id) => BY[id];
  const plink = (id, cls) => link(pl(id).name, '#/library/players/' + id, cls || 'it-p');
  const money = (m) => '$' + (m >= 10 ? Math.round(m) : m.toFixed(1)) + 'M';
  function hash(s) { let x = 2166136261; for (let i = 0; i < s.length; i++) x = Math.imul(x ^ s.charCodeAt(i), 16777619); return (x >>> 0) / 4294967296; }
  const ovrOf = (p, slot) => (slot === 'SP' || slot === 'RP' ? B3.overall.of(p, { role: slot }) : B3.overall.of(p, { pos: slot }));

  // ---- The invented contracts (M7 builds the real ones: DESIGN.md section 5, "Team control") ----
  // Big-league service from the age (give or take a year); under 3 years: pre-arbitration at the minimum; 3-5: arbitration,
  // a share of his worth; 6+: a free-agent contract worth about his overall, 0-4 years left after this one.
  function contract(p) {
    const r = hash(p.id), svc = Math.max(0, Math.min(16, p.age - 23 - Math.floor(r * 3)));
    const war = B3.overall.detail(p).war, worth = Math.max(1, 1 + 5 * war);
    if (svc < 3) return { kind: 'pre', salary: 0.8, left: 6 - svc, text: 'pre-arbitration · free agent after ' + (2027 + 6 - svc) };
    if (svc < 6) return { kind: 'arb', salary: Math.max(0.9, worth * [0.3, 0.5, 0.7][svc - 3]), year: svc - 2, left: 6 - svc, text: 'arbitration ' + (svc - 2) + ' of 3' };
    const left = Math.floor(hash(p.id + 'y') * 4.6);
    return { kind: 'fa', salary: worth, left: left, text: left ? 'signed through ' + (2027 + left) : 'free agent after 2027' };
  }

  // ---- The figures (M7 moves them to a logic file, with Node tests) ----
  // Each team's best at each slot as its depth chart stands: the regular's overall there, the top five starters' and the top
  // four relievers' average; each ranked among the 30.
  function slots(L, S) {
    const out = {};
    for (const t of L.teams) {
      const o = S.org[t.id], row = {};
      for (const pos of B3.data.LINEUP_POS) row[pos] = { id: o.reg[pos], v: B3.overall.of(pl(o.reg[pos]), { pos: pos }) };
      const avg = (ids, role) => ids.reduce((s, id) => s + B3.overall.of(pl(id), { role: role }), 0) / ids.length;
      row.SP = { v: Math.round(avg(o.rot.slice(0, 5), 'SP')) };
      const pen = o.pen.slice().sort((a, b) => B3.overall.of(pl(b), { role: 'RP' }) - B3.overall.of(pl(a), { role: 'RP' })).slice(0, 4);
      row.RP = { v: Math.round(avg(pen, 'RP')) };
      out[t.id] = row;
    }
    for (const k of SLOTS) {
      const order = Object.keys(out).sort((a, b) => out[b][k].v - out[a][k].v);
      order.forEach((id, i) => { out[id][k].rank = i + 1; });
    }
    return out;
  }

  // Where each team stands for October: games behind the last wild card (below 0: ahead of it; a division leader by its lead,
  // counted as ahead), and what its runs are worth.
  function races(L, S) {
    const st = B3.season.standings(L, S), out = {};
    for (const lg of st.leagues) {
      for (const d of lg.divisions) {
        const lead = d.teams[0], next = d.teams[1];
        out[lead.id] = { gb: -Math.max(next ? next.GB : 0, 0.5), leader: true };
      }
      for (const r of lg.wild) out[r.id] = { gb: r.GB, leader: false };
    }
    for (const id in out) {
      const t = S.teams[id], e = 1.83;
      let RS = 0, RA = 0;
      for (const g of L.schedule.games) {
        const x = S.results[g.id];
        if (!x || (g.away !== id && g.home !== id)) continue;
        RS += g.home === id ? x[1] : x[0]; RA += g.home === id ? x[0] : x[1];
      }
      out[id].pyth = Math.pow(RS, e) / (Math.pow(RS, e) + Math.pow(RA, e));
      out[id].W = t.W; out[id].L = t.L;
    }
    return out;
  }

  // The direction: Buy, Hold or Sell (the front office's read). Buy: within 3 games of a postseason spot (or in one) and runs
  // worth .490+; Sell: 9+ games out, or 6+ out with runs under .480; Hold between.
  function direction(r) {
    if (r.gb <= 3 && r.pyth >= 0.49) return 'buy';
    if (r.gb >= 9 || (r.gb >= 6 && r.pyth < 0.48)) return 'sell';
    return 'hold';
  }

  // Your needs from outside: a bench player of yours 8+ points better at a spot is Manage Team's fix (listed, linked there);
  // then the three spots ranked lowest once those fixes are made (12th or worse), each the place to look outside.
  function needs(L, S, SL) {
    const me = SL[S.user], o = S.org[S.user], fixes = [], out = [];
    const after = {};
    for (const k of SLOTS) after[k] = me[k].v;
    // Each bench player fixes one spot at most: the biggest gains first.
    const cand = [];
    for (const k of B3.data.LINEUP_POS) {
      if (k === 'DH') continue;
      const r = me[k];
      for (const b of o.active) {
        const p = pl(b);
        if (o.bench.indexOf(b) < 0 || p.pos === 'P' || o.il.indexOf(b) >= 0 || B3.staff.moveCost(p, k) === null) continue;
        const v = B3.overall.of(p, { pos: k });
        if (v >= r.v + 8) cand.push({ k: k, r: r, bench: { id: b, v: v }, gain: v - r.v });
      }
    }
    cand.sort((a, b) => b.gain - a.gain);
    const used = {};
    for (const c of cand) {
      if (used[c.bench.id] || fixes.some((f) => f.k === c.k)) continue;
      used[c.bench.id] = true; fixes.push(c); after[c.k] = c.bench.v;
    }
    for (const k of SLOTS) {
      const rank = 1 + Object.keys(SL).filter((id) => id !== S.user && SL[id][k].v > after[k]).length;
      if (rank >= 12) out.push({ k: k, r: { id: fixes.some((f) => f.k === k) ? fixes.find((f) => f.k === k).bench.id : me[k].id, v: after[k], rank: rank } });
    }
    out.sort((a, b) => b.r.rank - a.r.rank || a.r.v - b.r.v);
    return { fixes: fixes, out: out.slice(0, 3) };
  }

  // Who's out there for a need: in the season, players on teams out of the race (9+ games back) clearly better than yours
  // there; in the winter, the free agents (the sample's stand-in: other teams' players whose invented contract ends).
  function market(L, S, R, need) {
    const k = need.k, mine = need.r.v, out = [];
    for (const t of L.teams) {
      if (t.id === S.user) continue;
      if (!WINTER && !(R[t.id].gb >= 9)) continue;
      const o = S.org[t.id];
      for (const id of o.active.concat(o.reserves)) {
        const p = pl(id);
        if (o.il.indexOf(id) >= 0) continue;
        if (k === 'SP' || k === 'RP') { if (p.pos !== 'P' || (k === 'SP') !== (p.role === 'SP')) continue; }
        else if (p.pos === 'P' || (k !== 'DH' && B3.staff.moveCost(p, k) === null)) continue;
        const c = contract(p);
        if (WINTER && !(c.kind === 'fa' && c.left === 0)) continue;
        const v = ovrOf(p, k);
        if (v < mine + 6) continue;
        out.push({ id: id, team: t.id, v: v, c: c });
      }
    }
    out.sort((a, b) => b.v - a.v);
    return out.slice(0, 3);
  }

  // The year's key dates (M6's offseason calendar holds them; the season's from the schedule, the winter's invented).
  function year(L) {
    const lab = (d) => B3.calendar.label(d, 'md'), last = L.schedule.days - 1;
    const brk = L.schedule.breakDays || [];
    return [
      { day: 101, what: 'Today', when: lab(101), now: true, only: !WINTER },
      { day: brk[0], what: 'The All-Star break and the draft', when: lab(brk[0]) + '–' + B3.calendar.label(brk[brk.length - 1], 'md').replace(/^[A-Za-z]+ /, ''), page: 'draft' },
      { day: B3.calendar.dayOf('2027-07-31'), what: 'The trade deadline', when: 'Jul 31', page: 'trades', key: true },
      { day: last, what: 'The last day of the season', when: lab(last) },
      { what: 'The postseason', when: 'Oct' },
      { what: 'Free agency opens', when: 'Nov 8', page: 'free-agency', key: true },
      { what: 'Today', when: 'Nov 22', now: WINTER, only: WINTER },
      { what: 'Tender arbitration players', when: 'Dec 2', page: '', key: WINTER },
      { what: 'Spring training', when: 'Feb 24' },
      { what: 'Opening Day 2028', when: 'Mar 30' }
    ].filter((x) => x.only === undefined || x.only);
  }

  // ---- The parts of the page ----
  function directionCard(L, S, R) {
    const c = el('section', 'card it-dir');
    const r = R[S.user], d = direction(r), t = S.teams[S.user];
    const left = 162 - t.W - t.L;
    c.append(el('h2', 'card-title', 'Your direction'));
    const scale = el('div', 'it-scale');
    scale.setAttribute('role', 'img');
    scale.setAttribute('aria-label', 'The front office says: ' + d);
    for (const [k, name] of [['sell', 'Sell'], ['hold', 'Hold'], ['buy', 'Buy']]) scale.append(el('span', 'it-stop' + (k === d ? ' on' : ''), name));
    c.append(scale);
    const where = r.leader ? 'You lead your division by ' + half(-r.gb) : r.gb <= 0 ? 'You hold a wild card by ' + half(-r.gb || 0)
      : 'You\'re ' + half(r.gb) + ' game' + (r.gb === 1 ? '' : 's') + ' out of the last wild card';
    const xw = Math.round(r.pyth * (t.W + t.L));
    const say = {
      buy: where + ', with ' + left + ' to play, and your runs are worth ' + xw + '-' + (t.W + t.L - xw) + ': add for this season.',
      hold: where + ', with ' + left + ' to play: add only what helps next year too.',
      sell: where + ', with ' + left + ' to play: trade players who leave after the season for younger ones.'
    }[d];
    c.append(el('p', 'it-say', say));
    const dl = B3.calendar.dayOf('2027-07-31') - S.day;
    c.append(h('p', { class: 'it-dead' }, el('span', 'it-dead-n', String(dl)), h('span', null, el('b', null, 'days to the trade deadline'), el('br'), 'Saturday, July 31. After it, only players who clear waivers can move (M7).')));
    c.append(el('p', 'note', 'The CPU teams make the same read: a team that sells takes offers for its veterans; a team that buys pays for help now.'));
    return c;
  }

  function winterCard(L, S) {
    const c = el('section', 'card it-dir');
    c.append(el('h2', 'card-title', 'On your desk'));
    c.append(h('p', { class: 'it-now' }, el('b', null, 'Free agency, day 15'), el('span', 'muted', ' · Monday, November 22 · the offseason calendar\'s step')));
    const o = S.org[S.user], arb = o.active.concat(o.reserves).filter((id) => contract(pl(id)).kind === 'arb');
    const ul = el('ul', 'list it-todo');
    ul.append(h('li', null, el('b', null, 'Tender or non-tender ' + arb.length + ' arbitration players'), el('span', 'muted', 'By Thursday, December 2.'), link('Your contracts ›', '#/office', 'it-act')));
    ul.append(h('li', null, el('b', null, 'One offer out'), el('span', 'muted', 'He answers in 2 days; 3 other teams are in.'), link('Free agency ›', '#/office/free-agency', 'it-act')));
    ul.append(h('li', null, el('b', null, 'Two teams asked about your players'), el('span', 'muted', 'Their offers wait 3 days.'), link('Trades ›', '#/office/trades', 'it-act')));
    c.append(ul);
    c.append(el('p', 'note', 'A sample of the winter page: the day and these items are made up; the rosters are July\'s.'));
    return c;
  }

  function needsCard(L, S, SL, N) {
    const c = el('section', 'card it-needs');
    c.append(el('h2', 'card-title', 'What you need from outside'));
    const me = SL[S.user];
    const strip = el('div', 'it-strip');
    for (const k of SLOTS) {
      const r = me[k], cls = r.rank <= 8 ? ' top' : r.rank >= 21 ? ' low' : '';
      const tile = h('div', { class: 'it-tile' + cls, title: POS_NAME[k] + ': ' + ord(r.rank) + ' of 30 (' + r.v + ')' },
        el('span', 'it-tile-k', k), el('b', 'it-tile-v', String(r.v)), el('span', 'it-tile-r', ord(r.rank)));
      strip.append(tile);
    }
    c.append(strip, el('p', 'note it-strip-key', 'Your best at each spot as the depth chart stands, and where it ranks among the 30 (the rotation: your five; the bullpen: your best four).'));
    if (N.fixes.length) {
      const fx = el('p', 'it-fix');
      fx.append(el('b', null, 'On your bench already: '));
      N.fixes.forEach((f, i) => { fx.append(i ? '; ' : '', plink(f.bench.id), ' at ' + f.k + ' (' + f.bench.v + ' there, ' + f.r.v + ' now)'); });
      fx.append('. ', link('Manage Team ›', '#/manage/lineup', 'it-act'));
      c.append(fx);
    }
    const ul = el('ul', 'list it-items');
    for (const n of N.out) {
      const li = el('li', 'it-item');
      const who = n.r.id ? [plink(n.r.id), ' (' + n.r.v + ' there)'] : [(n.k === 'SP' ? 'Your five average ' : 'Your best four average ') + n.r.v];
      li.append(el('strong', 'it-item-head', POS_NAME[n.k] + ': ' + ord(n.r.rank) + ' of 30'));
      const p = el('p', 'it-item-body'); p.append.apply(p, who); p.append('.');
      li.append(p, link((WINTER ? 'Sign ' : 'Find ') + POS_ONE[n.k] + ' ›', '#/office/' + (WINTER ? 'free-agency' : 'trades') + '/find/' + n.k.toLowerCase(), 'it-act'));
      ul.append(li);
    }
    if (!N.out.length) ul.append(h('li', { class: 'muted' }, 'Every spot ranks in the top third: nothing pressing.'));
    c.append(ul);
    return c;
  }

  function marketCard(L, S, R, N) {
    const c = el('section', 'card it-market');
    c.append(el('h2', 'card-title', WINTER ? 'Free agents who fit' : 'Who\'s out there'));
    c.append(el('p', 'note', WINTER ? 'Unsigned, better than yours at a need. Each signs with the best offer once his waiting days are up.'
      : 'On teams out of the race (9+ games back), better than yours at a need. Their teams will listen.'));
    const want = N.out.slice(0, 2);
    let any = false;
    for (const n of want) {
      const list = market(L, S, R, n);
      if (!list.length) continue;
      any = true;
      c.append(el('h3', 'it-sub', POS_NAME[n.k] + ' (yours: ' + n.r.v + ')'));
      const ul = el('ul', 'list it-mk');
      for (const x of list) {
        const p = pl(x.id), t = L.byId(x.team), pot = B3.overall.potential(p);
        const ask = x.c.salary;
        ul.append(h('li', null,
          el('b', 'it-mk-v', String(x.v)),
          h('span', { class: 'it-mk-who' }, plink(x.id), el('span', 'it-mk-line', (WINTER ? 'last with ' : '') + t.city + ' · ' + p.age + (pot > x.v + 1 ? ' · potential ' + pot : '') + ' · ' +
            (WINTER ? 'asks about ' + money(ask * 1.1) + ' × ' + (p.age < 30 ? 4 : p.age < 33 ? 2 : 1) : money(x.c.salary) + ', ' + x.c.text))),
          chip(t.colors, 'it-mk-chip')));
      }
      c.append(ul);
    }
    if (!any) c.append(el('p', 'muted', 'Nobody out there beats what you have at your needs.'));
    c.append(link((WINTER ? 'Free agency' : 'The trade desk') + ' ›', '#/office/' + (WINTER ? 'free-agency' : 'trades'), 'more'));
    return c;
  }

  function yearCard(L) {
    const c = el('section', 'card it-year');
    c.append(el('h2', 'card-title', 'The year ahead'));
    const ol = el('ol', 'it-dates');
    let past = true;
    for (const x of year(L)) {
      if (x.now) past = false;
      const li = h('li', { class: (x.now ? 'now' : past ? 'past' : '') + (x.key ? ' key' : '') }, el('span', 'it-when', x.when),
        x.page !== undefined && !x.now ? link(x.what + ' ›', '#/office' + (x.page ? '/' + x.page : ''), 'it-what') : el('span', 'it-what', x.what));
      ol.append(li);
    }
    c.append(ol, link('The offseason calendar ›', '#/offseason', 'more'));
    return c;
  }

  function contractsCard(L, S) {
    const c = el('section', 'card it-con');
    c.append(el('h2', 'card-title', 'Your contracts'));
    const o = S.org[S.user], ids = o.active.concat(o.il, o.reserves);
    const ending = ids.filter((id) => { const k = contract(pl(id)); return k.kind === 'fa' && k.left === 0; });
    const arb = ids.filter((id) => contract(pl(id)).kind === 'arb');
    const row = (id, extra) => {
      const p = pl(id), k = contract(p);
      return h('li', null, el('b', 'it-mk-v', String(B3.overall.of(p))), h('span', { class: 'it-mk-who' }, plink(id), el('span', 'it-mk-line', (p.pos === 'P' ? p.role : p.pos) + ' · ' + p.age + ' · ' + money(k.salary) + (extra ? ' · ' + extra : ''))));
    };
    c.append(el('h3', 'it-sub', (WINTER ? 'Your free agents: re-sign before others do (' : 'Free agents after the season (') + ending.length + ')'));
    const u1 = el('ul', 'list it-mk');
    ending.sort((a, b) => B3.overall.of(pl(b)) - B3.overall.of(pl(a))).slice(0, 4).forEach((id) => u1.append(row(id, WINTER ? 'on the market' : 'extend until then')));
    c.append(u1);
    c.append(el('h3', 'it-sub', 'Arbitration (' + arb.length + ') · tender by Dec 2'));
    const u2 = el('ul', 'list it-mk');
    arb.sort((a, b) => B3.overall.of(pl(b)) - B3.overall.of(pl(a))).slice(0, 3).forEach((id) => u2.append(row(id, contract(pl(id)).text)));
    c.append(u2);
    const pay = ids.reduce((s, id) => s + contract(pl(id)).salary, 0);
    c.append(h('p', { class: 'note it-pay' }, 'Payroll ' + money(pay) + ' (the 40). Budgets and payroll live in ', link('Finances ›', '#/finances'), '.'));
    c.append(el('p', 'note', 'Every contract here is invented for the sample: M7 builds them.'));
    return c;
  }

  // The page bar (every Front Office page) and the calendar's link beside it.
  function bar(cur) {
    const wrap = el('div', 'it-top');
    const nav = el('nav', 'lib-bar it-bar');
    nav.setAttribute('aria-label', 'Front Office');
    for (const p of PAGES) {
      const a = link(p.name, '#/office' + (p.k ? '/' + p.k : ''), 'lib-bar-a' + (p.k === 'development' ? ' later' : ''));
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const cal = link('', '#/offseason', 'it-cal');
    cal.append(el('span', 'it-cal-k', 'Calendar'), el('span', 'it-cal-v', WINTER ? 'Free agency, day 15' : 'Deadline in 27 days'));
    cal.title = 'The offseason calendar (M6)';
    wrap.append(nav, cal);
    return wrap;
  }

  // ---- The overview ----
  function mainPage(view, Fr) {
    const L = Fr.league, S = Fr.season;
    index(L, S);
    const C = B3.home.content(L, S);
    const body = B3.itSample.paperPage(view, 'Front Office', WINTER ? 'The ' + C.team.full + ' in the offseason: free agents, trades and your contracts.'
      : 'The ' + C.team.full + ': which way to go, what you need, and who could fill it.');
    body.classList.add('it');
    body.append(bar(''));
    const SL = slots(L, S), R = races(L, S), N = needs(L, S, SL);
    const grid = el('div', 'it-grid');
    const main = el('div', 'it-main'), side = el('div', 'it-side');
    main.append(WINTER ? winterCard(L, S) : directionCard(L, S, R), needsCard(L, S, SL, N), marketCard(L, S, R, N));
    side.append(yearCard(L), contractsCard(L, S));
    grid.append(main, side);
    body.append(grid);
  }

  // Any other address: its entry in the page map, so the sample can be clicked through.
  function mapPage(view, route) {
    const k = route.parts[0];
    const p = PAGES.find((x) => x.k === k) || (k === 'offseason' ? { name: 'The offseason calendar', line: 'The winter day by day (M6): each step opens its Front Office page. From the final out to Opening Day it takes Home\'s place.' } : { name: k, line: '' });
    const body = B3.itSample.paperPage(view, p.name, p.line, true);
    body.classList.add('it');
    body.append(bar(k));
    const c = el('section', 'card');
    c.append(el('h2', 'card-title', 'A sample'), el('p', null, 'This page is planned (docs/look/improve/notes.md, "The page map"). Address: ' + route.path));
    body.append(c);
  }

  B3.itSample = { PAGES: PAGES, mainPage: mainPage, mapPage: mapPage, contract: contract, slots: slots, races: races };
})(typeof globalThis !== 'undefined' ? globalThis : this);
