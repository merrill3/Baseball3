// The paper page, shared (M3 step 3.2 task 1, Session 57; moved here from pages.js, where step 3.1 built it): a header band
// in the team's color (an optional crumb, the title, a line under it), then the Home style's band (B3.look.style().band), then
// the page's body on paper. Every wording and layout is Claude's default.
//
//   B3.paper.page(view, title, sub, opts)  draws the header and the band into view and returns the body. opts (optional):
//                                          crumb (text, or [text, href] for a link: the Library's "Library ›"), team (a team
//                                          id: the header and band wear that team's colors and its band shows that team's
//                                          season, for the Library's team pages), head (a function(headEl) to add to the header)
//   B3.paper.card(cls, heading)            a card (<section class="card">) with an optional heading
//   B3.paper.tokens(node, colors)          sets a team's color tokens on one element (for the scheme in use)
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link } = B3.dom;

  let redrawBand = null;
  function tokens(node, colors) {
    const tk = B3.color.team(colors, B3.look.scheme()).tokens;
    for (const k in tk) if (k[0] === '-') node.style.setProperty(k, tk[k]);
  }

  function page(view, text, sub, opts) {
    opts = typeof opts === 'string' ? { crumb: opts } : opts || {};
    const head = el('header', 'page-head');
    if (opts.crumb) {
      const c = el('div', 'crumb');
      if (Array.isArray(opts.crumb)) c.append(link(opts.crumb[0], opts.crumb[1])); else c.textContent = opts.crumb;
      head.append(c);
    }
    head.append(el('h1', 'page-title', text));
    if (sub) head.append(el('p', 'page-sub', sub));
    if (opts.head) opts.head(head);
    const band = el('div', 'band');
    const body = el('div', 'page-body');
    view.append(head, band, body);
    const F = B3.franchise.get();
    const team = F && opts.team ? F.league.byId(opts.team) : null;
    redrawBand = null;
    // The band follows the current style (it can change in Settings while the page is open), and the scheme.
    if (F && B3.look.style()) {
      redrawBand = () => {
        const style = B3.look.style();
        if (!band.isConnected) return;
        if (team) { head.classList.add('team-head'); tokens(head, team.colors); tokens(band, team.colors); }
        band.hidden = !style.band;
        band.replaceChildren();
        if (style.band) style.band(band, B3.home.content(F.league, F.season, team ? team.id : undefined));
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

  B3.paper = { page: page, card: card, tokens: tokens };
})(typeof globalThis !== 'undefined' ? globalThis : this);
