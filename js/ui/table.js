// The sortable table, one component for every Library table (M3 step 3.2 task 1, Session 57; docs/plan.md "Step 3.2": the name
// pinned, your rows striped, the sorted column underlined, wide tables scroll in their box, one "?" a table to the Reference's
// stats, Session 61). It draws what B3.library.table (or teamTable) returns; sorting is the page's (the Library's tables keep their sort in
// the address, so Back and links work). Every detail is Claude's default.
//
//   B3.table.draw(data, opts)  returns the table's box. data: { cols, rows, sort, asc } (B3.library.table's shape). opts:
//                              onSort(k, asc) (a header pressed: the column, and true to flip its order when it is already
//                              the sorted one), rowHref(row) (the name's link: a player page by default), limit (rows shown
//                              before "Show all", 50; 0 for all), key (false: no shading key above it), label (the table's accessible name), ref (false: no "?"),
//                              refHref (the one "?"'s address: the Reference's stats by default)
//   B3.table.chip(colors)      a team's two-color chip
//   B3.table.teamLink(L, id, cls)  a team's chip and code, linked to its page
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h, button } = B3.dom;
  const LIMIT = 50;

  function chip(colors, cls) {
    const s = el('span', 'chip' + (cls ? ' ' + cls : ''));
    s.setAttribute('aria-hidden', 'true');
    if (colors) s.style.background = 'linear-gradient(135deg, ' + colors[0] + ' 50%, ' + colors[1] + ' 50%)';
    return s;
  }
  function teamLink(L, id, cls) {
    const t = L.byId(id);
    const a = link('', '#/library/teams/' + id, 'tlink' + (cls ? ' ' + cls : ''));
    if (!t) { a.textContent = id; return a; }
    a.title = t.full;
    a.append(chip(t.colors), el('span', null, id));
    return a;
  }

  // The shading's key: one strip of swatches, bottom to top (also drawn once a card on the player page, Session 61).
  function key() {
    const k = el('p', 'tbl-key');
    k.append(el('span', null, 'Against the league\'s qualified players:'),
      h('span', { class: 'k-scale' }, 'bottom 4%',
        ...[['m5', 'bottom 4%'], ['m4', 'bottom 10%'], ['m3', 'bottom 20%'], ['m2', 'bottom 30%'], ['m1', 'bottom 40%'], ['0', 'middle 20%'],
        ['1', 'top 40%'], ['2', 'top 30%'], ['3', 'top 20%'], ['4', 'top 10%'], ['5', 'top 4%']]
        .map((x) => h('i', { class: 'k-sh' + x[0], title: x[1] })), 'top 4%'));
    return k;
  }

  function draw(data, opts) {
    opts = opts || {};
    const F = B3.franchise.get(), L = F ? F.league : null;
    const fmt = B3.library.fmt;
    const box = el('div', 'tbl');
    if (data.scale && Object.keys(data.scale).length && opts.key !== false) box.append(key());
    const sc = el('div', 'scroller tbl-scroll');
    sc.tabIndex = 0; // a wide table scrolls by keyboard too
    const tb = el('table', 'table sortable');
    if (opts.label) tb.setAttribute('aria-label', opts.label);
    const tr = el('tr');
    for (const c of data.cols) {
      const sorted = c.k === data.sort;
      const th = h('th', { scope: 'col', class: (c.name || c.text ? 'l' : '') + (c.name ? ' pin' : '') + (sorted ? ' sorted' : ''),
        'aria-sort': sorted ? (!!(c.low || c.name || c.text) !== !!data.asc ? 'ascending' : 'descending') : null }); // as B3.library's sortRows
      th.dataset.col = c.k;
      if (opts.onSort) {
        const b = button(c.label, 'sort-' + c.k, () => opts.onSort(c.k, sorted ? !data.asc : false), 'th-sort');
        // The header's full name (its Reference entry's: "Weighted on-base average (wOBA)") on hover and long-press.
        const e = c.ref && B3.reference ? B3.reference.get(c.ref) : null;
        b.title = (e ? e.name + '. ' : '') + 'Sort by ' + c.label + (sorted ? ' (press again to flip)' : '');
        th.append(b);
      } else th.append(el('span', null, c.label));
      // One "?" a table (owner's request, Session 61: not one a column), in the name's header, to the Reference's stats;
      // each header's full name still shows on hover and long-press.
      if (c === data.cols[0] && opts.ref !== false && data.cols.some((x) => x.ref)) {
        const q = link('?', opts.refHref || '#/library/reference/stats', 'th-ref');
        q.setAttribute('aria-label', 'What the columns mean');
        q.title = 'What the columns mean (the Reference)';
        th.append(q);
      }
      tr.append(th);
    }
    tb.append(h('thead', null, tr));
    const body = el('tbody');
    const limit = opts.limit === 0 ? Infinity : opts.limit || LIMIT;
    const fill = (n) => {
      body.replaceChildren();
      for (const r of data.rows.slice(0, n)) {
        const row = el('tr', r.mine ? 'me' : null);
        row.dataset.id = r.id;
        for (const c of data.cols) {
          const v = r.v[c.k];
          const sorted = c.k === data.sort ? ' sorted' : '';
          if (c.name) {
            const href = opts.rowHref ? opts.rowHref(r) : '#/library/players/' + r.id;
            row.append(h('th', { scope: 'row', class: 'l pin' + sorted }, href ? link(r.name, href, 'plink') : r.name));
          } else if (c.k === 'team' && L) {
            row.append(h('td', { class: 'l' + sorted }, teamLink(L, v)));
          } else {
            const sh = data.scale ? B3.library.shade(c, data.scale[c.k], v) : null;
            row.append(h('td', { class: (c.text ? 'l' : '') + sorted + (sh !== null ? ' sh' + (sh > 0 ? '+' : '') + sh : '') }, fmt(c, v)));
          }
        }
        body.append(row);
      }
    };
    fill(limit);
    tb.append(body);
    sc.append(tb);
    box.append(sc);
    if (data.rows.length > limit) {
      const more = button('Show all ' + data.rows.length, 'show-all', () => { fill(Infinity); more.remove(); }, 'tbl-more');
      box.append(more);
    }
    if (!data.rows.length) box.append(el('p', 'muted tbl-none', opts.none || 'Nobody yet.'));
    return box;
  }

  B3.table = { key: key, draw: draw, chip: chip, teamLink: teamLink, LIMIT: LIMIT };
})(typeof globalThis !== 'undefined' ? globalThis : this);
