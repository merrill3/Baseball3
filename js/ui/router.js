// The router (M3 step 3.1 task 2, Session 45; DESIGN.md section 9: pages have addresses, so Back works): the hash address
// picks the page, and the page draws itself into the shell's view.
//
//   B3.router.page(name, def)  registers a page: def { title, tab (the tab it lights: 'home', 'manage', 'office' or
//                              'library', or none), needs ('franchise' | 'none' | 'any': which state it opens in; or a
//                              function(route) giving one of them, so the Library's Reference opens without a franchise:
//                              step 3.2, Session 57), to (optional: function(route) giving the address an old one is sent
//                              on to, replacing the history entry: #/improve and #/finances, step 3.3 task 10),
//                              render(view, route) (may return a function to run when the page is left) }
//   B3.router.go(path, opts)   goes to '#/home' etc.; opts.replace replaces the history entry. Open popups close first,
//                              as if the user had closed them (B3.popup.closeAllThen)
//   B3.router.route()          the current { name, parts, path }
//   B3.router.refresh()        draws the current page again (after a new, imported, deleted or restored franchise)
//   B3.router.start(view, onPage)  starts listening; onPage(route, def) runs after each page is drawn
//   B3.router.ADDRESSES        the step's addresses: #/home, #/manage, #/office, #/library, #/welcome, #/new,
//                              #/how-to-play (step 3.3 task 9: settings.js; with or without a franchise)
//
// Claude's defaults: an empty or unknown address goes to Home (to the welcome page when there is no franchise); a page that
// needs a franchise goes to the welcome page without one; the welcome page goes to Home when there is one. Those fixes
// replace the history entry, so Back never lands on an address that sends you on again.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const pages = {};
  let view = null, onPage = null, leave = null, cur = null;

  function parse(hash) {
    const path = (hash || '').replace(/^#\/?/, '');
    const parts = path.split('/').filter((x) => x).map((x) => { try { return decodeURIComponent(x); } catch (e) { return x; } }); // a malformed % stays as typed
    return { name: parts[0] || '', parts: parts.slice(1), path: '#/' + parts.join('/') };
  }

  function go(path, opts) {
    opts = opts || {};
    const nav = () => {
      if (opts.replace) {
        const url = root.location.href.replace(/#.*$/, '') + path;
        root.location.replace(url);
      } else if (root.location.hash !== path) root.location.hash = path;
    };
    if (B3.popup && B3.popup.depth()) B3.popup.closeAllThen(nav); else nav();
  }

  function render() {
    const r = parse(root.location.hash);
    const has = !!B3.franchise.get();
    let name = r.name;
    if (!pages[name]) name = has ? 'home' : 'welcome';
    const def = pages[name];
    if (def.to) { root.location.replace(root.location.href.replace(/#.*$/, '') + def.to(r)); return; }
    const needs = typeof def.needs === 'function' ? def.needs(r) : def.needs;
    if (needs === 'franchise' && !has) name = 'welcome';
    else if (needs === 'none' && has) name = 'home';
    if (name !== r.name) {
      // Send the address on without leaving an entry behind (this fires hashchange, which draws the page).
      root.location.replace(root.location.href.replace(/#.*$/, '') + '#/' + name);
      return;
    }
    if (B3.popup) B3.popup.closeAll();
    if (leave) { try { leave(); } catch (e) { setTimeout(() => { throw e; }); } leave = null; }
    const d = pages[name];
    cur = { name: name, parts: r.parts, path: '#/' + [name].concat(r.parts).join('/') };
    view.replaceChildren();
    view.dataset.page = name;
    const out = d.render(view, cur);
    if (typeof out === 'function') leave = out;
    root.document.title = (d.title ? d.title + ' · ' : '') + B3.NAME;
    if (onPage) onPage(cur, d);
  }

  B3.router = {
    ADDRESSES: ['#/home', '#/manage', '#/office', '#/office/finances', '#/library', '#/welcome', '#/new', '#/how-to-play'],
    page: (name, def) => { pages[name] = Object.assign({ needs: 'franchise' }, def); },
    go: go,
    route: () => cur,
    refresh: render,
    start: (v, cb) => {
      view = v; onPage = cb || null;
      root.addEventListener('hashchange', render);
      render();
    }
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
