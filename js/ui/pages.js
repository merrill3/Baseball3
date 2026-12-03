// The pages of step 3.1 (M3, Session 45): the welcome page (a first visit with no save), New franchise (owner's choice,
// Session 41: it asks only for the team), Home (plain until the Home styles, tasks 6-11) and the other tabs' placeholder
// pages until steps 3.2 and 3.3 (Manage Team shows your alerts meanwhile, Session 41's default, so Home's count links
// somewhere). Every wording and layout here is Claude's default.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, button, link, h } = B3.dom;
  const say = (t, bad, pg) => B3.shell.say(t, bad, pg);
  const failSay = (e) => say(e && e.message ? e.message : String(e), true);

  function title(text, sub) {
    const head = el('div', 'page-head');
    head.append(el('h1', 'page-title', text));
    if (sub) head.append(el('p', 'page-sub', sub));
    return head;
  }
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
      wrap.append(el('h1', 'welcome-title', B3.NAME),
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
      view.append(title('New franchise', 'Pick the team you will run. ' + (F ? 'Your current franchise is kept as the backup.' : '')));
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
            sw.style.background = 'linear-gradient(135deg, ' + t.colors[0] + ' 50%, ' + t.colors[1] + ' 50%)';
            b.append(sw, el('span', 'team-city', t.city), el('span', 'team-nick', t.name));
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
      view.append(grid, foot);
    }
  });

  // ---- Home (plain; the styles come in tasks 6-11) ----
  function simButton(label, act, r, to) {
    const b = button('', act, () => {
      say('');
      B3.franchise.sim(to).then((x) => { if (x.stopped) say('Stopped. Saved.'); }, failSay);
    }, 'sim-btn');
    b.append(el('span', 'sim-label', label));
    const n = r.games;
    b.append(el('span', 'sim-sub', (n === 1 ? '1 game' : n + ' games') + (r.lastLabel ? ' · to ' + r.lastLabel : '')));
    return b;
  }

  function drawHome(view) {
    const F = B3.franchise.get();
    const L = F.league, S = F.season;
    const c = B3.home.content(L, S);
    const simming = B3.franchise.simming();
    view.replaceChildren();
    const page = el('div', 'home');
    page.dataset.day = String(S.day);
    view.append(page);
    const head = title('Home');
    head.querySelector('h1').classList.add('sr-only');
    page.append(head);

    // Today.
    const today = card('today');
    today.append(el('p', 'home-date', c.date));
    const g = c.today.game;
    if (c.today.kind === 'game' || c.today.kind === 'off' || c.today.kind === 'break') {
      const line = el('p', 'today-line');
      if (c.today.kind !== 'game') line.append(el('span', 'today-kind', c.today.text + ' Next: '));
      line.append(el('strong', null, (g.home ? 'vs ' : 'at ') + g.oppName), el('span', 'muted', ' (' + g.oppRecord + ')'));
      today.append(line, el('p', 'today-meta muted', 'Game ' + g.n + ' of 162 · ' + (c.today.kind === 'game' ? '' : g.dateLabel + ' · ') + g.park + ' · game ' + g.series.game + ' of ' + g.series.of + ' in the series'));
    } else {
      today.append(el('p', 'today-line', c.verdict ? c.verdict.text + '.' : c.today.text));
      if (c.verdict) today.append(el('p', 'today-meta muted', 'The postseason comes in M5.'));
    }
    const sims = el('div', 'sims');
    if (simming) {
      const stop = button('Stop', 'stop', null, 'sim-btn stop');
      // On press, since the page redraws as each day is played (Session 44's note).
      const doStop = (e) => { e.preventDefault(); B3.franchise.stop(); stop.disabled = true; stop.textContent = 'Stopping…'; };
      stop.addEventListener('pointerdown', doStop);
      stop.addEventListener('click', doStop);
      sims.append(stop, el('p', 'sim-progress', 'Simulating… ' + c.dateShort));
    } else if (c.reach.today) {
      const r = c.reach;
      sims.append(simButton('Sim today', 'sim-today', r.today, r.today.to));
      if (r.week) sims.append(simButton('A week', 'sim-week', r.week, r.week.to));
      if (r.month) sims.append(simButton('A month', 'sim-month', r.month, r.month.to));
      sims.append(simButton('To the end', 'sim-end', r.end, Infinity));
    }
    today.append(sims);
    page.append(today);

    // The record.
    const rec = card('record');
    rec.append(h('p', { class: 'rec-big' }, el('span', 'rec-wl', c.record.W + '-' + c.record.L), el('span', 'rec-pct muted', ' ' + c.record.pct)),
      el('p', 'rec-place', c.place.text),
      el('p', 'muted', [c.record.streak ? 'Streak ' + c.record.streak : null, 'Last 10: ' + c.record.last10,
        'Runs ' + c.record.RS + '-' + c.record.RA + ' (' + (c.record.diff > 0 ? '+' : '') + c.record.diff + ')'].filter((x) => x).join(' · ')));
    page.append(rec);

    // Alerts.
    const al = link('', '#/manage', 'card alerts-link');
    al.dataset.act = 'alerts';
    al.append(el('span', 'alerts-n', String(c.alerts)), el('span', null, c.alerts === 1 ? ' alert for your team' : ' alerts for your team'), el('span', 'go', '›'));
    page.append(al);

    // News.
    const news = card('news', 'League news');
    if (!c.news.length) news.append(el('p', 'muted', 'Quiet around the league.'));
    else {
      const ul = el('ul', 'news-list');
      for (const n of c.news) ul.append(h('li', null, el('span', 'news-date muted', B3.calendar.label(Math.min(n.day, S.days - 1), 'md')), ' ', n.text));
      news.append(ul);
    }
    page.append(news);

    // The division.
    const dv = card('division', c.place.division);
    const tb = el('table', 'standings');
    tb.append(h('thead', null, h('tr', null, h('th', { scope: 'col', class: 'l' }, 'Team'), h('th', { scope: 'col' }, 'W'), h('th', { scope: 'col' }, 'L'),
      h('th', { scope: 'col' }, 'Pct'), h('th', { scope: 'col' }, 'GB'), h('th', { scope: 'col', class: 'wide' }, 'L10'), h('th', { scope: 'col', class: 'wide' }, 'Strk'))));
    const body = el('tbody');
    for (const r of c.division) {
      body.append(h('tr', { class: r.me ? 'me' : null }, h('th', { scope: 'row', class: 'l' }, r.city + ' ' + r.name), h('td', null, String(r.W)), h('td', null, String(r.L)),
        h('td', null, r.pct), h('td', null, r.gb), h('td', { class: 'wide' }, r.last10), h('td', { class: 'wide' }, r.streak || '–')));
    }
    tb.append(body);
    dv.append(tb, h('p', { class: 'muted small' }, 'Full standings come with the Library (step 3.2).'));
    page.append(dv);
  }

  B3.router.page('home', {
    title: 'Home', tab: 'home',
    render: (view) => {
      drawHome(view);
      return B3.franchise.on((kind) => {
        if ((kind === 'day' || kind === 'simEnd' || kind === 'busy') && B3.franchise.get()) drawHome(view);
      });
    }
  });

  // ---- Manage Team (the alerts until step 3.3) ----
  B3.router.page('manage', {
    title: 'Manage Team', tab: 'manage',
    render: (view) => {
      const F = B3.franchise.get();
      view.append(title('Manage Team', 'The overview, roster, lineup and pitching pages come in step 3.3. Until then, here are your team\'s alerts.'));
      const list = B3.home.alerts(F.league, F.season);
      const c = card('alerts', 'Alerts');
      if (!list.length) c.append(el('p', 'muted', 'Nothing needs your attention.'));
      else {
        const ul = el('ul', 'alert-list');
        for (const a of list) {
          if (a.kind === 'injury') ul.append(h('li', { class: 'alert-injury' }, el('strong', null, a.name), ': ' + a.text + ' · ' + a.backLabel));
          else ul.append(h('li', { class: 'alert-move' }, el('span', 'muted', B3.calendar.label(a.day, 'md') + ' '), a.text));
        }
        c.append(ul);
      }
      view.append(c);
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
        view.append(title(label));
        const c = card('placeholder');
        c.append(el('p', null, text));
        view.append(c);
      }
    });
  }
})(typeof globalThis !== 'undefined' ? globalThis : this);
