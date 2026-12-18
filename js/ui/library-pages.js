// The Library's player page, team pages and Teams (M3 step 3.2 task 4, Session 57; docs/plan.md "Step 3.2", the page map in
// docs/look/library/notes.md). Draws what B3.library.player and B3.library.team give, on the Library's paper page
// (B3.lib.page); a team page's header wears that team's colors (the notes' decision 11). Every wording and layout is Claude's
// default.
//
//   B3.libPages.player(view, route, F)       a player's page, #/library/players/<id> (the 'players' subject calls it for an id)
//   B3.libPages.ovr(overall, potential, size)  the overall and potential: 'cell' (default: '47 ▸ 62', or '57' when he is at
//                                            or past his best) or 'full' (the player page's block). One small function so it
//                                            can become the one shared drawing of potential (M6, docs/look/develop/notes.md)
//   B3.libPages.pitchCard(card, zone)         a pitcher's pitch card (R2.1e; R2.1g the chart's look): B3.library.player's card drawn,
//                                             with its chart and legend (zone, optional: this season's shares for the legend's usage)
//   B3.libPages.roster(container, roster, opts)  the roster read-only (B3.library.team().roster): the lineup by position, the
//                                            bench, the rotation, the bullpen with roles, the injured list, the reserves.
//                                            opts: { reserves (false leaves them out) }
//   Teams: #/library/teams (/batting or /pitching, then /standard or /advanced, by-<col>, asc); a team's page:
//   #/library/teams/<ID> (/roster, /schedule, /stats with B3.library.tableParts' options after it)
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h } = B3.dom;
  const chip = (c, cls) => B3.table.chip(c, cls);

  // ---- Small helpers ----
  const MINUS = '−';
  const signed = (v, dec) => (v === null || v === undefined || !isFinite(v) ? '–' : (v > 0 ? '+' : v < 0 ? MINUS : '') + Math.abs(v).toFixed(dec || 0));
  const cap = (s) => (s ? s[0].toUpperCase() + s.slice(1) : '');
  const RATING_NAME = { contact: 'Contact', barrel: 'Barrel', launch: 'Launch', rawPower: 'Raw power', vision: 'Vision',
    discipline: 'Discipline', speed: 'Speed', baserunning: 'Baserunning', range: 'Range', hands: 'Hands', arm: 'Arm', framing: 'Framing', gameCalling: 'Game calling',
    velocity: 'Velocity', command: 'Command', stamina: 'Stamina', spin: 'Spin', extension: 'Extension', craftiness: 'Craftiness',
    batControl: 'Bat control' };
  const GROUP_NAME = { hitting: 'Hitting', running: 'Running', defense: 'Defense', pitching: 'Pitching' };
  const TENDENCY = { aggressiveness: 'Aggressiveness', swingPath: 'Swing path', armSlot: 'Arm slot' };
  const ROLE = { CL: 'Closer', SU: 'Setup', MR: 'Middle relief', LR: 'Long relief' };
  const card = (cls, title) => B3.paper.card('lp-card' + (cls ? ' ' + cls : ''), title);
  const pLink = (id, name) => link(name, '#/library/players/' + id, 'plink');
  const refLink = (text, ref) => link(text, '#/library/reference/' + ref, 'lp-ref');
  const qMark = (ref, what) => { const q = link('?', '#/library/reference/' + ref, 'lp-q'); q.setAttribute('aria-label', 'What is ' + what + '?'); return q; };
  function teamA(L, id, full) {
    const t = L.byId(id);
    const a = link('', '#/library/teams/' + id, 'lp-team');
    a.append(chip(t ? t.colors : null), t ? (full ? t.full : id) : id);
    return a;
  }
  // A one-row (or few-row) table drawn by the shared table, so its formats and "?" links match the Library's tables.
  // A one-line table; with kind and set (advanced, diagnostics) shaded against the league as the Library's tables are (owner's
  // request, Session 61), its key drawn once a card by the caller.
  function mini(cols, rows, label, kind, set) {
    const F = B3.franchise.get();
    const scale = kind && F ? B3.library.scale(F.league, F.season, kind, set) : null;
    const box = B3.table.draw({ cols: cols, rows: rows, sort: null, scale: scale }, { rowHref: () => null, limit: 0, label: label, key: false, ref: false }); // the card's title has the one "?"
    box.classList.add('lp-mini');
    return box;
  }
  const colsOf = (kind, set, drop) => B3.library.COLS[kind][set].filter((c) => !c.name && c.k !== 'team' && c.k !== 'pos' && (drop || []).indexOf(c.k) < 0);
  const nameCol = (label) => ({ k: 'name', label: label, name: true, ref: null });

  // ---- The overall and potential ----
  // Potential is his expected best overall (B3.overall); it shows only when it is above his overall now (Claude's default:
  // a player at or past his best shows the overall alone, as M6's "one look of potential" does for one at his peak).
  function ovr(overall, potential, size) {
    const up = potential !== null && potential !== undefined && overall !== null && potential > overall;
    if (size === 'full') {
      const box = el('div', 'lp-ovr');
      const a = el('div', 'lp-ovr-n');
      a.append(el('span', 'lp-big', overall === null ? '–' : String(overall)), refLink('Overall', 'stats/overall'));
      box.append(a);
      const b = el('div', 'lp-ovr-n lp-pot');
      if (up) b.append(el('span', 'lp-big', String(potential)), refLink('Potential', 'stats/potential'));
      else b.append(el('span', 'lp-pot-w', 'At or past peak'), refLink('Potential', 'stats/potential'));
      box.append(b);
      box.append(scale(overall, up ? potential : null));
      return box;
    }
    const s = el('span', 'lp-ovc');
    s.textContent = overall === null || overall === undefined ? '–' : up ? overall + ' ▸ ' + potential : String(overall);
    if (up) s.title = 'Overall ' + overall + ', potential ' + potential;
    return s;
  }
  // The overall on the 20-99 scale with its potential as a tick (the marks: 50 an average regular, 70 an all-star).
  function scale(o, pot) {
    const pos = (v) => Math.max(0, Math.min(100, (v - 20) / 79 * 100)) + '%';
    const s = el('div', 'lp-scale');
    const f = el('span', 'lp-scale-f');
    f.style.width = pos(o);
    s.append(f);
    if (pot !== null) { const t = el('span', 'lp-scale-pot'); t.style.left = pos(pot); s.append(t); }
    for (const [v, w] of [[50, 'average regular'], [70, 'all-star']]) { const m = el('span', 'lp-scale-m'); m.style.left = pos(v); m.title = v + ': ' + w; s.append(m); }
    const k = el('div', 'lp-scale-k');
    k.append(el('span', null, '20'), el('span', 'lp-k50', '50 regular'), el('span', 'lp-k70', '70 all-star'), el('span', null, '99'));
    const w = el('div', 'lp-scale-w');
    w.append(s, k);
    for (const [cls, v] of [['lp-k50', 50], ['lp-k70', 70]]) k.querySelector('.' + cls).style.left = pos(v);
    return w;
  }
  // One rating as a bar on the 20-99 scale, the league's average marked (B3.ratings.AVG, 50; avg: a rating on a scale of its own,
  // Stamina's 60).
  function bar(name, value, ref, avg) {
    const A = avg || B3.ratings.AVG;
    const row = el('div', 'lp-bar');
    row.append(ref ? refLink(name, ref) : el('span', 'lp-bar-n', name));
    const track = el('span', 'lp-track');
    const fill = el('span', 'lp-fill' + (value >= A ? ' up' : ''));
    fill.style.width = Math.max(2, Math.min(100, (value - 1) / 98 * 100)) + '%'; // the 1-99 scale (R2.0b)
    const mark = el('span', 'lp-avg');
    mark.style.left = ((A - 1) / 98 * 100) + '%';
    track.append(fill, mark);
    row.append(track, el('b', 'lp-bar-v', value === null || value === undefined ? '–' : String(value)));
    return row;
  }

  // ---- The player page ----
  function player(view, route, F) {
    const L = F.league, S = F.season, id = route.parts[1];
    const P = B3.library.player(L, S, id);
    if (!P) {
      const body = B3.lib.page(view, route, 'No such player');
      const c = card('placeholder');
      c.append(el('p', null, 'The league has no player ' + id + '.'), link('Every player ›', '#/library/players', 'more'));
      body.append(c);
      return;
    }
    const posName = P.pos === 'SP' ? 'Starting pitcher' : P.pos === 'RP' ? 'Relief pitcher' : cap(P.posName);
    const body = B3.lib.page(view, route, P.name, null, { team: P.team, head: (head) => {
      const line = el('p', 'page-sub lp-line');
      const bits = [posName + (P.cross ? ' (also ' + P.cross + ')' : ''), teamA(L, P.team, true), 'age ' + P.age,
        'bats ' + P.bats + ', throws ' + P.throws, P.country];
      bits.forEach((b, i) => { if (i) line.append(el('span', 'lp-dot', ' · ')); line.append(b); });
      head.append(line);
      const st = P.status === 'il' ? 'On the injured list' : P.status === 'reserves' ? 'In the reserves' : P.injury ? 'Day-to-day' : null;
      if (st) head.append(el('p', 'page-sub lp-status', st + (P.injury ? ': ' + P.injury.text + (P.injury.season ? '' : ', back ' + B3.calendar.label(P.injury.back, 'md')) : '')));
    } });
    body.classList.add('lp');
    const links = el('p', 'lp-links');
    links.append(link('The ' + L.byId(P.team).name + ' ›', '#/library/teams/' + P.team, 'more'));
    if (P.mine) links.append(link('Manage Team ›', '#/manage', 'more'));
    body.append(links);

    const grid = el('div', 'cards lp-cards');
    // The overall and potential.
    const oc = card('lp-o', 'Overall and potential');
    oc.append(ovr(P.overall, P.potential, 'full'));
    grid.append(oc);
    // The ratings in groups.
    const rc = card('lp-r', 'Ratings');
    for (const g of P.groups) {
      rc.append(el('h3', 'lp-h3', GROUP_NAME[g.name] || cap(g.name)));
      for (const r of g.ratings) {
        const b = bar(RATING_NAME[r.k] || r.k, r.value, r.ref, null);
        if (r.rollup) { b.classList.add('lp-roll'); b.title = 'A rollup of Contact, Barrel and Launch, not a rating of its own'; }
        rc.append(b);
      }
    }
    rc.append(el('p', 'note lp-scale-note', 'The 1–99 scale: 50 is the league\'s average (the mark on each bar), 20 about the worst big leaguer.' +
      (P.groups.some((g) => g.ratings.some((r) => r.rollup)) ? ' Bat control (in italics) sums up Contact, Barrel and Launch; it isn\'t a rating of its own.' : '')));
    // Tendencies: styles, not ratings.
    const tk = Object.keys(P.tendencies || {});
    if (tk.length) {
      rc.append(el('h3', 'lp-h3', 'Tendencies'));
      const dl = el('dl', 'lp-kv');
      for (const k of tk) dl.append(el('dt', null, TENDENCY[k] || cap(k)), el('dd', null, String(P.tendencies[k])));
      rc.append(dl);
    }
    grid.append(rc);
    // The Arsenal numbers and each pitch.
    if (P.arsenal) {
      const ac = card('lp-a', 'Arsenal');
      const A = P.arsenal;
      for (const [k, n] of [['arsenal', 'Arsenal'], ['fastball', 'Fastball'], ['breaking', 'Breaking'], ['offspeed', 'Off-speed']]) ac.append(bar(n, A[k], 'ratings/arsenal'));
      const hh = el('h3', 'lp-h3', 'Pitches ');
      hh.append(qMark('stats/pitch-types', 'a pitch type'));
      ac.append(hh);
      for (const pc of A.pitches) ac.append(bar(cap(pc.name), pc.mastery, null));
      grid.append(ac);
    }
    // WAR and its parts.
    const wc = card('lp-w');
    const wh = el('h2', 'card-title', 'Wins above replacement ');
    wh.append(qMark('stats/war', 'WAR'));
    wc.append(wh);
    if (P.war.bat || P.war.pit) {
      wc.append(h('p', { class: 'lp-war' }, el('span', 'lp-big', signed(P.war.total, 1)), el('span', 'muted', ' WAR this season')));
      const dl = el('dl', 'lp-kv lp-num');
      const row = (label, v) => dl.append(el('dt', null, label), el('dd', null, v)); // one "?" a card, in its title (Session 61)
      const wb = P.war.bat;
      if (wb) {
        if (P.war.pit) dl.append(el('dt', 'lp-sub', 'As a hitter, in runs'), el('dd', 'lp-sub', signed(wb.war, 1) + ' WAR'));
        row('Batting', signed(wb.batting, 1));
        row('Baserunning', signed(wb.bsr, 1), 1, 'stats/baserunning-runs');
        row('Fielding', signed(wb.fld, 1), 1, 'stats/fielding-runs');
        if (wb.frame) row('Framing', signed(wb.frame, 1), 1, 'stats/framing-runs');
        row('Position', signed(wb.pos, 1));
        row('League', signed(wb.lg, 1));
        row('Replacement', signed(wb.repl, 1));
      }
      const wp = P.war.pit;
      if (wp) {
        if (wb) dl.append(el('dt', 'lp-sub', 'As a pitcher'), el('dd', 'lp-sub', signed(wp.war, 1) + ' WAR'));
        row('Innings', B3.box.ip(Math.round(wp.IP * 3)));
        row('FIP', B3.library.fmt({ dec: 2 }, wp.FIP), 2, 'stats/fip');
      }
      wc.append(dl);
      wc.append(el('p', 'note', wb && !wp ? 'Each part in runs against an average player; about ten runs make a win.' : 'Pitchers\' WAR is figured from FIP and innings.'));
    } else wc.append(el('p', 'muted', 'No WAR yet: no games played this season.'));
    grid.append(wc);
    body.append(grid);
    if (P.card) body.append(pitchCard(P.card, P.zone));

    // This season's line.
    const yr = String(B3.calendar.date(0).y);
    const sc = card('lp-season', 'This season');
    sc.querySelector('.card-title').append(' ', qMark('stats', 'these stats'));
    if (!P.batting && !P.pitching) sc.append(el('p', 'muted', 'No games played this season.'));
    else sc.append(B3.table.key()); // the advanced lines are shaded (Session 61)
    if (P.batting) {
      const v = Object.assign({}, P.batting.line, P.batting.rate, { WAR: P.war.bat ? P.war.bat.war : null, bsr: P.war.bat ? P.war.bat.bsr : null });
      sc.append(el('h3', 'lp-h3', 'Batting' + (P.batting.qualified ? '' : ' (not qualified)')));
      sc.append(mini([nameCol('Year')].concat(colsOf('batting', 'standard')), [{ id: id, name: yr, v: v }], 'Batting, standard'));
      sc.append(mini([nameCol('Year')].concat(colsOf('batting', 'advanced')), [{ id: id, name: yr, v: v }], 'Batting, advanced', 'batting', 'advanced'));
    }
    if (P.pitching) {
      const v = Object.assign({}, P.pitching.line, P.pitching.rate, { ip: P.pitching.rate.ip, WAR: P.war.pit ? P.war.pit.war : null });
      sc.append(el('h3', 'lp-h3', 'Pitching' + (P.pitching.qualified ? '' : ' (not qualified)')));
      sc.append(mini([nameCol('Year')].concat(colsOf('pitching', 'standard')), [{ id: id, name: yr, v: v }], 'Pitching, standard'));
      sc.append(mini([nameCol('Year')].concat(colsOf('pitching', 'advanced')), [{ id: id, name: yr, v: v }], 'Pitching, advanced', 'pitching', 'advanced'));
    }
    if (P.fielding && P.fielding.byPos.length) {
      sc.append(el('h3', 'lp-h3', 'Fielding'));
      const fc = B3.library.COLS.fielding.standard.filter((c) => ['G', 'inn', 'PO', 'A', 'E', 'FPCT'].indexOf(c.k) >= 0);
      const rows = P.fielding.byPos.map((f) => ({ id: f.pos, name: f.pos, v: f }));
      sc.append(mini([nameCol('Pos')].concat(fc), rows, 'Fielding by position'));
    }
    body.append(sc);

    // The diagnostics.
    if (P.diag.bat || P.diag.pit) {
      const dc = card('lp-diag', 'Diagnostics');
      dc.querySelector('.card-title').append(' ', qMark('stats', 'these stats'));
      dc.append(el('p', 'note', 'How the swings and the contact went, pitch by pitch' + (P.diag.pit ? '; as a pitcher, what batters did.' : '.')), B3.table.key());
      if (P.diag.bat) {
        if (P.diag.pit) dc.append(el('h3', 'lp-h3', 'As a hitter'));
        dc.append(mini([nameCol('Year')].concat(colsOf('batting', 'diagnostics')), [{ id: id, name: yr, v: P.diag.bat }], 'Diagnostics', 'batting', 'diagnostics'));
      }
      if (P.diag.pit) {
        dc.append(el('h3', 'lp-h3', 'Batters against'));
        dc.append(mini([nameCol('Year')].concat(colsOf('pitching', 'diagnostics')), [{ id: id, name: yr, v: P.diag.pit }], 'Diagnostics against', 'pitching', 'diagnostics'));
      }
      body.append(dc);
    }
    if (P.zone) body.append(zoneCard(P.zone));

    // Injuries and moves.
    const two = el('div', 'cards');
    const ic = card('lp-injuries', 'Injuries this season');
    if (P.injuries.length) {
      const ul = el('ul', 'list');
      for (const x of P.injuries.slice().reverse()) ul.append(h('li', null, el('span', 'when', B3.calendar.label(x.day, 'md')), x.text));
      ic.append(ul);
    } else ic.append(el('p', 'muted', 'None.'));
    const mc = card('lp-moves', 'Moves this season');
    if (P.moves.length) {
      const ul = el('ul', 'list');
      for (const m of P.moves) ul.append(h('li', null, el('span', 'when', B3.calendar.label(m.day, 'md')), chip(L.byId(m.team).colors), m.text));
      mc.append(ul);
    } else mc.append(el('p', 'muted', 'None.'));
    two.append(ic, mc);
    body.append(two);
    body.append(el('p', 'note lp-later', 'Form, career and contract come later (M6, M7).'));
  }

  // ---- The pitch card (R2.1e, docs/overhaul/phase2-r21.md section 2; B3.pitchCard) ----
  // The pitcher's Spin, Extension and Arm slot; each pitch's speed, spin and shape (Ride, Break, Gyro) with its Mastery; the movement chart
  // and his arm angle beside it. The layout, wording and colors are Claude's defaults; the chart's form is the owner's (Dec 12).
  const NS = 'http://www.w3.org/2000/svg';
  const fix1 = (v) => (v < 0 ? MINUS : '') + Math.abs(v).toFixed(1);
  function pitchCard(C, Z) {
    const c = card('lp-pc', 'Pitch card ');
    c.querySelector('.card-title').append(qMark('ratings/movement', 'movement'));
    const facts = el('dl', 'lp-pc-facts');
    const fact = (label, ref, value, sub) => {
      const d = el('div', 'lp-pc-fact');
      const dt = el('dt');
      dt.append(refLink(label, ref));
      const dd = el('dd', null, value);
      if (sub) dd.append(el('span', 'lp-pc-sub', ' ' + sub));
      d.append(dt, dd);
      facts.append(d);
    };
    fact('Spin', 'ratings/spin', String(C.spin));
    fact('Extension', 'ratings/extension', C.extension.ft.toFixed(1) + ' ft', '(' + C.extension.rating + ')');
    fact('Arm slot', 'ratings/tendencies', C.slot.name, C.slot.angle + '°');
    c.append(facts);

    // Each pitch: one row, its color dot the chart's key.
    const tb = el('table', 'table lp-pt');
    tb.setAttribute('aria-label', 'Pitches');
    const th = (text, title, cls) => { const x = h('th', { class: cls || '' }, text); if (title) x.title = title; return x; };
    tb.append(h('thead', null, h('tr', null, th('Pitch', null, 'l'), th('mph', 'Release speed, mph'), th('rpm', 'Spin rate, revolutions a minute'),
      th('Ride', 'Induced vertical break, inches: rise against a pitch with no spin'), th('Break', 'Horizontal break, inches to the arm side (minus: to the glove side)'),
      th('Gyro', 'The share of this pitcher\'s spin on the pitch that does not move the ball'), th('Mastery', 'The pitch\'s Mastery, 1-99'))));
    const tbody = el('tbody');
    for (const x of C.pitches) {
      const name = el('th', 'l lp-pt-n');
      name.scope = 'row';
      name.append(el('span', 'lp-pc-dot lp-pc-' + x.code), cap(x.name));
      tbody.append(h('tr', null, name, el('td', null, x.speed.toFixed(1)), el('td', null, x.rpm.toLocaleString('en-US')),
        el('td', null, fix1(x.ride)), el('td', null, fix1(x.brk)), el('td', null, x.gyro + '%'), el('td', 'lp-pt-m', x.mastery === null ? '–' : String(x.mastery))));
    }
    tb.append(tbody);
    const sc = el('div', 'scroller');
    sc.append(tb);
    c.append(sc);
    c.append(el('p', 'note', 'Ride is rise against a pitch with no spin; Break is to the arm side (minus: the glove side); both in inches, ' +
      'in an average park. Gyro is the spin that doesn\'t move the ball. A Stuff grade comes later.'));

    // The movement chart (R2.1g: bigger, the season's cloud a pitch, the arm angle inset) and its legend under it.
    const chart = el('figure', 'lp-mv lp-mv-chart');
    chart.append(movementSvg(C));
    chart.append(legend(C, Z));
    chart.append(el('figcaption', 'note', 'Movement from the catcher\'s view: each small dot one throw from a season\'s sample of ' + B3.pitchCard.SAMPLE +
      ' a pitch, the hatched patch the league\'s usual range for that pitch. Tap a pitch for its spin and shape.'));
    c.append(chart);
    return c;
  }
  // The legend under the chart (R2.1g, owner's choice, Dec 12: it replaces the wide table on a phone): one column a pitch with its color
  // pill, name, usage, speed and the league's speed for its type; a tap opens rpm, Ride, Break, Gyro and Mastery below. The full
  // table stays on a desktop (CSS). Usage is this season's share when he has thrown, else his usual mix (Claude's default).
  function legend(C, Z) {
    const box = el('div', 'lp-mv-leg');
    const grid = el('div', 'lp-mv-lg-cols');
    grid.setAttribute('role', 'group');
    grid.setAttribute('aria-label', 'Pitches on the chart');
    const panel = el('div', 'lp-mv-more');
    panel.hidden = true;
    panel.setAttribute('aria-live', 'polite');
    const season = {};
    if (Z && Z.n > 0 && Z.types) for (const t of Z.types) season[t.code] = 100 * t.share;
    const thrown = Object.keys(season).length > 0;
    let open = null;
    const show = (x, b) => {
      for (const o of grid.children) o.setAttribute('aria-expanded', 'false');
      if (open === x.code) { open = null; panel.hidden = true; panel.replaceChildren(); return; }
      open = x.code;
      b.setAttribute('aria-expanded', 'true');
      const dl = el('dl', 'lp-mv-more-l');
      const row = (k, v, title) => { const d = el('div'); const dt = el('dt', null, k); if (title) dt.title = title; d.append(dt, el('dd', null, v)); dl.append(d); };
      row('rpm', x.rpm.toLocaleString('en-US'), 'Spin rate, revolutions a minute');
      row('Ride', fix1(x.ride) + ' in', 'Induced vertical break: rise against a pitch with no spin');
      row('Break', fix1(x.brk) + ' in', 'Horizontal break to the arm side (minus: to the glove side)');
      row('Gyro', x.gyro + '%', 'The share of this pitcher\'s spin on the pitch that does not move the ball');
      row('Mastery', x.mastery === null ? '–' : String(x.mastery), 'The pitch\'s Mastery, 1-99');
      const head = el('p', 'lp-mv-more-h');
      head.append(el('span', 'lp-mv-pill lp-pc-' + x.code), cap(x.name));
      panel.replaceChildren(head, dl);
      panel.hidden = false;
    };
    for (const x of C.pitches) {
      const use = thrown ? (season[x.code] || 0) : x.use;
      const b = h('button', { type: 'button', class: 'lp-mv-col lp-pc-' + x.code });
      b.setAttribute('aria-expanded', 'false');
      b.setAttribute('aria-label', cap(x.name) + ': ' + Math.round(use) + '% of pitches, ' + x.speed.toFixed(1) + ' mph' +
        (x.lgSpeed === null ? '' : ', league ' + x.lgSpeed.toFixed(1)) + '. Show spin and shape');
      const nm = el('span', 'lp-mv-col-n');
      nm.append(el('span', 'lp-mv-pill'), cap(x.name));
      b.append(nm, el('span', 'lp-mv-col-u', Math.round(use) + '%'), el('span', 'lp-mv-col-s', x.speed.toFixed(1) + ' mph'),
        el('span', 'lp-mv-col-l', x.lgSpeed === null ? '' : 'Lg ' + x.lgSpeed.toFixed(1)));
      b.addEventListener('click', () => show(x, b));
      grid.append(b);
    }
    box.append(grid, panel);
    box.append(el('p', 'lp-mv-leg-k', (thrown ? 'Usage this season' : 'Usual mix') + ' · the pitcher\'s speed · league average for the type'));
    return box;
  }
  // The chart (owner's choice, Dec 12: circular, rings at 6, 12, 18 and 24 in, crosshairs, rise up and drop down, from the catcher's
  // view, both hands drawn as they move, toward first and third base labelled). R2.1g (owner's choice, Dec 12: "as good as Savant's",
  // in Diamond Dash's own style): each pitch a translucent cloud of its season sample, no codes on the chart; the league's mark a fine
  // hatch in the type's color (no outline, no center); rings solid at 12 and 24, dashed at 6 and 18, inch labels on the axes; the
  // direction line across the top, More rise and More drop at the left edge; the arm angle inset in the lower right corner. Sizes are
  // Claude's defaults.
  let chartSeq = 0;
  function movementSvg(C) {
    const S = 6, R = 24 * S, MX = 44, TOP = 38, BOT = 40, cx = MX + R, cy = TOP + R, W = 2 * (R + MX), H = TOP + 2 * R + BOT;
    const uid = 'lpmv' + (++chartSeq);
    const svg = document.createElementNS(NS, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.setAttribute('class', 'lp-mv-svg');
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', 'Pitch movement from the catcher\'s view: ' + C.pitches.map((x) => cap(x.name) + ' ' + fix1(x.ride) + ' in ride, ' + fix1(x.brk) + ' in break').join('; ') +
      '. Arm angle ' + C.slot.angle + ' degrees, ' + C.slot.name + '.');
    const mk = (tag, attrs, text, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; (parent || svg).append(e); return e; };
    // A fine diagonal hatch per type (the type's color comes from the class on the pattern, since a pattern draws in its own place).
    const defs = mk('defs', {});
    for (const l of C.league) {
      const pt = mk('pattern', { id: uid + '-' + l.code, class: 'lp-pc-' + l.code, patternUnits: 'userSpaceOnUse', width: 5, height: 5, patternTransform: 'rotate(45)' }, null, defs);
      mk('line', { x1: 0, y1: 0, x2: 0, y2: 5, class: 'lp-mv-hatch' }, null, pt);
    }
    mk('circle', { cx: cx, cy: cy, r: R, class: 'lp-mv-bg' });
    // A point inside the chart: at most 26 inches out, so a big breaker stays on the paper.
    const at = (x, y) => { const d = Math.hypot(x, y), k = d > 26 ? 26 / d : 1; return [cx + x * k * S, cy - y * k * S]; };
    for (const l of C.league) {
      const [x, y] = at(l.x, l.y);
      mk('ellipse', { cx: x, cy: y, rx: l.sx * S, ry: l.sy * S, class: 'lp-mv-lg', fill: 'url(#' + uid + '-' + l.code + ')' });
    }
    for (const r of B3.pitchCard.RINGS) mk('circle', { cx: cx, cy: cy, r: r * S, class: 'lp-mv-ring' + (r % 12 ? ' dash' : '') });
    mk('line', { x1: cx - R, x2: cx + R, y1: cy, y2: cy, class: 'lp-mv-axis' });
    mk('line', { x1: cx, x2: cx, y1: cy - R, y2: cy + R, class: 'lp-mv-axis' });
    // The clouds: a small dot a throw.
    for (const p of C.pitches) {
      const g = mk('g', { class: 'lp-mv-cloud lp-pc-' + p.code });
      const pts = p.sample && p.sample.length ? p.sample : [[p.x, p.y]];
      for (const s of pts) { const [x, y] = at(s[0], s[1]); mk('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: 2.6, class: 'lp-mv-dot' }, null, g); }
    }
    // Inch labels over the clouds, with a paper halo: under the horizontal axis on both sides, right of the vertical axis going up.
    const lab = mk('g', { class: 'lp-mv-rts', 'aria-hidden': 'true' });
    for (const r of B3.pitchCard.RINGS) {
      mk('text', { x: cx - r * S, y: cy + 13, class: 'lp-mv-rt mid' }, r + '″', lab);
      mk('text', { x: cx + r * S, y: cy + 13, class: 'lp-mv-rt mid' }, r + '″', lab);
      mk('text', { x: cx + 4, y: cy - r * S + 12, class: 'lp-mv-rt' }, r + '″', lab);
    }
    mk('text', { x: cx, y: 16, class: 'lp-mv-lab mid' }, '◄ Toward 3B · Toward 1B ►');
    mk('text', { x: 4, y: TOP + 8, class: 'lp-mv-lab' }, '▲ More rise');
    mk('text', { x: 4, y: H - 6, class: 'lp-mv-lab' }, '▼ More drop');
    armInset(mk, C, W - 4, H - 4);
    return svg;
  }
  // The arm angle as a small inset in the chart's lower right corner (R2.1g; it was a figure beside the chart), from the catcher's view
  // as the chart is: 0 degrees sidearm, 90 straight over the top, the arm on the pitcher's arm side (a right-hander's toward third).
  function armInset(mk, C, right, bottom) {
    const side = C.throws === 'L' ? 1 : -1, L0 = 30, px = right - 36, py = bottom - 16;
    const g = mk('g', { class: 'lp-arm-svg', 'aria-hidden': 'true' });
    mk('path', { d: 'M' + (px + side * L0) + ' ' + py + ' A' + L0 + ' ' + L0 + ' 0 0 ' + (side < 0 ? 1 : 0) + ' ' + px + ' ' + (py - L0), class: 'lp-arm-arc' }, null, g);
    mk('line', { x1: px - 34, x2: px + 34, y1: py, y2: py, class: 'lp-mv-axis' }, null, g);
    const a = Math.max(-20, Math.min(90, C.slot.angle)) * Math.PI / 180;
    mk('line', { x1: px, y1: py, x2: px + side * L0 * Math.cos(a), y2: py - L0 * Math.sin(a), class: 'lp-arm-line' }, null, g);
    mk('circle', { cx: px + side * L0 * Math.cos(a), cy: py - L0 * Math.sin(a), r: 3.5, class: 'lp-arm-ball' }, null, g);
    mk('circle', { cx: px, cy: py, r: 2.5, class: 'lp-arm-pivot' }, null, g);
    mk('text', { x: px, y: py + 13, class: 'lp-arm-t mid' }, 'Arm ' + C.slot.angle + '°', g);
  }

  // ---- The roster, read-only ----
  function roster(container, R, opts) {
    opts = opts || {};
    if (!R) { container.append(el('p', 'muted', 'No roster.')); return; }
    const groups = [
      ['Lineup', R.lineup, (x) => x.slot],
      ['Bench', R.bench, (x) => x.pos],
      ['Rotation', R.rotation, (x, i) => 'SP' + (i + 1)],
      ['Bullpen', R.bullpen, (x) => x.slot],
      ['Injured list', R.il, (x) => x.pos],
      ['Reserves', opts.reserves === false ? [] : R.reserves, (x) => x.pos]
    ];
    const wrap = el('div', 'cards lp-roster');
    for (const [name, list, role] of groups) {
      if (!list || !list.length) continue;
      const c = card('lp-rg');
      const t = el('h2', 'card-title', name);
      t.append(el('span', 'lp-count', ' ' + list.length));
      c.append(t);
      const tb = el('table', 'table lp-rt');
      tb.setAttribute('aria-label', name);
      tb.append(h('thead', null, h('tr', null, h('th', { class: 'l' }, name === 'Bullpen' ? 'Role' : 'Pos'), h('th', { class: 'l' }, 'Player'),
        h('th', null, 'Age'), h('th', null, 'B/T'), h('th', { title: 'Overall, and potential when it is higher' }, 'Ovr'))));
      const body = el('tbody');
      list.forEach((x, i) => {
        const r = role(x, i);
        const who = el('th', 'l lp-who');
        who.scope = 'row';
        who.append(pLink(x.id, x.name));
        if (name === 'Bullpen' || name === 'Rotation') { /* the role says it */ } else if (x.pos !== r) who.append(el('span', 'muted lp-pos', ' ' + x.pos));
        if (x.injury) who.append(el('span', 'lp-inj', x.injury));
        const rc = el('td', 'l lp-role', r);
        if (ROLE[r]) rc.title = ROLE[r];
        body.append(h('tr', null, rc, who, el('td', null, x.age === null ? '–' : String(x.age)), el('td', null, (x.bats || '–') + '/' + (x.throws || '–')),
          h('td', { class: 'lp-o' }, ovr(x.overall, x.potential))));
      });
      tb.append(body);
      const sc = el('div', 'scroller');
      sc.append(tb);
      c.append(sc);
      wrap.append(c);
    }
    container.append(wrap);
  }

  // ---- A team's page ----
  function placeText(T) {
    if (!T.place) return '';
    return T.place.text;
  }
  function teamPage(view, route, F) {
    const L = F.league, S = F.season, id = route.parts[1];
    const T = B3.library.team(L, S, id);
    if (!T) {
      const body = B3.lib.page(view, route, 'No such team');
      const c = card('placeholder');
      c.append(el('p', null, 'The league has no team ' + id + '.'), link('All 30 teams ›', '#/library/teams', 'more'));
      body.append(c);
      return;
    }
    const sub = T.record.W + '-' + T.record.L + ' · ' + placeText(T) + ' · ' + signed(T.record.diff) + ' run difference';
    const body = B3.lib.page(view, route, T.full, sub, { team: id });
    body.classList.add('lp', 'lp-teampage');
    const v = ['roster', 'schedule', 'stats'].indexOf(route.parts[2]) >= 0 ? route.parts[2] : 'overview';
    const base = '#/library/teams/' + id;
    body.append(B3.lib.views([['overview', 'Overview', base], ['roster', 'Roster', base + '/roster'], ['schedule', 'Schedule', base + '/schedule'],
      ['stats', 'Stats', base + '/stats']], v, 'Team page views'));
    if (T.mine) { const m = link('Manage your team ›', '#/manage', 'more lp-manage'); body.append(m); }
    if (v === 'overview') overview(body, L, S, T);
    else if (v === 'roster') { if (T.mine && B3.mt && B3.mt.roster) body.append(B3.mt.roster(L, S, id, { readOnly: true })); else roster(body, T.roster); } // your team: Manage Team's roster, read-only
    else if (v === 'schedule') schedule(body, L, S, T);
    else teamStats(body, L, S, T, route.parts.slice(3));
  }

  // Where a pitcher's pitches went (the owner's choice, Session 57): the strike zone from behind the plate, its 3 x 3 and a ring
  // of misses around it (B3.season.zoneCell), each cell shaded by its share of the pitches shown and labeled with it; a switch
  // for all his pitches or one type, each with its share of his mix. Sizes and wording are Claude's defaults.
  function zoneCard(Z) {
    const c = card('lp-zone', 'Where the pitches went ');
    c.querySelector('.card-title').append(qMark('stats/pitch-types', 'a pitch type'));
    c.append(el('p', 'note', 'Seen from behind the plate, as the catcher sees it: the box is the strike zone, the outer ring misses it. ' +
      Z.n.toLocaleString('en-US') + ' pitches; ' + Z.zonePct.toFixed(0) + '% in the zone.'));
    const sw = el('div', 'lib-switch lp-zsw');
    sw.setAttribute('role', 'group');
    sw.setAttribute('aria-label', 'Pitch type');
    const fig = el('div', 'lp-zfig');
    c.append(sw, fig);
    const opts = [{ code: 'all', label: 'All', cells: Z.cells, n: Z.n }].concat(Z.types.map((t) => ({ code: t.code, label: cap(t.name) + ' ' + Math.round(t.share * 100) + '%', cells: t.cells, n: t.n, name: t.name })));
    const show = (o) => {
      for (const b of sw.children) b.setAttribute('aria-pressed', String(b.dataset.code === o.code));
      fig.replaceChildren(zoneSvg(o));
    };
    for (const o of opts) {
      const b = B3.dom.button(o.label, 'zone-' + o.code, () => show(o));
      b.dataset.code = o.code;
      sw.append(b);
    }
    show(opts[0]);
    return c;
  }
  function zoneSvg(o) {
    const ns = 'http://www.w3.org/2000/svg', IN = 44, OUT = 30, W = 2 * OUT + 3 * IN, PL = 22;
    const svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + (W + PL));
    svg.setAttribute('class', 'lp-zone-svg');
    svg.setAttribute('role', 'img');
    const share = o.cells.map((v) => (o.n ? v / o.n : 0)), top = Math.max.apply(null, share) || 1;
    const inZone = [6, 7, 8, 11, 12, 13, 16, 17, 18].reduce((a, i) => a + share[i], 0);
    svg.setAttribute('aria-label', (o.name ? cap(o.name) : 'All pitches') + ': ' + o.n + ' thrown, ' + Math.round(inZone * 100) + '% in the strike zone');
    const mk = (tag, attrs, text) => { const e = document.createElementNS(ns, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; svg.append(e); return e; };
    const edge = [0, OUT, OUT + IN, OUT + 2 * IN, OUT + 3 * IN, W];
    for (let r = 0; r < 5; r++) for (let col = 0; col < 5; col++) {
      const i = r * 5 + col, x = edge[col], y = edge[4 - r], w = edge[col + 1] - x, hh = edge[5 - r] - y; // row 0 is the lowest
      const t = share[i] / top;
      const cell = mk('rect', { x: x + 0.5, y: y + 0.5, width: w - 1, height: hh - 1, rx: 3, class: 'lp-zc' });
      cell.style.fillOpacity = (0.06 + 0.84 * t).toFixed(2);
      if (share[i] >= 0.005) mk('text', { x: x + w / 2, y: y + hh / 2 + 4, class: 'lp-zt' + (t > 0.7 ? ' dark' : '') }, Math.round(share[i] * 100) + '%');
    }
    mk('rect', { x: OUT, y: OUT, width: 3 * IN, height: 3 * IN, class: 'lp-zbox' });
    const px = W / 2, py = W + 4;
    mk('path', { d: 'M' + (px - 26) + ' ' + py + 'h52v7l-26 9l-26 -9z', class: 'lp-zplate' }); // home plate, the catcher's view of its point
    return svg;
  }

  // The season, game by game: wins minus losses after each (B3.look.level), small.
  function graph(T) {
    const lv = B3.look.level(T.games);
    const n = T.games.length, W = n * 4, H = 80, mid = H / 2, top = lv.top;
    const y = (v) => mid - v / top * (mid - 4);
    const ns = 'http://www.w3.org/2000/svg';
    const svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.setAttribute('preserveAspectRatio', 'none');
    svg.setAttribute('class', 'lp-graph');
    svg.setAttribute('role', 'img');
    const played = lv.v.filter((x) => x !== null);
    const last = played.length ? played[played.length - 1] : 0;
    svg.setAttribute('aria-label', 'Games over .500 by game: ' + (last > 0 ? last + ' over' : last < 0 ? -last + ' under' : 'even') + ' after ' + played.length + ' games');
    const mk = (tag, attrs) => { const e = document.createElementNS(ns, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); svg.append(e); return e; };
    mk('line', { x1: 0, x2: W, y1: mid, y2: mid, class: 'lp-g0' });
    lv.v.forEach((val, i) => {
      if (val === null) return;
      const a = y(val);
      mk('rect', { x: i * 4 + 0.5, width: 3, y: Math.min(a, mid), height: Math.max(0.8, Math.abs(a - mid)), class: val >= 0 ? 'lp-gu' : 'lp-gd' });
    });
    const box = el('div', 'lp-graph-box');
    const yk = el('div', 'lp-graph-y');
    yk.append(el('span', null, '+' + top), el('span', null, '.500'), el('span', null, MINUS + top));
    const frame = el('div', 'lp-graph-f');
    frame.append(svg);
    const xk = el('div', 'lp-graph-x');
    xk.append(el('span', null, 'Game 1'), el('span', null, 'Game ' + n));
    frame.append(xk);
    box.append(yk, frame);
    return box;
  }

  function overview(body, L, S, T) {
    const grid = el('div', 'cards lp-cards');
    // The season.
    const gc = card('lp-gcard', 'The season');
    B3.paper.tokens(gc, T.colors);
    const R = T.record;
    gc.append(h('p', { class: 'lp-rec' }, el('span', 'lp-big', R.W + '-' + R.L), el('span', 'muted', ' ' + B3.library.fmt({ dec: 3 }, R.pct))));
    gc.append(graph(T));
    const dl = el('dl', 'lp-kv lp-num');
    dl.append(el('dt', null, 'Runs scored'), el('dd', null, String(R.RS)), el('dt', null, 'Runs allowed'), el('dd', null, String(R.RA)),
      el('dt', null, 'Run difference'), el('dd', null, signed(R.diff)), el('dt', null, 'Last 10'), el('dd', null, R.last10 || '–'),
      el('dt', null, 'Streak'), el('dd', null, R.streak || '–'));
    gc.append(dl);
    gc.append(link('Standings ›', '#/library/standings', 'more'));
    grid.append(gc);
    // The leaders.
    const lc = card('lp-leaders', 'Team leaders');
    const ll = el('ul', 'list lp-rank');
    for (const x of T.leaders) {
      const li = el('li');
      li.append(el('span', 'lp-rk-n muted', x.label));
      if (x.who) li.append(pLink(x.who.id, x.who.name), el('b', 'lp-rk-r', B3.library.fmt({ k: x.k, dec: x.dec }, x.who.value)));
      else li.append(el('span', 'muted', 'Nobody yet'));
      ll.append(li);
    }
    lc.append(ll, link('Every player\'s line ›', '#/library/teams/' + T.id + '/stats', 'more'));
    grid.append(lc);
    // The five ranks.
    const rc = card('lp-ranks', 'Among the 30');
    rc.querySelector('.card-title').append(' ', qMark('stats', 'these measures'));
    const rk = T.ranks;
    const rows = [['Hitting', rk.hitting, 'wRC+ ' + Math.round(rk.hitting.value), 'stats/wrc-plus'],
      ['Runs scored', rk.runs, String(rk.runs.value), 'stats/r'],
      ['Pitching', rk.pitching, 'FIP ' + B3.library.fmt({ dec: 2 }, rk.pitching.value), 'stats/fip'],
      ['Runs allowed', rk.prevent, String(rk.prevent.value), 'stats/r-allowed'],
      ['Defense', rk.defense, signed(rk.defense.value, 1) + ' fielding runs', 'stats/fielding-runs']];
    const ul = el('ul', 'list lp-rank');
    for (const [name, r, val, ref] of rows) {
      const li = el('li');
      const n = el('span', 'lp-rk-n', name);
      const e = B3.reference.get(ref);
      if (e) n.title = e.name;
      li.append(n, el('span', 'muted lp-rk-v', val), el('b', 'lp-rk-r' + (r.rank <= 10 ? ' good' : r.rank > 20 ? ' poor' : ''), B3.home.ord(r.rank) + ' of 30'));
      ul.append(li);
    }
    rc.append(ul);
    grid.append(rc);
    // The park.
    const pc = card('lp-park', 'The park');
    const P = T.park;
    pc.append(el('p', 'lp-park-n', P.name));
    const runs = Math.round(P.runs);
    pc.append(el('p', 'muted', (P.elevation ? P.elevation.toLocaleString('en-US') + ' ft above sea level' : 'At sea level') + ' · ' +
      (runs ? signed(runs) + '% runs' : 'neutral for runs')));
    const ft = el('table', 'table lp-fence');
    ft.setAttribute('aria-label', 'Fences in feet');
    const ks = ['LF', 'LC', 'CF', 'RC', 'RF'];
    ft.append(h('thead', null, h('tr', null, ks.map((k) => el('th', null, k)))), h('tbody', null, h('tr', null, ks.map((k) => el('td', null, P.fences[k] ? String(P.fences[k]) : '–')))));
    pc.append(ft, el('p', 'note', 'Fences in feet from home plate.'));
    if (P.odd) pc.append(el('p', 'lp-odd', cap(P.odd) + '.'));
    grid.append(pc);
    body.append(grid);
  }

  function schedule(body, L, S, T) {
    const months = [];
    let cur = null, w = 0, l = 0, lastRow = null;
    for (const g of T.games) {
      const m = B3.calendar.label(g.day, 'month');
      if (!cur || cur.name !== m) { cur = { name: m, games: [] }; months.push(cur); }
      cur.games.push(g);
    }
    const wrap = el('div', 'lp-sched');
    const row = (g, n) => {
      const played = g.rs !== null && g.rs !== undefined;
      if (played) { if (g.rs > g.ra) w++; else l++; }
      const opp = el('td', 'l');
      const ob = el('span', 'lp-opp');
      ob.append(el('span', 'lp-at', g.home ? 'vs' : 'at'), teamA(L, g.opp, false));
      opp.append(ob);
      let res;
      if (played) {
        const txt = (g.rs > g.ra ? 'W ' : 'L ') + g.rs + '-' + g.ra;
        res = el('td', 'l lp-res ' + (g.rs > g.ra ? 'won' : 'lost'));
        res.append(g.id !== null && g.id !== undefined ? link(txt, '#/library/games/' + g.id, 'lp-glink') : el('span', null, txt));
      } else res = el('td', 'l muted', '');
      const tr = h('tr', { class: played ? null : 'lp-up' }, el('td', 'muted', n), el('td', 'l', B3.calendar.label(g.day, 'short')), opp, res,
        el('td', 'muted', played ? w + '-' + l : ''));
      if (played) lastRow = tr;
      return tr;
    };
    const table = (name, list, numbered) => {
      const c = card('lp-month', name);
      const tb = el('table', 'table lp-st');
      tb.setAttribute('aria-label', name);
      tb.append(h('thead', null, h('tr', null, el('th', null, '#'), h('th', { class: 'l' }, 'Date'), h('th', { class: 'l' }, 'Opponent'),
        h('th', { class: 'l' }, 'Result'), el('th', null, 'W-L'))));
      const tbody = el('tbody');
      for (const g of list) tbody.append(row(g, numbered ? String(g.n) : ''));
      tb.append(tbody);
      const sc = el('div', 'scroller');
      sc.append(tb);
      c.append(sc);
      return c;
    };
    for (const m of months) wrap.append(table(m.name, m.games, true));
    if (T.extra && T.extra.length) wrap.append(table('Tiebreaker games', T.extra, false));
    body.append(el('p', 'note lp-note', T.games.length + ' games; each result opens its box score (kept for your games and the last 7 days).'), wrap);
    // Scrolled to the latest result.
    if (lastRow) setTimeout(() => { if (lastRow.isConnected && lastRow.scrollIntoView) lastRow.scrollIntoView({ block: 'center' }); }, 0);
  }

  const KINDS = [['batting', 'Batting'], ['pitching', 'Pitching'], ['fielding', 'Fielding'], ['ratings', 'Ratings']];
  const SET_NAME = { standard: 'Standard', advanced: 'Advanced', diagnostics: 'Diagnostics', hitters: 'Hitters', pitchers: 'Pitchers' };
  function teamStats(body, L, S, T, parts) {
    const o = B3.library.parseTable(parts);
    const opts = { kind: o.kind, set: o.set, sort: o.sort, asc: o.asc, team: T.id, qualified: false, reserves: o.kind === 'ratings' ? true : undefined };
    const href = (x) => '#/library/teams/' + T.id + '/stats/' + B3.library.tableParts({ kind: x.kind, set: x.set, sort: x.sort, asc: x.asc }).join('/');
    const ctl = el('div', 'lib-filters');
    ctl.append(B3.lib.views(KINDS.map(([k, n]) => [k, n, href({ kind: k, set: B3.library.SETS[k][0] })]), o.kind, 'Kind'));
    if (B3.library.SETS[o.kind].length > 1) ctl.append(B3.lib.views(B3.library.SETS[o.kind].map((s) => [s, SET_NAME[s] || cap(s), href({ kind: o.kind, set: s })]), o.set, 'Columns'));
    body.append(ctl);
    const data = B3.library.table(L, S, opts);
    body.append(el('p', 'note lib-note', o.kind === 'ratings' ? 'Everyone in the organization: the 26, the injured and the reserves.' : 'Everyone who played for the ' + T.name + ' this season.'));
    body.append(B3.table.draw(data, { label: T.full + ' ' + o.kind, limit: 0, none: 'Nobody yet.',
      onSort: (k, asc) => B3.lib.go(href({ kind: data.kind, set: data.set, sort: k, asc: asc })) }));
  }

  // ---- Teams ----
  function crest(L, S) {
    const wrap = el('div', 'lib-crest lp-crest');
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
  function teamsPage(view, route, F) {
    const L = F.league, S = F.season;
    const kind = route.parts[1] === 'pitching' ? 'pitching' : 'batting';
    const rest = route.parts.slice(route.parts[1] === 'pitching' || route.parts[1] === 'batting' ? 2 : 1);
    const set = rest[0] === 'advanced' ? 'advanced' : 'standard';
    let sort = null, asc = false;
    for (const x of rest) { if (x.slice(0, 3) === 'by-') sort = x.slice(3); else if (x === 'asc') asc = true; }
    const body = B3.lib.page(view, route, 'Teams', 'All 30 teams by division, then the team tables.');
    body.classList.add('lp');
    const c = card('lp-crest-card', 'The 30');
    c.append(crest(L, S));
    body.append(c);
    const href = (k, s, by, a) => '#/library/teams/' + [k, s].concat(by ? ['by-' + by] : [], a ? ['asc'] : []).join('/');
    const ctl = el('div', 'lib-filters');
    ctl.append(B3.lib.views([['batting', 'Batting', href('batting', set)], ['pitching', 'Pitching', href('pitching', set)]], kind, 'Kind'),
      B3.lib.views([['standard', 'Standard', href(kind, 'standard')], ['advanced', 'Advanced', href(kind, 'advanced')]], set, 'Columns'));
    body.append(ctl);
    const data = B3.library.teamTable(L, S, { kind: kind, set: set, sort: sort, asc: asc });
    body.append(B3.table.draw(data, { label: 'Teams, ' + kind, limit: 0, rowHref: (r) => '#/library/teams/' + r.id,
      onSort: (k, a) => B3.lib.go(href(kind, set, k, a)) }));
  }

  B3.lib.register('teams', (view, route, F) => {
    if (/^[A-Z0-9]{2,3}$/.test(route.parts[1] || '')) return teamPage(view, route, F);
    return teamsPage(view, route, F);
  });

  B3.libPages = { player: player, ovr: ovr, roster: roster, pitchCard: pitchCard };
})(typeof globalThis !== 'undefined' ? globalThis : this);
