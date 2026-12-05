// The Library (M3 step 3.2, Session 57; DESIGN.md section 9, the page map in docs/look/library/notes.md): its address
// (#/library and every #/library/<subject>/...), the main page as sampled in planning session (a) (the almanac index: search,
// the Archive's subjects with their key figures and, on desktops, a live peek of each, then the Reference shelf), and what
// every subject page shares: the paper page with the crumb "Library ›" and the subject bar. The subject pages are
// js/ui/library-*.js, each registered with B3.lib.register. Every wording and layout is Claude's default.
//
//   B3.lib.register(subject, render)   render(view, route, F) draws the subject's pages (route.parts[0] is the subject)
//   B3.lib.page(view, route, title, sub, opts)  a subject page: the paper page (B3.paper.page; opts passes on, e.g. team),
//                                      the subject bar, and the body it returns
//   B3.lib.views(items, current, label)  a switch of views as links: items [[key, label, href]]; the current one marked
//   B3.lib.playerLink(L, S, id, text)  a player's name linked to his page
//   B3.lib.SUBJECTS, B3.lib.REF         the Archive's subjects and the Reference's shelves
//   B3.lib.go(href)                    goes to a Library address, replacing the current entry (a sort or a filter: Back then
//                                      leaves the page rather than stepping through every sort)
//   B3.lib.newsHref(n), newsText(n)    a Home news item's Library page, and its words linked there
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h } = B3.dom;
  const chip = (c, cls) => B3.table.chip(c, cls);

  const SUBJECTS = [
    { k: 'standings', name: 'Standings', line: 'Divisions, the wild card and the whole league; the bracket from M5.' },
    { k: 'scores', name: 'Scores', line: 'Each day\'s games, every final linked to its box score.' },
    { k: 'leaders', name: 'Leaders', line: 'The top five in each category, for each league and all 30 teams.' },
    { k: 'players', name: 'Players', line: 'Every player in sortable tables: batting, pitching, fielding, ratings, diagnostics.' },
    { k: 'teams', name: 'Teams', line: 'All 30 teams: each one\'s page, roster, schedule and park, and the team tables.' },
    { k: 'moves', name: 'Transactions', line: 'Injured-list moves, call-ups, signings and releases, league-wide.' }
  ];
  const REF = [
    { k: 'ratings', name: 'Ratings', line: 'Every rating on the 20–99 scale: what it does and what 60 means.' },
    { k: 'stats', name: 'Stats', line: 'Every stat in the tables: what it measures, how it\'s figured, what\'s good.' },
    { k: 'rules', name: 'Rules', line: 'The season, tiebreakers, the postseason, rosters and injuries.' }
  ];
  const TERMS = [['wOBA', 'stats/woba'], ['wRC+', 'stats/wrc-plus'], ['FIP', 'stats/fip'], ['WAR', 'stats/war'], ['Barrel %', 'stats/barrel'],
    ['Chase %', 'stats/chase'], ['Squared-up %', 'stats/squared-up'], ['Timing', 'ratings/timing'], ['Recognition', 'ratings/recognition'],
    ['Command', 'ratings/command'], ['Arsenal', 'ratings/arsenal'], ['Game 163', 'rules/tiebreakers']];
  const renders = {};

  // ---- Small helpers ----
  const fmt3 = (x) => x.toFixed(3).replace(/^0/, '');
  const num = (n) => n.toLocaleString('en-US');
  function short(name) { const i = name.indexOf(' '); return i > 0 ? name[0] + '. ' + name.slice(i + 1) : name; }
  function last(name) { const i = name.lastIndexOf(' '); return i > 0 ? name.slice(i + 1) : name; }
  function playerLink(L, S, id, text) {
    const w = B3.library.who(L, S, id);
    return link(text || (w ? w.p.name : id), '#/library/players/' + id, 'plink');
  }
  function go(href) { if (B3.shell.keepScroll) B3.shell.keepScroll(); B3.router.go(href, { replace: true }); }

  function views(items, current, label) {
    const nav = el('nav', 'lib-switch');
    nav.setAttribute('aria-label', label || 'Views');
    for (const [k, text, href] of items) {
      const a = link(text, href);
      a.dataset.view = k;
      if (k === current) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    return nav;
  }

  function bar(current) {
    const nav = el('nav', 'lib-bar');
    nav.setAttribute('aria-label', 'Library subjects');
    const has = !!B3.franchise.get();
    for (const s of (has ? SUBJECTS : []).concat([{ k: 'reference', name: 'Reference' }])) {
      const a = link(s.name, s.k !== current && lastView[s.k] || '#/library/' + s.k, 'lib-bar-a');
      a.dataset.subject = s.k;
      if (s.k === current) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    return nav;
  }

  // Each subject's last view (Session 57, Claude's default): the subject bar goes back to it, so a Players table set to pitching
  // advanced is still there after a look at Standings; the current subject's own name goes to its first view. A player's or a
  // team's page is not a view. Kept while the page is open.
  const lastView = {};
  function remember(route) {
    const k = route.parts[0], p1 = route.parts[1] || '';
    if (/^p\d+$/.test(p1) || (k === 'teams' && /^[A-Z]{2,3}$/.test(p1))) return;
    lastView[k] = '#/library/' + route.parts.join('/');
  }
  function page(view, route, title, sub, opts) {
    remember(route);
    const body = B3.paper.page(view, title, sub, Object.assign({ crumb: ['Library ›', '#/library'] }, opts || {}));
    body.classList.add('lib');
    const nav = bar(route.parts[0]);
    body.append(nav);
    // Find on every subject page (Session 57, Claude's default): the bar's last chip opens the main page's search under it.
    const F = B3.franchise.get();
    if (F) {
      const find = B3.dom.button('Find', 'lib-find', () => {
        let s = body.querySelector('.lib-search');
        if (!s) { s = search(F.league, F.season); s.classList.add('lib-search-sm'); nav.after(s); }
        find.setAttribute('aria-expanded', 'true');
        s.querySelector('input').focus();
      }, 'lib-bar-a lib-find');
      find.setAttribute('aria-expanded', 'false');
      find.setAttribute('aria-keyshortcuts', '/');
      find.title = 'Find a player or team (/)';
      nav.append(find);
    }
    // Keep the current subject in view in the bar (phones scroll it sideways), clear of Find, which stays pinned at its left.
    const cur = nav.querySelector('[aria-current]');
    if (cur) setTimeout(() => {
      if (!cur.isConnected) return;
      const f = nav.querySelector('.lib-find'), pinned = f && getComputedStyle(f).position === 'sticky' ? f.offsetWidth + 12 : 0;
      nav.scrollLeft = Math.max(0, nav.scrollLeft + cur.getBoundingClientRect().left - nav.getBoundingClientRect().left - pinned - 24);
    }, 0);

    return body;
  }

  // An entry of the index: the subject's name, dot leaders to its key figure, then its brief (phones: one line) and its peek
  // (from 760 px: a live preview of the subject's page).
  function entry(k, name, figure, brief, peek, cls) {
    const box = el('section', 'lib-entry' + (cls ? ' ' + cls : ''));
    box.dataset.subject = k;
    const head = link('', '#/library/' + k, 'lib-head');
    head.append(el('span', 'lib-name', name), el('span', 'lib-dots'), el('span', 'lib-fig', figure));
    box.append(head);
    if (brief) { const b = el('div', 'lib-brief'); b.append.apply(b, [].concat(brief)); box.append(b); }
    if (peek) { const p = el('div', 'lib-peek'); p.append.apply(p, [].concat(peek)); box.append(p); }
    return box;
  }

  // ---- The peeks ----
  function standingsPeek(L, S, C) {
    const st = B3.library.standings(L, S, 'divisions');
    const tb = el('table', 'table lib-mini');
    const body = el('tbody');
    for (const lg of st.leagues) {
      body.append(h('tr', { class: 'lib-sub' }, h('th', { colspan: 4, scope: 'colgroup', class: 'l' }, lg.name)));
      for (const g of lg.groups) {
        const a = g.rows[0], b = g.rows[1];
        const nm = link('', '#/library/teams/' + a.id, 'lib-team');
        nm.append(chip(a.colors), a.name);
        body.append(h('tr', { class: a.mine ? 'mine' : null },
          h('td', { class: 'l muted' }, g.name.replace(lg.name + ' ', '')),
          h('th', { scope: 'row', class: 'l' }, nm),
          h('td', null, a.W + '-' + a.L),
          h('td', { class: 'muted' }, b ? '+' + B3.library.gbText(b.GB).replace('–', '0') : '')));
      }
    }
    tb.append(h('thead', null, h('tr', null, h('th', { class: 'l' }, 'Division'), h('th', { class: 'l' }, 'Leader'), h('th', null, 'W-L'), h('th', null, 'Lead'))), body);
    const you = C.place;
    const box = el('div');
    const sc = el('div', 'scroller');
    sc.append(tb);
    box.append(sc, h('p', { class: 'lib-you' }, el('span', 'lib-you-k', 'You'), ' ' + you.ord + ' in the ' + abbr(you.division) + ', ' +
      (you.gb ? B3.library.gbText(you.gb) + ' back' : 'in first')));
    return box;
  }
  const abbr = (d) => d.replace('United League', 'UL').replace('Diamond League', 'DL');

  function scoresPeek(L, S, n) {
    const sc = B3.library.scores(L, S);
    const grid = el('div', 'lib-scores');
    for (const g of sc.games.slice(0, n || sc.games.length)) {
      const a = link('', '#/library/games/' + g.id, 'lib-score' + (g.mine ? ' mine' : ''));
      for (const [id, runs, other] of [[g.away, g.runs[0], g.runs[1]], [g.home, g.runs[1], g.runs[0]]]) {
        const t = L.byId(id);
        a.append(h('span', { class: 'lib-sl' + (runs > other ? ' won' : '') }, chip(t.colors), el('span', 'lib-code', id), el('span', 'lib-r', String(runs))));
      }
      if (g.inn !== 9) a.append(el('span', 'lib-inn', g.inn + ' inn.'));
      grid.append(a);
    }
    return { grid: grid, count: sc.games.length, day: sc.day, any: sc.games.length > 0 };
  }

  function leadersPeek(L, S) {
    const ld = B3.library.leaders(L, S, 'all', 3);
    const cat = (k) => ld.cats.find((c) => c.k === k && (k !== 'K' || c.kind === 'pitching'));
    const cats = [['HR', 'Home runs', (v) => String(v)], ['AVG', 'Batting average', fmt3], ['ERA', 'ERA', (v) => v.toFixed(2)], ['K', 'Strikeouts', (v) => String(v)]];
    const wrap = el('div', 'lib-leaders');
    for (const [k, label, f] of cats) {
      const c = cat(k), rows = c ? c.rows : [];
      const a = link('', '#/library/players/' + c.parts.join('/'), 'lib-lead');
      a.append(el('span', 'label', label));
      if (rows[0]) {
        const t = L.byId(rows[0].team);
        a.append(el('span', 'lib-big', f(rows[0].value)), h('span', { class: 'lib-who' }, chip(t.colors), short(rows[0].name)));
        const ol = el('ol', 'lib-next');
        for (const r of rows.slice(1)) ol.append(h('li', null, el('span', null, short(r.name) + ' ' + r.team), el('b', null, f(r.value))));
        a.append(ol);
      } else a.append(el('span', 'muted', 'Nobody qualifies yet.'));
      wrap.append(a);
    }
    const brief = h('div', { class: 'lib-figs' }, cats.filter((x) => cat(x[0]) && cat(x[0]).rows[0])
      .map(([k, , f]) => h('span', { class: 'lib-figure' }, el('small', null, k), el('b', null, f(cat(k).rows[0].value)), el('span', null, last(cat(k).rows[0].name)))));
    const hr = cat('HR');
    return { box: wrap, top: hr && hr.rows[0] ? hr.rows[0].value + ' HR' : 'Opening Day', brief: brief };
  }

  function playersPeek(L, S) {
    const w = B3.library.day(L, S).war;
    const rows = [].concat(Object.values(w.bat), Object.values(w.pit));
    rows.sort((a, b) => b.war - a.war);
    const tb = el('table', 'table lib-mini');
    const body = el('tbody');
    for (const r of rows.slice(0, 5)) {
      const t = L.byId(r.team), x = B3.library.who(L, S, r.id);
      const nm = link('', '#/library/players/' + r.id, 'lib-team');
      nm.append(chip(t.colors), x ? x.p.name : r.id);
      body.append(h('tr', { class: r.team === S.user ? 'mine' : null }, h('th', { scope: 'row', class: 'l' }, nm),
        h('td', { class: 'muted' }, x ? B3.library.posOf(x.p) : ''), h('td', null, r.war.toFixed(1))));
    }
    tb.append(h('thead', null, h('tr', null, h('th', { class: 'l' }, 'Most wins above replacement'), h('th', null, 'Pos'), h('th', null, 'WAR'))), body);
    const box = el('div', 'scroller');
    box.append(tb);
    const top = rows[0];
    const x = top ? B3.library.who(L, S, top.id) : null;
    return { box: box, count: B3.library.all(L, S).length, brief: top ? [h('span', { class: 'lib-bit' }, 'Most WAR: ' + (x ? x.p.name : top.id) + ' ', el('b', null, top.war.toFixed(1)))] : null };
  }

  // The 30 as their two-color chips: six columns, one a division, United League first.
  function teamsPeek(L, S) {
    const wrap = el('div', 'lib-crest');
    for (const lg of B3.teams.LEAGUES) wrap.append(el('span', 'lib-lg-name', lg.name));
    for (const lg of B3.teams.LEAGUES) {
      for (const d of lg.divisions) {
        const c = el('div', 'lib-div');
        c.append(el('span', 'lib-div-name', d.name));
        for (const id of d.teams) {
          const t = L.byId(id);
          if (!t) continue;
          const a = link('', '#/library/teams/' + id, 'lib-tm' + (id === S.user ? ' mine' : ''));
          a.title = t.full;
          a.append(chip(t.colors, 'big'), el('span', null, id));
          c.append(a);
        }
        wrap.append(c);
      }
    }
    return wrap;
  }

  function movesPeek(L, S, n) {
    const list = B3.library.moves(L, S, {});
    const week = list.filter((m) => m.day >= S.day - 7).length;
    const ul = el('ul', 'list lib-moves');
    const line = (m) => [el('span', 'when', B3.calendar.label(m.day, 'md')), chip(L.byId(m.team).colors), el('span', null, m.text)];
    for (const m of list.slice(0, n)) ul.append(h('li', null, line(m)));
    if (!list.length) ul.append(h('li', { class: 'muted' }, 'No moves yet.'));
    return { box: ul, week: week, brief: list[0] ? line(list[0]) : null };
  }

  // "/" goes to the search on any Library page (as on many sites), unless you are typing.
  root.document.addEventListener('keydown', (e) => {
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey || root.document.body.dataset.page !== 'library') return;
    const t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    const q = root.document.getElementById('lib-q'), f = root.document.querySelector('#view .lib-find');
    if (q) q.focus(); else if (f) f.click(); else return;
    e.preventDefault();
  });

  // ---- Search ----
  function search(L, S) {
    const wrap = el('div', 'lib-search');
    const id = 'lib-q';
    const lab = h('label', { for: id, class: 'sr-only' }, 'Find a player or team');
    const input = h('input', { id: id, type: 'search', placeholder: 'Find a player or team', autocomplete: 'off', 'aria-controls': 'lib-found', enterkeyhint: 'search' });
    const out = h('ul', { id: 'lib-found', class: 'lib-found', hidden: true });
    const show = () => {
      const q = input.value.trim();
      out.replaceChildren();
      out.hidden = !q;
      if (!q) return;
      for (const r of B3.library.search(L, S, q, 8)) {
        const t = L.byId(r.team);
        const a = r.kind === 'team'
          ? h('a', { href: '#/library/teams/' + r.id }, chip(t.colors), r.name, el('span', 'muted', ' · team'))
          : h('a', { href: '#/library/players/' + r.id }, chip(t.colors), r.name, el('span', 'muted', ' · ' + r.pos + ', ' + r.team + ', ' + r.overall + ' overall' + (r.status === 'reserves' ? ', reserves' : '')));
        out.append(h('li', null, a));
      }
      if (!out.children.length) out.append(h('li', { class: 'muted lib-none' }, 'No player or team by that name.'));
    };
    input.addEventListener('input', show);
    // Enter opens the first result; Escape clears.
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') { const a = out.querySelector('a'); if (a) { e.preventDefault(); root.location.hash = a.getAttribute('href'); } }
      else if (e.key === 'Escape' && input.value) { e.stopPropagation(); input.value = ''; show(); }
    });
    wrap.append(lab, input, out);
    return wrap;
  }

  // ---- The main page ----
  function mainPage(view, F) {
    const L = F.league, S = F.season;
    const C = B3.home.content(L, S);
    const body = B3.paper.page(view, 'Library', 'The league\'s record book: every game, player, team and stat, and what each one means.');
    body.classList.add('lib', 'lib-main');
    body.append(search(L, S));

    const arch = el('div', 'lib-shelf');
    const days = B3.library.scoreDays(L, S);
    const through = days.length ? 'through ' + B3.calendar.label(days[days.length - 1]) : 'before Opening Day';
    arch.append(h('h2', { class: 'lib-part' }, el('span', null, 'Archive'), el('span', 'lib-part-note', 'The ' + B3.calendar.date(0).y + ' season, ' + through)));
    const grid = el('div', 'lib-grid');

    const pill = () => el('span', 'lib-you-k', 'You');
    const you = C.place.ord + (C.place.gb ? ', ' + B3.library.gbText(C.place.gb) + ' back' : ', in first');
    const st = entry('standings', 'Standings', C.place.ord + (C.place.gb ? ' · ' + B3.library.gbText(C.place.gb) + ' GB' : ''),
      [pill(), ' ' + you + ' in the ' + abbr(C.place.division)], standingsPeek(L, S, C), 'e-standings');
    const sc = scoresPeek(L, S, 10), mineSc = scoresPeek(L, S, 1);
    const scE = sc.any
      ? entry('scores', 'Scores', B3.calendar.label(sc.day, 'md') + ' · ' + sc.count + ' games',
        [mineSc.grid, el('span', 'lib-brief-note', sc.count > 1 ? 'and ' + (sc.count - 1) + ' more finals' : '')],
        [sc.grid, link('All ' + sc.count + ' games and the days before ›', '#/library/scores', 'more')], 'e-scores')
      : entry('scores', 'Scores', 'None yet', el('span', 'muted', 'No games played yet.'), el('p', 'muted', 'No games played yet.'), 'e-scores');
    const ld = leadersPeek(L, S);
    const ldE = entry('leaders', 'Leaders', ld.top, ld.brief, ld.box, 'e-leaders');
    const pl = playersPeek(L, S);
    const plE = entry('players', 'Players', num(pl.count), pl.brief,
      [pl.box, link('Batting, pitching, fielding, ratings ›', '#/library/players', 'more')], 'e-players');
    const tmE = entry('teams', 'Teams', String(L.teams.length), null, teamsPeek(L, S), 'e-teams');
    const mv = movesPeek(L, S, 5);
    const mvE = entry('moves', 'Transactions', mv.week + ' this week', mv.brief, mv.box, 'e-moves');
    grid.append(st, scE, ldE, plE, tmE, mvE);
    arch.append(grid, h('p', { class: 'note lib-later' }, 'Coming later: awards and the All-Star Game (M5), past seasons and records (M6).'));
    body.append(arch);
    body.append(refShelf());
  }

  // The Reference: what it all means (also the Reference's own page's shelves).
  function refShelf() {
    const ref = el('div', 'lib-shelf lib-ref');
    ref.append(h('h2', { class: 'lib-part' }, el('span', null, 'Reference'), el('span', 'lib-part-note', 'What every rating, stat and rule means')));
    const rg = el('div', 'lib-ref-grid');
    for (const r of REF) {
      const a = link('', '#/library/reference/' + r.k, 'lib-ref-item');
      a.append(el('span', 'lib-name', r.name), el('span', 'lib-line', r.line));
      rg.append(a);
    }
    const terms = el('p', 'lib-terms');
    terms.append(el('span', 'label', 'Look up'));
    for (const [t, k] of TERMS) terms.append(link(t, '#/library/reference/' + k, 'lib-term'));
    ref.append(rg, terms);
    return ref;
  }

  // A subject not built yet (or an unknown address): a line saying so.
  function later(view, route) {
    const known = { awards: ['Awards', 'Each season\'s MVP, Cy Young, Rookie and Reliever of the Year, with the voting. They come in M5.'],
      'all-star': ['All-Star Game', 'Both rosters, then its box score. It comes in M5.'],
      postseason: ['Postseason', 'The bracket, each series and its games. It comes in M5.'],
      history: ['History and records', 'Past seasons, champions and records. They come in M6.'] };
    const k = known[route.parts[0]] || ['Not found', 'The Library has no page at ' + route.path + '.'];
    const body = page(view, route, k[0]);
    const c = B3.paper.card('placeholder');
    c.append(el('p', null, k[1]), link('Back to the Library ›', '#/library', 'more'));
    body.append(c);
  }

  B3.router.page('library', {
    title: 'Library', tab: 'library',
    // The Reference opens without a franchise (docs/plan.md "Step 3.2"); every other page needs one.
    needs: (r) => (r.parts[0] === 'reference' ? 'any' : 'franchise'),
    render: (view, route) => {
      const F = B3.franchise.get();
      const k = route.parts[0];
      if (!k) { mainPage(view, F); return; }
      if (renders[k]) return renders[k](view, route, F);
      later(view, route);
    }
  });

  // A news item's page (Home's news, step 3.2 task 6): the player it is about, else its game, else its team.
  function newsHref(n) {
    return n.player ? '#/library/players/' + n.player : n.game !== null && n.game !== undefined ? '#/library/games/' + n.game : n.team ? '#/library/teams/' + n.team : null;
  }
  // The item's words as a link to it (or plain words).
  function newsText(n) { const href = newsHref(n); return href ? link(n.text, href, 'news-a') : n.text; }

  B3.lib = { newsHref: newsHref, newsText: newsText, register: (k, fn) => { renders[k] = fn; }, page: page, views: views, playerLink: playerLink, go: go, refShelf: refShelf,
    SUBJECTS: SUBJECTS, REF: REF, TERMS: TERMS, abbr: abbr, short: short };
})(typeof globalThis !== 'undefined' ? globalThis : this);
