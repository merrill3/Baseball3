// Starts the page (M3 step 3.1, Session 45; replaces M2's title page and its temporary franchise box): the shell, then the
// saved franchise, then the page the address names. With a franchise saved the page opens straight to Home; a first visit
// with no save shows the welcome page (owner's choices, Session 41).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  B3.boot = function () {
    const app = document.getElementById('app');
    const view = B3.shell.mount(app);
    view.append(B3.dom.el('p', 'loading', 'Loading…'));
    B3.franchise.load().then(() => {
      B3.router.start(view, B3.shell.onPage);
      // A new, imported, deleted or restored franchise: the page checks it still fits (Home <-> the welcome page).
      B3.franchise.on((kind) => { if (kind === 'change' && B3.router.route()) B3.router.refresh(); });
    });
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', B3.boot);
  else B3.boot();
})(typeof globalThis !== 'undefined' ? globalThis : this);
