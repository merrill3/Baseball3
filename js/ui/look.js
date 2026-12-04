// The look in the browser (M3 step 3.1 task 5, Session 46): sets the team's color tokens (B3.color.team) on the page for the
// device's light or dark setting, follows that setting when it changes, and keeps the Home styles (docs/plan.md "Step 3.1":
// a style changes only tokens and drawings, never what Home shows).
//
//   B3.look.scheme()          'light' | 'dark': the device's setting
//   B3.look.apply(colors)     sets the shared team tokens for a team's two colors (the house colors with none) and the
//                             current Home style's class on <body> (home-<name>)
//   B3.look.team()            the colors last applied
//   B3.look.on(fn)            fn() after the scheme changes (the tokens are already set again); returns an unsubscribe
//   B3.look.addStyle(name, def)  registers a Home style: def { label, home(view, ctx), band(el, content), preview(el, content,
//                             from, to) } (ctx: below); the first one registered is the default until task 9's setting
//   B3.look.style()           the current style's { name, label, ... }
//   B3.look.STYLES            the registered styles by name
//
// A style's home(view, ctx) draws Home into view; ctx = { content (B3.home.content), sim (the sim state: B3.homeSim.state()),
// grow (the first game index to animate, or undefined) }. Claude's defaults (Session 46): the welcome and New franchise pages
// wear the house colors (B3.color.HOUSE); a franchise's pages wear its team's.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const STYLES = {};
  let order = [];
  let colors = null;
  const subs = [];
  const mq = root.matchMedia ? root.matchMedia('(prefers-color-scheme: dark)') : null;

  function scheme() { return mq && mq.matches ? 'dark' : 'light'; }

  function setTokens(tokens, node) {
    const s = (node || root.document.documentElement).style;
    for (const k in tokens) if (k[0] === '-') s.setProperty(k, tokens[k]);
  }

  function style() { return STYLES[order[0]] || null; }

  function apply(c) {
    colors = c ? c.slice() : null;
    const sc = scheme();
    setTokens(B3.color.team(colors || B3.color.HOUSE, sc).tokens);
    const de = root.document.documentElement;
    de.dataset.scheme = sc;
    const st = style(), body = root.document.body;
    for (const n of order) body.classList.toggle('home-' + n, !!st && st.name === n);
  }

  if (mq) {
    const changed = () => { apply(colors); for (const fn of subs.slice()) { try { fn(); } catch (e) { setTimeout(() => { throw e; }); } } };
    if (mq.addEventListener) mq.addEventListener('change', changed); else if (mq.addListener) mq.addListener(changed);
  }

  B3.look = {
    scheme: scheme,
    apply: apply,
    team: () => colors,
    setTokens: setTokens,
    on: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
    addStyle: (name, def) => { STYLES[name] = Object.assign({ name: name }, def); if (order.indexOf(name) < 0) order.push(name); },
    style: style,
    STYLES: STYLES
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
