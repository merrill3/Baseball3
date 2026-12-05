// Home in the seam style (M3 step 3.1 task 6, Session 46; the design: docs/look/seam/, Session 42b, rewritten for the game).
// Home is a poster in your team's two colors; the seismograph is the edge where they meet: each win lifts the edge into the
// top color, each loss drops it into the bottom one, as far as the run margin. The record sits across the edge: the wins on
// it, the losses under it. The style changes only tokens and drawings; Home's content is B3.home.content's.
//
//   B3.seam.tokens(content, road)       the poster's tokens (--top ... --go-ring) from the shared team tokens
//   B3.seam.draw(box, games, o)         the seismograph: games = content.games; o = { day (today), width, run (px a run),
//                                       cap (runs), ticks (px), months, tag, ahead: [fromDay, toDay], grow (game index),
//                                       needle (false: none), name(id) (a team's nickname), label }
//   B3.seam.mini(recent, colors)        a team's last ten as a tiny seam in its own colors (an <svg>)
//
// Claude's defaults (Session 46, from the proposal's notes; the numbers there are kept): home and road (the first color on top
// on a home day, the second on a road day; held during a sim, cross-faded once at its end); 3.2 px a run capped at 9 runs on
// phones, 5 px and 10 on desktops; tall ticks for home games, short for road; the needle at today's game.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const NS = 'http://www.w3.org/2000/svg';
  const { el, h } = B3.dom;

  function svgEl(parent, tag, attrs, text) {
    const e = root.document.createElementNS(NS, tag);
    for (const k in attrs) if (attrs[k] !== undefined && attrs[k] !== null) e.setAttribute(k, attrs[k]);
    if (text !== undefined) e.textContent = text;
    if (parent) parent.appendChild(e);
    return e;
  }
  const f1 = (v) => (Math.round(v * 10) / 10).toString();

  // ---- The poster's tokens ----
  function tokens(c, road) {
    const t = B3.color.team(c.team.colors, B3.look.scheme()).tokens;
    const a = road ? '1' : '0', b = road ? '0' : '1';
    const close = t['--edge'] !== 'transparent';
    return {
      '--top': t['--fill' + a], '--top-ink': t['--fill' + a + '-ink'], '--top-soft': t['--fill' + a + '-soft'], '--top-line': t['--fill' + a + '-line'],
      '--bottom': t['--fill' + b], '--bottom-ink': t['--fill' + b + '-ink'], '--bottom-soft': t['--fill' + b + '-soft'], '--bottom-line': t['--fill' + b + '-line'],
      '--go': t['--fill' + b], '--go-ink': t['--fill' + b + '-ink'],
      '--go-ring': close ? B3.color.rgba(t['--fill' + a + '-ink'], 0.85) : t['--fill' + b],
      '--seam-edge': close ? B3.color.rgba(t['--fill' + a + '-ink'], 0.55) : 'transparent'
    };
  }

  // ---- The seismograph ----
  function draw(box, games, o) {
    const W = Math.max(160, o.width || box.clientWidth || 390), run = o.run, cap = o.cap, half = run * cap + 4;
    const monthsH = o.months ? 18 : 0, H = half * 2 + monthsH, base = half, gw = W / games.length;
    const svg = svgEl(null, 'svg', { viewBox: '0 0 ' + f1(W) + ' ' + f1(H), width: f1(W), height: f1(H), role: 'img',
      'aria-label': o.label || (B3.look.graph() === 'over' ? 'Your season: the line is your games over or under .500 after each game'
        : 'Your season, one bar a game: up for a win, down for a loss, as tall as the run margin') });
    svgEl(svg, 'rect', { x: 0, y: 0, width: f1(W), height: f1(H), class: 'l' });
    // The season as one flowing edge (the owner's note, Session 48: a smoother graph): each game's margin, eased with its
    // neighbors (weights 1-2-4-2-1 over the played games), is a point; a smooth curve runs through the points, the bottom
    // color filling under it. Each played game keeps an invisible strip with its score. Games to come stay ticks.
    let next = -1;
    const name = o.name || ((id) => id);
    const played = [];
    games.forEach((g, i) => { if (g.rs !== null && g.rs !== undefined) played.push(i); else if (next < 0) next = i; });
    const val = played.map((i) => { const g = games[i]; return Math.max(-cap, Math.min(cap, B3.look.margin(g))); });
    const W5 = [1, 2, 4, 2, 1], lv = B3.look.graph() === 'over' ? B3.look.level(games) : null;
    // Games over .500 (Session 48b): the record itself, unsmoothed, its farthest point at the band's edge.
    const sm = lv ? played.map((i) => lv.v[i] / lv.top * (half - 6) / (run * 1.6)) : val.map((_, k) => { let a = 0, w = 0; for (let j = -2; j <= 2; j++) { const v = val[k + j]; if (v === undefined) continue; a += v * W5[j + 2]; w += W5[j + 2]; } return a / w; });
    const pts = played.map((i, k) => [i * gw + gw / 2, base - sm[k] * run * 1.6]);
    let edge = 'M0,' + f1(base);
    if (pts.length) {
      edge += ' L' + f1(pts[0][0] - gw / 2) + ',' + f1(base) + ' L' + f1(pts[0][0]) + ',' + f1(pts[0][1]);
      for (let k = 1; k < pts.length; k++) { // a Catmull-Rom curve through the points, as cubic Beziers
        const p0 = pts[k - 2] || pts[k - 1], p1 = pts[k - 1], p2 = pts[k], p3 = pts[k + 1] || p2;
        edge += ' C' + f1(p1[0] + (p2[0] - p0[0]) / 6) + ',' + f1(p1[1] + (p2[1] - p0[1]) / 6) + ' ' + f1(p2[0] - (p3[0] - p1[0]) / 6) + ',' +
          f1(p2[1] - (p3[1] - p1[1]) / 6) + ' ' + f1(p2[0]) + ',' + f1(p2[1]);
      }
      const lx = pts[pts.length - 1][0] + gw / 2;
      edge += ' L' + f1(lx) + ',' + f1(base);
    }
    const doneX = pts.length ? pts[pts.length - 1][0] + gw / 2 : 0;
    // The bottom color under the curve (over the top half's color), so wins lift it and losses let the top color down.
    if (pts.length) {
      svgEl(svg, 'path', { d: edge + ' L' + f1(doneX) + ',' + f1(H) + ' L0,' + f1(H) + ' Z', class: 'w' });
      svgEl(svg, 'rect', { x: f1(doneX), y: f1(base), width: f1(W - doneX), height: f1(H - base), class: 'w' });
    } else svgEl(svg, 'rect', { x: 0, y: f1(base), width: f1(W), height: f1(H - base), class: 'w' });
    if (o.titles !== false) {
      for (const i of played) {
        const g = games[i], win = g.rs > g.ra;
        const r = svgEl(svg, 'rect', { x: f1(i * gw), y: 0, width: f1(gw), height: f1(half * 2), class: 'hit' });
        svgEl(r, 'title', {}, B3.calendar.label(g.day) + ' · ' + (win ? 'W ' : 'L ') + g.rs + '-' + g.ra + (g.home ? ' vs ' : ' at ') + name(g.opp));
      }
    }
    games.forEach((g, i) => {
      if (g.rs !== null && g.rs !== undefined || !o.ticks) return;
      const x = i * gw, cx = x + gw / 2, len = g.home ? o.ticks : o.ticks * 0.5;
      const ahead = o.ahead && g.day >= o.ahead[0] && g.day <= o.ahead[1];
      const grp = svgEl(svg, 'g', ahead ? { class: 'ahead' } : {});
      const sw = f1(Math.min(1.2, gw * 0.55));
      svgEl(grp, 'line', { x1: f1(cx), x2: f1(cx), y1: f1(base - len), y2: f1(base), class: 'tick-t', 'stroke-width': sw });
      svgEl(grp, 'line', { x1: f1(cx), x2: f1(cx), y1: f1(base), y2: f1(base + len), class: 'tick-b', 'stroke-width': sw });
      if (o.titles !== false) svgEl(grp, 'title', {}, B3.calendar.label(g.day) + (g.home ? ' vs ' : ' at ') + name(g.opp));
    });
    svgEl(svg, 'path', { d: edge, class: 'edge' });
    if (o.ahead && next >= 0) {
      let last = -1;
      games.forEach((g, i) => { if (i >= next && g.day <= o.ahead[1]) last = i; });
      if (last >= next) {
        const x0 = next * gw, x1 = (last + 1) * gw;
        svgEl(svg, 'rect', { x: f1(x0), y: f1(base - half + 2), width: f1(x1 - x0), height: f1(half - 2), class: 'band-t' });
        svgEl(svg, 'rect', { x: f1(x0), y: f1(base), width: f1(x1 - x0), height: f1(half - 2), class: 'band-b' });
      }
    }
    if (next >= 0 && o.needle !== false) {
      const nx = next * gw + gw / 2;
      svgEl(svg, 'line', { x1: f1(nx), x2: f1(nx), y1: f1(base - half + 3), y2: f1(base), class: 'needle-t', 'stroke-width': 2 });
      svgEl(svg, 'line', { x1: f1(nx), x2: f1(nx), y1: f1(base), y2: f1(base + half - 3), class: 'needle-b', 'stroke-width': 2 });
      if (o.tag) {
        const right = nx < W - 130;
        svgEl(svg, 'text', { x: f1(right ? nx + 6 : nx - 6), y: f1(base - half + 13), class: 'tag', 'text-anchor': right ? 'start' : 'end' }, o.tag);
      }
    } else if (next < 0 && o.tag) {
      svgEl(svg, 'text', { x: f1(W - 6), y: f1(base - half + 13), class: 'tag', 'text-anchor': 'end' }, o.tag);
    }
    if (o.months) {
      const seen = {};
      games.forEach((g, i) => {
        const m = B3.calendar.date(g.day).m;
        if (seen[m] || m === 3) return;
        seen[m] = 1;
        svgEl(svg, 'text', { x: f1(i * gw + 2), y: f1(H - 4), class: 'month' }, B3.calendar.MONTHS[m - 1].slice(0, 3).toUpperCase());
      });
    }
    box.replaceChildren(svg);
    return { next: next, gw: gw };
  }

  function mini(recent, colors) {
    const w = 4.4, run = 1.15, cap = 6, hf = run * cap + 1, W = 10 * w;
    const svg = svgEl(null, 'svg', { width: f1(W), height: f1(hf * 2), viewBox: '0 0 ' + f1(W) + ' ' + f1(hf * 2), 'aria-hidden': 'true' });
    svgEl(svg, 'rect', { width: f1(W), height: f1(hf * 2), fill: colors[0] });
    svgEl(svg, 'rect', { x: 0, y: f1(hf), width: f1((10 - recent.length) * w), height: f1(hf), fill: colors[1] });
    const pts = recent.map((g, i) => [((i + 10 - recent.length) + 0.5) * w, hf - Math.max(-cap, Math.min(cap, B3.look.margin(g))) * run]);
    if (pts.length) {
      let d = 'M' + f1(pts[0][0] - w / 2) + ',' + f1(hf) + ' L' + f1(pts[0][0]) + ',' + f1(pts[0][1]);
      for (let k = 1; k < pts.length; k++) {
        const p0 = pts[k - 2] || pts[k - 1], p1 = pts[k - 1], p2 = pts[k], p3 = pts[k + 1] || p2;
        d += ' C' + f1(p1[0] + (p2[0] - p0[0]) / 6) + ',' + f1(p1[1] + (p2[1] - p0[1]) / 6) + ' ' + f1(p2[0] - (p3[0] - p1[0]) / 6) + ',' + f1(p2[1] - (p3[1] - p1[1]) / 6) + ' ' + f1(p2[0]) + ',' + f1(p2[1]);
      }
      const lx = pts[pts.length - 1][0] + w / 2;
      svgEl(svg, 'path', { d: d + ' L' + f1(lx) + ',' + f1(hf) + ' L' + f1(lx) + ',' + f1(hf * 2) + ' L' + f1(pts[0][0] - w / 2) + ',' + f1(hf * 2) + ' Z', fill: colors[1] });
    }
    return svg;
  }

  // ---- Home ----
  const cssNum = (k) => parseFloat(getComputedStyle(root.document.documentElement).getPropertyValue(k));
  function chip(colors) {
    const s = el('span', 'chip');
    s.style.setProperty('--c0', colors[0]);
    s.style.setProperty('--c1', colors[1]);
    return s;
  }
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's');

  let heldRoad = null; // the poster's colors during a sim

  function home(view, ctx) {
    const c = ctx.content, sim = ctx.sim, L = ctx.league;
    const teamOf = (id) => L.byId(id);
    const g = c.today.game;
    let road = g ? !g.home : (heldRoad === null ? false : heldRoad);
    if (sim.running && heldRoad !== null) road = heldRoad; else heldRoad = road;
    B3.look.setTokens(tokens(c, road));

    const poster = el('div', 'poster');
    poster.dataset.day = String(c.day);
    poster.dataset.road = road ? '1' : '0';

    // The upper half: today, the sims, the wins.
    const upper = el('section', 'upper');
    const today = el('div', 'today');
    const eyebrow = el('div', 'eyebrow label');
    const match = el('div', 'match');
    const meta = el('div', 'meta');
    if (c.today.kind === 'over') {
      eyebrow.textContent = 'Final · ' + B3.calendar.label(c.games[c.games.length - 1].day, 'long');
      match.textContent = c.verdict ? c.verdict.text : 'The regular season is over';
      meta.textContent = c.place.text + '. The postseason comes in M5.';
    } else if (g) {
      const opp = teamOf(g.opp), me = teamOf(c.team.id);
      const on = c.today.kind === 'game';
      eyebrow.textContent = sim.running ? 'Simulating · ' + c.dateShort
        : on ? (c.day === 0 ? 'Opening Day · ' : 'Today · ') + g.time + ' · ' + g.park
          : (c.today.kind === 'break' ? 'The All-Star break' : 'Off today') + ' · next ' + g.dateLabel + ', ' + g.time;
      match.append(chip(opp.colors), g.home ? opp.name + ' at ' + me.name : me.name + ' at ' + opp.name);
      meta.textContent = sim.running ? sim.done + ' of ' + plural(sim.total, 'game') + (sim.stopping ? ' · stopping after this day' : '')
        : (g.home ? 'Home' : 'On the road') + ' · game ' + g.series.game + ' of ' + g.series.of + ' · ' + opp.name + ' ' + g.oppRecord + ' · ' + c.date;
    } else {
      eyebrow.textContent = sim.running ? 'Simulating · ' + c.dateShort : c.today.kind === 'tiebreak' ? 'Tiebreaker' : c.dateShort;
      match.textContent = c.today.text;
      meta.textContent = c.place.text;
    }
    today.append(eyebrow, match, meta);
    upper.append(today, ctx.sims('sims'));
    const W = el('div', 'big W');
    W.append(el('span', 'n', String(c.record.W)), el('span', 'lab label', c.record.W === 1 ? 'win' : 'wins'));
    const side = el('div', 'side');
    if (!c.played) side.append(el('b', null, '162 to play'), el('br'), B3.calendar.label(c.day, 'md'));
    else if (c.left) side.append(el('b', null, (c.today.kind === 'game' ? 'Game ' : 'Next: game ') + c.number + ' of 162'), el('br'), c.left + ' to play');
    else side.append(el('b', null, 'All 162 played'), el('br'), c.place.ord + ' · ' + c.record.pct);
    upper.append(W, side);

    // The seam.
    const seam = el('div', 'seam');
    seam.dataset.act = 'seam';

    // The lower half: the losses, the alerts, the news, the division.
    const lower = el('section', 'lower');
    const Lb = el('div', 'big L');
    Lb.append(el('span', 'n', String(c.record.L)), el('span', 'lab label', c.record.L === 1 ? 'loss' : 'losses'));
    const al = B3.dom.link('', '#/manage', 'alerts');
    al.dataset.act = 'alerts';
    const parts = [];
    if (c.alertParts.injured) parts.push(c.alertParts.injured + ' hurt');
    if (c.alertParts.moves) parts.push(plural(c.alertParts.moves, 'move'));
    al.append(el('b', null, c.alerts ? plural(c.alerts, 'alert') : 'No alerts'), el('span', null, (parts.length ? parts.join(' · ') : 'All clear') + ' · Manage Team ›'));
    const news = el('div', 'news');
    news.append(el('h2', 'label', 'Around the league'));
    if (!c.news.length) news.append(el('p', 'quiet', 'Quiet around the league.'));
    else {
      const ul = el('ul');
      const fresh = ctx.fresh;
      for (const n of c.news) ul.append(h('li', { class: fresh ? 'fresh' : null }, el('span', 'when', B3.calendar.label(Math.min(n.day, ctx.season.days - 1), 'md')), ' ', B3.lib.newsText(n)));
      news.append(ul);
    }
    const stand = el('div', 'stand');
    stand.append(el('h2', 'label', c.place.division));
    const tb = el('table');
    tb.append(h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'Team'), h('th', { scope: 'col' }, 'W-L'), h('th', { scope: 'col' }, 'GB'), h('th', { scope: 'col', class: 'l10' }, 'Last 10'))));
    const body = el('tbody');
    for (const r of c.division) {
      const t = teamOf(r.id);
      body.append(h('tr', { class: r.me ? 'me' : null }, h('th', { scope: 'row' }, chip(t.colors), r.name),
        h('td', null, r.W + '-' + r.L), h('td', null, r.gb), h('td', { class: 'l10', title: r.last10 }, mini(r.recent, t.colors))));
    }
    tb.append(body);
    const more = B3.dom.link('Full standings ›', '#/library/standings', 'more');
    stand.append(tb, more);
    lower.append(Lb, al, news, stand);

    poster.append(upper, seam, lower);
    view.replaceChildren(poster);
    const drawSeam = (ahead) => draw(seam, c.games, {
      day: c.day, width: seam.clientWidth, run: cssNum('--seam-run'), cap: cssNum('--seam-cap'), ticks: cssNum('--seam-ticks'), months: true,
      ahead: ahead, grow: ctx.grow, stagger: 0, name: (id) => teamOf(id).name,
      tag: c.today.kind === 'over' || !c.left ? 'Game 162 · final' : !c.played ? 'Opening Day' : (c.today.kind === 'game' ? 'Today · game ' : 'Next · game ') + c.number
    });
    drawSeam(null);
    return { preview: drawSeam };
  }

  // The header band on the other pages: the first color, its bottom edge your season so far, drawn small.
  function band(box, c) {
    const wide = root.matchMedia && root.matchMedia('(min-width: 760px)').matches;
    draw(box, c.games, { day: c.day, width: box.clientWidth, run: wide ? 1.4 : 1, cap: 8, ticks: 0, needle: false, titles: false,
      label: 'Your season so far' });
  }

  // Sim to a date's picture: the season with the chosen stretch lit.
  function preview(box, c, from, to) {
    const wide = root.matchMedia && root.matchMedia('(min-width: 760px)').matches;
    draw(box, c.games, { day: c.day, width: box.clientWidth, run: wide ? 2.6 : 2, cap: 8, ticks: 5, months: true, ahead: [from, to], tag: 'Today', titles: false });
  }

  B3.seam = { tokens: tokens, draw: draw, mini: mini };
  B3.look.addStyle('seam', { label: 'The seam', note: 'A poster in your colors, the season as a seismograph', home: home, band: band, preview: preview });
})(typeof globalThis !== 'undefined' ? globalThis : this);
