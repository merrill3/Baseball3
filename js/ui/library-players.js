// The Library's Leaders and Players (M3 step 3.2 task 3, Session 57; docs/plan.md "Step 3.2", the page map in
// docs/look/library/notes.md). Every wording and layout is Claude's default.
//
//   #/library/leaders[/batting|/pitching][/UL|/DL|/all]   each category's top five as a card (the leader large, the next four
//                                         in a list, "Full table ›" to Players sorted by it); switches for kind and league
//   #/library/players[/<kind>/<set>/<options...>]          the sortable tables (B3.library.table): a kind switch, a set
//                                         switch, the filters (league, team, position, qualified, reserves), a count line
//   #/library/players/p<id>               a player's page: B3.libPages.player (js/ui/library-pages.js)
//
// Every sort and filter change replaces the address (B3.lib.go), so Back leaves the table for the page before it.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h } = B3.dom;

  // ---- Leaders ----
  // Each category in plain words (the short label stays beside it).
  const NAMES = {
    batting: { AVG: 'Batting average', OBP: 'On-base percentage', SLG: 'Slugging percentage', OPS: 'On-base plus slugging',
      OPSplus: 'Park-adjusted OPS', wOBA: 'Weighted on-base average', wRCplus: 'Weighted runs created', HR: 'Home runs',
      RBI: 'Runs batted in', R: 'Runs', H: 'Hits', '2B': 'Doubles', SB: 'Stolen bases', BB: 'Walks', WAR: 'Wins above replacement' },
    pitching: { ERA: 'Earned run average', ERAplus: 'Park-adjusted ERA', FIP: 'Fielding-independent pitching',
      WHIP: 'Walks and hits per inning', Kp: 'Strikeout rate', KBBp: 'Strikeouts minus walks', W: 'Wins', K: 'Strikeouts',
      ip: 'Innings pitched', QS: 'Quality starts', SV: 'Saves', HLD: 'Holds', WAR: 'Wins above replacement' }
  };
  const QUAL = { batting: 'Qualified: 3.1 PA a team game', pitching: 'Qualified: 1 IP a team game' };
  const SCOPES = [['all', 'All'], ['UL', 'United League'], ['DL', 'Diamond League']];
  const KINDS = [['both', 'Both'], ['batting', 'Batting'], ['pitching', 'Pitching']];

  function leadersHref(kind, scope) {
    return '#/library/leaders' + (kind !== 'both' ? '/' + kind : '') + (scope !== 'all' ? '/' + scope : '');
  }

  function leaderCard(L, S, c) {
    const card = el('section', 'card lp-cat' + (c.rate ? ' rate' : ''));
    card.dataset.cat = c.kind + '-' + c.k;
    const col = { k: c.k, dec: c.dec };
    const f = (v) => B3.library.fmt(col, v);
    card.append(h('h3', { class: 'lp-cat-name' }, el('span', null, NAMES[c.kind][c.k] || c.name), el('span', 'lp-cat-k', c.name)));
    // Ties in the table's order (by name), so "Full table ›" opens with the same player on top.
    const at = new Map();
    c.rows.forEach((r, i) => { if (!at.has(r.value)) at.set(r.value, i); });
    c.rows = c.rows.slice().sort((a, b) => at.get(a.value) - at.get(b.value) || (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
    const first = c.rows[0];
    if (!first) card.append(el('p', 'muted lp-none', c.rate ? 'Nobody qualifies yet.' : 'Nobody yet.'));
    else {
      const t = L.byId(first.team);
      const top = el('div', 'lp-top' + (first.team === S.user ? ' me' : ''));
      top.append(el('span', 'lp-big', f(first.value)),
        h('span', { class: 'lp-who' }, B3.table.chip(t && t.colors), B3.lib.playerLink(L, S, first.id, first.name), el('span', 'lp-tm', first.team)));
      card.append(top);
      const ol = h('ol', { class: 'lp-next', start: 2 });
      for (const r of c.rows.slice(1)) {
        const tt = L.byId(r.team);
        ol.append(h('li', { class: r.team === S.user ? 'me' : null },
          h('span', { class: 'lp-nm' }, B3.table.chip(tt && tt.colors), B3.lib.playerLink(L, S, r.id, B3.lib.short(r.name)), el('span', 'lp-tm', r.team)),
          el('b', null, f(r.value))));
      }
      card.append(ol);
    }
    const foot = el('div', 'lp-foot');
    if (c.rate) foot.append(el('span', 'lp-qual', QUAL[c.kind]));
    foot.append(link('Full table ›', '#/library/players/' + c.parts.join('/'), 'lp-full'));
    card.append(foot);
    return card;
  }

  function leadersPage(view, route, F) {
    const L = F.league, S = F.season;
    let kind = 'both', scope = 'all';
    for (const x of route.parts.slice(1)) {
      if (x === 'batting' || x === 'pitching') kind = x;
      else if (x === 'UL' || x === 'DL' || x === 'all') scope = x;
    }
    const body = B3.lib.page(view, route, 'Leaders', 'The top five in each category, with wins above replacement.');
    body.classList.add('lp');
    const ctl = el('div', 'lp-controls');
    ctl.append(B3.lib.views(KINDS.map(([k, t]) => [k, t, leadersHref(k, scope)]), kind, 'Batting or pitching'),
      B3.lib.views(SCOPES.map(([k, t]) => [k, t, leadersHref(kind, k)]), scope, 'League'));
    body.append(ctl);
    body.append(h('p', { class: 'note lib-note' }, 'Rate stats (averages, ERA and the like) count only the qualified, MLB\'s rule: 3.1 plate appearances or 1 inning pitched for each game his team has played. Your players are marked.'));
    const ld = B3.library.leaders(L, S, scope, 5);
    for (const k of kind === 'both' ? ['batting', 'pitching'] : [kind]) {
      const sec = el('section', 'lp-group');
      sec.dataset.kind = k;
      sec.append(el('h2', 'lp-group-name', k === 'batting' ? 'Batting' : 'Pitching'));
      const grid = el('div', 'lp-grid');
      for (const c of ld.cats.filter((x) => x.kind === k)) grid.append(leaderCard(L, S, c));
      sec.append(grid);
      body.append(sec);
    }
  }

  // ---- Players ----
  const KIND_NAMES = [['batting', 'Batting'], ['pitching', 'Pitching'], ['fielding', 'Fielding'], ['ratings', 'Ratings']];
  const SET_NAMES = { standard: 'Standard', advanced: 'Advanced', diagnostics: 'Diagnostics', hitters: 'Hitters', pitchers: 'Pitchers' };
  const FIELD = ['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
  function positions(o) {
    if (o.kind === 'pitching' || (o.kind === 'ratings' && o.set === 'pitchers')) return ['SP', 'RP'];
    if (o.kind === 'fielding') return FIELD.concat(['P']);
    return FIELD.concat(['DH']);
  }
  const href = (o) => '#/library/players/' + B3.library.tableParts(o).join('/');

  function select(name, value, items, onChange) {
    const id = 'lp-' + name;
    const s = h('select', { id: id, name: name });
    for (const it of items) {
      if (it.group) {
        const g = h('optgroup', { label: it.group });
        for (const [v, t] of it.items) g.append(h('option', { value: v }, t));
        s.append(g);
      } else s.append(h('option', { value: it[0] }, it[1]));
    }
    s.value = value || '';
    s.addEventListener('change', () => onChange(s.value || null));
    return s;
  }
  function check(name, text, on, onChange) {
    const box = h('input', { type: 'checkbox', id: 'lp-' + name, name: name });
    box.checked = !!on;
    box.addEventListener('change', () => onChange(box.checked));
    return h('label', { for: 'lp-' + name }, box, text);
  }
  const labelled = (text, ctl) => h('label', { class: 'lp-sel' }, el('span', 'lp-sel-k', text), ctl);

  function filters(L, S, o) {
    const go = (patch) => B3.lib.go(href(Object.assign({}, o, patch)));
    const wrap = el('div', 'lib-filters lp-filters');
    wrap.append(labelled('League', select('league', o.league, [['', 'Both leagues'], ['UL', 'United League'], ['DL', 'Diamond League']], (v) => {
      const t = o.team && L.byId(o.team);
      go({ league: v, team: t && v && t.league !== v ? null : o.team });
    })));
    const teams = B3.teams.LEAGUES.map((lg) => ({ group: lg.name,
      items: L.teams.filter((t) => t.league === lg.id).slice().sort((a, b) => a.full.localeCompare(b.full)).map((t) => [t.id, t.full]) }));
    wrap.append(labelled('Team', select('team', o.team, [['', 'All teams']].concat(teams), (v) => {
      const t = v && L.byId(v);
      go({ team: v, league: t && o.league && t.league !== o.league ? null : o.league });
    })));
    const ps = positions(o);
    wrap.append(labelled('Position', select('pos', ps.indexOf(o.pos) >= 0 ? o.pos : '', [['', 'All']].concat(ps.map((p) => [p, p])), (v) => go({ pos: v }))));
    if (o.kind === 'batting' || o.kind === 'pitching') wrap.append(check('qualified', 'Qualified only', o.qualified, (v) => go({ qualified: v })));
    if (o.kind === 'ratings') wrap.append(check('reserves', 'Include reserves', o.reserves, (v) => go({ reserves: v || null })));
    return wrap;
  }

  // The count line: "214 qualified hitters in the United League · sorted by OPS, highest first".
  function countLine(L, data, o) {
    const n = data.rows.length;
    const noun = o.kind === 'pitching' || (o.kind === 'ratings' && data.set === 'pitchers') ? ['pitcher', 'pitchers']
      : o.kind === 'fielding' ? ['fielder', 'fielders'] : ['hitter', 'hitters'];
    const t = o.team && L.byId(o.team);
    let s = n.toLocaleString('en-US') + ' ' + ((o.kind === 'batting' || o.kind === 'pitching') && o.qualified ? 'qualified ' : '') + noun[n === 1 ? 0 : 1];
    if (o.pos) s += o.kind === 'fielding' ? ' who played ' + o.pos : ' at ' + o.pos;
    if (t) s += ' on the ' + t.full; else if (o.league) s += ' in the ' + (o.league === 'UL' ? 'United' : 'Diamond') + ' League';
    if (o.kind === 'ratings') s += o.reserves ? ', reserves included' : ' on 26-man rosters and injured lists';
    const c = data.cols.find((x) => x.k === data.sort) || data.cols[0];
    const up = !!(c.low || c.name || c.text) !== !!data.asc;
    const dir = c.name || c.text ? (up ? 'A to Z' : 'Z to A') : (up ? 'lowest first' : 'highest first');
    return s + ' · sorted by ' + (c.name ? 'name' : c.label) + ', ' + dir;
  }

  // One sentence on what the diagnostics are, with "?" links to their Reference entries.
  function diagNote(kind) {
    const q = (text, ref) => { const a = link(text, '#/library/reference/stats/' + ref, 'lp-ref'); return a; };
    const p = el('p', 'note lib-note lp-diag');
    if (kind === 'pitching') {
      p.append('What batters did against him, pitch by pitch: how often they ', q('squared the ball up', 'squared-up'), ', how often they ',
        q('chased pitches that looked like strikes', 'strike-looking-chase'), ', and the ', q('run value of their swing decisions', 'swing-decision-run-value'),
        '. These show a pitcher\'s stuff more directly than his season line.');
    } else {
      p.append('How he hits, pitch by pitch: how often he ', q('squares the ball up', 'squared-up'), ', how often he ',
        q('chases pitches that look like strikes', 'strike-looking-chase'), ', the ', q('spread of his launch angles', 'launch-angle-spread'),
        ' and the ', q('run value of his swing decisions', 'swing-decision-run-value'), '. These show his ratings more directly than his season line.');
    }
    return p;
  }

  function fallbackPlayer(view, route, F) {
    const w = B3.library.who(F.league, F.season, route.parts[1]);
    const body = B3.lib.page(view, route, w ? w.p.name : 'Player not found', w ? B3.library.posOf(w.p) + ', ' + w.team : null);
    const c = B3.paper.card('placeholder');
    c.append(el('p', null, 'The player page comes with step 3.2\'s task 4.'), link('Back to the tables ›', '#/library/players', 'more'));
    body.append(c);
  }

  function playersPage(view, route, F) {
    if (/^p\d+$/.test(route.parts[1] || '')) {
      return B3.libPages && B3.libPages.player ? B3.libPages.player(view, route, F) : fallbackPlayer(view, route, F);
    }
    const L = F.league, S = F.season;
    const o = B3.library.parseTable(route.parts.slice(1));
    const body = B3.lib.page(view, route, 'Players', 'Every player in sortable tables. Press a column to sort; press again to flip.');
    body.classList.add('lp');
    const ctl = el('div', 'lp-controls');
    // Changing the kind keeps the league and team (the position and sort belong to a kind); changing the set keeps the filters.
    ctl.append(B3.lib.views(KIND_NAMES.map(([k, t]) => [k, t, href({ kind: k, league: o.league, team: o.team })]), o.kind, 'Kind of table'));
    const sets = B3.library.SETS[o.kind];
    if (sets.length > 1) {
      ctl.append(B3.lib.views(sets.map((k) => [k, SET_NAMES[k] || k, href(Object.assign({}, o, { set: k, sort: null, asc: null,
        pos: o.kind === 'ratings' ? null : o.pos }))]), o.set, 'Columns'));
    }
    body.append(ctl, filters(L, S, o));
    const data = B3.library.table(L, S, o);
    if (o.set === 'diagnostics') body.append(diagNote(o.kind));
    if (o.kind === 'fielding') body.append(h('p', { class: 'note lib-note' }, 'Each line is his total at every position he played, most innings first. Fielding runs come from WAR; framing is for catchers.'));
    body.append(h('p', { class: 'lp-count', 'aria-live': 'polite' }, countLine(L, data, o)));
    const what = (o.kind === 'ratings' ? 'Ratings, ' + data.set : o.kind[0].toUpperCase() + o.kind.slice(1) + ', ' + data.set);
    body.append(B3.table.draw(data, {
      label: what,
      none: o.qualified ? 'Nobody qualifies with these filters. Untick "Qualified only" to see everyone.' : 'Nobody with these filters.',
      onSort: (k, flip) => B3.lib.go(href(Object.assign({}, o, { sort: k, asc: flip })))
    }));
  }

  B3.lib.register('leaders', leadersPage);
  B3.lib.register('players', playersPage);
  B3.libPlayers = { NAMES: NAMES, leadersHref: leadersHref, countLine: countLine };
})(typeof globalThis !== 'undefined' ? globalThis : this);
