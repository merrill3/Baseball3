// The pages of step 3.1 (M3, Sessions 45-46): the welcome page (a first visit with no save), New franchise (owner's choice,
// Session 41: it asks only for the team), Home (drawn by the current Home style, B3.look.style(), with B3.homeSim's sims) and
// the other tabs' placeholder pages until steps 3.2 and 3.3 (Manage Team shows your alerts meanwhile, Session 41's default,
// so Home's count links somewhere). A paper page is a header band in the team's color (the title, then the Home style's
// band: B3.look.style().band) and the page's body on paper. Every wording and layout here is Claude's default.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, button, link, h } = B3.dom;
  const say = (t, bad, pg) => B3.shell.say(t, bad, pg);
  const failSay = (e) => say(e && e.message ? e.message : String(e), true);

  // A paper page: the header band (crumb, title, a line under it, then the style's band) and the body it returns.
  let redrawBand = null;
  function paperPage(view, text, sub, crumb) {
    const head = el('header', 'page-head');
    if (crumb) head.append(el('div', 'crumb', crumb));
    head.append(el('h1', 'page-title', text));
    if (sub) head.append(el('p', 'page-sub', sub));
    const band = el('div', 'band');
    const body = el('div', 'page-body');
    view.append(head, band, body);
    const F = B3.franchise.get();
    redrawBand = null;
    // The band follows the current style (it can change in Settings while the page is open).
    if (F && B3.look.style()) {
      redrawBand = () => {
        const style = B3.look.style();
        if (!band.isConnected) return;
        band.hidden = !style.band;
        if (style.band) style.band(band, B3.home.content(F.league, F.season));
      };
      redrawBand();
    } else band.hidden = true;
    return body;
  }
  let rt = null;
  root.addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (redrawBand) redrawBand(); }, 120); });
  B3.look.on(() => { if (redrawBand) redrawBand(); });

  function card(cls, heading) {
    const c = el('section', 'card' + (cls ? ' ' + cls : ''));
    if (heading) c.append(el('h2', 'card-title', heading));
    return c;
  }

  // ---- Welcome ----
  B3.router.page('welcome', {
    title: 'Welcome', needs: 'none',
    render: (view) => {
      const wrap = el('div', 'welcome');
      wrap.append(el('span', 'welcome-mark'), el('h1', 'welcome-title', B3.NAME),
        el('p', 'welcome-line', 'A baseball game for your browser. Take over one of 30 teams and play a 162-game season.'));
      if (B3.franchise.loadError) wrap.append(el('p', 'note bad', B3.franchise.loadError));
      const row = el('div', 'welcome-actions');
      const start = link('Start a new franchise', '#/new', 'btn primary big');
      start.dataset.act = 'start-new';
      row.append(start, button('Import a save', 'import', () => B3.shell.importPick(), 'big'));
      wrap.append(row);
      const slot = el('div', 'welcome-restore');
      wrap.append(slot);
      B3.franchise.backup().then((b) => {
        if (!b || !slot.isConnected) return;
        const what = b.broken ? 'damaged' : (b.team || 'franchise') + (b.record ? ', ' + b.record : '') + ', day ' + B3.franchise.dayOf(b);
        slot.append(el('span', 'note', 'A backup is kept: ' + what + '. Restore it from ☰.'));
      }, () => {});
      if (B3.store.kind === 'memory') wrap.append(el('p', 'note', 'This browser window can\'t keep saves: they last until the page closes. Use Export in Settings (⚙).'));
      wrap.append(el('p', 'version', 'Baseball3 · version ' + B3.VERSION));
      view.append(wrap);
    }
  });

  // ---- New franchise ----
  B3.router.page('new', {
    title: 'New franchise', needs: 'any',
    render: (view) => {
      const F = B3.franchise.get();
      const page = paperPage(view, 'New franchise', 'Pick the team you will run. ' + (F ? 'Your current franchise is kept as the backup.' : ''));
      let pick = null;
      const go = button('Start', 'start', null, 'primary big');
      go.disabled = true;
      const picked = el('p', 'pick-line', 'No team picked yet.');
      const grid = el('div', 'team-grid');
      const sel = (id, b) => {
        pick = id;
        for (const x of grid.querySelectorAll('.team-btn')) x.setAttribute('aria-pressed', x === b ? 'true' : 'false');
        picked.textContent = 'You will run the ' + B3.teams.byId(id).full + '.';
        go.disabled = false;
      };
      for (const lg of B3.teams.LEAGUES) {
        for (const d of lg.divisions) {
          const box = el('div', 'team-group');
          box.append(el('h2', 'card-title', lg.name + ' ' + d.name));
          for (const id of d.teams) {
            const t = B3.teams.byId(id);
            const b = button('', 'team', null, 'team-btn');
            b.dataset.team = id;
            b.setAttribute('aria-pressed', 'false');
            const sw = el('span', 'swatch');
            sw.setAttribute('aria-hidden', 'true');
            sw.style.background = 'linear-gradient(135deg, ' + t.colors[0] + ' 50%, ' + t.colors[1] + ' 50%)';
            b.append(sw, h('span', { class: 'team-name' }, el('span', 'team-city', t.city), ' ', el('span', 'team-nick', t.name)));
            b.addEventListener('click', () => sel(id, b));
            box.append(b);
          }
          grid.append(box);
        }
      }
      const start = () => {
        if (!pick) return;
        go.disabled = true;
        say('Making a new league…');
        B3.franchise.start(pick).then(() => { say('New franchise started and saved.', false, 'home'); B3.router.go('#/home', { replace: true }); },
          (e) => { go.disabled = false; failSay(e); });
      };
      go.addEventListener('click', () => {
        if (!B3.franchise.get()) { start(); return; }
        B3.popup.confirm('Start a new franchise with the ' + B3.teams.byId(pick).full + '? Your current franchise is kept as the backup.', { yes: 'Start' })
          .then((ok) => { if (ok) start(); });
      });
      const foot = el('div', 'pick-foot');
      foot.append(picked, go);
      page.append(grid, foot);
    }
  });

  // ---- Home: drawn by the current Home style (B3.look.style()); the sims are B3.homeSim's ----
  B3.router.page('home', {
    title: 'Home', tab: 'home',
    render: (view) => {
      const wrap = el('div', 'home');
      view.replaceChildren(el('h1', 'sr-only', 'Home'), wrap);
      let cur = null, preview = null, prevPlayed = null;
      const draw = (kind) => {
        const F = B3.franchise.get();
        if (!F) return;
        const L = F.league, S = F.season;
        const c = B3.home.content(L, S);
        cur = c;
        const sim = B3.homeSim.state();
        const playedAll = c.played + c.extra.filter((g) => g.rs !== null).length;
        sim.done = sim.running ? playedAll - sim.startPlayed : 0;
        // The games played since the last drawing grow in (none on the first drawing).
        const grow = prevPlayed !== null && c.played > prevPlayed ? prevPlayed : undefined;
        prevPlayed = c.played;
        wrap.dataset.day = String(S.day);
        wrap.dataset.record = c.record.W + '-' + c.record.L;
        wrap.dataset.date = c.date;
        wrap.dataset.phase = c.phase;
        const p = c.place;
        const gbText = p.rank === 1 ? (c.division[1] && c.division[1].GB ? ' · +' + c.division[1].gb : '') : p.gb ? ' · ' + c.division[p.rank - 1].gb + ' GB' : '';
        B3.shell.note((p.gb === 0 && p.rank > 1 ? 'Tied for 1st' : p.ord), ' in the ' + p.division, gbText);
        // Keep the keyboard's place across the redraw: the same control, or Stop once a sim has started from it.
        // (Only for the keyboard: a mouse's click leaves no lit preview behind.)
        const ae = root.document.activeElement;
        let had = null;
        try { had = wrap.contains(ae) && ae.matches(':focus-visible') ? ae.dataset.act : null; } catch (e) { had = null; }
        const style = B3.look.style();
        const out = style.home(wrap, { content: c, sim: sim, league: L, season: S, grow: grow, fresh: kind === 'simEnd',
          sims: (cls) => B3.homeSim.buttons(c, cls) });
        preview = out && out.preview ? out.preview : null;
        if (had) {
          const again = wrap.querySelector('[data-act="' + had + '"]:not([disabled])') || (sim.running ? wrap.querySelector('[data-act="stop"]') : null) ||
            wrap.querySelector('[data-sim]:not([disabled])');
          if (again) again.focus({ preventScroll: true });
        }
      };
      draw();
      // The sims (one handler for every style's buttons).
      const onClick = (e) => {
        const b = e.target.closest && e.target.closest('[data-sim]');
        if (!b || b.disabled || !cur) return;
        const k = b.dataset.sim;
        if (k === 'date') { B3.homeSim.datePopup(cur); return; }
        const r = cur.reach[k];
        if (!r) return;
        say('');
        B3.homeSim.run(k, r.to).then((x) => { if (x.stopped) say('Stopped. Saved.'); }, failSay);
      };
      // Pointing at or focusing a sim lights the games it would play (desktops and keyboards).
      let lit = null;
      const light = (e) => {
        if (!preview || !cur) return;
        const b = e.target.closest && e.target.closest('[data-sim]');
        const k = b && !b.disabled ? b.dataset.sim : null;
        const r = k && k !== 'date' ? cur.reach[k] : null;
        const key = r ? k : null;
        if (key === lit) return;
        lit = key;
        for (const x of wrap.querySelectorAll('[data-sim]')) x.classList.toggle('lit', x.dataset.sim === key);
        preview(r ? [cur.day, r.to === Infinity ? 1e9 : r.to - 1] : null);
      };
      const unlight = () => { if (lit) { lit = null; for (const x of wrap.querySelectorAll('[data-sim].lit')) x.classList.remove('lit'); if (preview) preview(null); } };
      wrap.addEventListener('click', onClick);
      wrap.addEventListener('mouseover', light);
      wrap.addEventListener('focusin', light);
      wrap.addEventListener('mouseleave', unlight);
      wrap.addEventListener('focusout', (e) => { if (!wrap.contains(e.relatedTarget)) unlight(); });
      let rt = null;
      const onResize = () => { clearTimeout(rt); rt = setTimeout(() => { lit = null; draw(); }, 120); };
      root.addEventListener('resize', onResize);
      const offF = B3.franchise.on((kind) => {
        if ((kind === 'day' || kind === 'simEnd' || kind === 'busy') && B3.franchise.get()) { lit = null; draw(kind); }
      });
      const offL = B3.look.on(() => draw());
      // Leaving Home: the style stops its clock and its motion (the skyline's sky; a style with nothing running has no leave).
      return () => {
        offF(); offL(); root.removeEventListener('resize', onResize); clearTimeout(rt);
        const st = B3.look.style();
        if (st && st.leave) st.leave();
      };
    }
  });

  // ---- Manage Team (the alerts until step 3.3) ----
  B3.router.page('manage', {
    title: 'Manage Team', tab: 'manage',
    render: (view) => {
      const F = B3.franchise.get();
      const page = paperPage(view, 'Manage Team', 'The overview, roster, lineup and pitching pages come in step 3.3. Until then, here are your team\'s alerts.');
      const list = B3.home.alerts(F.league, F.season);
      const c = card('alerts', 'Alerts');
      if (!list.length) c.append(el('p', 'muted', 'Nothing needs your attention.'));
      else {
        const ul = el('ul', 'list alert-list');
        for (const a of list) {
          if (a.kind === 'injury') ul.append(h('li', { class: 'alert-injury' }, el('strong', null, a.name), ': ' + a.text + (/out for the season/.test(a.text) ? '' : ' · ' + a.backLabel)));
          else ul.append(h('li', { class: 'alert-move' }, el('span', 'when', B3.calendar.label(a.day, 'md')), ' ', a.text));
        }
        c.append(ul);
      }
      page.append(c);
    }
  });

  // ---- The placeholder tabs ----
  const later = [
    ['improve', 'Improve Team', 'Trades, free agency and the draft live here (M7), with the offseason calendar (M6). A placeholder page comes in step 3.3.'],
    ['finances', 'Finances', 'Budget, payroll and contracts live here, kept light. They come in M7; a placeholder page comes in step 3.3.'],
    ['library', 'Library', 'Players, teams, standings, leaders and the reference pages live here. The Library comes in step 3.2.']
  ];
  for (const [name, label, text] of later) {
    B3.router.page(name, {
      title: label, tab: name,
      render: (view) => {
        const page = paperPage(view, label);
        const c = card('placeholder');
        c.append(el('p', null, text));
        page.append(c);
      }
    });
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
