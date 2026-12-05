// Home in the pinstripes style (M3 step 3.1 task 10, Session 48; the design: docs/look/jersey/fabric/, jersey B "the fabric is
// the season", Session 44, rewritten for the game). Home is the pinstriped home white: 162 pinstripes across the page, one a
// game. A played game is woven as a bar from the band across the chest, up in the win color, down in the loss color, as long
// as the run margin; games to come stay plain pinstripe; tonight's stripe runs in the brighter thread the full height of
// Home, behind the cards. The chest script is the team's nickname. The style changes only tokens and drawings; Home's
// content is B3.home.content's. The colors are B3.pinstripes.theme's (js/core/pinstripes.js).
//
//   B3.pinstripes.draw(svg, games, o)   the cloth: games = content.games; o = { W, H, pad, mid (the band's center line), run
//                                       (px a run), cap (runs), base (px any game), weft (px between cross threads), months (y
//                                       of the month names, or 0), lit ([fromDay, toDay]: a sim's reach, basted, and the stripe
//                                       it stops at), grow (the first game index to weave in), busy (the shuttle), label (name
//                                       tonight's thread), offday, titles (each game's score as a <title>), name(id), cloth
//                                       (paint the cloth under it) }. It keeps its threads between calls, so a sim adds only the
//                                       new bars and tonight's thread slides.
//   B3.pinstripes.script(svg, name, o)  the chest script: o = { W, H, size, pad, align ('left' | 'center'), base (y) }
//
// Claude's defaults (Session 48), from the proposal's notes (docs/look/jersey/fabric/notes.md; its numbers are kept):
// - A stripe is a game (162, off days don't show); bars are a base (4 px phones, 5 desktops) plus 6.4 px (9) a run, capped
//   at 10 runs; tonight's thread 1.8 px with a 7 px glow; the pinstripes 1 px.
// - Phones: the script, the band, Today with the sims (Sim today spans the card, the four others under it, each with its
//   game count), the round alert patch with the news, the division. Desktops (900 px and up): the script left and Today
//   right on the chest, the band the full width (about 7.4 px a game at 1280) with the month names, a one-line legend and
//   each game's score on hover, the news and the division side by side.
// - The record (the shared top bar shows the place on Home) sits under the script as a sewn label: "51-44 · .537 · last 10:
//   6-4 · W3".
// - The top bar is the placket (the cloth with two lines of piping under it) and the phone's tab bar the same cloth with the
//   piping over it, both through their shared tokens on every franchise page; on the paper pages the header (crumb and
//   title, the title in italic black) sits on the cloth over a strip of the season's fabric (46 px phones, 60 desktops)
//   with "Your season · W-L" in its corner.
// - Motion: a simmed game's stripe weaves out of the band (0.22 s), tonight's thread slides on (0.14 s) carrying a shuttle
//   during a sim, the news fades in at the sim's end; with reduced motion nothing moves.
// - Not built (they'd change the shared shell or popup for one style): the proposal's own Sim to a date list, tab icons, a
//   light/dark switch, "Sim to the next game" on an off day, Stop's "102 woven so far" (Today's line says it instead), and
//   lighting Home's own cloth behind the Sim to a date popup (the popup has no close hook to clear it).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const NS = 'http://www.w3.org/2000/svg';
  const { el, h } = B3.dom;

  const f2 = (v) => (Math.round(v * 100) / 100).toString();
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's');
  const mq = (q) => !!(root.matchMedia && root.matchMedia(q).matches);
  const isWide = () => mq('(min-width: 900px)');
  const reduced = () => B3.look.calm(); // reduced motion or Less motion (step 3.3 task 8)
  const played = (g) => g.rs !== null && g.rs !== undefined;

  // The drawing's geometry on phones and desktops.
  const GEO = {
    phone: { pad: 14, run: 6.4, cap: 10, base: 4, weft: 4, label: 18, months: 22, size: 68, scriptH: 92 },
    desk: { pad: 40, run: 9, cap: 10, base: 5, weft: 4, label: 18, months: 40, size: 118, scriptH: 150 }
  };

  let applied = null;
  function useTheme(colors) {
    const th = B3.pinstripes.theme(colors, B3.look.scheme());
    if (applied !== th) { B3.look.setTokens(th.tokens); applied = th; }
    return th;
  }

  // ---- The cloth ----
  function draw(svg, games, o) {
    const n = games.length, dx = (o.W - 2 * o.pad) / n, X = (i) => o.pad + (i + 0.5) * dx;
    let next = -1;
    for (let i = 0; i < n; i++) if (!played(games[i])) { next = i; break; }
    const ext = o.base + o.cap * o.run, barW = Math.max(1.1, Math.min(4.6, dx * 0.6));
    // The threads run a little past the bottom (in steps of 400 px), so a page that grows a line keeps them.
    const HK = o.cloth ? o.H : Math.ceil((o.H + 1) / 400) * 400;
    const key = [o.W, HK, o.mid, o.pad, ext, o.months || 0, o.weft, o.cloth ? 1 : 0, o.titles ? 1 : 0].join(',');
    let st = svg._ps;
    if (!st || st.H !== o.H) {
      svg.setAttribute('width', f2(o.W));
      svg.setAttribute('height', f2(o.H));
      svg.setAttribute('viewBox', '0 0 ' + f2(o.W) + ' ' + f2(o.H));
      if (st) st.H = o.H;
    }
    if (!st || st.key !== key) {
      let pins = '', weft = '', months = '';
      for (let i = 0; i < n; i++) pins += 'M' + f2(X(i)) + ' 0V' + HK;
      for (let y = o.mid - ext; y <= o.mid + ext + 0.01; y += o.weft) if (Math.abs(y - o.mid) > 1) weft += 'M' + f2(o.pad) + ' ' + f2(y) + 'H' + f2(o.W - o.pad);
      if (o.months) {
        let prevX = -99, prevM = 0;
        const count = {};
        for (const g of games) { const m = B3.calendar.date(g.day).m; count[m] = (count[m] || 0) + 1; }
        games.forEach((g, i) => {
          const m = B3.calendar.date(g.day).m;
          if (m === prevM) return;
          prevM = m;
          if (count[m] * dx < 24 || X(i) - prevX < 28) return;
          prevX = X(i);
          months += '<text x="' + f2(X(i) - dx / 2) + '" y="' + f2(o.months) + '">' + B3.calendar.MONTHS[m - 1].slice(0, 3).toUpperCase() + '</text>';
        });
      }
      const ty = f2(Math.max(11, o.mid - ext - 6));
      svg.innerHTML = (o.cloth ? '<rect class="ps-bg" width="' + f2(o.W) + '" height="' + f2(o.H) + '"/>' : '') +
        '<path class="ps-pins" d="' + pins + '"/><path class="ps-weft" d="' + weft + '"/>' +
        '<line class="ps-mid" x1="' + f2(o.pad - 4) + '" x2="' + f2(o.W - o.pad + 4) + '" y1="' + f2(o.mid) + '" y2="' + f2(o.mid) + '"/>' +
        '<g class="ps-lits"></g><g class="ps-bars"></g><g class="ps-stop"></g>' +
        '<g class="ps-thread"><line class="ps-halo" x1="0" x2="0" y1="0" y2="' + HK + '"/><line class="ps-tl" x1="0" x2="0" y1="0" y2="' + HK + '"/>' +
        '<path class="ps-shuttle" d=""/><text class="ps-tlabel" y="' + ty + '"></text></g>' +
        '<text class="ps-endl" y="' + ty + '"></text>' + (months ? '<g class="ps-months">' + months + '</g>' : '');
      st = svg._ps = { key: key, H: o.H, bars: svg.querySelector('.ps-bars'), lits: svg.querySelector('.ps-lits'), stop: svg.querySelector('.ps-stop'),
        thread: svg.querySelector('.ps-thread'), tlabel: svg.querySelector('.ps-tlabel'), endl: svg.querySelector('.ps-endl'),
        shuttle: svg.querySelector('.ps-shuttle'), drawn: 0, sig: '', ty: ty };
    }
    // The woven bars: up for a win, down for a loss, as long as the run margin (capped). A sim adds only the new ones.
    const sig = (g) => g.day + ':' + g.rs + ':' + g.ra;
    let upto = 0;
    for (let i = 0; i < n; i++) if (played(games[i])) upto = i + 1;
    const lv = B3.look.graph() === 'over' ? B3.look.level(games) : null, gk = B3.look.graph() + (lv ? ':' + lv.top : '');
    const keep = st.drawn <= upto && (st.drawn === 0 || sig(games[st.drawn - 1]) === st.sig) && st.graph === gk;
    st.graph = gk;
    const from = keep ? st.drawn : 0;
    let b = '';
    const name = o.name || ((id) => id);
    for (let k = from; k < upto; k++) {
      const g = games[k];
      if (!played(g)) continue;
      // Games over .500 (Session 48b): each bar is the record after that game, above the middle when over .500.
      const won = g.rs > g.ra, d = lv ? lv.v[k] : 0, w = lv ? d > 0 || (d === 0 && won) : won;
      const a = o.base + (lv ? Math.abs(d) / lv.top * o.cap : Math.min(o.cap, B3.look.runs(g))) * o.run, x = f2(X(k));
      const grow = o.grow !== undefined && o.grow !== null && k >= o.grow;
      b += '<line class="' + (w ? 'w' : 'l') + (grow ? ' grow' : '') + '" x1="' + x + '" x2="' + x + '" y1="' + f2(w ? o.mid - a : o.mid) +
        '" y2="' + f2(w ? o.mid : o.mid + a) + '" stroke-width="' + f2(barW) + '">' +
        (o.titles ? '<title>Game ' + g.n + ' · ' + B3.calendar.label(g.day) + ' · ' + (won ? 'W ' : 'L ') + Math.max(g.rs, g.ra) + '-' + Math.min(g.rs, g.ra) +
          (g.home ? ' vs ' : ' at ') + esc(name(g.opp)) + '</title>' : '') + '</line>';
    }
    if (keep) { if (b) st.bars.insertAdjacentHTML('beforeend', b); } else st.bars.innerHTML = b;
    st.drawn = upto;
    st.sig = upto ? sig(games[upto - 1]) : '';
    // A sim's reach: its games basted across the band (short dashed stitches) and the stripe it stops after.
    let l = '', sp = '', stop = -1;
    if (o.lit && next >= 0) {
      for (let j = next; j < n; j++) {
        const g = games[j];
        if (played(g) || g.day < o.lit[0] || g.day > o.lit[1]) continue;
        stop = j;
        l += '<line class="lit" x1="' + f2(X(j)) + '" x2="' + f2(X(j)) + '" y1="' + f2(o.mid - ext * 0.42) + '" y2="' + f2(o.mid + ext * 0.42) +
          '" stroke-width="' + f2(Math.max(1.2, barW * 0.8)) + '"/>';
      }
    }
    // Tonight's label (joined by the stop when they are close and the two fit on one side of the thread).
    const xt = next >= 0 ? X(next) : 0, est = (t) => t.length * 6.3 + 4;
    const fits = (t) => xt + 5 + est(t) <= o.W - 2 || xt - 5 - est(t) >= 2;
    let label = '';
    if (o.label && next >= 0) label = next === 0 ? 'Opening Day · game 1' : (o.offday ? 'Next · game ' : 'Tonight · game ') + games[next].n;
    let join = false;
    if (stop >= 0) {
      const xs = X(stop), right = xs + 5 + est('stops after game 162') <= o.W - 2;
      const both = label + ' → stops after ' + games[stop].n;
      const near = !!label && Math.abs(xs - xt) < 170;
      join = near && fits(both);
      if (join) label = both;
      const y = near && !join ? f2(+st.ty + 13) : st.ty;
      sp = '<line class="lit ps-stopl" x1="' + f2(xs) + '" x2="' + f2(xs) + '" y1="0" y2="' + HK + '"/>' + (join ? '' :
        '<text class="ps-stopt" x="' + f2(xs + (right ? 5 : -5)) + '" y="' + y + '" text-anchor="' + (right ? 'start' : 'end') + '">stops after game ' + games[stop].n + '</text>');
    }
    st.lits.innerHTML = l;
    st.stop.innerHTML = sp;
    // Tonight's thread: the first game to come, the full height; it slides (a CSS transition) as a sim moves it.
    if (next >= 0) {
      const room = xt + 5 + est(label) <= o.W - 2;
      st.thread.style.display = '';
      st.thread.style.transform = 'translateX(' + f2(xt) + 'px)';
      st.tlabel.setAttribute('x', room ? 5 : -5);
      st.tlabel.setAttribute('text-anchor', room ? 'start' : 'end');
      st.tlabel.textContent = label;
      st.shuttle.setAttribute('d', o.busy ? 'M0 ' + f2(o.mid - 11) + 'C4 ' + f2(o.mid - 5) + ' 4 ' + f2(o.mid + 5) + ' 0 ' + f2(o.mid + 11) + 'C-4 ' + f2(o.mid + 5) + ' -4 ' + f2(o.mid - 5) + ' 0 ' + f2(o.mid - 11) + 'Z' : '');
      st.endl.textContent = '';
    } else {
      st.thread.style.display = 'none';
      st.endl.setAttribute('x', f2(o.W - o.pad));
      st.endl.setAttribute('text-anchor', 'end');
      st.endl.textContent = o.label ? 'All ' + n + ' woven' : '';
    }
    return { next: next, dx: dx };
  }

  // ---- The chest script ----
  const lens = {};
  let cv = null;
  // The name's width at 100 px in the script's type (measured once a name, without a layout).
  function textLen(name) {
    if (lens[name] === undefined) {
      let w = name.length * 62;
      try {
        cv = cv || root.document.createElement('canvas').getContext('2d');
        const fam = getComputedStyle(root.document.documentElement).getPropertyValue('--font').trim() || 'system-ui, sans-serif';
        cv.font = 'italic 900 100px ' + fam;
        w = cv.measureText(name).width - 2.5 * name.length; // the script's letter-spacing, -0.025em
      } catch (e) { /* the estimate */ }
      lens[name] = w;
    }
    return lens[name];
  }
  function script(svg, name, o) {
    let size = o.size, len = textLen(name) * size / 100;
    const max = o.W - 2 * o.pad - size * 0.3;
    if (len > max) { size = size * max / len; len = max; }
    const x = o.align === 'left' ? o.pad + size * 0.04 : (o.W - len) / 2, y = o.base, s = size / 70;
    const L = x + len * 0.03, R = x + len * 0.97, W = R - L, Y = y + 5 * s;
    const P = (a, b) => f2(a) + ' ' + f2(b);
    const d = 'M' + P(L, Y + 2 * s) + 'C' + P(L + W * 0.3, Y + 18 * s) + ' ' + P(L + W * 0.72, Y + 15 * s) + ' ' + P(R + 8 * s, Y - 2 * s) +
      'C' + P(R + 15 * s, Y - 6 * s) + ' ' + P(R + 20 * s, Y - s) + ' ' + P(R + 12 * s, Y + 3 * s) +
      'C' + P(L + W * 0.72, Y + 25 * s) + ' ' + P(L + W * 0.3, Y + 27 * s) + ' ' + P(L - 7 * s, Y + 8 * s) + 'Z';
    svg.setAttribute('width', f2(o.W));
    svg.setAttribute('height', f2(o.H));
    svg.setAttribute('viewBox', '0 0 ' + f2(o.W) + ' ' + f2(o.H));
    svg.innerHTML = '<path class="ps-swash" d="' + d + '"/><text class="ps-script-t" x="' + f2(x) + '" y="' + f2(y) + '" font-size="' + f2(size) +
      '" stroke-width="' + f2(3 * s) + '">' + esc(name) + '</text>';
  }

  // ---- Small marks ----
  // A team named with a swatch of its jersey: its first color with two pinstripes of its second.
  function chip(colors) {
    const s = el('i', 'ps-chip');
    s.setAttribute('aria-hidden', 'true');
    s.style.setProperty('--ps-a', colors[0]);
    s.style.setProperty('--ps-b', colors[1]);
    return s;
  }
  // A team's last ten as a swatch of its own fabric, woven in its own inks.
  function swatch(recent, colors, label) {
    const bars = B3.pinstripes.lastTen(recent, colors, B3.look.scheme());
    let s = '';
    bars.forEach((x, i) => {
      const a = 1.5 + x.len * 1.2, xx = f2(2.2 + (i + 10 - bars.length) * 4);
      s += '<line x1="' + xx + '" x2="' + xx + '" y1="' + f2(x.win ? 9 - a : 9) + '" y2="' + f2(x.win ? 9 : 9 + a) + '" stroke="' + x.color + '" stroke-width="2.2"/>';
    });
    const svg = root.document.createElementNS(NS, 'svg');
    svg.setAttribute('class', 'ps-sw');
    svg.setAttribute('viewBox', '0 0 40 18');
    svg.setAttribute('width', '40');
    svg.setAttribute('height', '18');
    svg.setAttribute('role', 'img');
    svg.setAttribute('aria-label', 'Last 10: ' + label);
    svg.innerHTML = s + '<line class="ps-swm" x1="0" x2="40" y1="9" y2="9"/>';
    return svg;
  }

  // ---- Home ----
  let S = null; // the drawn Home, kept between drawings so the cloth's threads stay and tonight's thread can slide

  function skeleton(view) {
    const r = el('div', 'ps-home');
    const cloth = root.document.createElementNS(NS, 'svg');
    cloth.setAttribute('class', 'ps-cloth');
    cloth.setAttribute('aria-hidden', 'true');
    const chest = el('div', 'ps-chest');
    const sc = root.document.createElementNS(NS, 'svg');
    sc.setAttribute('class', 'ps-script');
    sc.setAttribute('role', 'img');
    const recline = el('p', 'ps-recline');
    chest.append(sc, recline);
    const woven = el('div', 'ps-woven');
    woven.setAttribute('role', 'img');
    const legend = el('p', 'ps-legend');
    legend.append('Each pinstripe is one game: ', el('b', null, 'up for a win, down for a loss'),
      ', as long as the run margin (10 or more drawn as 10). Games to come stay plain. Point at a stripe for its score.');
    woven.append(legend);
    const today = el('section', 'ps-card ps-today');
    const news = el('section', 'ps-card ps-news');
    const stand = el('section', 'ps-card ps-stand');
    r.append(cloth, chest, woven, today, news, stand);
    view.replaceChildren(r);
    return { view: view, root: r, cloth: cloth, chest: chest, script: sc, recline: recline, woven: woven, today: today, news: news, stand: stand, chestKey: '' };
  }

  function splitReach(box) {
    for (const s of box.querySelectorAll('small')) {
      const t = s.textContent, i = t.indexOf(' · ');
      if (i < 0) continue;
      const wd = el('span', 'ps-wd');
      wd.append(el('span', 'ps-dot', ' · '), t.slice(i + 3));
      s.replaceChildren(t.slice(0, i), wd);
    }
    return box;
  }

  function fillToday(box, c, sim, L, ctx) {
    const g = c.today.game, teamOf = (id) => L.byId(id);
    const kick = el('div', 'ps-kick'), match = el('div', 'ps-match'), sub = el('div', 'ps-sub');
    if (c.today.kind === 'over') {
      kick.textContent = 'Final · ' + B3.calendar.label(c.games[c.games.length - 1].day, 'long');
      match.textContent = c.verdict ? c.verdict.text : 'The regular season is over';
      sub.textContent = c.place.text.replace(/^./, (x) => x.toUpperCase()) + '. The postseason comes in M5.';
    } else if (g) {
      const opp = teamOf(g.opp), me = teamOf(c.team.id), on = c.today.kind === 'game';
      kick.textContent = sim.running ? 'Simulating · ' + c.dateShort
        : on ? (c.played === 0 ? 'Opening Day' : 'Today') + ' · game ' + c.number + ' · ' + g.time
          : (c.today.kind === 'break' ? 'The All-Star break' : 'Off today') + ' · game ' + c.number + ' is ' + g.dateLabel + ', ' + g.time;
      match.append(chip(opp.colors), g.home ? opp.name + ' at ' + me.name : me.name + ' at ' + opp.name);
      sub.textContent = sim.running ? sim.done + ' of ' + plural(sim.total, 'game') + ' woven' + (sim.stopping ? ' · stopping after this day' : '')
        : (on ? c.date : g.dateLabel) + ' · ' + g.park + ' · game ' + g.series.game + ' of ' + g.series.of + ' · ' + opp.name + ' ' + g.oppRecord;
    } else {
      kick.textContent = sim.running ? 'Simulating · ' + c.dateShort : c.today.kind === 'tiebreak' ? 'Tiebreaker' : c.dateShort;
      match.textContent = c.today.text;
      sub.textContent = c.place.text.replace(/^./, (x) => x.toUpperCase()) + '.';
    }
    box.replaceChildren(kick, match, sub, splitReach(ctx.sims('ps-sims')));
  }

  function fillNews(box, c, sim, L, S0, fresh) {
    const n = c.alerts;
    const al = B3.dom.link('', '#/manage', 'ps-alerts');
    al.dataset.act = 'alerts';
    let first = '';
    if (n && !sim.running) {
      const a = B3.home.alerts(L, S0)[0];
      if (a) first = (a.kind === 'injury' ? a.name + ': ' + a.text : a.text) + (n > 1 ? ', and ' + (n - 1) + ' more' : '');
    }
    if (!first) {
      const parts = [];
      if (c.alertParts.injured) parts.push(c.alertParts.injured + ' hurt');
      if (c.alertParts.moves) parts.push(plural(c.alertParts.moves, 'move'));
      first = parts.length ? parts.join(' · ') : 'All clear';
    }
    al.append(el('span', 'ps-patch' + (n ? '' : ' zero'), String(n)),
      h('span', { class: 'ps-al' }, n ? plural(n, 'alert') + ' for your team' : 'No alerts', el('small', null, first + ' · Manage Team ›')));
    const kids = [al, el('h2', 'ps-caps', 'Around the league')];
    if (!c.news.length) kids.push(el('p', 'ps-quiet', 'Quiet around the league.'));
    else {
      const ul = el('ul');
      for (const x of c.news) {
        const t = x.team ? L.byId(x.team) : null;
        ul.append(h('li', { class: fresh ? 'fresh' : null }, t ? chip(t.colors) : null, B3.lib.newsText(x)));
      }
      kids.push(ul);
    }
    box.replaceChildren.apply(box, kids);
  }

  function fillStand(box, c, L) {
    const tb = el('table');
    tb.append(h('thead', null, h('tr', null, h('th', { scope: 'col' }, 'Team'), h('th', { scope: 'col' }, 'W-L'), h('th', { scope: 'col' }, 'GB'),
      h('th', { scope: 'col', class: 'ps-l10' }, 'Last 10'))));
    const body = el('tbody');
    for (const r of c.division) {
      const t = L.byId(r.id);
      body.append(h('tr', { class: r.me ? 'me' : null }, h('th', { scope: 'row' }, chip(t.colors), r.name),
        h('td', null, r.W + '-' + r.L), h('td', null, r.gb), h('td', { class: 'ps-l10' }, swatch(r.recent, t.colors, r.last10))));
    }
    tb.append(body);
    box.replaceChildren(el('h2', 'ps-caps', c.place.division), tb, B3.dom.link('Full standings ›', '#/library/standings', 'ps-more'));
  }

  function recLine(box, c) {
    const r = c.record;
    const rest = !c.played ? ' · 162 to play' : !c.left ? ' · ' + r.pct + ' · final' : ' · ' + r.pct + ' · last 10: ' + r.last10 + (r.streak ? ' · ' + r.streak : '');
    box.replaceChildren(el('span', 'ps-rec', r.W + '-' + r.L), rest);
  }

  function home(view, ctx) {
    const c = ctx.content, sim = ctx.sim, L = ctx.league;
    useTheme(c.team.colors);
    const wide = isWide(), G = wide ? GEO.desk : GEO.phone;
    if (!S || S.root.parentNode !== view) S = skeleton(view);
    const D = S;
    D.root.dataset.day = String(c.day);
    D.script.setAttribute('aria-label', c.team.name);
    recLine(D.recline, c);
    fillToday(D.today, c, sim, L, ctx);
    fillNews(D.news, c, sim, L, ctx.season, ctx.fresh && !reduced());
    fillStand(D.stand, c, L);
    const ext = G.base + G.cap * G.run;
    D.woven.style.height = f2(G.label + 2 * ext + G.months) + 'px';
    D.woven.setAttribute('aria-label', 'Your season, one pinstripe a game: ' + plural(c.record.W, 'win') + ' and ' + plural(c.record.L, 'loss', 'losses') +
      ' in ' + plural(c.played, 'game') + '; ' + c.left + ' to play');
    // One layout read, then the drawings.
    const W = D.root.clientWidth, cw = D.chest.clientWidth, mid = D.woven.offsetTop + G.label + ext, H = D.root.offsetHeight;
    const key = c.team.name + '|' + cw + '|' + wide;
    if (D.chestKey !== key) {
      script(D.script, c.team.name, { W: cw, H: G.scriptH, size: G.size, pad: wide ? 0 : 14, align: wide ? 'left' : 'center', base: G.scriptH * (wide ? 0.62 : 0.66) });
      D.chestKey = key;
    }
    const o = { W: W, H: H, pad: G.pad, mid: mid, run: G.run, cap: G.cap, base: G.base, weft: G.weft, months: mid + ext + 17,
      grow: reduced() ? undefined : ctx.grow, busy: !!sim.running, label: true, titles: wide, offday: c.today.kind !== 'game',
      name: (id) => L.byId(id).name, lit: null };
    draw(D.cloth, c.games, o);
    return { preview: (ahead) => { o.lit = ahead; o.grow = undefined; if (D.cloth.isConnected) draw(D.cloth, c.games, o); } };
  }

  // ---- The header band on the paper pages: a strip of the season's fabric ----
  function band(box, c) {
    useTheme(c.team.colors);
    const wide = isWide(), H = wide ? 60 : 46, W = Math.max(160, box.clientWidth || 390);
    let svg = box.querySelector('svg.ps-band'), cap = box.querySelector('.ps-band-cap');
    if (!svg || !cap) {
      svg = root.document.createElementNS(NS, 'svg');
      svg.setAttribute('class', 'ps-band');
      svg.setAttribute('aria-hidden', 'true');
      cap = el('span', 'ps-band-cap');
      box.replaceChildren(svg, cap);
    }
    draw(svg, c.games, { W: W, H: H, pad: wide ? 40 : 14, mid: H / 2, run: wide ? 2.2 : 1.6, cap: 8, base: 2, weft: 3, months: 0, label: false, cloth: true });
    cap.textContent = 'Your season · ' + c.record.W + '-' + c.record.L;
  }

  // ---- Sim to a date's picture: a strip of the cloth with the chosen stretch basted and its last stripe marked ----
  function preview(box, c, from, to) {
    useTheme(c.team.colors);
    const W = Math.max(200, box.clientWidth || 360), H = 92;
    let svg = box.querySelector('svg.ps-pick');
    if (!svg) {
      svg = root.document.createElementNS(NS, 'svg');
      svg.setAttribute('class', 'ps-pick');
      svg.setAttribute('aria-hidden', 'true');
      box.replaceChildren(svg);
    }
    draw(svg, c.games, { W: W, H: H, pad: 16, mid: 44, run: isWide() ? 2.6 : 2.3, cap: 9, base: 2, weft: 3, months: 84, lit: [from, to], label: false, cloth: true });
  }

  B3.pinstripes = Object.assign(B3.pinstripes || {}, { draw: draw, script: script, GEO: GEO });
  B3.look.addStyle('pinstripes', { label: 'The pinstripes', note: 'Your home whites, each pinstripe one game', home: home, band: band, preview: preview });
})(typeof globalThis !== 'undefined' ? globalThis : this);
