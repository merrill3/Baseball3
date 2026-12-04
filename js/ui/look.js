// The look in the browser (M3 step 3.1 task 5, Session 46): sets the team's color tokens (B3.color.team) on the page for the
// device's light or dark setting, follows that setting when it changes, and keeps the Home styles (docs/plan.md "Step 3.1":
// a style changes only tokens and drawings, never what Home shows).
//
//   B3.look.scheme()          'light' | 'dark': the device's setting
//   B3.look.apply(colors)     sets the shared team tokens for a team's two colors (the house colors with none) and the
//                             current Home style's class on <body> (home-<name>)
//   B3.look.team()            the colors last applied
//   B3.look.on(fn)            fn() after the scheme or the Home style changes (the tokens are already set again); returns an
//                             unsubscribe
//   B3.look.addStyle(name, def)  registers a Home style: def { label, note, home(view, ctx), band(el, content), preview(el,
//                             content, from, to), leave() (optional: stops its clock and motion), setting (optional: one
//                             choice of its own for Settings: { label, choices: [[value, label], ...], get(), set(value) }) }
//                             (ctx: below); the first one registered is the default
//   B3.look.style()           the current style's { name, label, ... }: the one chosen in Settings, else the default
//   B3.look.styles()          the registered styles in order
//   B3.look.setStyle(name)    makes name the Home style (step 3.1 task 9): stored in localStorage (baseball3.homeStyle), the
//                             old style's leave() called, <body>'s class and the tokens set again, and every on(fn) told,
//                             so the page on screen redraws in the new style without a reload and stays where it is.
//                             False for a name not registered.
//   B3.look.STYLES            the registered styles by name
//   B3.look.graph() / setGraph(v)  the season graph: 'runs' (each game's run margin) or 'wl' (every win and loss the same
//                             size); stored in baseball3.graph; a change tells every on(fn)
//   B3.look.runs(g), margin(g)  a played game's size on the graph (runs, or WL) and its signed value (+ win, - loss)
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
  const KEY = 'baseball3.homeStyle';
  let chosen = null;
  try { chosen = root.localStorage.getItem(KEY); } catch (e) { /* no storage: the default style */ }

  function scheme() { return mq && mq.matches ? 'dark' : 'light'; }
  function tell() { for (const fn of subs.slice()) { try { fn(); } catch (e) { setTimeout(() => { throw e; }); } } }

  function setTokens(tokens, node) {
    const s = (node || root.document.documentElement).style;
    for (const k in tokens) if (k[0] === '-') s.setProperty(k, tokens[k]);
  }

  function style() { return STYLES[chosen] || STYLES[order[0]] || null; }

  function setStyle(name) {
    if (!STYLES[name]) return false;
    const old = style();
    chosen = name;
    try { root.localStorage.setItem(KEY, name); } catch (e) { /* kept for this visit */ }
    if (old === STYLES[name]) return true;
    if (old && old.leave) { try { old.leave(); } catch (e) { setTimeout(() => { throw e; }); } }
    apply(colors);
    tell();
    return true;
  }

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
    const changed = () => { apply(colors); tell(); };
    if (mq.addEventListener) mq.addEventListener('change', changed); else if (mq.addListener) mq.addListener(changed);
  }

  // The season graph (the owner's request, Session 48): every style's seismograph shows each game's run margin ('runs', the
  // default) or the same size for every win and every loss ('wl'), stored in localStorage (baseball3.graph). Claude's
  // default: a win or a loss counts as WL runs, so the graph sits at about the middle of the runs' scale.
  const GKEY = 'baseball3.graph', WL = 4;
  let graph = 'runs';
  try { if (root.localStorage.getItem(GKEY) === 'wl') graph = 'wl'; } catch (e) { /* the default */ }
  function setGraph(v) {
    v = v === 'wl' ? 'wl' : 'runs';
    try { root.localStorage.setItem(GKEY, v); } catch (e) { /* kept for this visit */ }
    if (v === graph) return;
    graph = v;
    tell();
  }
  const runs = (g) => graph === 'wl' ? WL : Math.abs(g.rs - g.ra);

  B3.look = {
    graph: () => graph,
    setGraph: setGraph,
    runs: runs,
    margin: (g) => (g.rs > g.ra ? 1 : -1) * runs(g),
    scheme: scheme,
    apply: apply,
    team: () => colors,
    setTokens: setTokens,
    on: (fn) => { subs.push(fn); return () => { const i = subs.indexOf(fn); if (i >= 0) subs.splice(i, 1); }; },
    addStyle: (name, def) => { STYLES[name] = Object.assign({ name: name }, def); if (order.indexOf(name) < 0) order.push(name); },
    style: style,
    styles: () => order.map((n) => STYLES[n]),
    setStyle: setStyle,
    STYLES: STYLES
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
