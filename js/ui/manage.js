// Manage Team (M3 step 3.3, Session 58; the page map and the overview's decisions are docs/look/manage/notes.md, Session 50):
// the address, the page bar with the Auto-manage switch and its popup, and the overview (where you stand, strengths and needs,
// today's game, the alerts). Roster, Lineup, Pitching and Injuries register their pages here (B3.mt.register) from
// manage-*.js. The figures are B3.manage's; every edit is B3.staff's, saved at once. Every wording and layout is Claude's
// default unless DESIGN.md section 9 says the owner chose it (assessment-first; the overview's parts; Auto-manage's parts).
//
//   B3.mt.register(k, fn)       a page: fn(view, route, F) draws #/manage/<k>/...
//   B3.mt.page(view, k, title, sub)  the paper page with the crumb (off the overview), the page bar and the switch; returns the body
//   B3.mt.plink(L, id, cls)     a player's name linked to his Library page
//   B3.mt.body(L, parts)        an item's body ([text | { player: id }]) as nodes
//   B3.mt.changed(res)          after an edit: { ok } saves and redraws; { ok: false, why } shows why (a toast); returns res.ok
//   B3.mt.PAGES, B3.mt.PARTS    the page bar's pages and Auto-manage's parts
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h, button } = B3.dom;

  const PAGES = [
    { k: '', name: 'Overview', line: 'How your team is doing, what it needs, and today\'s game.' },
    { k: 'roster', name: 'Roster', line: 'The 26, the injured list and the reserves: call-ups and send-downs.' },
    { k: 'lineup', name: 'Lineup', line: 'The batting order and positions against right- and left-handed starters, and the bench.' },
    { k: 'pitching', name: 'Pitching', line: 'The rotation\'s order and the bullpen\'s roles, with who is rested today.' },
    { k: 'injuries', name: 'Injuries', line: 'Your injured players, who fills in for each, and when they\'re due back.' }
  ];
  // Auto-manage's three parts (owner's choice, Session 50).
  const PARTS = [
    { k: 'lineup', name: 'Lineup', staff: 'The staff sets the order and positions by ability, and gives the regulars their days off.' },
    { k: 'pitching', name: 'Pitching', staff: 'The staff orders the rotation ace first and the bullpen by ability.' },
    { k: 'roster', name: 'Roster moves', staff: 'The staff calls up and sends down: fill-ins for the injured, the bullpen shuttle, a better reserve now and then.' }
  ];
  const renders = {};
  const ord = (n) => B3.home.ord(n);
  const f2 = (x) => (x === null || x === undefined ? '—' : x.toFixed(2));
  const sign = (x) => (x > 0 ? '+' : x < 0 ? '−' : '') + Math.abs(Math.round(x));
  const art = (n) => (/^(8|11|18)/.test(String(n)) ? 'an' : 'a');
  const P = (L, id) => B3.staff.player(L, id);

  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }
  function plink(L, id, cls) { const p = P(L, id); return link(p ? p.name : id, '#/library/players/' + id, cls || 'mt-p'); }
  function body(L, parts) { return parts.map((x) => (typeof x === 'string' ? x : plink(L, x.player))); }

  // ---- After an edit: save at once (the autosave), redraw, or say why not ----
  let toastT = null;
  function toast(text) {
    let t = document.querySelector('.mt-toast');
    if (!t) { t = el('div', 'mt-toast'); t.setAttribute('role', 'status'); document.body.append(t); }
    t.textContent = text;
    t.classList.add('on');
    clearTimeout(toastT);
    toastT = setTimeout(() => t.classList.remove('on'), 4200);
  }
  function changed(res, keep) {
    if (!res.ok) { toast(res.why); return false; }
    B3.franchise.saveNow().catch(() => toast('Could not save: your browser\'s storage may be full.'));
    if (!keep) { if (B3.shell && B3.shell.keepScroll) B3.shell.keepScroll(); B3.router.refresh(); }
    return true;
  }

  // ---- The page bar (every Manage Team page) and Auto-manage beside it ----
  function bar(cur) {
    const F = B3.franchise.get(), mine = B3.staff.mine(F.season, F.season.user);
    const wrap = el('div', 'mt-top');
    const nav = el('nav', 'lib-bar mt-bar');
    nav.setAttribute('aria-label', 'Manage Team');
    for (const p of PAGES) {
      const a = link(p.name, '#/manage' + (p.k ? '/' + p.k : ''), 'lib-bar-a');
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const on = PARTS.filter((p) => !mine[p.k]).length;
    const btn = button('', 'auto', openAuto, 'mt-auto' + (on ? ' on' : ''));
    btn.append(el('span', 'mt-auto-k', 'Auto-manage'), el('span', 'mt-auto-v', on === 3 ? 'On' : on === 0 ? 'Off' : on + ' of 3'),
      el('span', 'mt-switch' + (on === 3 ? ' on' : on ? ' part' : ''), ''));
    btn.title = 'Who runs the lineup, the pitching and the roster moves';
    btn.setAttribute('aria-label', 'Auto-manage: ' + (on === 3 ? 'on' : on === 0 ? 'off' : on + ' of 3 parts on'));
    wrap.append(nav, btn);
    return wrap;
  }
  function openAuto() {
    B3.popup.open({
      title: 'Auto-manage',
      build: (bodyEl, pop) => {
        const F = B3.franchise.get(), L = F.league, S = F.season, mine = B3.staff.mine(S, S.user);
        bodyEl.append(el('p', 'note', 'Your staff runs each part the way the CPU teams run theirs. Take over a part and it stays as you set it; change a part by hand and it becomes yours. Injuries are always covered: if a part of yours can\'t field a team, the staff fills the gap and tells you in the alerts.'));
        const ul = el('ul', 'list mt-parts');
        for (const p of PARTS) {
          const li = el('li');
          const seg = el('div', 'mt-seg');
          seg.setAttribute('role', 'group');
          seg.setAttribute('aria-label', p.name);
          for (const [staff, label] of [[true, 'Staff'], [false, 'Mine']]) {
            const isOn = !mine[p.k] === staff;
            const b = button(label, 'auto-' + p.k + '-' + (staff ? 'staff' : 'mine'), () => {
              if (isOn) return;
              B3.staff.setMine(L, S, S.user, p.k, !staff);
              changed({ ok: true }, true);
              pop.close();
              B3.router.refresh();
            }, isOn ? 'on' : '');
            b.setAttribute('aria-pressed', String(isOn));
            seg.append(b);
          }
          li.append(h('div', { class: 'mt-part-head' }, el('strong', null, p.name), seg),
            el('p', 'note', mine[p.k] ? 'Yours: it stays as you set it. "Staff" hands it back (the staff re-sets it by ability).' : p.staff));
          ul.append(li);
        }
        bodyEl.append(ul);
      }
    });
  }

  // A Manage Team page: the header (with the crumb off the overview), the band, the page bar.
  function page(view, k, title, sub) {
    const F = B3.franchise.get(), t = F.league.byId(F.season.user);
    const pg = PAGES.find((x) => x.k === k);
    const b = B3.paper.page(view, title || (pg ? pg.name : 'Manage Team'), sub !== undefined ? sub : k ? (pg ? pg.line : '') : 'The ' + t.full + ': how you\'re doing, what you need, and today\'s game.',
      k ? { crumb: ['Manage Team ›', '#/manage'] } : {});
    b.classList.add('mt');
    b.append(bar(k));
    return b;
  }
  // A line saying a part is yours, with the hand-back (every page that edits a part).
  function yours(part, what) {
    const F = B3.franchise.get(), S = F.season, mine = B3.staff.mine(S, S.user);
    const p = el('p', 'mt-mine' + (mine[part] ? ' on' : ''));
    const are = /s$/.test(what || '') ? ' are ' : ' is ';
    if (mine[part]) {
      p.append(el('span', null, (what || 'This') + are + 'yours: ' + (are === ' are ' ? 'they stay' : 'it stays') + ' as you set ' + (are === ' are ' ? 'them' : 'it') + '. '),
        button('Let the staff set it', 'staff-' + part, () => { B3.staff.setMine(F.league, S, S.user, part, false); changed({ ok: true }); }, 'mt-linkbtn'));
    } else p.append(el('span', null, (what || 'This') + are + 'the staff\'s. Change ' + (are === ' are ' ? 'them' : 'it') + ' by hand and ' + (are === ' are ' ? 'they become' : 'it becomes') + ' yours.'));
    return p;
  }

  // ---- The overview's parts ----
  // The ladder: 30 places, 1st at the left; your chip at this season's rank, a ring at the rank on paper.
  function ladder(a, r, x, colors) {
    const row = el('div', 'mt-area');
    const name = link('', '#/manage/' + a.page, 'mt-area-name');
    name.append(el('span', null, a.name), el('b', 'mt-area-rank', r.res ? ord(r.res) : '—'));
    const track = el('div', 'mt-track');
    track.setAttribute('role', 'img');
    track.setAttribute('aria-label', a.name + ': ' + (r.res ? ord(r.res) + ' of 30 this season, ' : 'no games yet, ') + ord(r.paper) + ' on paper');
    const at = (n) => ((n - 1) / 29 * 100) + '%';
    track.append(el('span', 'mt-zone top'), el('span', 'mt-zone low'));
    if (r.res) {
      const lo = Math.min(r.res, r.paper), hi = Math.max(r.res, r.paper);
      const span = el('span', 'mt-gap');
      span.style.left = at(lo); span.style.width = 'calc(' + at(hi) + ' - ' + at(lo) + ')';
      track.append(span);
    }
    const ring = el('span', 'mt-ring'); ring.style.left = at(r.paper);
    track.append(ring);
    if (r.res) { const dot = chip(colors, 'mt-dot'); dot.style.left = at(r.res); track.append(dot); }
    row.append(name, track, el('span', 'mt-area-val', r.res ? areaFig(a.k, x) : 'no games'));
    return row;
  }
  function areaFig(k, x) {
    switch (k) {
      case 'hit': return Math.round(x.res.hit) + ' wRC+';
      case 'run': return sign(x.res.run) + ' runs';
      case 'fld': return sign(x.res.fld) + ' runs';
      case 'sp': return f2(x.pit.sp.ERA) + ' ERA';
      case 'rp': return f2(x.pit.rp.ERA) + ' ERA';
    }
    return '';
  }

  function standCard(L, S, C) {
    const c = B3.paper.card('mt-stand', 'Where you stand');
    const V = B3.manage.record(L, S), R = B3.manage.ranks(L, S), F = B3.manage.figures(L, S);
    const big = el('div', 'mt-big');
    big.append(
      h('div', { class: 'mt-fig' }, el('b', null, V.W + '-' + V.L), el('span', null, C.place.ord + ', ' + (C.place.gb ? C.place.gb + ' back' : V.W + V.L ? 'in first' : 'Opening Day'))),
      h('div', { class: 'mt-fig' }, el('b', null, V.W + V.L ? sign(V.diff) : '0'), el('span', null, 'run difference (' + V.RS + '–' + V.RA + ')')),
      h('div', { class: 'mt-fig' }, el('b', null, V.xw + '-' + V.xl), el('span', null, 'what the runs are worth')));
    c.append(big);
    const w = Math.abs(V.luck);
    c.append(el('p', 'mt-say', !(V.W + V.L) ? 'No games yet: the ladders show where your team ranks on paper.'
      : V.luck <= -2 ? 'You\'ve played like a better team than your record: ' + w + ' wins short of what your runs are worth, with ' + art(V.one[0]) + ' ' + V.one[0] + '-' + V.one[1] + ' record in one-run games.'
        : V.luck >= 2 ? 'Your record is ' + w + ' wins better than your runs: close games have gone your way (' + V.one[0] + '-' + V.one[1] + ' in one-run games).'
          : 'Your record matches your runs.'));
    const lad = el('div', 'mt-ladders');
    lad.append(h('div', { class: 'mt-ladder-key', 'aria-hidden': 'true' },
      el('span', null, '1st'), h('span', { class: 'mt-key' }, chip(C.team.colors, 'mt-dot k'), 'this season', el('span', 'mt-ring k'), 'on paper'), el('span', null, '30th')));
    for (const a of B3.manage.AREAS) lad.append(ladder(a, R[a.k], F.team[S.user], C.team.colors));
    c.append(lad);
    return c;
  }

  function assessCard(L, S) {
    const A = B3.manage.assess(L, S);
    const c = el('section', 'card mt-assess');
    const cols = el('div', 'mt-cols');
    for (const [k, title, list] of [['strong', 'Strengths', A.strong], ['need', 'Needs', A.need]]) {
      const col = el('div', 'mt-col ' + k);
      col.append(el('h2', 'card-title', title));
      const ul = el('ul', 'list mt-items');
      for (const it of list) {
        const li = el('li', 'mt-item');
        li.append(el('strong', 'mt-item-head', it.head));
        const p = el('p', 'mt-item-body'); p.append.apply(p, body(L, it.body)); li.append(p);
        if (it.act) li.append(link(PAGES.find((x) => x.k === it.act).name + ' ›', '#/manage/' + it.act, 'mt-act'));
        ul.append(li);
      }
      if (!list.length) ul.append(h('li', { class: 'muted' }, k === 'strong' ? 'Nothing stands out yet.' : 'Nothing pressing.'));
      col.append(ul);
      cols.append(col);
    }
    c.append(cols);
    c.append(el('p', 'note mt-foot', 'Trades and signings to fill a need will live in the Front Office (M7).'));
    return c;
  }

  // Today's game: the lineup card as set, both starters, and the bullpen's rest.
  function todayCard(L, S) {
    const c = B3.paper.card('mt-today', 'Today\'s game');
    const T = B3.manage.today(L, S);
    if (!T.game) { c.append(el('p', null, T.text)); return c; }
    const g = T.game, opp = L.byId(g.opp), me = T.me, them = T.them;
    c.append(h('p', { class: 'mt-game' }, chip(opp.colors), el('strong', null, (g.home ? 'vs ' : 'at ') + g.oppName), el('span', 'muted', g.oppRecord + (g.time ? ' · ' + g.time : ''))));
    const sp = P(L, me.pitcher), osp = P(L, them.pitcher), C = B3.stats.constants(L, S);
    const ln = (id) => { const x = S.pit[id]; return x && x.outs ? (x.W + '-' + x.L + ', ' + B3.stats.pit(x, C, 1).ERA.toFixed(2)) : 'no games yet'; };
    c.append(h('p', { class: 'mt-duel' }, el('span', 'label', 'Starters'), ' ', plink(L, sp.id), el('span', 'muted', ' (' + sp.throws + ', ' + ln(sp.id) + ')'), ' vs ', plink(L, osp.id), el('span', 'muted', ' (' + osp.throws + ', ' + ln(osp.id) + ')')));
    const ol = el('ol', 'mt-card');
    for (const x of me.lineup) {
      const p = P(L, x.id), sub = me.info.subs.find((s) => s.id === x.id && s.for);
      ol.append(h('li', null, el('span', 'mt-pos', x.pos), plink(L, x.id), el('span', 'mt-bt', p.bats),
        sub ? el('span', 'mt-tag', 'in for ' + P(L, sub.for).last) : ''));
    }
    c.append(h('div', { class: 'mt-card-head' }, el('span', 'label', 'The lineup card vs a ' + (T.hand === 'L' ? 'left' : 'right') + '-hander'), link('Lineup ›', '#/manage/lineup', 'mt-act')), ol);
    if (me.info.sat.length) c.append(el('p', 'note mt-rest', me.info.sat.map((id) => P(L, id).name).join(' and ') + (me.info.sat.length > 1 ? ' rest' : ' rests') + ' today (a planned day off).'));
    const pen = el('ul', 'mt-pen');
    for (const r of T.pen) {
      const last = r.recent.length ? r.recent.join('+') + ' pitches' : 'rested';
      pen.append(h('li', { class: r.ok ? 'ok' : 'tired' }, el('span', 'mt-role', r.ok ? B3.manage.ROLE[r.role] || '' : r.hurt ? 'Hurt' : 'Rest'),
        plink(L, r.id), el('span', 'mt-last', r.ok ? last : r.hurt ? 'injured' : 'until ' + B3.calendar.label(r.back, 'short').split(',')[0] + ' · ' + last)));
    }
    c.append(h('div', { class: 'mt-card-head' }, el('span', 'label', 'The bullpen today'), link('Pitching ›', '#/manage/pitching', 'mt-act')), pen);
    return c;
  }

  // The alerts (Session 41: their one home; Home shows the count): the staff's covers, the injured, the staff's moves.
  function alertItem(L, a) {
    if (a.kind === 'cover') return h('li', { class: 'alert-cover' }, el('span', 'when', 'Today'), ' ', link(a.text, '#/manage/' + (a.part === 'lineup' ? 'lineup' : 'pitching'), 'news-a'));
    if (a.kind === 'injury') return h('li', { class: 'alert-injury' }, h('strong', null, plink(L, a.id)), ': ' + a.text + (/out for the season/.test(a.text) ? '' : ' · ' + a.backLabel));
    return h('li', { class: 'alert-move' }, el('span', 'when', B3.calendar.label(a.day, 'md')), ' ', link(a.text, '#/library/players/' + a.id, 'news-a'));
  }
  function alertsCard(L, S) {
    const list = B3.manage.alerts(L, S);
    const c = el('section', 'card mt-alerts');
    c.append(h('h2', { class: 'card-title' }, 'Alerts', list.length ? el('span', 'mt-count', String(list.length)) : ''));
    if (!list.length) { c.append(el('p', 'muted', 'Nothing needs your attention.')); return c; }
    const ul = el('ul', 'list alert-list');
    for (const a of list) ul.append(alertItem(L, a));
    c.append(ul, link('Injuries ›', '#/manage/injuries', 'more'));
    return c;
  }

  function overview(view, F) {
    const L = F.league, S = F.season, C = B3.home.content(L, S);
    const b = page(view, '', 'Manage Team');
    const grid = el('div', 'mt-grid');
    const main = el('div', 'mt-main'), side = el('div', 'mt-side');
    main.append(standCard(L, S, C), assessCard(L, S));
    side.append(todayCard(L, S), alertsCard(L, S));
    grid.append(main, side);
    b.append(grid);
  }

  // A page not built yet (the parallel agents' pages register over it).
  function later(view, route) {
    const k = route.parts[0];
    const b = page(view, PAGES.some((x) => x.k === k) ? k : '');
    const c = B3.paper.card('placeholder');
    c.append(el('p', null, 'This page comes later in step 3.3. Address: ' + route.path));
    b.append(c);
  }

  // The toast belongs to the page it was raised on.
  root.addEventListener('hashchange', () => { const t = document.querySelector('.mt-toast'); if (t) t.classList.remove('on'); });

  B3.router.page('manage', {
    title: 'Manage Team', tab: 'manage',
    render: (view, route) => {
      const F = B3.franchise.get();
      const k = route.parts[0];
      if (!k) { overview(view, F); return; }
      if (renders[k]) return renders[k](view, route, F);
      later(view, route);
    }
  });

  B3.mt = { register: (k, fn) => { renders[k] = fn; }, page: page, bar: bar, yours: yours, plink: plink, body: body, chip: chip,
    changed: changed, toast: toast, alertItem: alertItem, PAGES: PAGES, PARTS: PARTS };
})(typeof globalThis !== 'undefined' ? globalThis : this);
