// Finances: a sample for M3's planning session (e) (Session 56). It runs inside the real shell (the top bar, the tabs, Settings,
// each Home style's header band) on the Library sample's real season (../library/data.js: seed 1, the New York Bodegas on
// Sunday, July 4, 2027) and draws the area's three pages and the contract block. Nothing in the game's code changes. Every
// wording, number and layout here is Claude's default, for the owner to keep or change.
//
// Invented here, since the game has none of it yet (M7.1 builds it): **contracts** (the Front Office sample's stand-ins,
// B3.itSample.contract in ../improve/improve.js, so both samples show the same salaries), **budgets** (from each team's market,
// the rule below) and **one released player** still being paid.
(function (root) {
  'use strict';
  const B3 = root.B3;
  const { el, link, h, button } = B3.dom;

  const PAGES = [
    { k: '', name: 'Overview' },
    { k: 'contracts', name: 'Contracts' },
    { k: 'league', name: 'League' }
  ];
  const YEAR = 2027, YEARS = [2027, 2028, 2029, 2030, 2031];
  const MIN = 0.8; // the minimum salary ($M; MLB's is $0.76M in 2025)

  // ---- Small helpers ----
  const ord = (n) => B3.home.ord(n);
  const money = (m) => (m < 0 ? '−' : '') + '$' + (Math.abs(m) >= 100 ? Math.round(Math.abs(m)) : Math.abs(m).toFixed(1)) + 'M';
  const yy = (y) => '’' + String(y).slice(2);
  let BY = null;
  function index(L) {
    if (BY) return;
    BY = {};
    for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p;
  }
  const pl = (id) => BY[id];
  function hashOf(t) { let x = 2166136261; for (let i = 0; i < t.length; i++) x = Math.imul(x ^ t.charCodeAt(i), 16777619); return (x >>> 0) / 4294967296; }
  const plink = (id, cls) => link(pl(id).name, '#/library/players/' + id, cls || 'fi-p');
  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }

  // ---- The budget (Claude's default, M7.1 calibrates): from the home market, the same every year ----
  // 150 + 30 × ln(metro ÷ 3) $M, kept between $85M and $215M, to the nearest $5M. The biggest market (New York, 19.5M people)
  // gets $205M, the smallest (Sioux Falls, 0.3M) $85M: about MLB's spread of payrolls (2025: about $70M to $320M, the top
  // teams past any budget we'd allow). Revenue budgets that move with winning come after the release (DESIGN.md section 11).
  function budget(t) {
    const b = 150 + 30 * Math.log(t.metro / 3);
    return Math.max(85, Math.min(215, Math.round(b / 5) * 5));
  }

  // ---- A contract's years (the stand-in's, year by year) ----
  // Each year: { y, amt, kind }: 'signed' (guaranteed), 'arb' (an arbitration year: an estimate until it is settled), 'pre'
  // (pre-arbitration, near the minimum). The list ends the year before he becomes a free agent.
  function years(p) {
    const c = B3.itSample.contract(p), out = [];
    const war = B3.overall.detail(p).war, worth = Math.max(1, 1 + 5 * war);
    if (c.kind === 'fa') {
      for (let i = 0; i <= c.left; i++) out.push({ y: YEAR + i, amt: c.salary, kind: 'signed' });
    } else {
      // service years so far: pre has 6 − left (0–2), arb 3–5
      const svc = 6 - c.left;
      for (let s = svc, i = 0; s < 6; s++, i++) {
        const y = YEAR + i;
        if (s < 3) out.push({ y: y, amt: MIN, kind: i === 0 ? 'signed' : 'pre' });
        else out.push({ y: y, amt: i === 0 ? c.salary : Math.max(0.9, worth * [0.3, 0.5, 0.7][s - 3]), kind: i === 0 ? 'signed' : 'arb' });
      }
    }
    return { c: c, list: out, fa: YEAR + out.length, worth: worth, war: war };
  }

  // The words for a contract's state (the one look's tag).
  function tag(c, fa) {
    if (c.kind === 'pre') return { k: 'pre', short: 'Pre-arb', long: 'Pre-arbitration (near the minimum) · free agent after ' + (fa - 1) };
    if (c.kind === 'arb') return { k: 'arb', short: 'Arb ' + c.year + '/3', long: 'Arbitration, year ' + c.year + ' of 3 · free agent after ' + (fa - 1) };
    if (c.left === 0) return { k: 'last', short: 'Final year', long: 'Final year · a free agent this winter' };
    return { k: 'signed', short: 'Signed', long: 'Signed through ' + (YEAR + c.left) + ' · ' + (c.left + 1) + ' years left' };
  }

  // ---- The released player still being paid (invented for the sample) ----
  let RELEASED = null;
  function released() {
    if (RELEASED) return RELEASED;
    const n = B3.names.pick(B3.rng.create('finances-sample'), {});
    RELEASED = { name: n.first + ' ' + n.last, pos: 'RP', age: 34, when: 'May 12', list: [{ y: 2027, amt: 6.5, kind: 'signed' }, { y: 2028, amt: 6.5, kind: 'signed' }] };
    return RELEASED;
  }

  // ---- The books: every team's payroll by group and by year ----
  // Payroll is the whole organization (the 26, the injured list, the reserves; M6's Prospects on minor-league pay add a
  // little) plus released players still being paid (DESIGN.md section 5).
  function book(L, S, id) {
    const o = S.org[id], groups = { active: [], il: [], reserves: [] };
    for (const x of o.active) groups[o.il.indexOf(x) >= 0 ? 'il' : 'active'].push(x);
    for (const x of o.il) if (o.active.indexOf(x) < 0 && groups.il.indexOf(x) < 0) groups.il.push(x);
    for (const x of o.reserves) if (groups.il.indexOf(x) < 0) groups.reserves.push(x);
    const rows = [];
    for (const g in groups) for (const pid of groups[g]) rows.push(Object.assign({ id: pid, g: g }, years(pl(pid))));
    const rel = id === S.user ? [released()] : [];
    const by = {}, sum = { active: 0, il: 0, reserves: 0, released: 0 };
    for (const y of YEARS) by[y] = { signed: 0, arb: 0, pre: 0 };
    for (const r of rows) {
      sum[r.g] += r.list[0].amt;
      for (const x of r.list) if (by[x.y]) by[x.y][x.kind] += x.amt;
    }
    for (const r of rel) { sum.released += r.list[0].amt; for (const x of r.list) if (by[x.y]) by[x.y].signed += x.amt; }
    let total = sum.active + sum.il + sum.reserves + sum.released;
    const bud = budget(L.byId(id));
    // The stand-in contracts know nothing of budgets, so for the other 29 teams the sample scales every salary to land the
    // payroll at 78–100% of the budget (as M7's CPU teams would spend). Yours stays as the Front Office sample shows it.
    if (id !== S.user) {
      const f = bud * (0.78 + 0.22 * hashOf(id)) / total;
      for (const r of rows) for (const x of r.list) x.amt *= f;
      for (const k in sum) sum[k] *= f;
      for (const y in by) for (const k in by[y]) by[y][k] *= f;
      total *= f;
    }
    return { rows: rows, rel: rel, sum: sum, total: total, by: by, budget: bud };
  }
  let BOOKS = null;
  function books(L, S) {
    if (BOOKS) return BOOKS;
    BOOKS = {};
    for (const t of L.teams) BOOKS[t.id] = book(L, S, t.id);
    const order = (f) => Object.keys(BOOKS).sort((a, b) => f(BOOKS[b]) - f(BOOKS[a]));
    order((b) => b.total).forEach((id, i) => { BOOKS[id].payRank = i + 1; });
    order((b) => b.budget).forEach((id, i) => { BOOKS[id].budRank = i + 1; });
    return BOOKS;
  }

  // ---- A contract's one look (DESIGN.md section 9: "contract status drawn by one shared function") ----
  // The tag, then a strip of boxes, one a season from this one to free agency: solid for guaranteed money, striped for an
  // arbitration estimate, outlined for pre-arbitration; the end cap says FA. 'row' is the compact form for tables and lists;
  // 'full' labels each box with its year and amount (the contract block).
  function look(list, t, form) {
    const w = el('span', 'cl cl-' + form);
    w.append(el('span', 'cl-tag cl-' + t.k, t.short));
    const strip = el('span', 'cl-strip');
    strip.setAttribute('aria-label', t.long);
    for (const x of list) {
      const b = el('span', 'cl-y cl-' + x.kind);
      if (form === 'full') b.append(el('span', 'cl-yy', String(x.y)), el('b', 'cl-amt', (x.kind === 'arb' ? '~' : '') + money(x.amt)));
      strip.append(b);
    }
    if (t.k !== 'rel') strip.append(el('span', 'cl-fa', 'FA'));
    w.append(strip);
    return w;
  }
  function rowLook(r) { return look(r.list, tag(r.c, r.fa), 'row'); }

  // ---- The page bar ----
  function bar(cur) {
    const nav = el('nav', 'lib-bar fi-bar');
    nav.setAttribute('aria-label', 'Finances');
    for (const p of PAGES) {
      const a = link(p.name, '#/finances' + (p.k ? '/' + p.k : ''), 'lib-bar-a');
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    return nav;
  }

  // ---- The overview: this season's money ----
  function moneyCard(L, S, B) {
    const me = B[S.user], t = L.byId(S.user), room = me.budget - me.total;
    const c = el('section', 'card fi-money');
    c.append(el('h2', 'card-title', 'This season\'s money'));
    const big = el('div', 'fi-big');
    big.append(h('div', { class: 'fi-fig' }, el('span', 'fi-fig-k', 'Payroll'), el('b', 'fi-fig-v', money(me.total))),
      h('div', { class: 'fi-fig' }, el('span', 'fi-fig-k', 'Budget'), el('b', 'fi-fig-v', money(me.budget))),
      h('div', { class: 'fi-fig room' + (room < 0 ? ' over' : '') }, el('span', 'fi-fig-k', room < 0 ? 'Over by' : 'Room'), el('b', 'fi-fig-v', money(Math.abs(room)))));
    c.append(big);
    // The bar: the groups end to end against the budget.
    const meter = el('div', 'fi-meter');
    meter.setAttribute('role', 'img');
    meter.setAttribute('aria-label', 'Payroll ' + money(me.total) + ' of a ' + money(me.budget) + ' budget');
    const scale = Math.max(me.budget, me.total) * 1.04;
    const parts = [['active', 'The 26'], ['il', 'Injured list'], ['reserves', 'Reserves'], ['released', 'Released, still paid']];
    for (const [k] of parts) {
      if (!me.sum[k]) continue;
      const s = el('span', 'fi-seg fi-' + k);
      s.style.width = (100 * me.sum[k] / scale) + '%';
      meter.append(s);
    }
    const line = el('span', 'fi-budline');
    line.style.left = (100 * me.budget / scale) + '%';
    meter.append(line);
    c.append(meter);
    const key = el('ul', 'fi-key');
    for (const [k, name] of parts) {
      if (!me.sum[k]) continue;
      key.append(h('li', null, el('span', 'fi-dot fi-' + k), el('span', null, name + ' '), el('b', null, money(me.sum[k]))));
    }
    key.append(h('li', null, el('span', 'fi-dot fi-bud'), el('span', null, 'Budget')));
    c.append(key);
    c.append(el('p', 'fi-say', 'Your payroll is the ' + ord(me.payRank) + ' highest of the 30; your budget the ' + ord(me.budRank) +
      ', from the ' + t.city + ' market (' + t.metro + ' million people). ' + (room >= 0 ? 'You have ' + money(room) + ' to add this season.' : 'You can\'t add salary until you are under it.')));
    c.append(el('p', 'note', 'The rule for a big market (owner\'s choice): you may spend past the budget, but a luxury tax on the payroll past it comes off next season\'s budget. Small markets can\'t go past theirs at all; middle markets only a little. The CPU teams follow the same rules.'));
    return c;
  }

  // ---- The years ahead: what you've committed, against the budget ----
  function yearsCard(L, S, B) {
    const me = B[S.user];
    const c = el('section', 'card fi-years');
    c.append(el('h2', 'card-title', 'The years ahead'));
    const top = Math.max(me.budget, ...YEARS.map((y) => me.by[y].signed + me.by[y].arb + me.by[y].pre)) * 1.08;
    const chart = el('div', 'fi-chart');
    chart.setAttribute('role', 'img');
    chart.setAttribute('aria-label', YEARS.map((y) => y + ': ' + money(me.by[y].signed + me.by[y].arb + me.by[y].pre)).join('; '));
    const line = el('span', 'fi-chart-bud');
    line.style.bottom = (100 * me.budget / top) + '%';
    line.append(el('span', 'fi-chart-bud-t', 'Budget ' + money(me.budget)));
    chart.append(line);
    for (const y of YEARS) {
      const v = me.by[y], tot = v.signed + v.arb + v.pre;
      const col = el('div', 'fi-col');
      const stack = el('div', 'fi-stack');
      stack.style.height = (100 * tot / top) + '%';
      for (const k of ['pre', 'arb', 'signed']) {
        if (!v[k]) continue;
        const s = el('span', 'fi-st cl-' + k);
        s.style.flexGrow = v[k];
        stack.append(s);
      }
      col.append(el('b', 'fi-col-v', money(tot)), stack, el('span', 'fi-col-y', y === YEAR ? 'Now' : String(y)));
      chart.append(col);
    }
    c.append(chart);
    const key = el('ul', 'fi-key');
    key.append(h('li', null, el('span', 'fi-dot cl-signed'), 'Guaranteed'), h('li', null, el('span', 'fi-dot cl-arb'), 'Arbitration (estimated)'),
      h('li', null, el('span', 'fi-dot cl-pre'), 'Pre-arbitration'));
    c.append(key);
    const nx = me.by[YEAR + 1], nt = nx.signed + nx.arb + nx.pre;
    const leaving = me.rows.filter((r) => r.fa === YEAR + 1);
    c.append(el('p', 'fi-say', 'For ' + (YEAR + 1) + ' you\'ve committed ' + money(nt) + ' (' + money(nx.signed) + ' of it guaranteed), leaving ' + money(me.budget - nt) +
      ' before you replace ' + leaving.length + ' player' + (leaving.length === 1 ? '' : 's') + ' who become free agents this winter.'));
    c.append(link('Who leaves, and who to keep: the Front Office ›', '#/office', 'more'));
    return c;
  }

  // ---- Where the money goes: the biggest contracts and the value for it ----
  function biggestCard(L, S, B) {
    const me = B[S.user];
    const c = el('section', 'card fi-big5');
    c.append(el('h2', 'card-title', 'Your biggest contracts'));
    const rows = me.rows.slice().sort((a, b) => b.list[0].amt - a.list[0].amt).slice(0, 6);
    const ul = el('ul', 'list fi-rows');
    for (const r of rows) {
      const p = pl(r.id), left = r.list.reduce((s, x) => s + (x.kind === 'signed' ? x.amt : 0), 0);
      ul.append(h('li', null, el('b', 'fi-row-v', money(r.list[0].amt)),
        h('span', { class: 'fi-row-who' }, plink(r.id), el('span', 'fi-row-line', (p.pos === 'P' ? p.role : p.pos) + ' · ' + p.age + ' · ' + money(left) + ' guaranteed in all')),
        rowLook(r)));
    }
    c.append(ul);
    // The value: wins above replacement bought per $M, the 26's best and worst (season pace).
    const act = me.rows.filter((r) => r.g === 'active' && r.list[0].amt >= 2);
    const per = (r) => r.war / r.list[0].amt;
    act.sort((a, b) => per(b) - per(a));
    const best = act[0], worst = act[act.length - 1];
    if (best && worst) {
      const p = el('p', 'fi-say fi-val');
      p.append('Best value: ', plink(best.id), ' (' + best.war.toFixed(1) + ' WAR for ' + money(best.list[0].amt) + '). Least: ', plink(worst.id),
        ' (' + worst.war.toFixed(1) + ' for ' + money(worst.list[0].amt) + ').');
      c.append(p);
    }
    c.append(link('Every contract ›', '#/finances/contracts', 'more'));
    return c;
  }

  // ---- The league: every team's payroll against its budget ----
  function leagueCard(L, S, B) {
    const c = el('section', 'card fi-league');
    c.append(el('h2', 'card-title', 'The league\'s payrolls'));
    const ids = Object.keys(B).sort((a, b) => B[b].total - B[a].total);
    const top = Math.max(...ids.map((id) => Math.max(B[id].total, B[id].budget)));
    const ol = el('ol', 'fi-lg');
    for (const id of ids) {
      const b = B[id], t = L.byId(id), st = S.teams[id];
      const li = h('li', { class: id === S.user ? 'me' : '' });
      const lab = link(t.abbr || id, '#/library/teams/' + id, 'fi-lg-t');
      lab.prepend(chip(t.colors, 'fi-lg-chip'));
      const track = el('span', 'fi-lg-track');
      const fill = el('span', 'fi-lg-fill' + (b.total > b.budget ? ' over' : ''));
      fill.style.width = (100 * b.total / top) + '%';
      const tick = el('span', 'fi-lg-tick');
      tick.style.left = (100 * b.budget / top) + '%';
      track.append(fill, tick);
      li.append(lab, track, el('span', 'fi-lg-v', money(b.total)), el('span', 'fi-lg-w', st.W + '-' + st.L));
      li.title = t.full + ': payroll ' + money(b.total) + ', budget ' + money(b.budget) + ', ' + st.W + '-' + st.L;
      ol.append(li);
    }
    c.append(ol);
    c.append(el('p', 'note', 'The bar is the payroll, the tick the budget; each team\'s record at the right.'));
    c.append(link('The league\'s money ›', '#/finances/league', 'more'));
    return c;
  }

  // ---- Pages ----
  function overview(view, Fr) {
    const L = Fr.league, S = Fr.season;
    index(L);
    const C = B3.home.content(L, S), B = books(L, S);
    const body = B3.fiSample.paperPage(view, 'Finances', 'The ' + C.team.full + '\'s money: the budget, the payroll and what you owe in the years ahead.');
    body.classList.add('fi');
    body.append(bar(''));
    const grid = el('div', 'fi-grid'), main = el('div', 'fi-main'), side = el('div', 'fi-side');
    main.append(moneyCard(L, S, B), yearsCard(L, S, B), biggestCard(L, S, B));
    side.append(leagueCard(L, S, B));
    grid.append(main, side);
    body.append(grid);
  }

  // Contracts: every contract in your organization, a table (the Library's table component) by group.
  function contracts(view, Fr) {
    const L = Fr.league, S = Fr.season;
    index(L);
    const B = books(L, S), me = B[S.user];
    const body = B3.fiSample.paperPage(view, 'Contracts', 'Every contract in your organization and each year\'s salary until he can leave. Estimates marked ~.', true);
    body.classList.add('fi');
    body.append(bar('contracts'));
    const groups = [['active', 'The 26'], ['il', 'Injured list'], ['reserves', 'Reserves (the rest of the 40)']];
    const sw = el('div', 'fi-filters');
    for (const [k, name] of [['all', 'All'], ['active', 'The 26'], ['il', 'Injured'], ['reserves', 'Reserves'], ['released', 'Released']])
      sw.append(el('span', 'fi-filter' + (k === 'all' ? ' on' : ''), name));
    body.append(sw);
    const card = el('section', 'card fi-tablecard');
    const sc = el('div', 'scroller');
    const tb = el('table', 'table fi-table');
    const head = el('tr');
    head.append(h('th', { class: 'l pin' }, 'Player'), h('th', { class: 'wide' }, 'Pos'), h('th', { class: 'wide' }, 'Age'), h('th', null, 'Ovr'),
      h('th', { class: 'l' }, 'Contract'));
    for (const y of YEARS) head.append(h('th', { class: y === YEAR ? 'sorted' : '' }, String(y)));
    head.append(h('th', null, 'FA'));
    const thead = el('thead'); thead.append(head);
    const tbody = el('tbody');
    for (const [g, name] of groups) {
      const rows = me.rows.filter((r) => r.g === g).sort((a, b) => b.list[0].amt - a.list[0].amt);
      if (!rows.length) continue;
      const sub = h('tr', { class: 'fi-sub' }, h('th', { class: 'l pin', colspan: '1' }, name + ' · ' + money(me.sum[g])));
      sub.append(h('td', { colspan: String(5 + YEARS.length) }));
      tbody.append(sub);
      for (const r of rows) {
        const p = pl(r.id), tr = el('tr');
        const nm = h('th', { class: 'l pin' }); nm.append(plink(r.id));
        tr.append(nm, h('td', { class: 'wide' }, p.pos === 'P' ? p.role : p.pos), h('td', { class: 'wide' }, String(p.age)), h('td', null, String(B3.overall.of(p))));
        const lk = h('td', { class: 'l' }); lk.append(rowLook(r)); tr.append(lk);
        for (const y of YEARS) {
          const x = r.list.find((q) => q.y === y);
          tr.append(h('td', { class: (x ? 'fi-' + x.kind : 'fi-none') + (y === YEAR ? ' sorted' : '') }, x ? (x.kind === 'arb' ? '~' : '') + money(x.amt) : '·'));
        }
        tr.append(h('td', null, String(r.fa - 1 + 1) === String(YEAR) ? 'now' : String(r.fa)));
        tbody.append(tr);
      }
    }
    // Released players still being paid.
    const sub = h('tr', { class: 'fi-sub' }, h('th', { class: 'l pin' }, 'Released, still paid · ' + money(me.sum.released)));
    sub.append(h('td', { colspan: String(5 + YEARS.length) }));
    tbody.append(sub);
    for (const r of me.rel) {
      const tr = el('tr');
      tr.append(h('th', { class: 'l pin' }, r.name), h('td', { class: 'wide' }, r.pos), h('td', { class: 'wide' }, String(r.age)), h('td', null, '–'));
      const lk = h('td', { class: 'l' }); lk.append(look(r.list, { k: 'rel', short: 'Released ' + r.when, long: 'Released on ' + r.when + '; paid through 2028' }, 'row')); tr.append(lk);
      for (const y of YEARS) { const x = r.list.find((q) => q.y === y); tr.append(h('td', { class: x ? 'fi-signed' : 'fi-none' }, x ? money(x.amt) : '·')); }
      tr.append(h('td', null, '–'));
      tbody.append(tr);
    }
    const foot = el('tr', 'fi-total');
    foot.append(h('th', { class: 'l pin' }, 'Payroll'), h('td', { class: 'wide' }), h('td', { class: 'wide' }), h('td'), h('td', { class: 'l' }, 'Budget ' + money(me.budget)));
    for (const y of YEARS) { const v = me.by[y]; foot.append(h('td', { class: y === YEAR ? 'sorted' : '' }, money(v.signed + v.arb + v.pre))); }
    foot.append(h('td'));
    const tfoot = el('tfoot'); tfoot.append(foot);
    tb.append(thead, tbody, tfoot);
    sc.append(tb);
    card.append(sc);
    card.append(el('p', 'note', 'Each name opens his player page, where his contract block has Extend and Release. Every column sorts (the Library\'s table). Contracts are invented for the sample: M7 builds them.'));
    body.append(card);
  }

  // League: every team's market, budget, payroll, room and record, one table.
  function league(view, Fr) {
    const L = Fr.league, S = Fr.season;
    index(L);
    const B = books(L, S);
    const body = B3.fiSample.paperPage(view, 'The league\'s money', 'Every team\'s budget and payroll. Budgets come from the home market and stay the same each year.', true);
    body.classList.add('fi');
    body.append(bar('league'));
    const card = el('section', 'card fi-tablecard');
    const sc = el('div', 'scroller'), tb = el('table', 'table fi-table');
    const head = el('tr');
    for (const [t, cls] of [['Team', 'l pin'], ['Market', 'wide'], ['Budget', ''], ['Payroll', 'sorted'], ['Room', ''], ['W-L', ''], ['$ a win', 'wide']]) head.append(h('th', { class: cls }, t));
    const thead = el('thead'); thead.append(head);
    const tbody = el('tbody');
    for (const id of Object.keys(B).sort((a, b) => B[b].total - B[a].total)) {
      const b = B[id], t = L.byId(id), st = S.teams[id], tr = h('tr', { class: id === S.user ? 'me' : '' });
      const nm = h('th', { class: 'l pin' }); const a = link(t.full, '#/library/teams/' + id, 'fi-p'); a.prepend(chip(t.colors, 'fi-lg-chip')); nm.append(a);
      const room = b.budget - b.total;
      tr.append(nm, h('td', { class: 'wide' }, t.metro + 'M'), h('td', null, money(b.budget)), h('td', { class: 'sorted' }, money(b.total)),
        h('td', { class: room < 0 ? 'bad' : '' }, money(room)), h('td', null, st.W + '-' + st.L), h('td', { class: 'wide' }, st.W ? money(b.total / st.W) : '–'));
      tbody.append(tr);
    }
    tb.append(thead, tbody);
    sc.append(tb);
    card.append(sc, el('p', 'note', 'Market: the home city\'s metro population (the two New York, Chicago and Los Angeles teams share theirs). $ a win: payroll over wins so far.'));
    body.append(card);
  }

  // The contract block (the Library's player page shows it; reached from here, Manage Team and the Front Office).
  function block(view, Fr, id) {
    const L = Fr.league, S = Fr.season;
    index(L);
    const B = books(L, S), me = B[S.user];
    const r = me.rows.find((x) => x.id === id) || me.rows.slice().sort((a, b) => b.list.length - a.list.length || b.list[0].amt - a.list[0].amt).find((x) => x.c.kind === 'arb') || me.rows[0];
    const p = pl(r.id), t = tag(r.c, r.fa);
    const body = B3.fiSample.paperPage(view, p.name, 'The contract block, as on his player page (the Library\'s). A sample.', true);
    body.classList.add('fi');
    body.append(bar('block'));
    const c = el('section', 'card fi-block');
    c.append(el('h2', 'card-title', 'Contract'));
    c.append(h('p', { class: 'fi-block-head' }, el('b', 'fi-block-sal', money(r.list[0].amt)), el('span', null, ' this season · ' + t.long)));
    c.append(look(r.list, t, 'full'));
    const svc = r.c.kind === 'fa' ? '6+ years' : (6 - r.c.left) + ' years';
    const dl = el('dl', 'fi-dl');
    const row = (k, v) => dl.append(el('dt', null, k), el('dd', null, v));
    row('Big-league service', svc + ' (6 to free agency)');
    row('Guaranteed still owed', money(r.list.filter((x) => x.kind === 'signed').reduce((s, x) => s + x.amt, 0)));
    if (r.c.kind === 'arb' || r.c.kind === 'pre') row('Next winter', r.c.kind === 'arb' ? 'Tender him (an automatic raise, about ' + money(r.list[1] ? r.list[1].amt : 0) + ') or let him go' : 'Renewed near the minimum');
    row('Worth this season', r.war.toFixed(1) + ' WAR at his pace; about ' + money(r.worth) + ' on the open market');
    c.append(dl);
    const acts = el('div', 'fi-acts');
    const ext = button('Extend…', 'extend', null, 'btn primary');
    const rel = button('Release…', 'release', null, 'btn');
    ext.disabled = true; rel.disabled = true;
    acts.append(ext, rel);
    c.append(acts);
    c.append(el('p', 'note', 'Extend opens a popup: years and salary, his answer (M7.2). Release says what it costs first: you keep paying him to the end of his contract, and it counts in your payroll. Both are the Front Office\'s actions (M7), drawn here because the contract is one block, in one place.'));
    c.append(h('p', { class: 'note' }, 'Your payroll and every contract: ', link('Finances ›', '#/finances')));
    body.append(c);
    body.append(el('p', 'note fi-block-note', 'Other contracts on this sample: change the address to #/finances/block/<player id>.'));
  }

  B3.fiSample = { overview: overview, contracts: contracts, league: league, block: block, budget: budget, books: books, look: look, years: years };
})(typeof globalThis !== 'undefined' ? globalThis : this);
