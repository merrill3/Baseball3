// The Library's main page: a sample for planning session (a) (Session 49). It runs inside the real shell (the top bar, the
// tabs, Settings, the header band of each Home style) on a real season from data.js, and draws only the main page; every
// other Library address shows its entry in the page map (notes.md). Nothing in the game's code changes. Every wording and
// layout here is Claude's default, for the owner to keep or change; step 3.2 rewrites it for the game.
(function (root) {
  'use strict';
  const B3 = root.B3;
  const { el, link, h } = B3.dom;

  // ---- The page map (the subjects; notes.md has every page) ----
  const SUBJECTS = [
    { k: 'standings', name: 'Standings', line: 'Divisions, the wild card and the whole league; the bracket from M5.' },
    { k: 'scores', name: 'Scores', line: 'Each day\'s games, every final linked to its box score.' },
    { k: 'leaders', name: 'Leaders', line: 'The top five in each category, for each league and all 30 teams.' },
    { k: 'players', name: 'Players', line: 'Every player in sortable tables: batting, pitching, fielding, ratings, diagnostics.' },
    { k: 'teams', name: 'Teams', line: 'All 30 teams: each one\'s page, roster, schedule and park, and the team tables.' },
    { k: 'moves', name: 'Transactions', line: 'Injured-list moves, call-ups, signings and releases, league-wide.' }
  ];
  const REF = [
    { k: 'how-to-play', name: 'How to play', line: 'The controls, a first game and a first season (its text comes in M8).' },
    { k: 'ratings', name: 'Ratings', line: 'Every rating on the 20–99 scale: what it does and what 60 means.' },
    { k: 'stats', name: 'Stats', line: 'Every stat in the tables: what it measures, how it\'s figured, what\'s good.' },
    { k: 'rules', name: 'Rules', line: 'The season, tiebreakers, the postseason, rosters and injuries.' }
  ];
  const TERMS = [['wOBA', 'stats'], ['wRC+', 'stats'], ['FIP', 'stats'], ['WAR', 'stats'], ['Barrel %', 'stats'], ['Chase %', 'stats'],
    ['Squared-up %', 'stats'], ['Timing', 'ratings'], ['Recognition', 'ratings'], ['Command', 'ratings'], ['Arsenal', 'ratings'], ['Game 163', 'rules']];

  // ---- Small helpers ----
  const fmt3 = (x) => x.toFixed(3).replace(/^0/, '');
  const num = (n) => n.toLocaleString('en-US');
  const team = (L, id) => L.byId(id);
  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }
  function pname(L, id) {
    if (!L._lib) {
      L._lib = {};
      for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) L._lib[p.id] = { p: p, team: t.id };
    }
    const x = L._lib[id];
    return x ? x.p.name : id;
  }
  function short(name) { const i = name.indexOf(' '); return i > 0 ? name[0] + '. ' + name.slice(i + 1) : name; }
  function last(name) { const i = name.lastIndexOf(' '); return i > 0 ? name.slice(i + 1) : name; }
  const gb = (x) => (x >= 1 ? String(Math.floor(x)) : '') + (x % 1 ? '½' : '') || '0';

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
    const st = B3.season.standings(L, S);
    const tb = el('table', 'table lib-mini');
    const body = el('tbody');
    for (const lg of st.leagues) {
      body.append(h('tr', { class: 'lib-sub' }, h('th', { colspan: 4, scope: 'colgroup', class: 'l' }, lg.name)));
      for (const d of lg.divisions) {
        const a = d.teams[0], b = d.teams[1], t = team(L, a.id);
        body.append(h('tr', null,
          h('td', { class: 'l muted' }, d.name),
          h('th', { scope: 'row', class: 'l' }, link('', '#/library/teams/' + a.id, 'lib-team'), ''),
          h('td', null, a.W + '-' + a.L),
          h('td', { class: 'muted' }, b ? '+' + gb(b.GB) : '')));
        const th = body.lastChild.children[1].firstChild;
        th.append(chip(t.colors), t.name);
      }
    }
    tb.append(h('thead', null, h('tr', null, h('th', { class: 'l' }, 'Division'), h('th', { class: 'l' }, 'Leader'), h('th', null, 'W-L'), h('th', null, 'Lead'))), body);
    const you = C.place;
    const box = el('div');
    const sc = el('div', 'scroller');
    sc.append(tb);
    const where = you.division.replace('United League', 'UL').replace(/^([A-Z])[a-z]+ League/, '$1L');
    box.append(sc, h('p', { class: 'lib-you' }, el('span', 'lib-you-k', 'You'), ' ' + you.ord + ' in the ' + where + ', ' +
      (you.gb ? gb(you.gb) + ' back' : 'in first')));
    return box;
  }

  function scoresPeek(L, S, day, n) {
    const games = L.schedule.games.filter((g) => g.day === day && S.results[g.id]);
    games.sort((a, b) => (b.away === S.user || b.home === S.user) - (a.away === S.user || a.home === S.user));
    const grid = el('div', 'lib-scores');
    for (const g of games.slice(0, n || games.length)) {
      const r = S.results[g.id];
      const a = link('', '#/library/games/' + g.id, 'lib-score' + (g.away === S.user || g.home === S.user ? ' mine' : ''));
      for (const [id, runs, other] of [[g.away, r[0], r[1]], [g.home, r[1], r[0]]]) {
        const t = team(L, id);
        a.append(h('span', { class: 'lib-sl' + (runs > other ? ' won' : '') }, chip(t.colors), el('span', 'lib-code', t.code || t.id), el('span', 'lib-r', String(runs))));
      }
      if (r[2] !== 9) a.append(el('span', 'lib-inn', r[2] + ' inn.'));
      grid.append(a);
    }
    return { grid: grid, count: games.length };
  }

  function leadersPeek(L, S) {
    const ld = B3.stats.leaders(L, S, { n: 3 }).all;
    const cats = [['HR', 'Home runs', (v) => String(v)], ['AVG', 'Batting average', fmt3], ['ERA', 'ERA', (v) => v.toFixed(2)], ['K', 'Strikeouts', (v) => String(v)]];
    const wrap = el('div', 'lib-leaders');
    for (const [k, label, f] of cats) {
      const rows = ld[k] || [];
      const c = link('', '#/library/leaders/' + k, 'lib-lead');
      c.append(el('span', 'label', label));
      if (rows[0]) {
        const t = team(L, rows[0].team);
        c.append(el('span', 'lib-big', f(rows[0].value)), h('span', { class: 'lib-who' }, chip(t.colors), short(rows[0].name)));
        const ol = el('ol', 'lib-next');
        for (const r of rows.slice(1)) ol.append(h('li', null, el('span', null, short(r.name) + ' ' + (team(L, r.team).code || r.team)), el('b', null, f(r.value))));
        c.append(ol);
      }
      wrap.append(c);
    }
    const brief = h('div', { class: 'lib-figs' }, [['HR', 'HR', String], ['AVG', 'AVG', fmt3], ['ERA', 'ERA', (v) => v.toFixed(2)], ['K', 'K', String]]
      .filter((c) => ld[c[0]] && ld[c[0]][0])
      .map(([k, unit, f]) => h('span', { class: 'lib-figure' }, el('small', null, unit), el('b', null, f(ld[k][0].value)), el('span', null, last(ld[k][0].name)))));
    return { box: wrap, top: ld.HR && ld.HR[0] ? ld.HR[0].value + ' HR' : '', brief: brief };
  }

  function playersPeek(L, S) {
    const w = B3.war.season(L, S);
    const rows = [].concat(Object.values(w.bat), Object.values(w.pit));
    rows.sort((a, b) => b.war - a.war);
    const tb = el('table', 'table lib-mini');
    const body = el('tbody');
    for (const r of rows.slice(0, 5)) {
      const t = team(L, r.team);
      const p = L._lib[r.id] && L._lib[r.id].p;
      const nm = link('', '#/library/players/' + r.id, 'lib-team');
      nm.append(chip(t.colors), pname(L, r.id));
      body.append(h('tr', { class: r.team === S.user ? 'mine' : null }, h('th', { scope: 'row', class: 'l' }, nm),
        h('td', { class: 'muted' }, p ? (p.pos === 'P' ? (p.role === 'SP' ? 'SP' : 'RP') : p.pos) : ''), h('td', null, r.war.toFixed(1))));
    }
    tb.append(h('thead', null, h('tr', null, h('th', { class: 'l' }, 'Most wins above replacement'), h('th', null, 'Pos'), h('th', null, 'WAR'))), body);
    const box = el('div', 'scroller');
    box.append(tb);
    let count = 0;
    for (const t of L.teams) for (const g in t.org) count += t.org[g].length;
    const top = rows[0];
    return { box: box, count: count, brief: top ? [h('span', { class: 'lib-bit' }, 'Most WAR: ' + pname(L, top.id) + ' ', el('b', null, top.war.toFixed(1)))] : null };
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
          const t = team(L, id);
          const a = link('', '#/library/teams/' + id, 'lib-tm' + (id === S.user ? ' mine' : ''));
          a.title = t.full;
          a.append(chip(t.colors, 'big'), el('span', null, t.code || t.id));
          c.append(a);
        }
        wrap.append(c);
      }
    }
    return wrap;
  }

  function movesPeek(L, S, n) {
    const lists = { DTD: 'day-to-day', IL10: 'the 10-day IL', IL15: 'the 15-day IL', IL60: 'the 60-day IL' };
    const text = (m) => {
      const who = pname(L, m.id);
      switch (m.kind) {
        case 'IL': return who + ' to ' + (lists[m.list] || 'the injured list');
        case 'activate': return who + ' back from the injured list';
        case 'recall': return who + ' called up';
        case 'option': return who + ' sent down';
        case 'sign': return who + ' signed';
        case 'release': return who + ' released';
        default: return who + ': ' + m.kind;
      }
    };
    // The bullpen shuttle's routine trips are left out here (the page has a switch for them).
    const list = (S.moves || []).filter((m) => !m.shuttle && m.kind !== 'DTD' && m.list !== 'DTD');
    const week = list.filter((m) => m.day >= S.day - 7).length;
    const ul = el('ul', 'list lib-moves');
    for (const m of list.slice(-n).reverse()) {
      const t = team(L, m.team);
      ul.append(h('li', null, el('span', 'when', B3.calendar.label(m.day, 'md')), chip(t.colors), el('span', null, text(m))));
    }
    const m = list[list.length - 1];
    return { box: ul, week: week, brief: m ? [el('span', 'when', B3.calendar.label(m.day, 'md')), chip(team(L, m.team).colors), text(m)] : null };
  }

  // ---- The main page ----
  function search(L, S) {
    const wrap = el('div', 'lib-search');
    const id = 'lib-q';
    const lab = h('label', { for: id, class: 'sr-only' }, 'Find a player or team');
    const input = h('input', { id: id, type: 'search', placeholder: 'Find a player or team', autocomplete: 'off', 'aria-controls': 'lib-found' });
    const out = h('ul', { id: 'lib-found', class: 'lib-found', role: 'listbox', hidden: true });
    pname(L, 'x');
    const all = Object.keys(L._lib).map((k) => L._lib[k]);
    input.addEventListener('input', () => {
      const q = input.value.trim().toLowerCase();
      out.replaceChildren();
      out.hidden = !q;
      if (!q) return;
      const ts = L.teams.filter((t) => t.full.toLowerCase().includes(q) || (t.code || t.id).toLowerCase() === q).slice(0, 3);
      for (const t of ts) out.append(h('li', null, h('a', { href: '#/library/teams/' + t.id }, chip(t.colors), t.full, el('span', 'muted', ' · team'))));
      // Names that start with what you typed first (the first name or the last), then the better players.
      const at = (x) => (' ' + x.p.name.toLowerCase()).indexOf(' ' + q) >= 0 ? 0 : 1;
      const ps = all.filter((x) => x.p.name.toLowerCase().includes(q)).map((x) => ({ x: x, at: at(x), ov: B3.overall.of(x.p) }))
        .sort((a, b) => a.at - b.at || b.ov - a.ov).slice(0, 8 - ts.length).map((r) => r.x);
      for (const x of ps) {
        const t = team(L, x.team);
        out.append(h('li', null, h('a', { href: '#/library/players/' + x.p.id }, chip(t.colors), x.p.name, el('span', 'muted', ' · ' + x.p.pos + ', ' + (t.code || t.id) + ', ' + B3.overall.of(x.p) + ' overall'))));
      }
      if (!out.children.length) out.append(h('li', { class: 'muted lib-none' }, 'No player or team by that name.'));
    });
    wrap.append(lab, input, out);
    return wrap;
  }

  function mainPage(view, F) {
    const L = F.league, S = F.season;
    const C = B3.home.content(L, S);
    const body = B3.libSample.paperPage(view, 'Library', 'The league\'s record book: every game, player, team and stat, and what each one means.');
    body.classList.add('lib');
    body.append(search(L, S));

    // The Archive: the league's record.
    const day = S.day - 1;
    const arch = el('div', 'lib-shelf');
    arch.append(h('h2', { class: 'lib-part' }, el('span', null, 'Archive'), el('span', 'lib-part-note', 'The ' + (2027) + ' season, through ' + B3.calendar.label(day))));
    const grid = el('div', 'lib-grid');

    const pill = () => el('span', 'lib-you-k', 'You');
    const you = C.place.ord + (C.place.gb ? ', ' + gb(C.place.gb) + ' back' : ', in first');
    const st = entry('standings', 'Standings', C.place.ord + (C.place.gb ? ' · ' + gb(C.place.gb) + ' GB' : ''),
      [pill(), ' ' + you + ' in the ' + C.place.division.replace('United League', 'UL').replace('Diamond League', 'DL')],
      standingsPeek(L, S, C), 'e-standings');
    const sc = scoresPeek(L, S, day, 10), mineSc = scoresPeek(L, S, day, 1);
    const scE = entry('scores', 'Scores', B3.calendar.label(day, 'md') + ' · ' + sc.count + ' games',
      [mineSc.grid, el('span', 'lib-brief-note', 'and ' + (sc.count - 1) + ' more finals')],
      [sc.grid, link('All ' + sc.count + ' games and the schedule ›', '#/library/scores', 'more')], 'e-scores');
    const ld = leadersPeek(L, S);
    const ldE = entry('leaders', 'Leaders', ld.top, ld.brief, ld.box, 'e-leaders');
    const pl = playersPeek(L, S);
    const plE = entry('players', 'Players', num(pl.count), pl.brief,
      [pl.box, link('Batting, pitching, fielding, ratings ›', '#/library/players', 'more')], 'e-players');
    const tm = teamsPeek(L, S);
    const tmE = entry('teams', 'Teams', '30', null, tm, 'e-teams');
    const mv = movesPeek(L, S, 5);
    const mvE = entry('moves', 'Transactions', mv.week + ' this week', mv.brief, mv.box, 'e-moves');
    grid.append(st, scE, ldE, plE, tmE, mvE);
    arch.append(grid, h('p', { class: 'note lib-later' }, 'Coming later: awards and the All-Star Game (M5), past seasons and records (M6).'));
    body.append(arch);

    // The Reference: what it all means.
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
    for (const [t, k] of TERMS) terms.append(link(t, '#/library/reference/' + k + '/' + t.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/-$/, ''), 'lib-term'));
    ref.append(rg, terms);
    body.append(ref);
  }

  // Any other Library address: its entry in the page map, so the sample can be clicked through.
  function mapPage(view, route) {
    const parts = route.parts;
    const all = SUBJECTS.concat(REF.map((r) => Object.assign({ ref: true }, r)));
    const key = parts[0] === 'reference' ? parts[1] : parts[0];
    const subj = all.find((s) => s.k === key) || ({ games: { name: 'Box score', line: 'One game: the line score, both teams\' batting and pitching, the notes and the play-by-play.' } })[key] || { name: key, line: '' };
    const body = B3.libSample.paperPage(view, subj.name, subj.line, true);
    body.classList.add('lib');
    const bar = el('nav', 'lib-bar');
    bar.setAttribute('aria-label', 'Library subjects');
    for (const s of SUBJECTS.concat([{ k: 'reference', name: 'Reference' }])) {
      const a = link(s.name, '#/library/' + s.k, 'lib-bar-a');
      if (s.k === parts[0]) a.setAttribute('aria-current', 'page');
      bar.append(a);
    }
    body.append(bar);
    const c = el('section', 'card');
    c.append(el('h2', 'card-title', 'A sample'), el('p', null, 'This page is planned (docs/look/library/notes.md, "The page map") and comes in step 3.2. Address: ' + route.path));
    body.append(c);
  }

  B3.libSample = { SUBJECTS: SUBJECTS, REF: REF, mainPage: mainPage, mapPage: mapPage };
})(typeof globalThis !== 'undefined' ? globalThis : this);
