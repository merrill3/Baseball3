// Settings: a sample for M3's planning session (c) (Session 51). It runs inside the real shell (the top bar, the tabs, each
// Home style) on the Library sample's real season (../library/data.js: seed 1, the New York Bodegas on Sunday, July 4, 2027)
// and replaces only what the gear (⚙) opens. The mechanics follow the owner's reference (a phone's Settings app): a list of
// rows in groups, each group under one header; pressing a row slides its own panel in over the list, with "‹" (or Back,
// Escape, a phone's back gesture) sliding it out again. The look is the game's own (paper, the team's accent), not the
// reference's. Every grouping, wording and layout here is Claude's default, for the owner to keep or change; step 3.3
// rewrites it for the game (js/ui/settings.js). Nothing in the game's code changes, and the sample never touches a save.
(function (root) {
  'use strict';
  const B3 = root.B3;
  const { el, button, h } = B3.dom;
  const SVGNS = 'http://www.w3.org/2000/svg';
  const LS = root.localStorage;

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
  // The rows' icons: one stroke drawing each on a 20×20 grid (Claude's defaults).
  const ICONS = {
    saves: 'M4 3h10l3 3v11H4z M7 3v5h6V3 M7 17v-5h7v5',
    new: 'M10 4v12 M4 10h12',
    difficulty: 'M3 15a7 7 0 0 1 14 0 M10 15l4-5',
    quick: 'M11 2L5 11h5l-1 7 6-9h-5z',
    gameview: 'M2 10s3-6 8-6 8 6 8 6-3 6-8 6-8-6-8-6z M10 7.5a2.5 2.5 0 1 0 0 5a2.5 2.5 0 1 0 0-5',
    home: 'M3 10l7-6 7 6 M5 8.5V17h10V8.5 M8.5 17v-4h3v4',
    graph: 'M2 13l4-4 3 3 4-6 5 4 M2 17h16',
    screen: 'M10 3a7 7 0 1 0 0 14z M10 3a7 7 0 0 1 0 14',
    howto: 'M3 4h5a2 2 0 0 1 2 2v11a2 2 0 0 0-2-2H3z M17 4h-5a2 2 0 0 0-2 2v11a2 2 0 0 1 2-2h5z',
    reference: 'M10 3a7 7 0 1 0 0 14a7 7 0 1 0 0-14 M8 8a2 2 0 1 1 2.6 1.9c-.4.2-.6.5-.6 1.1v.5 M10 14v.1',
    about: 'M10 3a7 7 0 1 0 0 14a7 7 0 1 0 0-14 M10 9v5 M10 6.2v.1'
  };
  function icon(name, team) {
    const box = el('span', 'set-ic');
    if (team) {
      // Your team's row shows its two colors instead of a drawing.
      box.classList.add('set-ic-team');
      box.style.background = 'linear-gradient(135deg, ' + team[0] + ' 50%, ' + team[1] + ' 50%)';
      return box;
    }
    const s = svg(20, 20);
    path(s, ICONS[name], { fill: 'none', stroke: 'currentColor', 'stroke-width': '1.7', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' });
    box.append(s);
    return box;
  }

  // ---- The values the rows show ----
  const DIFF = [
    ['easy', 'Easy', 'A bigger sweet spot, slower pitches, and the pitch\'s type shown as it\'s thrown.'],
    ['medium', 'Medium', 'Big-league pitches at a fair speed; the pitch\'s type shown after the swing.'],
    ['hard', 'Hard', 'Full speed, a small sweet spot, and nothing shown until the ball is in play.']
  ];
  const PACE = [['quick', 'Quick'], ['normal', 'Normal'], ['broadcast', 'Broadcast']];
  const SCHEME = [['device', 'Follow the device'], ['light', 'Light'], ['dark', 'Dark']];
  const MOTION = [['device', 'Follow the device'], ['less', 'Less motion']];
  const GRAPH = [
    ['over', 'Games over .500', 'The line climbs a game for each win and drops one for each loss: its height is the record.'],
    ['runs', 'Run margin', 'Each game as tall as its run margin, up for a win and down for a loss.'],
    ['wl', 'Wins and losses', 'Every game the same size: up for a win, down for a loss.']
  ];
  const get = (k, d) => { const v = LS.getItem('baseball3.' + k); return v === null ? d : v; };
  const set = (k, v) => LS.setItem('baseball3.' + k, v);
  const label = (list, v) => (list.find((x) => x[0] === v) || list[0])[1];

  function teamInfo() {
    const F = B3.franchise.get();
    if (!F) return null;
    const t = F.season.user ? F.league.byId(F.season.user) : null;
    if (!t) return null;
    const r = F.season.teams[t.id];
    let when = '';
    try { when = B3.calendar.label(F.season.day); } catch (e) { /* no date */ }
    return { city: t.city, name: t.name, abbr: String(t.id).toUpperCase().slice(0, 3), colors: t.colors, rec: r.W + '-' + r.L, when: when, F: F };
  }

  // ---- The parts of a panel ----
  // A group: an optional header, then a card of rows (the owner's "group related settings into one header").
  function group(head, rows, foot) {
    const g = el('section', 'set-group');
    if (head) g.append(el('h3', 'set-head', head));
    const card = el('div', 'set-card');
    for (const r of rows) if (r) card.append(r);
    g.append(card);
    if (foot) g.append(el('p', 'set-foot', foot));
    return g;
  }
  // A row that opens a panel (›) or a page (↗), or runs an action. opts: { icon, team, value, later, go, act, danger, off }
  function row(text, opts) {
    const b = button('', opts.act, opts.go, 'set-row' + (opts.danger ? ' set-danger' : ''));
    if (opts.icon || opts.team) b.append(icon(opts.icon, opts.team));
    const words = el('span', 'set-words');
    words.append(el('span', 'set-title', text));
    if (opts.value) words.append(el('span', 'set-value', opts.value));
    b.append(words);
    if (opts.later) b.append(el('span', 'set-later', opts.later));
    if (opts.kind) b.append(el('span', 'set-go', opts.kind === 'page' ? '↗' : '›'));
    if (opts.kind === 'page') b.setAttribute('aria-label', text + ' (opens a page)');
    if (opts.off) b.disabled = true;
    return b;
  }
  // A choice of one: rows with a mark on the chosen one (radio semantics). opts.lines: a line under each label.
  function choose(name, list, cur, pick, lines) {
    const card = el('div', 'set-card');
    card.setAttribute('role', 'radiogroup');
    card.setAttribute('aria-label', name);
    const draw = (v) => {
      card.replaceChildren();
      for (const it of list) {
        const b = button('', name + '-' + it[0], () => { draw(it[0]); pick(it[0]); card.querySelector('[data-act="' + name + '-' + it[0] + '"]').focus(); }, 'set-row set-radio');
        b.setAttribute('role', 'radio');
        b.setAttribute('aria-checked', String(it[0] === v));
        const words = el('span', 'set-words');
        words.append(el('span', 'set-title', it[1]));
        if (lines && it[2]) words.append(el('span', 'set-value', it[2]));
        b.append(el('span', 'set-dot'), words);
        card.append(b);
      }
    };
    draw(cur);
    return card;
  }
  function soon(text) { return el('p', 'set-soon', text); }
  function sampleOnly(what) { B3.shell.say(what + ': not in the sample (step 3.3 wires it to the game\'s own code).'); }

  // ---- The stack of panels ----
  // The drawer is the popup stack's own 'menu' popup; each panel is one more popup on the same stack, moved inside the drawer
  // and slid in from its right edge, so Back, Escape and a phone's back gesture close only the top panel (DESIGN.md section 9:
  // one stack). The list behind slides a little left and dims, as the reference does.
  let drawer = null;
  function panel(title, act, build) {
    const p = B3.popup.open({
      kind: 'panel', title: title,
      build: (body, pp) => {
        const head = pp.el.querySelector('.popup-head');
        const back = button('‹', 'back', () => pp.close(), 'set-back');
        back.setAttribute('aria-label', 'Back to ' + (drawer && drawer.depthTitle ? drawer.depthTitle : 'Settings'));
        head.prepend(back);
        pp.el.dataset.panel = act;
        build(body, pp);
      },
      // The list's values follow a change made in a panel: drawn again when the panel closes.
      onClose: () => { if (drawer && drawer.redraw) drawer.redraw(); }
    });
    p.scrim.classList.add('set-scrim');
    drawer.box.append(p.el);
    return p;
  }

  // ---- The panels ----
  function teamPanel() {
    const T = teamInfo();
    panel('Your team', 'team', (body) => {
      body.append(soon('Built later (owner\'s choice, Session 50). This is its design: changes show here first, then on every page.'));
      let nick = T.name, abbr = T.abbr, c0 = T.colors[0], c1 = T.colors[1];
      const prev = el('div', 'set-preview');
      const drawPrev = () => {
        prev.style.background = c0;
        prev.style.color = B3.color.contrast(c0, '#ffffff') >= 4.5 ? '#ffffff' : '#14161a';
        prev.style.borderBottom = '8px solid ' + c1;
        prev.replaceChildren(el('span', 'set-preview-city', T.city), el('span', 'set-preview-name', nick || ' '), el('span', 'set-preview-abbr', abbr));
        ok.textContent = B3.color.contrast(c0, c1) >= 1.6 ? 'The two colors stand apart ✓' : 'The two colors are too alike to tell apart';
      };
      const ok = el('p', 'set-foot');
      const field = (lab, val, max, fn) => {
        const w = el('label', 'set-field');
        w.append(el('span', 'set-title', lab));
        const inp = h('input', { type: 'text', value: val, maxlength: String(max), autocomplete: 'off' });
        inp.addEventListener('input', () => { fn(inp.value); drawPrev(); });
        w.append(inp);
        return w;
      };
      const PAL = ['#22344F', '#0F2A5C', '#1F5FA8', '#5B8FC9', '#1D4D3A', '#2E7D4F', '#8CB33F', '#E0B13A', '#E8862B', '#C8643B',
        '#A82F2A', '#7A1F2B', '#5B2C6F', '#9C6BB5', '#4A3426', '#8B6B4A', '#E5CB97', '#EEF0EA', '#8E949C', '#14161A'];
      const swatches = (lab, cur, fn) => {
        const wrap = el('div', 'set-colors');
        wrap.setAttribute('role', 'radiogroup');
        wrap.setAttribute('aria-label', lab);
        const draw = (v) => {
          wrap.replaceChildren();
          for (const c of PAL) {
            const s = button('', 'color-' + c.slice(1), () => { fn(c); draw(c); drawPrev(); }, 'set-swatch');
            s.style.background = c;
            s.setAttribute('role', 'radio');
            s.setAttribute('aria-label', c);
            s.setAttribute('aria-checked', String(c.toLowerCase() === String(v).toLowerCase()));
            wrap.append(s);
          }
        };
        draw(cur);
        const g = el('div', 'set-pad');
        g.append(el('span', 'set-title', lab), wrap);
        return g;
      };
      body.append(prev,
        group('Name', [field('Nickname', nick, 18, (v) => { nick = v; }), field('Short name', abbr, 3, (v) => { abbr = v.toUpperCase(); })],
          'The city stays ' + T.city + '. The short name shows in the standings and box scores.'),
        group('Colors', [swatches('First color', c0, (v) => { c0 = v; }), swatches('Second color', c1, (v) => { c1 = v; })]),
        ok,
        group(null, [row('Back to ' + T.city + '\'s own', { act: 'team-reset', go: () => sampleOnly('Reset') })]));
      drawPrev();
    });
  }

  function savesPanel() {
    const F = B3.franchise.get(), T = teamInfo(), busy = B3.franchise.busy();
    panel('Saves', 'saves', (body) => {
      if (T) {
        const st = el('div', 'set-status');
        st.append(el('strong', null, T.city + ' ' + T.name),
          el('span', null, T.rec + (T.when ? ' · ' + T.when : '') + ' · saved after every day, in this browser'));
        body.append(st);
      }
      body.append(group('This franchise', [
        T && row('Export', { act: 'export', value: 'Save a copy as a file', go: () => sampleOnly('Export'), off: busy }),
        row('Import', { act: 'import', value: 'Open a save file (it replaces this one; this one becomes the backup)', go: () => sampleOnly('Import'), off: busy }),
        row('Restore backup', { act: 'restore', value: 'The backup: kept from the last delete, import or new franchise', go: () => sampleOnly('Restore'), off: busy })
      ], busy ? 'A sim is running: Stop it to use the saves.' : null));
      if (T) body.append(group(null, [row('Delete this franchise', { act: 'delete', danger: true, value: 'Kept as the backup until another replaces it', go: () => sampleOnly('Delete'), off: busy })]));
      if (B3.store.kind === 'memory') body.append(el('p', 'set-foot', 'This window can\'t keep saves (the sample keeps them in memory): they last until the page closes.'));
    });
  }

  function difficultyPanel() {
    panel('Difficulty', 'difficulty', (body) => {
      body.append(soon('Used from the game view (M4). One setting for every game you play (owner\'s choice, Session 45).'),
        choose('difficulty', DIFF, get('difficulty', 'medium'), (v) => { set('difficulty', v); }, true),
        el('p', 'set-foot', 'Sims and the CPU\'s games never change with it.'));
    });
  }

  function gameViewPanel() {
    panel('Game view', 'gameview', (body) => {
      body.append(soon('Comes with the game view (M4).'),
        el('h3', 'set-head', 'Pace'), choose('pace', PACE, get('pace', 'normal'), (v) => set('pace', v)),
        el('p', 'set-foot', 'Quick: the next pitch at once. Broadcast: replays and a beat between pitches.'),
        el('h3', 'set-head', 'Sound'), choose('sound', [['on', 'On'], ['off', 'Off']], get('sound', 'off'), (v) => set('sound', v)),
        el('p', 'set-foot', 'The crowd, the bat and the mitt. Off until you turn it on, so a phone never surprises anyone.'));
    });
  }

  // Each style in miniature, in your colors and drawn from your season (Claude's default: a small drawing per style, since
  // a style's own band only draws inside its own page styling).
  function thumb(name, content) {
    const T = teamInfo(), c = T ? T.colors.map((x) => B3.color.hex(B3.color.soft(x))) : B3.color.HOUSE, W = 360, H = 64, s = svg(W, H);
    s.setAttribute('preserveAspectRatio', 'none');
    const games = content ? content.games.filter((g) => g.rs !== null) : [];
    let v = 0;
    const lv = games.map((g) => (v += g.rs > g.ra ? 1 : -1)), top = Math.max(10, ...lv.map(Math.abs), 1), dx = W / 162;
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
        if (g !== undefined) path(s, 'M' + x.toFixed(1) + ' ' + H / 2 + 'V' + (H / 2 - g / top * 22).toFixed(1), { stroke: games[i].rs > games[i].ra ? c[0] : c[1], 'stroke-width': '1.6' });
      }
    } else {
      rect(0, 0, W, H, c[0]);
      const t = document.createElementNS(SVGNS, 'text');
      t.setAttribute('x', W / 2); t.setAttribute('y', H - 10); t.setAttribute('text-anchor', 'middle');
      t.setAttribute('font-size', '52'); t.setAttribute('font-weight', '900'); t.setAttribute('fill', c[1]);
      t.setAttribute('stroke', '#fff'); t.setAttribute('stroke-width', '1.5'); t.setAttribute('font-family', 'Impact, system-ui, sans-serif');
      t.textContent = String(Math.min(162, games.length + 1));
      s.append(t);
      path(s, 'M8 0V' + H, { stroke: c[1], 'stroke-width': '3', 'stroke-dasharray': '3 3' });
    }
    return s;
  }

  function stylePanel() {
    const F = B3.franchise.get();
    panel('Home style', 'style', (body) => {
      const list = el('div', 'set-styles');
      list.setAttribute('role', 'radiogroup');
      list.setAttribute('aria-label', 'Home style');
      const content = F ? B3.home.content(F.league, F.season) : null;
      const draw = () => {
        const cur = B3.look.style();
        list.replaceChildren();
        for (const st of B3.look.styles()) {
          const card = button('', 'style-' + st.name, () => { B3.look.setStyle(st.name); draw(); const b = list.querySelector('[data-act="style-' + st.name + '"]'); if (b) b.focus(); }, 'set-style');
          card.setAttribute('role', 'radio');
          card.setAttribute('aria-checked', String(st === cur));
          const pic = el('span', 'set-style-pic');
          pic.append(thumb(st.name, content));
          const words = el('span', 'set-words');
          words.append(el('span', 'set-title', st.label), el('span', 'set-value', st.note));
          card.append(pic, words);
          list.append(card);
          if (st === cur && st.setting) {
            const s = st.setting;
            const sub = el('div', 'set-sub');
            sub.append(el('span', 'set-value', s.label),
              choose('setting', s.choices, s.get(), (v) => s.set(v)));
            list.append(sub);
          }
        }
      };
      draw();
      body.append(list, el('p', 'set-foot', 'A pick restyles Home and every page\'s header band at once. On a desktop the page beside Settings changes as you pick.'));
    });
  }

  function graphPanel() {
    const F = B3.franchise.get();
    const games = F ? B3.home.content(F.league, F.season).games.filter((g) => g.rs !== null) : [];
    const spark = (kind) => {
      const W = 240, H = 44, s = svg(W, H, 'set-spark');
      if (!games.length) return s;
      const n = games.length, dx = W / Math.max(n, 1);
      if (kind === 'over') {
        let v = 0, d = 'M0 ' + H / 2;
        const vals = games.map((g) => (v += g.rs > g.ra ? 1 : -1));
        const top = Math.max(10, ...vals.map(Math.abs));
        vals.forEach((x, i) => { d += ' L' + ((i + 1) * dx).toFixed(1) + ' ' + (H / 2 - x / top * (H / 2 - 2)).toFixed(1); });
        path(s, 'M0 ' + H / 2 + 'H' + W, { stroke: 'currentColor', 'stroke-opacity': '0.25', fill: 'none' });
        path(s, d, { stroke: 'currentColor', 'stroke-width': '1.6', fill: 'none' });
      } else {
        let d = '';
        games.forEach((g, i) => {
          const m = kind === 'wl' ? (g.rs > g.ra ? 4 : -4) : Math.max(-10, Math.min(10, g.rs - g.ra));
          const y = m / 10 * (H / 2 - 2), x = (i + 0.5) * dx;
          d += 'M' + x.toFixed(1) + ' ' + H / 2 + 'V' + (H / 2 - y).toFixed(1);
        });
        path(s, d, { stroke: 'currentColor', 'stroke-width': Math.max(1, dx * 0.6).toFixed(1), fill: 'none' });
      }
      return s;
    };
    panel('Season graph', 'graph', (body) => {
      const card = choose('graph', GRAPH, B3.look.graph(), (v) => B3.look.setGraph(v), true);
      // Each choice drawn from your own season so far, so the words have a picture.
      card.querySelectorAll('.set-radio').forEach((b, i) => b.querySelector('.set-words').append(spark(GRAPH[i][0])));
      body.append(soon('Every Home style draws your season this way. The standings\' last-ten graphs stay one size a game.'), card);
    });
  }

  function screenPanel() {
    panel('Light and dark', 'screen', (body) => {
      body.append(el('h3', 'set-head', 'Light or dark'),
        choose('scheme', SCHEME, get('scheme', 'device'), (v) => { set('scheme', v); sampleOnly('Light or dark'); }),
        el('p', 'set-foot', 'Following the device turns dark when your phone or computer does. On Samsung Internet, its own "Use website dark theme" (Labs) must be on.'),
        el('h3', 'set-head', 'Motion'),
        choose('motion', MOTION, get('motion', 'device'), (v) => { set('motion', v); sampleOnly('Motion'); }),
        el('p', 'set-foot', 'Less motion: the sims, the skyline\'s sky and the jersey\'s stitches jump instead of moving.'));
    });
  }

  function aboutPanel() {
    panel('About', 'about', (body) => {
      body.append(h('div', { class: 'set-status' }, el('strong', null, 'Diamond Dash'), el('span', null, 'Version ' + B3.VERSION + ' · made from scratch as Baseball3')),
        group(null, [
          h('p', { class: 'set-pad set-text' }, 'Every nickname, player, coach and logo is invented. The cities and states are real.'),
          h('p', { class: 'set-pad set-text' }, 'Your franchise and these settings stay in this browser. Nothing is sent anywhere; Export keeps a copy.')
        ]));
    });
  }

  // ---- The main list ----
  function open() {
    const p = B3.popup.open({
      kind: 'menu', title: 'Settings',
      build: (body, pp) => {
        pp.el.classList.add('settings');
        drawer = { box: pp.el, depthTitle: 'Settings', redraw: () => { body.replaceChildren(); fill(body); } };
        fill(body);
      },
      onClose: () => { drawer = null; }
    });
    return p;
  }
  function fill(body) {
    const T = teamInfo(), busy = B3.franchise.busy();
    const styleNow = B3.look.style();
    body.append(
      group('Your franchise', [
        T && row('Your team', { act: 'team', team: T.colors, value: T.city + ' ' + T.name + ' · name and colors', later: 'later', kind: 'panel', go: teamPanel }),
        row('Saves', { act: 'saves', icon: 'saves', value: T ? 'Saved after every day · export, import, backup' : 'Import a save or restore the backup', kind: 'panel', go: savesPanel }),
        row('New franchise', { act: 'new', icon: 'new', value: 'Pick a team and start a season', kind: 'page', off: busy, go: () => B3.router.go('#/new') })
      ]),
      group('Playing', [
        row('Difficulty', { act: 'difficulty', icon: 'difficulty', value: label(DIFF, get('difficulty', 'medium')), later: 'M4', kind: 'panel', go: difficultyPanel }),
        row('Game view', { act: 'gameview', icon: 'gameview', value: 'Pace: ' + label(PACE, get('pace', 'normal')) + ' · Sound: ' + (get('sound', 'off') === 'on' ? 'On' : 'Off'), later: 'M4', kind: 'panel', go: gameViewPanel }),
        row('Quick Game', { act: 'quick', icon: 'quick', value: 'One game, any two teams, right now', later: 'M4', kind: 'page', go: () => sampleOnly('Quick Game') })
      ]),
      group('Look', [
        row('Home style', { act: 'style', icon: 'home', value: styleNow ? styleNow.label : '', kind: 'panel', go: stylePanel }),
        row('Season graph', { act: 'graph', icon: 'graph', value: label(GRAPH, B3.look.graph()), kind: 'panel', go: graphPanel }),
        row('Light and dark', { act: 'screen', icon: 'screen', value: label(SCHEME, get('scheme', 'device')), kind: 'panel', go: screenPanel })
      ]),
      group('Help', [
        row('How to play', { act: 'howto', icon: 'howto', value: 'From your first day to a title', kind: 'page', go: () => B3.router.go('#/how-to-play') }),
        row('Words and numbers', { act: 'reference', icon: 'reference', value: 'The Library\'s Reference: ratings, stats, rules', kind: 'page', go: () => B3.router.go('#/library/reference') }),
        row('About', { act: 'about', icon: 'about', value: 'Version ' + B3.VERSION, kind: 'panel', go: aboutPanel })
      ])
    );
    if (busy) body.append(el('p', 'set-foot', 'A sim is running: Stop it to use the saves or start a new franchise.'));
  }

  // ---- How to play: a page with its own address (opens with or without a franchise) ----
  const CHAPTERS = [
    ['first-day', 'Your first day', 'Pick a team, read Home, and sim your first day.', ''],
    ['home', 'Home and the sims', 'Today\'s game, the sims and Stop, the news and your alerts.', ''],
    ['manage', 'Managing your team', 'The overview, the lineup cards, the rotation and bullpen, call-ups, and what the staff does for you.', '3.3'],
    ['play', 'Playing a game', 'Batting, pitching and fielding from behind the batter; the field view.', 'M4'],
    ['season', 'The season and the postseason', 'The schedule, the wild cards, the bracket and the awards.', 'M5'],
    ['improve', 'Improving your team', 'Trades, free agency, the draft and the offseason calendar.', 'M6–M7'],
    ['money', 'Money', 'Payroll and contracts, kept light.', 'M7'],
    ['library', 'Finding things', 'The Library: standings, leaders, players, teams and the Reference.', '']
  ];
  function howToPlay(view, route) {
    const page = el('div', 'howto');
    const head = el('header', 'page-head');
    head.append(el('div', 'crumb', 'Settings ›'), el('h1', 'page-title', 'How to play'), el('p', 'page-sub', 'Short chapters, each with its own address. Words in blue open the Reference.'));
    const body = el('div', 'page-body');
    const list = el('ol', 'howto-list');
    const want = route.parts[0];
    for (const [k, name, line, when] of CHAPTERS) {
      const li = el('li', 'howto-ch' + (k === want ? ' is-open' : ''));
      const a = B3.dom.link('', '#/how-to-play/' + k, 'howto-link');
      a.append(el('span', 'set-title', name), el('span', 'set-value', line));
      if (when) a.append(el('span', 'set-later', when));
      li.append(a);
      if (k === want) li.append(el('p', 'howto-text', 'M8 writes this chapter: a few short paragraphs and a picture or two, each term linked to the Reference (for example "' + (k === 'manage' ? 'wRC+' : 'overall') + '").'));
      list.append(li);
    }
    body.append(list);
    page.append(head, el('div', 'band'), body);
    view.append(page);
  }

  B3.setSample = { open: open, howToPlay: howToPlay };
})(typeof globalThis !== 'undefined' ? globalThis : this);
