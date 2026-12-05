// The shell (M3 step 3.1 tasks 2-4, Session 45; DESIGN.md section 9): the top bar (☰, your team and record), the five tabs (a
// bottom bar on phones, in the top bar on desktops), the message line and the ☰ menu (New franchise, Quick Game, the saves:
// Export, Import, Delete, Restore backup; owner's choice, Session 41: the saves live in ☰; owner's choice, Session 45: ☰ became
// the Settings gear ⚙).
//
//   B3.shell.mount(app)        builds the frame in #app and returns the view (the <main> the pages draw into)
//   B3.shell.say(text, bad, page)  the message line (role=status); '' clears it. It belongs to `page` (a page name; the
//                              current page if left out) and clears when another page shows, so a message said just before
//                              a choice goes to a page shows on that page
//   B3.shell.menu()            opens the ☰ menu
//   B3.shell.importPick()      asks for an Import file (the hidden file input)
//   B3.shell.note(text, wide)  the top bar's right side for the current page (Home shows your place there, since its poster is
//                              the record); wide is the longer form shown on desktops; cleared when the page changes, when
//                              it shows your record
//   B3.shell.keepScroll()      the next page drawn opens at the current scroll (a page redrawn in place); otherwise Back and
//                              Forward open a page where it was left, and a new page at the top
//   B3.shell.TABS              [[name, label, short label], ...]
//
// Claude's defaults: Quick Game is listed and marked "Coming in M4"; Home style lists the styles (task 9); a choice that
// replaces or deletes the franchise asks first in a popup on top of the menu (Import, Delete, Restore backup, New franchise).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  // The short labels are the phone's tab bar (Claude's default, Session 46, from the look proposals).
  const TABS = [['home', 'Home', 'Home'], ['manage', 'Manage Team', 'Manage'], ['improve', 'Improve Team', 'Improve'], ['finances', 'Finances', 'Finances'], ['library', 'Library', 'Library']];

  let top, teamEl, recEl, noteEl, tabsEl, msgEl, fileEl, view;
  let msgOn = null; // the page the message belongs to
  let noteText = null, noteOn = null; // the page's own note for the bar (B3.shell.note) and the page it belongs to

  function say(text, bad, page) {
    msgEl.textContent = text || '';
    msgEl.classList.toggle('bad', !!bad);
    msgEl.hidden = !text;
    msgOn = text ? page || (B3.router.route() ? B3.router.route().name : null) : null;
  }
  function failSay(e) { say(e && e.message ? e.message : String(e), true); }

  function updateBar() {
    const F = B3.franchise.get();
    if (F && F.season.user) {
      const t = F.league.byId(F.season.user), r = F.season.teams[F.season.user];
      teamEl.textContent = t.full;
      recEl.textContent = r.W + '-' + r.L;
      B3.look.apply(t.colors);
    } else {
      teamEl.textContent = B3.NAME;
      recEl.textContent = '';
      B3.look.apply(null);
    }
    showNote();
    tabsEl.hidden = !F;
    root.document.body.classList.toggle('no-franchise', !F);
  }
  function showNote() {
    const { el } = B3.dom;
    if (noteText) {
      noteEl.replaceChildren(noteText[0]);
      if (noteText[1]) noteEl.append(el('span', 'wd', noteText[1]));
      noteEl.append(noteText[2] || '');
    } else noteEl.replaceChildren(recEl);
  }
  // text: the note; wide: words shown only on desktops after it; tail: words after those.
  function note(text, wide, tail) {
    noteText = text ? [text, wide || '', tail || ''] : null;
    noteOn = B3.router.route() ? B3.router.route().name : null;
    showNote();
  }

  function onPage(route, def) {
    for (const a of tabsEl.querySelectorAll('a')) {
      if (a.dataset.tab === def.tab) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    }
    // A message stays on the page it belongs to (the page it was said on, or the one a choice goes to next).
    if (msgOn !== route.name) say('');
    root.document.body.dataset.page = route.name;
    if (noteOn !== route.name) noteText = null;
    updateBar();
    // Move the focus to the page (for keyboards and screen readers), without scrolling the bar away.
    const h = view.querySelector('h1');
    if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    // Where the page opens (Session 57, Claude's default): a page you come back to (Back, Forward) where you left it; a page
    // redrawn in place (a sort or a filter: keepScroll) where it was; any other at the top.
    const st = root.history.state;
    const y = keep !== null ? keep : st && typeof st.y === 'number' && !st.b3popup ? st.y : 0;
    keep = null;
    root.scrollTo(0, y);
  }
  // Each history entry remembers how far down its page was scrolled (in history.state, written a moment after scrolling stops;
  // a popup's entry is left alone).
  let keep = null, scrollT = null;
  function keepScroll() { keep = root.scrollY; }
  root.addEventListener('scroll', () => {
    clearTimeout(scrollT);
    scrollT = setTimeout(() => {
      const st = root.history.state;
      if (st && st.b3popup) return;
      try { root.history.replaceState(Object.assign({}, st, { y: root.scrollY }), ''); } catch (e) { /* rate-limited: skip */ }
    }, 200);
  }, { passive: true });

  // ---- The saves ----
  function doExport() {
    B3.franchise.exportFile().then((x) => {
      say('Exported ' + x.name + ' (' + Math.round(x.size / 1024) + ' KB).');
      B3.popup.closeAllThen(() => {});
    }, failSay);
  }

  function doImport(file) {
    if (!file) return;
    if (B3.franchise.busy()) { say('Busy: wait for the sim to finish or stop it.', true); return; }
    let what;
    B3.franchise.readImport(file).then((x) => {
      what = x.what;
      if (!B3.franchise.get()) return x.save;
      return B3.popup.confirm('Replace your franchise with the imported one (' + what + ')? Your current save is kept as the backup.',
        { yes: 'Replace', danger: true }).then((ok) => (ok ? x.save : null));
    }).then((save) => {
      if (!save) { say('Import cancelled.'); return; }
      return B3.franchise.useImport(save).then((got) => {
        say('Imported ' + what + '.' + (got.upgraded.length ? ' It was upgraded from an older version.' : ''), false, 'home');
        B3.router.go('#/home');
      });
    }).catch(failSay);
  }

  function doDelete() {
    B3.popup.confirm('Delete this franchise? It is kept as the backup until another backup replaces it.', { yes: 'Delete', danger: true }).then((ok) => {
      if (!ok) return;
      return B3.franchise.remove().then(() => {
        say('Deleted. "Restore backup" in Settings (⚙) brings it back.', false, 'welcome');
        B3.router.go('#/welcome');
      });
    }).catch(failSay);
  }

  function doRestore() {
    const go = () => B3.franchise.restore().then(() => { say('Backup restored.', false, 'home'); B3.router.go('#/home'); }, failSay);
    if (!B3.franchise.get()) { go(); return; }
    B3.popup.confirm('Restore the backup? Your current franchise becomes the backup.', { yes: 'Restore' }).then((ok) => { if (ok) go(); });
  }

  function menu() {
    const { el, button, h } = B3.dom;
    const F = B3.franchise.get(), busy = B3.franchise.busy();
    B3.popup.open({
      kind: 'menu', title: 'Settings',
      build: (body) => {
        const item = (text, act, fn, note, off) => {
          const b = button(text, act, fn, 'menu-item');
          if (note) b.append(el('span', 'menu-note', note));
          if (off) b.disabled = true;
          return b;
        };
        body.append(
          item('New franchise', 'new', () => B3.router.go('#/new'), null, busy),
          item('Quick Game', 'quick', null, 'Coming in M4', true),
          el('h3', 'menu-head', 'Home style')
        );
        // Home style (step 3.1 task 9): each style, the current one marked; a pick applies at once, the page stays and the
        // menu stays open (Claude's default), and the current style's own choice (the skyline's sky) shows under it.
        // A style's own choice (the skyline's sky) shows only after its style is pressed (the owner's request, Session 48);
        // pressing it again folds the choice away.
        let opened = null;
        const looks = el('div', 'menu-looks');
        const drawLooks = () => {
          const cur = B3.look.style();
          looks.replaceChildren();
          for (const st of B3.look.styles()) {
            const b = item(st.label, 'style-' + st.name, () => { opened = opened === st && st === B3.look.style() ? null : st; B3.look.setStyle(st.name); redo('style-' + st.name); }, st.note);
            if (st.setting) b.setAttribute('aria-expanded', String(st === cur && st === opened));
            b.classList.add('menu-pick');
            b.setAttribute('aria-pressed', String(st === cur));
            looks.append(b);
            const set = st === cur && st === opened && st.setting;
            if (!set) continue;
            const row = el('div', 'menu-choice');
            row.setAttribute('role', 'group');
            row.setAttribute('aria-label', set.label);
            row.append(el('span', 'menu-choice-label', set.label));
            const seg = el('div', 'menu-seg');
            for (const [v, label] of set.choices) {
              const b = button(label, 'setting-' + v, () => { set.set(v); redo('setting-' + v); }, 'menu-seg-b');
              b.setAttribute('aria-pressed', String(set.get() === v));
              seg.append(b);
            }
            row.append(seg);
            looks.append(row);
          }
        };
        // Drawn again after a pick, with the focus kept on the control that was pressed.
        const redo = (act) => { drawLooks(); const b = looks.querySelector('[data-act="' + act + '"]'); if (b) b.focus(); };
        drawLooks();
        // The season graph (the owner's request, Session 48; games over .500 from Session 48b), for every style.
        const graph = el('div', 'menu-choice menu-graph');
        graph.setAttribute('role', 'group');
        graph.setAttribute('aria-label', 'Season graph');
        const drawGraph = () => {
          const seg = el('div', 'menu-seg');
          for (const [v, label] of [['over', 'Games over .500'], ['runs', 'Run margin'], ['wl', 'Wins and losses']]) {
            const b = button(label, 'graph-' + v, () => { B3.look.setGraph(v); drawGraph(); const x = graph.querySelector('[data-act="graph-' + v + '"]'); if (x) x.focus(); }, 'menu-seg-b');
            b.setAttribute('aria-pressed', String(B3.look.graph() === v));
            seg.append(b);
          }
          graph.replaceChildren(el('span', 'menu-choice-label', 'The season graph shows'), seg);
        };
        drawGraph();
        body.append(looks, graph, el('h3', 'menu-head', 'Saves'));
        if (F) body.append(item('Export', 'export', doExport, 'Save a copy as a file', busy));
        body.append(item('Import', 'import', () => fileEl.click(), 'Open a save file', busy));
        if (F) body.append(item('Delete', 'delete', doDelete, 'Kept as the backup', busy));
        const slot = el('div', 'menu-restore');
        body.append(slot);
        B3.franchise.backup().then((b) => {
          if (!b) return;
          const what = b.broken ? 'damaged' : (b.team || 'franchise') + (b.record ? ', ' + b.record : '') + ', day ' + B3.franchise.dayOf(b);
          slot.append(item('Restore backup', 'restore', doRestore, what, busy));
        }, () => {});
        if (busy) body.append(el('p', 'menu-foot', 'A sim is running: Stop it to use the saves.'));
        if (B3.store.kind === 'memory') body.append(el('p', 'menu-foot', 'This browser window can\'t keep saves: they last until the page closes. Use Export.'));
        body.append(h('p', { class: 'menu-foot' }, 'Baseball3 · version ' + B3.VERSION));
      }
    });
  }

  function mount(app) {
    const { el, button, link } = B3.dom;
    top = el('header', 'topbar');
    const menuBtn = button('⚙\uFE0E', 'menu', menu, 'menu-btn');
    menuBtn.setAttribute('aria-label', 'Settings');
    const brand = link('', '#/home', 'brand');
    teamEl = el('span', 'brand-team');
    brand.append(teamEl);
    recEl = el('span', 'brand-rec');
    noteEl = el('span', 'bar-note');
    tabsEl = el('nav', 'tabs');
    tabsEl.setAttribute('aria-label', 'Main');
    for (const [name, label, short] of TABS) {
      const a = link('', '#/' + name, 'tab');
      a.dataset.tab = name;
      a.setAttribute('aria-label', label);
      a.append(el('span', 'full', label), el('span', 'short', short));
      tabsEl.append(a);
    }
    top.append(menuBtn, brand, tabsEl, noteEl);
    msgEl = el('p', 'msg');
    msgEl.setAttribute('role', 'status');
    msgEl.hidden = true;
    view = el('main', 'view');
    view.id = 'view';
    fileEl = el('input');
    fileEl.type = 'file';
    fileEl.accept = '.json,.gz,application/json,application/gzip';
    fileEl.hidden = true;
    fileEl.dataset.act = 'import-file';
    fileEl.addEventListener('change', () => { const f = fileEl.files[0]; fileEl.value = ''; doImport(f); });
    app.replaceChildren(top, msgEl, view, fileEl);
    updateBar();
    B3.franchise.on((kind) => {
      if (kind === 'day' || kind === 'simEnd' || kind === 'change' || kind === 'load') updateBar();
    });
    return view;
  }

  B3.shell = { mount: mount, say: say, note: note, menu: menu, importPick: () => fileEl.click(), onPage: onPage, keepScroll: keepScroll, TABS: TABS };
})(typeof globalThis !== 'undefined' ? globalThis : this);
