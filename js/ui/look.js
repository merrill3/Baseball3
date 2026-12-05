// The look in the browser (M3 step 3.1 task 5, Session 46): sets the team's color tokens (B3.color.team) on the page for the
// device's light or dark setting, follows that setting when it changes, and keeps the Home styles (docs/plan.md "Step 3.1":
// a style changes only tokens and drawings, never what Home shows).
//
//   B3.look.scheme()          'light' | 'dark': the scheme in use: the choice in Settings' Light and dark (baseball3.scheme:
//                             'light' or 'dark'), else the device's setting (step 3.3 task 8)
//   B3.look.schemeChoice() / setScheme(v)  the stored choice: 'device' (the default), 'light' or 'dark'; a change sets the
//                             classes on <html> (scheme-light, scheme-dark: the CSS's dark tokens follow them as well as the
//                             media query), the tokens again and tells every on(fn), so every Home style redraws
//   B3.look.motion() / setMotion(v)  'device' (the default) or 'less' (baseball3.motion): Less motion is the class
//                             motion-less on <html>, which the motion rules check beside prefers-reduced-motion
//   B3.look.calm()            true when motion should be cut: Less motion, or the device asks for reduced motion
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
//   B3.look.graph() / setGraph(v)  the season graph: 'over' (games over .500 after each game: the line's height is the
//                             record), 'runs' (each game's run margin) or 'wl' (every win and loss the same size); stored in
//                             baseball3.graph; a change tells every on(fn)
//   B3.look.runs(g), margin(g)  a played game's size on a per-game graph (runs, or WL; WL in 'over') and its signed value
//   B3.look.level(games)      { v: wins minus losses after each game (null for one not played), top: the scale's reach,
//                             at least 10 games, else the season's farthest point from .500 }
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

  // Light and dark, and Less motion (step 3.3 task 8, owner's choice, Session 51; Follow the device is the default).
  const SKEY = 'baseball3.scheme', MKEY = 'baseball3.motion';
  let schemeChosen = 'device', motionChosen = 'device';
  try {
    const v = root.localStorage.getItem(SKEY); if (v === 'light' || v === 'dark') schemeChosen = v;
    if (root.localStorage.getItem(MKEY) === 'less') motionChosen = 'less';
  } catch (e) { /* the defaults */ }
  const rmq = root.matchMedia ? root.matchMedia('(prefers-reduced-motion: reduce)') : null;
  function scheme() { return schemeChosen !== 'device' ? schemeChosen : mq && mq.matches ? 'dark' : 'light'; }
  function calm() { return motionChosen === 'less' || !!(rmq && rmq.matches); }
  function marks() {
    const c = root.document && root.document.documentElement;
    if (!c) return;
    c.classList.toggle('scheme-light', schemeChosen === 'light');
    c.classList.toggle('scheme-dark', schemeChosen === 'dark');
    c.classList.toggle('motion-less', motionChosen === 'less');
  }
  marks(); // before the first paint
  function setScheme(v) {
    v = v === 'light' || v === 'dark' ? v : 'device';
    try { root.localStorage.setItem(SKEY, v); } catch (e) { /* kept for this visit */ }
    if (v === schemeChosen) return;
    schemeChosen = v;
    marks();
    apply(colors);
    tell();
  }
  function setMotion(v) {
    v = v === 'less' ? 'less' : 'device';
    try { root.localStorage.setItem(MKEY, v); } catch (e) { /* kept for this visit */ }
    if (v === motionChosen) return;
    motionChosen = v;
    marks();
    tell();
  }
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
    const changed = () => { if (schemeChosen !== 'device') return; apply(colors); tell(); };
    if (mq.addEventListener) mq.addEventListener('change', changed); else if (mq.addListener) mq.addListener(changed);
  }

  // The season graph (the owner's request, Session 48): every style's seismograph shows each game's run margin ('runs') or
  // the same size for every win and every loss ('wl'), stored in localStorage (baseball3.graph). Claude's default: a win or
  // a loss counts as WL runs, so the graph sits at about the middle of the runs' scale. Session 48b (the owner's request:
  // the graph placed by wins above or below .500): 'over', the line's height after each game is the record's wins minus
  // losses, scaled so the season's farthest point (at least 10 games) reaches the style's full height; the default
  // (Claude's default), the other two kept as choices. The small last-ten graphs stay per game (each game the same size).
  const GKEY = 'baseball3.graph', WL = 4, GRAPHS = ['over', 'runs', 'wl'];
  let graph = 'over';
  try { const v = root.localStorage.getItem(GKEY); if (GRAPHS.indexOf(v) >= 0) graph = v; } catch (e) { /* the default */ }
  function setGraph(v) {
    v = GRAPHS.indexOf(v) >= 0 ? v : 'over';
    try { root.localStorage.setItem(GKEY, v); } catch (e) { /* kept for this visit */ }
    if (v === graph) return;
    graph = v;
    tell();
  }
  const runs = (g) => graph !== 'runs' ? WL : Math.abs(g.rs - g.ra);
  function level(games) {
    let d = 0, top = 10;
    const v = games.map((g) => {
      if (g.rs === null || g.rs === undefined) return null;
      d += g.rs > g.ra ? 1 : -1;
      top = Math.max(top, Math.abs(d));
      return d;
    });
    return { v: v, top: top };
  }

  B3.look = {
    graph: () => graph,
    setGraph: setGraph,
    runs: runs,
    level: level,
    margin: (g) => (g.rs > g.ra ? 1 : -1) * runs(g),
    scheme: scheme,
    schemeChoice: () => schemeChosen,
    setScheme: setScheme,
    motion: () => motionChosen,
    setMotion: setMotion,
    calm: calm,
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
