// The Library's Archive pages and the Reference (M3 step 3.2 tasks 2 and 5, Session 57; the page map in
// docs/look/library/notes.md): Standings (#/library/standings, /wildcard, /league), Scores (#/library/scores, /<iso date>),
// the box score (#/library/games/<id>), Transactions (#/library/moves, /injuries, /team/<ID>, a kind, /shuttle) and the
// Reference (#/library/reference, /<shelf>, /<shelf>/<id>; it opens without a franchise). Each is registered with
// B3.lib.register and drawn on B3.lib.page. Every wording and layout is Claude's default.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h, button } = B3.dom;
  const chip = (c, cls) => B3.table.chip(c, cls);
  const Lb = () => B3.library;

  // ---- Small helpers ----
  const pct3 = (x) => (isFinite(x) ? x.toFixed(3).replace(/^0/, '') : '.000');
  const wl = (a) => a[0] + '-' + a[1];
  const signed = (n) => (n > 0 ? '+' + n : n < 0 ? '−' + -n : '0');
  const iso = (d) => B3.calendar.iso(d);
  function refQ(addr, label) {
    const q = link('?', '#/library/reference/' + addr, 'th-ref');
    q.setAttribute('aria-label', 'What is ' + label + '?');
    return q;
  }
  // A header cell: its label, and its Reference entry's full name on hover (one "?" a table, owner's request, Session 61:
  // thQ puts it in the first header).
  function th(label, addr, cls) {
    const c = h('th', { scope: 'col', class: cls || null }, el('span', null, label));
    const e = addr && B3.reference ? B3.reference.get(addr) : null;
    if (e) c.title = e.name;
    return c;
  }
  function thQ(label, cls) {
    const c = th(label, null, cls);
    const q = refQ('stats', 'the columns');
    q.setAttribute('aria-label', 'What the columns mean');
    c.append(q);
    return c;
  }
  function boxed(table, cls) {
    const sc = el('div', 'scroller tbl-scroll' + (cls ? ' ' + cls : ''));
    sc.tabIndex = 0;
    sc.append(table);
    return sc;
  }
  function teamName(L, id, cls) {
    const t = L.byId(id);
    const a = link('', '#/library/teams/' + id, 'arc-team' + (cls ? ' ' + cls : ''));
    if (!t) { a.textContent = id; return a; }
    a.title = t.full;
    a.append(chip(t.colors), el('span', 'arc-full', t.full), el('span', 'arc-short', t.name));
    return a;
  }
  function none(body, text) { const c = B3.paper.card('arc-none'); c.append(el('p', 'muted', text)); body.append(c); }

  // ---- Standings ----
  function seam(s) {
    const box = el('span', 'arc-seam');
    const w = (s.match(/W/g) || []).length, l = s.length - w;
    box.setAttribute('role', 'img');
    box.setAttribute('aria-label', 'Last ' + s.length + ': ' + w + '-' + l + ' (' + s.split('').join(' ') + ', oldest first)');
    for (const c of s) box.append(el('i', c === 'W' ? 'w' : 'l'));
    box.append(el('span', 'arc-seam-t', w + '-' + l));
    return box;
  }
  const streak = (n) => (n > 0 ? 'W' + n : n < 0 ? 'L' + -n : '–');

  function standingsTable(L, g, view) {
    const tb = el('table', 'table arc-st');
    tb.setAttribute('aria-label', g.name);
    tb.append(h('thead', null, h('tr', null, thQ('Team', 'l pin'), th('W', null), th('L', null), th('PCT', 'stats/pct'),
      th(view === 'wildcard' && g.cut ? 'WCGB' : 'GB', 'stats/gb'), th('Home', null), th('Road', null), th('Last 10', 'stats/last-10', 'l'),
      th('Strk', 'stats/streak'), th('RS', 'stats/run-diff'), th('RA', null), th('Diff', null))));
    const body = el('tbody');
    g.rows.forEach((r, i) => {
      const name = h('th', { scope: 'row', class: 'l pin' }, teamName(L, r.id));
      if (r.tb) {
        const m = el('abbr', 'arc-tb', '163');
        m.title = 'Played a tiebreaker game (Game 163)';
        name.append(m);
      }
      const cls = [r.mine ? 'me' : '', g.cut && i === g.cut - 1 ? 'cut' : ''].join(' ').trim();
      body.append(h('tr', { class: cls || null }, name, h('td', null, String(r.W)), h('td', null, String(r.L)), h('td', null, pct3(r.pct)),
        h('td', null, g.cut && i < g.cut && r.GB ? '+' + Lb().gbText(Math.abs(r.GB)) : r.gb), h('td', null, wl(r.home)), h('td', null, wl(r.away)), h('td', { class: 'l' }, seam(r.last10 || '')),
        h('td', null, streak(r.streak)), h('td', null, String(r.RS)), h('td', null, String(r.RA)),
        h('td', { class: r.diff > 0 ? 'arc-plus' : r.diff < 0 ? 'arc-minus' : null }, signed(r.diff))));
    });
    tb.append(body);
    return tb;
  }

  function standings(view, route, F) {
    const L = F.league, S = F.season;
    const v = { wildcard: 'wildcard', league: 'league' }[route.parts[1]] || 'divisions';
    const titles = { divisions: 'Standings', wildcard: 'The wild-card race', league: 'The league by record' };
    const body = B3.lib.page(view, route, titles[v], 'The ' + B3.calendar.date(0).y + ' season, through ' +
      (Lb().scoreDays(L, S).length ? B3.calendar.label(Lb().scoreDays(L, S).slice(-1)[0], 'long') : 'Opening Day') + '.');
    body.append(B3.lib.views([['divisions', 'Divisions', '#/library/standings'], ['wildcard', 'Wild card', '#/library/standings/wildcard'],
      ['league', 'League', '#/library/standings/league']], v, 'Standings views'));
    const st = Lb().standings(L, S, v);
    for (const lg of st.leagues) {
      const sec = el('section', 'arc-league');
      sec.append(el('h2', 'arc-h2', lg.name));
      for (const g of lg.groups) {
        const nm = v === 'divisions' ? g.name.replace(lg.name + ' ', '') : v === 'wildcard' ? g.name.replace(lg.name + ' ', '') : null;
        if (nm) sec.append(el('h3', 'arc-h3', nm.charAt(0).toUpperCase() + nm.slice(1)));
        sec.append(boxed(standingsTable(L, g, v)));
        if (g.cut) sec.append(el('p', 'note arc-cut-note', 'The line: the top three wild cards go to the postseason. WCGB counts from the third; a + is the lead over the line.'));
      }
      body.append(sec);
    }
    if (st.tiebreaks.length) {
      const c = B3.paper.card('arc-tbs', 'Tiebreaker games (Game 163)');
      const ul = el('ul', 'list');
      for (const x of st.tiebreaks) {
        const what = (x.for === 'wild' ? 'the ' + B3.lib.abbr(lgName(L, x.league)) + ' wild card' : 'the ' + divName(L, x.home) + ' title');
        const score = x.runs ? x.away + ' ' + x.runs[0] + ', ' + x.home + ' ' + x.runs[1] : x.away + ' at ' + x.home + ', not played yet';
        ul.append(h('li', null, el('span', 'when', B3.calendar.label(x.day, 'md')), link(score, '#/library/games/' + x.id), el('span', 'muted', ' · for ' + what)));
      }
      c.append(ul, link('How tiebreakers work ›', '#/library/reference/rules/tiebreakers', 'more'));
      body.append(c);
    } else body.append(h('p', { class: 'note arc-foot' }, 'A tie for a division or the last wild-card spot is played off in a tiebreaker game, Game 163. ',
      link('How tiebreakers work ›', '#/library/reference/rules/tiebreakers')));
  }
  function lgName(L, id) { const lg = B3.teams.LEAGUES.find((x) => x.id === id); return lg ? lg.name : id; }
  function divName(L, team) {
    const t = L.byId(team);
    const lg = t && B3.teams.LEAGUES.find((x) => x.id === t.league);
    const d = lg && lg.divisions.find((x) => x.id === t.division);
    return d ? B3.lib.abbr(lg.name) + ' ' + d.name : team;
  }

  // ---- Scores ----
  // A line score: the innings (when the box is kept), then R (and H E when kept); the winner bold.
  function lineScore(L, S, g, box) {
    const tb = el('table', 'table arc-line');
    const n = box ? Math.max(box.line[0].length, box.line[1].length, 9) : 0;
    const head = h('tr', null, h('th', { scope: 'col', class: 'l pin' }, el('span', 'sr-only', 'Team')));
    for (let i = 1; i <= n; i++) head.append(h('th', { scope: 'col', class: 'inn' }, String(i)));
    head.append(h('th', { scope: 'col', class: 'rhe first' }, 'R'));
    if (box) head.append(h('th', { scope: 'col', class: 'rhe' }, 'H'), h('th', { scope: 'col', class: 'rhe' }, 'E'));
    tb.append(h('thead', null, head));
    const body = el('tbody');
    [g.away, g.home].forEach((id, s) => {
      const runs = g.runs ? g.runs[s] : null, other = g.runs ? g.runs[1 - s] : null;
      const tr = h('tr', { class: (runs !== null && runs > other ? 'won' : '')  || null },
        h('th', { scope: 'row', class: 'l pin' }, B3.table.teamLink(L, id)));
      for (let i = 0; i < n; i++) { const x = box.line[s][i]; tr.append(h('td', { class: 'inn' }, x === undefined ? 'x' : String(x))); }
      tr.append(h('td', { class: 'rhe first r' }, runs === null ? '–' : String(runs)));
      if (box) { const t = box.teams[s]; tr.append(h('td', { class: 'rhe' }, String(t.H)), h('td', { class: 'rhe' }, String(t.E))); }
      body.append(tr);
    });
    tb.append(body);
    return tb;
  }
  const pitcher = (L, S, x) => (x ? B3.lib.playerLink(L, S, x.id, B3.lib.short(x.name)) : null);
  function decisions(L, S, g) {
    const p = el('p', 'arc-dec');
    for (const k of ['W', 'L', 'SV']) if (g[k]) p.append(h('span', null, el('b', null, k + ' '), pitcher(L, S, g[k])));
    return p.children.length ? p : null;
  }
  function scoreCard(L, S, g) {
    const full = Lb().game(L, S, g.id);
    const c = el('article', 'card arc-card' + (g.mine ? ' mine' : ''));
    const top = el('div', 'arc-card-top');
    top.append(el('span', 'label', g.kind === 'tiebreak' ? 'Final · Game 163' : g.inn && g.inn !== 9 ? 'Final · ' + g.inn + ' innings' : 'Final'));
    if (g.mine) top.append(el('span', 'lib-you-k', 'You'));
    c.append(top, boxed(lineScore(L, S, g, full && full.box), 'arc-line-box'));
    const d = decisions(L, S, g);
    if (d) c.append(d);
    c.append(link(g.kept ? 'Box score ›' : 'Final score ›', '#/library/games/' + g.id, 'more'));
    return c;
  }
  // The date strip: the day before and after with finals, and nearby days with finals as chips.
  function strip(L, S, sc) {
    const days = Lb().scoreDays(L, S);
    const nav = el('nav', 'arc-strip');
    nav.setAttribute('aria-label', 'Days');
    const step = (d, text, cls) => (d === null ? B3.dom.h('span', { class: 'arc-step off ' + cls, 'aria-disabled': 'true' }, text) : link(text, '#/library/scores/' + iso(d), 'arc-step ' + cls));
    nav.append(step(sc.prev, '‹', 'prev'));
    const near = el('div', 'arc-days');
    let i = days.indexOf(sc.day);
    if (i < 0) { i = days.findIndex((x) => x > sc.day); if (i < 0) i = days.length; }
    const from = Math.max(0, i - 3), to = Math.min(days.length, i + 4);
    const list = days.slice(from, to);
    if (days.indexOf(sc.day) < 0) list.push(sc.day), list.sort((a, b) => a - b);
    for (const d of list) {
      const a = link('', '#/library/scores/' + iso(d), 'arc-day');
      const x = B3.calendar.date(d);
      a.append(el('small', null, B3.calendar.WEEKDAYS[x.wd].slice(0, 3)), el('b', null, B3.calendar.label(d, 'md')));
      if (d === sc.day) a.setAttribute('aria-current', 'date');
      near.append(a);
    }
    nav.append(near, step(sc.next, '›', 'next'));
    if (sc.prev !== null) nav.querySelector('.prev').setAttribute('aria-label', 'Previous day with games: ' + B3.calendar.label(sc.prev, 'md'));
    if (sc.next !== null) nav.querySelector('.next').setAttribute('aria-label', 'Next day with games: ' + B3.calendar.label(sc.next, 'md'));
    return nav;
  }
  function scores(view, route, F) {
    const L = F.league, S = F.season;
    let day = null, bad = false;
    if (route.parts[1]) { try { day = B3.calendar.dayOf(route.parts[1]); } catch (e) { bad = true; } }
    const days = Lb().scoreDays(L, S);
    if (!days.length && day === null) {
      const body = B3.lib.page(view, route, 'Scores', 'Each day\'s games.');
      none(body, 'No games played yet.');
      return;
    }
    if (bad) {
      const body = B3.lib.page(view, route, 'Scores', 'Each day\'s games.');
      none(body, 'There is no date ' + route.parts[1] + '. Dates are written like ' + iso(days.length ? days[days.length - 1] : 0) + '.');
      return;
    }
    const sc = Lb().scores(L, S, day);
    const body = B3.lib.page(view, route, 'Scores', B3.calendar.label(sc.day, 'full') + (sc.games.length ? ' · ' + sc.games.length + (sc.games.length === 1 ? ' game' : ' games') : ''));
    body.append(strip(L, S, sc));
    if (!sc.games.length) {
      none(body, sc.day > days[days.length - 1] ? 'No finals on this day yet.' : 'No games were played on this day.');
      return;
    }
    const grid = el('div', 'arc-cards');
    for (const g of sc.games) grid.append(scoreCard(L, S, g));
    body.append(grid);
  }

  // ---- The box score ----
  const BAT = ['AB', 'R', 'H', 'RBI', 'BB', 'K'];
  const PIT = [['IP', 'IP'], ['H', 'H'], ['R', 'R'], ['ER', 'ER'], ['BB', 'BB'], ['K', 'K'], ['HR', 'HR']];
  function battingTable(L, S, t) {
    const tb = el('table', 'table arc-box');
    tb.setAttribute('aria-label', t.name + ' batting');
    const head = h('tr', null, h('th', { scope: 'col', class: 'l pin' }, t.code + ' batting'), h('th', { scope: 'col', class: 'l' }, 'Pos'));
    for (const k of BAT) head.append(h('th', { scope: 'col' }, k));
    tb.append(h('thead', null, head));
    const body = el('tbody');
    const tot = {};
    for (const b of t.batting) {
      const tr = h('tr', null, h('th', { scope: 'row', class: 'l pin' }, B3.lib.playerLink(L, S, b.id, B3.lib.short(b.name))), h('td', { class: 'l muted' }, b.pos));
      for (const k of BAT) { tot[k] = (tot[k] || 0) + b[k]; tr.append(h('td', null, String(b[k]))); }
      body.append(tr);
    }
    const tr = h('tr', { class: 'tot' }, h('th', { scope: 'row', class: 'l pin' }, 'Totals'), h('td', null, ''));
    for (const k of BAT) tr.append(h('td', null, String(tot[k] || 0)));
    body.append(tr);
    tb.append(body);
    return tb;
  }
  function pitchingTable(L, S, t) {
    const tb = el('table', 'table arc-box');
    tb.setAttribute('aria-label', t.name + ' pitching');
    const head = h('tr', null, h('th', { scope: 'col', class: 'l pin' }, t.code + ' pitching'));
    for (const [, lab] of PIT) head.append(h('th', { scope: 'col' }, lab));
    tb.append(h('thead', null, head));
    const body = el('tbody');
    for (const p of t.pitching) {
      const dec = ['W', 'L', 'SV', 'HLD', 'BS'].filter((k) => p[k]);
      const name = h('th', { scope: 'row', class: 'l pin' }, B3.lib.playerLink(L, S, p.id, B3.lib.short(p.name)));
      if (dec.length) name.append(el('span', 'arc-decs', ' (' + dec.join(', ') + ')'));
      const tr = h('tr', null, name);
      for (const [k] of PIT) tr.append(h('td', null, String(p[k])));
      body.append(tr);
    }
    tb.append(body);
    return tb;
  }
  // The notes under a team's batting, as in a newspaper box: 2B, 3B, HR, SB, CS, E, then LOB.
  function notes(L, S, t) {
    const p = el('p', 'arc-notes');
    const part = (k, items) => {
      if (!items.length) return;
      if (p.children.length) p.append('. ');
      p.append(el('b', null, k + ': '));
      items.forEach(([id, nm, n], i) => { if (i) p.append(', '); p.append(B3.lib.playerLink(L, S, id, nm), n > 1 ? ' ' + n : ''); });
    };
    for (const k of ['2B', '3B', 'HR', 'SB', 'CS']) part(k, t.batting.filter((b) => b[k]).map((b) => [b.id, B3.lib.short(b.name).replace(/^.\. /, ''), b[k]]));
    const errs = {};
    for (const id of t.errors || []) errs[id] = (errs[id] || 0) + 1;
    part('E', Object.keys(errs).map((id) => { const w = Lb().who(L, S, id); return [id, w ? w.p.name.slice(w.p.name.lastIndexOf(' ') + 1) : id, errs[id]]; }));
    if (p.children.length) p.append('. ');
    p.append(el('b', null, 'LOB: '), String(t.LOB), '.');
    return p;
  }
  function others(L, S, g) {
    if (!g.others.length) return null;
    const c = B3.paper.card('arc-others', 'Other games on ' + B3.calendar.label(g.day, 'md'));
    const grid = el('div', 'lib-scores');
    for (const x of g.others) {
      const a = link('', '#/library/games/' + x.id, 'lib-score' + (x.mine ? ' mine' : ''));
      [[x.away, 0], [x.home, 1]].forEach(([id, s]) => {
        const t = L.byId(id), r = x.runs ? x.runs[s] : null;
        a.append(h('span', { class: 'lib-sl' + (x.runs && r > x.runs[1 - s] ? ' won' : '') }, chip(t && t.colors), el('span', 'lib-code', id), el('span', 'lib-r', r === null ? '' : String(r))));
      });
      if (x.inn && x.inn !== 9) a.append(el('span', 'lib-inn', x.inn + ' inn.'));
      grid.append(a);
    }
    c.append(grid, link('All of the day\'s scores ›', '#/library/scores/' + iso(g.day), 'more'));
    return c;
  }
  function games(view, route, F) {
    const L = F.league, S = F.season;
    const raw = route.parts[1];
    const id = /^\d+$/.test(raw || '') ? +raw : raw; // the schedule's ids are numbers
    const g = id !== undefined && id !== '' ? Lb().game(L, S, id) : null;
    if (!g) {
      const body = B3.lib.page(view, route, 'Box score');
      none(body, 'There is no game at this address.');
      body.append(link('Scores ›', '#/library/scores', 'more'));
      return;
    }
    const when = B3.calendar.label(g.day, 'full') + (g.kind === 'tiebreak' ? ' · Game 163' : '');
    if (!g.played) {
      const body = B3.lib.page(view, route, g.away + ' at ' + g.home, when);
      const c = B3.paper.card('arc-final');
      c.append(boxed(lineScore(L, S, g, null), 'arc-line-box'), el('p', 'muted', 'Not played yet.'));
      body.append(c);
      return;
    }
    const title = g.away + ' ' + g.runs[0] + ', ' + g.home + ' ' + g.runs[1];
    const body = B3.lib.page(view, route, title, when + ' · Final' + (g.inn !== 9 ? ' in ' + g.inn + ' innings' : ''));
    body.classList.add('arc-game');
    const top = B3.paper.card('arc-final');
    top.append(boxed(lineScore(L, S, g, g.box), 'arc-line-box'));
    const d = decisions(L, S, { W: g.decisions.W, L: g.decisions.L, SV: g.decisions.SV });
    if (d) top.append(d);
    body.append(top);
    if (!g.box) {
      top.append(el('p', 'muted arc-unkept', 'This game\'s box score isn\'t kept: the season keeps box scores for your team\'s games and every game of the last 7 days.'));
    } else {
      const wrap = el('div', 'arc-teams');
      for (const t of g.box.teams) {
        const c = el('section', 'card arc-side');
        const hd = el('h2', 'arc-side-h');
        hd.append(teamName(L, t.id));
        c.append(hd, boxed(battingTable(L, S, t)), notes(L, S, t), boxed(pitchingTable(L, S, t)));
        wrap.append(c);
      }
      body.append(wrap);
    }
    const o = others(L, S, g);
    if (o) body.append(o);
  }

  // ---- Transactions ----
  const KIND = { il: 'injuries', roster: 'roster', signings: 'signings' };
  const KIND_NAME = [['all', 'All'], ['il', 'Injured list'], ['roster', 'Call-ups and send-downs'], ['signings', 'Signings']];
  const PAGE = 100;
  function movesAddr(o) {
    const p = ['#/library/moves'];
    if (o.view === 'injuries') p.push('injuries');
    if (o.team) p.push('team', o.team);
    if (o.view !== 'injuries') { if (o.kind && o.kind !== 'all') p.push(o.kind); if (o.shuttle) p.push('shuttle'); }
    return p.join('/');
  }
  function parseMoves(parts) {
    const o = { view: 'moves', team: null, kind: 'all', shuttle: false };
    for (let i = 1; i < parts.length; i++) {
      const x = parts[i];
      if (x === 'injuries') o.view = 'injuries';
      else if (x === 'team' && parts[i + 1]) o.team = parts[++i].toUpperCase();
      else if (KIND[x]) o.kind = x;
      else if (x === 'shuttle') o.shuttle = true;
    }
    return o;
  }
  // The leading name in a move's words, linked to his page.
  function moveLine(L, S, m) {
    const li = el('li', 'arc-move');
    const t = L.byId(m.team);
    const tl = link('', '#/library/teams/' + m.team, 'arc-mteam');
    tl.title = t ? t.full : m.team;
    tl.append(chip(t && t.colors), el('span', null, m.team));
    const txt = el('span', 'arc-mtext');
    if (m.text.indexOf(m.name) === 0) txt.append(B3.lib.playerLink(L, S, m.id, m.name), m.text.slice(m.name.length));
    else txt.textContent = m.text;
    li.append(tl, txt);
    if (m.team === S.user) li.classList.add('me');
    return li;
  }
  function teamSelect(L, o) {
    const id = 'arc-team-sel';
    const sel = h('select', { id: id });
    sel.append(h('option', { value: '' }, 'All 30 teams'));
    for (const t of L.teams.slice().sort((a, b) => a.full.localeCompare(b.full))) {
      const op = h('option', { value: t.id }, t.full);
      if (t.id === o.team) op.selected = true;
      sel.append(op);
    }
    sel.addEventListener('change', () => B3.lib.go(movesAddr(Object.assign({}, o, { team: sel.value || null }))));
    return h('label', { for: id }, el('span', 'sr-only', 'Team'), sel);
  }
  function moves(view, route, F) {
    const L = F.league, S = F.season;
    const o = parseMoves(route.parts);
    const tname = o.team && L.byId(o.team) ? L.byId(o.team).full : null;
    const body = B3.lib.page(view, route, o.view === 'injuries' ? 'The injured list' : 'Transactions',
      o.view === 'injuries' ? 'Everyone hurt now' + (tname ? ' on the ' + tname : '') + ', soonest back first.' : 'The league\'s moves' + (tname ? ' for the ' + tname : '') + ', newest first.');
    body.append(B3.lib.views([['moves', 'Moves', movesAddr(Object.assign({}, o, { view: 'moves' }))],
      ['injuries', 'Injured now', movesAddr(Object.assign({}, o, { view: 'injuries' }))]], o.view, 'Transactions views'));
    const filters = el('div', 'lib-filters');
    filters.append(teamSelect(L, o));
    body.append(filters);
    if (o.view === 'injuries') { injuredList(body, L, S, o); return; }
    body.append(B3.lib.views(KIND_NAME.map(([k, n]) => [k, n, movesAddr(Object.assign({}, o, { kind: k }))]), o.kind, 'Kinds of moves'));
    const opts = { team: o.team, kind: KIND[o.kind] || 'all' };
    const list = Lb().moves(L, S, Object.assign({ shuttle: o.shuttle }, opts));
    const hidden = o.shuttle ? 0 : Lb().moves(L, S, Object.assign({ shuttle: true }, opts)).length - list.length;
    const sw = h('label', { class: 'arc-shuttle' });
    const cb = h('input', { type: 'checkbox' });
    cb.checked = o.shuttle;
    cb.addEventListener('change', () => B3.lib.go(movesAddr(Object.assign({}, o, { shuttle: cb.checked }))));
    sw.append(cb, 'Show the bullpen shuttle\'s routine trips');
    const sf = el('div', 'lib-filters');
    sf.append(sw, el('span', 'note', o.shuttle ? 'Shown.' : hidden + (hidden === 1 ? ' trip' : ' trips') + ' hidden. '), link('What is it?', '#/library/reference/rules/bullpen', 'arc-what'));
    body.append(sf);
    if (!list.length) { none(body, 'No moves yet.'); return; }
    const box = el('div', 'arc-moves');
    let shown = 0;
    let more = null;
    const fill = () => {
      const next = list.slice(shown, shown + PAGE);
      let day = shown ? list[shown - 1].day : null, ul = box.lastElementChild && box.lastElementChild.tagName === 'UL' ? box.lastElementChild : null;
      for (const m of next) {
        if (m.day !== day) {
          day = m.day;
          box.append(el('h3', 'arc-h3 arc-mday', B3.calendar.label(m.day, 'long')));
          ul = el('ul', 'list arc-mlist');
          box.append(ul);
        }
        ul.append(moveLine(L, S, m));
      }
      shown += next.length;
      if (more) more.remove();
      more = null;
      if (shown < list.length) {
        more = button('Show more (' + (list.length - shown) + ' older)', 'more-moves', fill, 'tbl-more');
        box.after(more);
      }
    };
    body.append(box);
    fill();
  }
  const LIST_NAME = { DTD: 'Day-to-day', IL10: '10-day IL', IL15: '15-day IL', IL60: '60-day IL' };
  function injuredList(body, L, S, o) {
    const rows = Lb().injured(L, S, o.team).map((x) => ({ id: x.id, name: x.name, mine: x.team === S.user,
      v: { team: x.team, pos: x.pos, what: x.text.replace(/\s*\([^)]*\)\s*$/, ''), list: LIST_NAME[x.list] || x.list,
        since: B3.calendar.label(x.since, 'md'), back: x.backLabel.replace(/^back /, '') } }));
    const cols = [{ k: 'name', label: 'Player', name: true }, { k: 'team', label: 'Team', text: true }, { k: 'pos', label: 'Pos', text: true },
      { k: 'what', label: 'Injury', text: true }, { k: 'list', label: 'List', text: true, ref: 'rules/injuries' },
      { k: 'since', label: 'Since', text: true }, { k: 'back', label: 'Back', text: true }];
    body.append(el('p', 'note lib-note', rows.length + (rows.length === 1 ? ' player' : ' players') + ' hurt now. Day-to-day players stay on the roster and sit a few days.'));
    body.append(B3.table.draw({ cols: cols, rows: rows, sort: null }, { limit: 0, label: 'The injured list', none: 'Nobody is hurt.' }));
  }

  // ---- The Reference ----
  const SHELF_NAME = { ratings: 'Ratings', stats: 'Stats', rules: 'Rules' };
  function refViews(cur) {
    return B3.lib.views([['', 'All, A–Z', '#/library/reference']].concat(B3.reference.SHELVES.map((s) => [s.k, s.name, '#/library/reference/' + s.k])), cur, 'Reference shelves');
  }
  function entryLink(e, withShelf) {
    const a = link('', '#/library/reference/' + e.addr, 'arc-entry');
    a.append(el('span', 'arc-entry-n', e.name));
    if (withShelf) a.append(el('span', 'arc-entry-s', SHELF_NAME[e.shelf]));
    a.append(el('span', 'arc-entry-l', e.short));
    return a;
  }
  function reference(view, route) {
    const R = B3.reference;
    const shelf = route.parts[1], id = route.parts[2];
    if (!shelf) {
      const body = B3.lib.page(view, route, 'Reference', 'What every rating, stat and rule means.');
      body.classList.add('arc-ref');
      body.append(B3.lib.refShelf());
      const az = el('section', 'arc-az');
      az.append(el('h2', 'lib-part', 'A–Z'));
      const groups = {};
      for (const e of R.all()) { const k = /[a-z]/i.test(e.name[0]) ? e.name[0].toUpperCase() : '#'; (groups[k] = groups[k] || []).push(e); }
      const jump = el('nav', 'arc-letters');
      jump.setAttribute('aria-label', 'Letters');
      const cols = el('div', 'arc-az-cols');
      for (const k of Object.keys(groups).sort()) {
        const a = link(k, '#/library/reference', 'arc-letter');
        a.addEventListener('click', (ev) => { ev.preventDefault(); const t = document.getElementById('arc-l-' + k); if (t) t.scrollIntoView({ block: 'start' }); });
        jump.append(a);
        const g = el('div', 'arc-az-g');
        g.append(h('h3', { class: 'arc-az-k', id: 'arc-l-' + k }, k));
        for (const e of groups[k]) g.append(entryLink(e, true));
        cols.append(g);
      }
      az.append(jump, cols);
      body.append(az);
      return;
    }
    if (!id) {
      const sh = R.SHELVES.find((s) => s.k === shelf);
      if (!sh) return refMissing(view, route);
      const body = B3.lib.page(view, route, sh.name, sh.line);
      body.classList.add('arc-ref');
      body.append(refViews(shelf));
      const list = el('div', 'arc-shelf-list');
      for (const e of R.shelf(shelf)) list.append(entryLink(e, false));
      body.append(list);
      return;
    }
    const e = R.get(shelf + '/' + id);
    if (!e) return refMissing(view, route);
    const body = B3.lib.page(view, route, e.name, e.short);
    body.classList.add('arc-ref');
    body.append(refViews(e.shelf));
    const c = B3.paper.card('arc-ref-entry');
    c.append(h('p', { class: 'arc-ref-text' }, e.text));
    const F = B3.franchise.get();
    const lv = F && e.shelf === 'stats' ? R.league(e.addr, Lb().day(F.league, F.season).C) : null;
    const facts = el('dl', 'arc-facts');
    const fact = (k, v) => { if (v) facts.append(el('dt', null, k), h('dd', null, v)); };
    fact('How it\'s figured', e.how);
    fact('What\'s good', e.good);
    if (lv) fact('The league this season', lv);
    if (facts.children.length) c.append(facts);
    if (e.ladder) {
      const tb = el('table', 'table arc-ladder');
      tb.setAttribute('aria-label', e.name + ': ' + e.ladder.stat + ' by rating');
      const bodyR = el('tbody');
      (e.ladder.levels || R.LADDER).forEach((lvl, i) => {
        const v = e.ladder.at[i];
        const txt = (v > 0 && e.id === 'arm' ? '+' : '') + String(v).replace('-', '−');
        bodyR.append(h('tr', { class: lvl === (e.ladder.avg || B3.ratings.AVG) ? 'avg' : null }, h('th', { scope: 'row' }, String(lvl)), h('td', null, txt)));
      });
      tb.append(h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'Rating'), h('th', { scope: 'col' }, e.ladder.stat + ' (' + e.ladder.unit + ')'))), bodyR);
      const lc = el('div', 'arc-ladder-box');
      lc.append(el('h2', 'card-title', 'The ladder: its own stat at each rating'), boxed(tb), el('p', 'note', e.ladder.avg === 60 ? 'Stamina\'s own scale: 60 is an average starter; relievers sit at about 20–30.'
        : '50 is an average big-leaguer; 30 and 70 the bottom and top 5%; the best real player reaches the high 80s, and 20 is the floor, where the worst sit.'));
      c.append(lc);
    }
    const linkList = (label, addrs) => {
      const xs = addrs.map((a) => R.get(a)).filter(Boolean);
      if (!xs.length) return;
      const p = el('p', 'lib-terms arc-see');
      p.append(el('span', 'label', label));
      for (const x of xs) p.append(link(x.name, '#/library/reference/' + x.addr, 'lib-term'));
      c.append(p);
    };
    linkList('Pairs with', e.pairs);
    linkList('See also', e.see);
    body.append(c);
    body.append(link('‹ All ' + SHELF_NAME[e.shelf].toLowerCase(), '#/library/reference/' + e.shelf, 'more'));
  }
  function refMissing(view, route) {
    const body = B3.lib.page(view, route, 'Reference');
    none(body, 'The Reference has no entry at ' + route.path + '.');
    body.append(link('The Reference ›', '#/library/reference', 'more'));
  }

  B3.lib.register('standings', standings);
  B3.lib.register('scores', scores);
  B3.lib.register('games', games);
  B3.lib.register('moves', moves);
  B3.lib.register('reference', reference);
  B3.lib.archive = { movesAddr: movesAddr, parseMoves: parseMoves };
})(typeof globalThis !== 'undefined' ? globalThis : this);
