// Settings (M3 step 3.3 tasks 7-9; planned in Session 51, docs/look/settings/notes.md; owner's choice: the form as sampled).
// The gear (⚙) opens a drawer (the whole screen on phones, 420 px from the left on desktops) with one list of rows in four
// groups; a row slides its own panel in over the list, and ‹, Escape, Back or a phone's back gesture slides it out (the
// owner's reference: a phone's Settings app; the look is the game's own). A panel is one more popup on the one stack
// (B3.popup, kind 'panel', laid inside the drawer). A change in a panel is kept at once and the list's value line follows.
//
//   B3.settings.open()         opens Settings (B3.shell.menu() calls it)
//   B3.settings.CHAPTERS       How to play's chapters: [[key, name, line, when], ...]
//
// It also registers How to play (#/how-to-play and #/how-to-play/<chapter>; task 9), a paper page that opens with or without
// a franchise. Every grouping, wording, icon and layout here is Claude's default unless DESIGN.md section 9 says otherwise.
// Rows for features not built yet (Your team, Difficulty, Game view, Quick Game) are hidden until their milestone builds them.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, button, h } = B3.dom;
  const SVGNS = 'http://www.w3.org/2000/svg';

  // ---- Small drawings ----
  function svg(w, hgt, cls) {
    const s = document.createElementNS(SVGNS, 'svg');
    s.setAttribute('viewBox', '0 0 ' + w + ' ' + hgt);
    s.setAttribute('aria-hidden', 'true');
    if (cls) s.setAttribute('class', cls);
    return s;
  }
  function path(s, d, extra) {
    const p = document.createElementNS(SVGNS, 'path');
    p.setAttribute('d', d);
    for (const k in extra || {}) p.setAttribute(k, extra[k]);
    s.append(p);
    return p;
  }
  // The rows' icons: one stroke drawing each on a 20×20 grid.
  const ICONS = {
    saves: 'M4 3h10l3 3v11H4z M7 3v5h6V3 M7 17v-5h7v5',
    new: 'M10 4v12 M4 10h12',
    home: 'M3 10l7-6 7 6 M5 8.5V17h10V8.5 M8.5 17v-4h3v4',
    graph: 'M2 13l4-4 3 3 4-6 5 4 M2 17h16',
    screen: 'M10 3a7 7 0 1 0 0 14z M10 3a7 7 0 0 1 0 14',
    howto: 'M3 4h5a2 2 0 0 1 2 2v11a2 2 0 0 0-2-2H3z M17 4h-5a2 2 0 0 0-2 2v11a2 2 0 0 1 2-2h5z',
    reference: 'M10 3a7 7 0 1 0 0 14a7 7 0 1 0 0-14 M8 8a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6 1.1v.5 M10 14v.1',
    about: 'M10 3a7 7 0 1 0 0 14a7 7 0 1 0 0-14 M10 9v5 M10 6.2v.1'
  };
  function icon(name) {
    const box = el('span', 'set-ic');
    const s = svg(20, 20);
    path(s, ICONS[name], { fill: 'none', stroke: 'currentColor', 'stroke-width': '1.7', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    box.append(s);
    return box;
  }

  // ---- The choices and the values the rows show ----
  const SCHEME = [['device', 'Follow the device'], ['light', 'Light'], ['dark', 'Dark']];
  const MOTION = [['device', 'Follow the device'], ['less', 'Less motion']];
  const GRAPH = [
    ['over', 'Games over .500', 'The line climbs a game for each win and drops one for each loss: its height is the record.'],
    ['runs', 'Run margin', 'Each game as tall as its run margin, up for a win and down for a loss.'],
    ['wl', 'Wins and losses', 'Every game the same size: up for a win, down for a loss.']
  ];
  const label = (list, v) => (list.find((x) => x[0] === v) || list[0])[1];

  function teamInfo() {
    const F = B3.franchise.get();
    if (!F || !F.season.user) return null;
    const t = F.league.byId(F.season.user);
    if (!t) return null;
    const r = F.season.teams[t.id];
    let when = '';
    try { when = B3.calendar.label(F.season.day); } catch (e) { /* no date */ }
    return { full: t.full, colors: t.colors, rec: r.W + '-' + r.L, when: when };
  }
  // The season's games so far, for the pictures (none before a franchise).
  function games() {
    const F = B3.franchise.get();
    if (!F) return [];
    return B3.home.content(F.league, F.season).games.filter((g) => g.rs !== null && g.rs !== undefined);
  }

  // ---- The parts of a panel ----
  // A group: an optional header, then a card of rows.
  function group(head, rows, foot) {
    const g = el('section', 'set-group');
    if (head) g.append(el('h3', 'set-head', head));
    const card = el('div', 'set-card');
    for (const r of rows) if (r) card.append(r);
    g.append(card);
    if (foot) g.append(el('p', 'set-foot', foot));
    return g;
  }
  // A row that opens a panel (›) or a page (↗), or runs an action. opts: { icon, value, kind: 'panel' | 'page', act, go,
  // danger, off }
  function row(text, opts) {
    const b = button('', opts.act, opts.go, 'set-row' + (opts.danger ? ' set-danger' : ''));
    if (opts.icon) b.append(icon(opts.icon));
    const words = el('span', 'set-words');
    words.append(el('span', 'set-title', text));
    if (opts.value) words.append(el('span', 'set-value', opts.value));
    b.append(words);
    if (opts.kind) b.append(el('span', 'set-go', opts.kind === 'page' ? '↗' : '›'));
    if (opts.kind === 'page') b.setAttribute('aria-label', text + ' (opens a page)');
    if (opts.off) b.disabled = true;
    return b;
  }
  // A choice of one: radio rows, the chosen one marked. Each button's data-act is name-value. lines: a line under each.
  function choose(name, list, cur, pick, lines) {
    const card = el('div', 'set-card');
    card.setAttribute('role', 'radiogroup');
    card.setAttribute('aria-label', name);
    const draw = (v) => {
      card.replaceChildren();
      for (const it of list) {
        const b = button('', name + '-' + it[0], () => {
          pick(it[0]);
          draw(it[0]);
          const x = card.querySelector('[data-act="' + name + '-' + it[0] + '"]');
          if (x) x.focus();
        }, 'set-row set-radio');
        b.setAttribute('role', 'radio');
        b.setAttribute('aria-checked', String(it[0] === v));
        const words = el('span', 'set-words');
        words.append(el('span', 'set-title', it[1]));
        if (lines && it[2]) words.append(el('span', 'set-value', it[2]));
        if (card.decorate) card.decorate(words, it[0]);
        b.append(el('span', 'set-dot'), words);
        card.append(b);
      }
    };
    card.redraw = draw;
    draw(cur);
    return card;
  }

  // ---- The drawer and its panels ----
  let drawer = null; // { pop (the drawer's popup), body, redraw() }
  function panel(title, act, build) {
    const p = B3.popup.open({
      kind: 'panel', title: title, into: drawer.pop.el,
      build: (body, pp) => {
        const head = pp.el.querySelector('.popup-head');
        const back = button('‹', 'back', () => pp.close(), 'set-back');
        back.setAttribute('aria-label', 'Back to Settings');
        head.prepend(back);
        pp.el.dataset.panel = act;
        build(body, pp);
      },
      // The list's values follow a change made in the panel; the focus goes back to the panel's row.
      onClose: () => {
        if (!drawer || drawer.pop.closed) return;
        drawer.redraw();
        const r = drawer.body.querySelector('[data-act="' + act + '"]');
        if (r) r.focus({ preventScroll: true });
      }
    });
    return p;
  }

  // Saves: your franchise's card, Export, Import, Restore backup, and Delete apart in red (the actions are B3.shell.saves').
  function savesPanel() {
    const T = teamInfo(), busy = B3.franchise.busy(), S = B3.shell.saves;
    panel('Saves', 'saves', (body) => {
      if (T) {
        const st = el('div', 'set-status');
        st.append(el('strong', null, T.full), el('span', null, T.rec + (T.when ? ' · ' + T.when : '') + ' · saved after every day, in this browser'));
        body.append(st);
      }
      const g = group(T ? 'This franchise' : 'Saves', [
        T && row('Export', { act: 'export', value: 'Save a copy as a file', go: S.exportIt, off: busy }),
        row('Import', { act: 'import', value: T ? 'Open a save file (it replaces this one; this one becomes the backup)' : 'Open a save file', go: S.importPick, off: busy })
      ], busy ? 'A sim is running: Stop it to use the saves.' : null);
      body.append(g);
      const card = g.querySelector('.set-card');
      B3.franchise.backup().then((b) => {
        if (!card.isConnected) return;
        const what = !b ? null : b.broken ? 'damaged' : (b.team || 'franchise') + (b.record ? ', ' + b.record : '') + ', day ' + B3.franchise.dayOf(b);
        card.append(row('Restore backup', { act: 'restore', value: b ? 'The backup: ' + what : 'No backup yet: one is kept from the last delete, import or new franchise', go: S.restore, off: busy || !b }));
      }, () => {});
      if (T) body.append(group(null, [row('Delete this franchise', { act: 'delete', danger: true, value: 'Kept as the backup until another replaces it', go: S.remove, off: busy })]));
      if (B3.store.kind === 'memory') body.append(el('p', 'set-foot', 'This browser window can\'t keep saves: they last until the page closes. Use Export.'));
    });
  }

  // Each Home style in miniature, in your colors and drawn from your season (a small drawing per style, since a style's own
  // band draws only inside its own page styling).
  function thumb(name, list) {
    const T = teamInfo(), c = (T ? T.colors : B3.color.HOUSE).map((x) => B3.color.hex(B3.color.soft(x)));
    const W = 360, H = 64, s = svg(W, H);
    s.setAttribute('preserveAspectRatio', 'none');
    const lev = B3.look.level(list), lv = lev.v, top = lev.top, dx = W / 162;
    const rect = (x, y, w, hh, fill, op) => path(s, 'M' + x + ' ' + y + 'h' + w + 'v' + hh + 'h' + -w + 'z', { fill: fill, 'fill-opacity': op || 1 });
    if (name === 'skyline') {
      rect(0, 0, W, H, '#1b2340');
      let d = 'M0 ' + H;
      lv.forEach((x, i) => { d += ' L' + (i * dx).toFixed(1) + ' ' + (40 - x / top * 14).toFixed(1); });
      d += ' L' + (lv.length * dx).toFixed(1) + ' ' + H + 'Z';
      path(s, d, { fill: '#0b0e18' });
      rect(lv.length * dx, 40, W - lv.length * dx, 24, '#0b0e18', 0.7);
      for (let i = 0; i < 12; i++) path(s, 'M' + (13 + i * 31) + ' ' + (6 + (i * 7) % 18) + 'h1.5', { stroke: '#fff', 'stroke-opacity': '0.7' });
      rect(0, H - 4, W, 4, c[0]);
    } else if (name === 'seam') {
      rect(0, 0, W, H / 2, c[0]); rect(0, H / 2, W, H / 2, c[1]);
      let d = 'M0 ' + H / 2;
      lv.forEach((x, i) => { d += ' L' + (i * dx).toFixed(1) + ' ' + (H / 2 - x / top * 24).toFixed(1); });
      path(s, d, { stroke: '#fff', 'stroke-width': '2', fill: 'none' });
    } else if (name === 'pinstripes') {
      rect(0, 0, W, H, '#f4f1ea');
      for (let i = 0; i < 162; i++) {
        const x = (i + 0.5) * dx, g = lv[i];
        path(s, 'M' + x.toFixed(1) + ' 0V' + H, { stroke: c[0], 'stroke-opacity': '0.28', 'stroke-width': '0.8' });
        if (g !== undefined && g !== null) path(s, 'M' + x.toFixed(1) + ' ' + H / 2 + 'V' + (H / 2 - g / top * 22).toFixed(1), { stroke: list[i].rs > list[i].ra ? c[0] : c[1], 'stroke-width': '1.6' });
      }
    } else {
      rect(0, 0, W, H, c[0]);
      const t = document.createElementNS(SVGNS, 'text');
      t.setAttribute('x', W / 2); t.setAttribute('y', H - 10); t.setAttribute('text-anchor', 'middle');
      t.setAttribute('font-size', '52'); t.setAttribute('font-weight', '900'); t.setAttribute('fill', c[1]);
      t.setAttribute('stroke', '#fff'); t.setAttribute('stroke-width', '1.5'); t.setAttribute('font-family', 'Impact, system-ui, sans-serif');
      t.textContent = String(Math.min(162, list.length + 1));
      s.append(t);
      path(s, 'M8 0V' + H, { stroke: c[1], 'stroke-width': '3', 'stroke-dasharray': '3 3' });
    }
    return s;
  }

  // Home style: the four styles as cards with their miniatures; a pick restyles the page at once. A style's own choice (the
  // skyline's sky) shows under it only after it is pressed (the owner's request, Session 48), and pressing it again folds it.
  function stylePanel() {
    panel('Home style', 'style', (body) => {
      const list = el('div', 'set-styles');
      list.setAttribute('role', 'radiogroup');
      list.setAttribute('aria-label', 'Home style');
      const played = games();
      let opened = null;
      const draw = (focus) => {
        const cur = B3.look.style();
        list.replaceChildren();
        for (const st of B3.look.styles()) {
          const card = button('', 'style-' + st.name, () => {
            opened = opened === st && st === B3.look.style() ? null : st;
            B3.look.setStyle(st.name);
            draw('style-' + st.name);
          }, 'set-style');
          card.setAttribute('role', 'radio');
          card.setAttribute('aria-checked', String(st === cur));
          if (st.setting) card.setAttribute('aria-expanded', String(st === cur && st === opened));
          const pic = el('span', 'set-style-pic');
          pic.append(thumb(st.name, played));
          const words = el('span', 'set-words');
          words.append(el('span', 'set-title', st.label), el('span', 'set-value', st.note || ''));
          card.append(pic, words);
          list.append(card);
          if (st === cur && st === opened && st.setting) {
            const s = st.setting, sub = el('div', 'set-sub');
            sub.append(el('span', 'set-value', s.label), choose('setting', s.choices, s.get(), (v) => s.set(v)));
            list.append(sub);
          }
        }
        if (focus) { const b = list.querySelector('[data-act="' + focus + '"]'); if (b) b.focus(); }
      };
      draw();
      body.append(list, el('p', 'set-foot', 'A pick restyles Home and every page\'s header band at once. On a desktop the page beside Settings changes as you pick.'));
    });
  }

  // Season graph: the three choices, each drawn from your season so far.
  function graphPanel() {
    const list = games();
    const spark = (kind) => {
      const W = 240, H = 44, s = svg(W, H, 'set-spark');
      if (!list.length) return s;
      const dx = W / list.length;
      if (kind === 'over') {
        const lev = B3.look.level(list);
        let d = 'M0 ' + H / 2;
        lev.v.forEach((x, i) => { d += ' L' + ((i + 1) * dx).toFixed(1) + ' ' + (H / 2 - x / lev.top * (H / 2 - 2)).toFixed(1); });
        path(s, 'M0 ' + H / 2 + 'H' + W, { stroke: 'currentColor', 'stroke-opacity': '0.25', fill: 'none' });
        path(s, d, { stroke: 'currentColor', 'stroke-width': '1.6', fill: 'none' });
      } else {
        let d = '';
        list.forEach((g, i) => {
          const m = kind === 'wl' ? (g.rs > g.ra ? 4 : -4) : Math.max(-10, Math.min(10, g.rs - g.ra));
          const y = m / 10 * (H / 2 - 2), x = (i + 0.5) * dx;
          d += 'M' + x.toFixed(1) + ' ' + H / 2 + 'V' + (H / 2 - y).toFixed(1);
        });
        path(s, d, { stroke: 'currentColor', 'stroke-width': Math.max(1, dx * 0.6).toFixed(1), fill: 'none' });
      }
      return s;
    };
    panel('Season graph', 'graph', (body) => {
      const c = choose('graph', GRAPH, B3.look.graph(), (v) => B3.look.setGraph(v), true);
      c.decorate = (words, v) => words.append(spark(v));
      c.redraw(B3.look.graph());
      body.append(el('p', 'set-soon', 'Every Home style draws your season this way. The standings\' last-ten graphs stay one size a game.'), c);
    });
  }

  // Light and dark (task 8, owner's choice): light or dark, and motion.
  function screenPanel() {
    panel('Light and dark', 'screen', (body) => {
      body.append(el('h3', 'set-head', 'Light or dark'),
        choose('scheme', SCHEME, B3.look.schemeChoice(), (v) => B3.look.setScheme(v)),
        el('p', 'set-foot', 'Following the device turns dark when your phone or computer does. On Samsung Internet, its own "Use website dark theme" (Labs) must be on.'),
        el('h3', 'set-head', 'Motion'),
        choose('motion', MOTION, B3.look.motion(), (v) => B3.look.setMotion(v)),
        el('p', 'set-foot', 'Less motion: the sims, the skyline\'s sky and the jersey\'s stitches jump instead of moving. Following the device does the same when it asks for reduced motion.'));
    });
  }

  function aboutPanel() {
    panel('About', 'about', (body) => {
      body.append(h('div', { class: 'set-status' }, el('strong', null, B3.NAME), el('span', null, 'Version ' + B3.VERSION + ' · made from scratch as Baseball3')),
        group(null, [
          h('p', { class: 'set-pad set-text' }, 'Every nickname, player, coach and logo is invented. The cities and states are real.'),
          h('p', { class: 'set-pad set-text' }, 'Your franchise and these settings stay in this browser. Nothing is sent anywhere; Export keeps a copy.')
        ]));
    });
  }

  // ---- The list ----
  function fill(body) {
    const T = teamInfo(), busy = B3.franchise.busy(), st = B3.look.style();
    body.append(
      group('Your franchise', [
        row('Saves', { act: 'saves', icon: 'saves', value: T ? 'Saved after every day · export, import, backup' : 'Import a save or restore the backup', kind: 'panel', go: savesPanel }),
        row('New franchise', { act: 'new', icon: 'new', value: 'Pick a team and start a season', kind: 'page', off: busy, go: () => B3.router.go('#/new') })
      ]),
      group('Look', [
        row('Home style', { act: 'style', icon: 'home', value: st ? st.label : '', kind: 'panel', go: stylePanel }),
        row('Season graph', { act: 'graph', icon: 'graph', value: label(GRAPH, B3.look.graph()), kind: 'panel', go: graphPanel }),
        row('Light and dark', { act: 'screen', icon: 'screen', value: label(SCHEME, B3.look.schemeChoice()) + (B3.look.motion() === 'less' ? ' · Less motion' : ''), kind: 'panel', go: screenPanel })
      ]),
      group('Help', [
        row('How to play', { act: 'howto', icon: 'howto', value: 'From your first day to a title', kind: 'page', go: () => B3.router.go('#/how-to-play') }),
        row('Words and numbers', { act: 'reference', icon: 'reference', value: 'The Library\'s Reference: ratings, stats, rules', kind: 'page', go: () => B3.router.go('#/library/reference') }),
        row('About', { act: 'about', icon: 'about', value: 'Version ' + B3.VERSION, kind: 'panel', go: aboutPanel })
      ])
    );
    if (busy) body.append(el('p', 'set-foot', 'A sim is running: Stop it to use the saves or start a new franchise.'));
  }

  function open() {
    return B3.popup.open({
      kind: 'menu', title: 'Settings',
      build: (body, pp) => {
        pp.el.classList.add('settings');
        drawer = { pop: pp, body: body, redraw: () => { body.replaceChildren(); fill(body); } };
        fill(body);
      },
      onClose: () => { drawer = null; }
    });
  }

  // ---- How to play (task 9; owner's choice: numbered chapters, each with its own address; M8 writes the text) ----
  const CHAPTERS = [
    ['first-day', 'Your first day', 'Pick a team, read Home, and sim your first day.', ''],
    ['home', 'Home and the sims', 'Today\'s game, the sims and Stop, the news and your alerts.', ''],
    ['manage', 'Managing your team', 'The overview, the lineup cards, the rotation and bullpen, call-ups, and what the staff does for you.', ''],
    ['play', 'Playing a game', 'Batting, pitching and fielding from behind the batter; the field view.', 'M4'],
    ['season', 'The season and the postseason', 'The schedule, the wild cards, the bracket and the awards.', 'M5'],
    ['improve', 'Improving your team', 'Trades, free agency, the draft and the offseason calendar.', 'M6–M7'],
    ['money', 'Money', 'Payroll and contracts, kept light.', 'M7'],
    ['library', 'Finding things', 'The Library: standings, leaders, players, teams and the Reference.', '']
  ];
  B3.router.page('how-to-play', {
    title: 'How to play', needs: 'any',
    render: (view, route) => {
      const body = B3.paper.page(view, 'How to play', 'Short chapters, each with its own address.', {
        // The crumb "Settings ›" opens Settings over the page.
        head: (head) => {
          const c = el('div', 'crumb');
          const b = button('Settings ›', 'crumb-settings', () => open(), 'crumb-btn');
          c.append(b);
          head.prepend(c);
        }
      });
      const want = route.parts[0];
      const list = el('ol', 'howto-list');
      for (const [k, name, line, when] of CHAPTERS) {
        const li = el('li', 'howto-ch' + (k === want ? ' is-open' : ''));
        li.dataset.chapter = k;
        const a = B3.dom.link('', '#/how-to-play/' + k, 'howto-link');
        if (k === want) a.setAttribute('aria-current', 'page');
        a.append(el('span', 'set-title', name), el('span', 'set-value', line));
        if (when) a.append(el('span', 'set-later', when));
        li.append(a);
        if (k === want) li.append(el('p', 'howto-text', 'This chapter is written in M8: a few short paragraphs, each term linked to the Library\'s Reference.'));
        list.append(li);
      }
      body.append(list);
    }
  });

  B3.settings = { open: open, CHAPTERS: CHAPTERS };
})(typeof globalThis !== 'undefined' ? globalThis : this);
