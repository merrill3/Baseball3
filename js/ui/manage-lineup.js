// Manage Team's Lineup and Pitching pages (M3 step 3.3 task 5, Session 58; the page map is docs/look/manage/notes.md, rows
// "Lineup" and "Pitching"). Drawn inside B3.mt's page (the page bar and Auto-manage); every edit is B3.staff's (setCard,
// setBench, setRotation, setPen), saved at once by B3.mt.changed. Every wording, layout and rule here is Claude's default.
//
//   #/manage/lineup (/vs-left)   the lineup card against right- (or left-) handed starters in batting order, each man's
//                                position, his overall there and his season line; the bench in order; the days off ahead
//   #/manage/pitching            the rotation in order with each starter's next start and rest; the bullpen by role with
//                                today's rest; the rest rules, linked to the Reference
//
// Tap-to-swap: tap a man (his row, or its button for the keyboard), then another. In the lineup card two men trade places
// in the batting order (each keeps his position); two position tags trade positions; a bench man tapped with a man in the
// card takes his place (order and position) and the starter goes to the bench in his spot; two bench men trade places in
// the bench order. In Pitching two starters or two relievers trade places, and a starter with a reliever trade jobs (the
// reliever takes the starter's turn). Escape or a second tap on the same man cancels.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h, button } = B3.dom;

  const P = (L, id) => B3.staff.player(L, id);
  const f3 = (x) => (isFinite(x) ? x.toFixed(3).replace(/^0/, '') : '.000');
  const POSN = { C: 'catcher', '1B': 'first base', '2B': 'second base', '3B': 'third base', SS: 'shortstop', LF: 'left field',
    CF: 'center field', RF: 'right field', DH: 'designated hitter' };
  const ROLE = { CL: 'Closer', SU: 'Setup', MR: 'Middle', LR: 'Long' };

  // ---- The tap-to-swap selection (one page at a time; every drawing of the page clears it) ----
  let sel = null; // { page, key, kind, id, i, row }
  let hint = null;
  function clearSel() {
    if (sel && sel.row) sel.row.classList.remove('picked');
    if (sel && sel.btn) sel.btn.setAttribute('aria-pressed', 'false');
    sel = null;
    if (hint) hint.textContent = hint.dataset.rest || '';
  }
  root.addEventListener('keydown', (e) => { if (e.key === 'Escape' && sel && !e.defaultPrevented) clearSel(); }); // a popup's Escape is the popup's
  root.addEventListener('hashchange', () => { sel = null; });

  // A row's tap target: the whole row (but its links) and a button inside it for the keyboard.
  function tappable(row, btn, what, onPick) {
    row.classList.add('ml-row');
    btn.setAttribute('aria-pressed', 'false');
    const go = () => onPick(what, row, btn);
    btn.addEventListener('click', (e) => { e.stopPropagation(); go(); });
    row.addEventListener('click', (e) => { if (!e.target.closest('a, button')) go(); });
  }
  // The pick handler for one page: first tap selects, the second calls act(a, b).
  function picker(page, name, act) {
    return (what, row, btn) => {
      if (sel && sel.page === page && sel.kind === what.kind && sel.i === what.i && sel.part === what.part) { clearSel(); return; }
      if (!sel || sel.page !== page) {
        clearSel();
        sel = Object.assign({ page: page, row: row, btn: btn }, what);
        row.classList.add('picked');
        btn.setAttribute('aria-pressed', 'true');
        if (hint) hint.textContent = 'Now tap the ' + (what.part === 'pos' ? 'position' : 'player') + ' to swap with ' + name(what) + '. (Escape cancels.)';
        return;
      }
      const a = sel;
      clearSel();
      act(a, what);
    };
  }
  function hintLine(text) {
    hint = el('p', 'ml-hint', text);
    hint.dataset.rest = text;
    hint.setAttribute('aria-live', 'polite');
    return hint;
  }

  // ---- Lines and numbers ----
  function batLine(S, id, C) {
    const x = S.bat[id];
    if (!x || !x.PA) return 'no games yet';
    const r = B3.stats.bat(x, C, 1);
    return f3(r.AVG) + '/' + f3(r.OBP) + '/' + f3(r.SLG) + ', ' + (x.HR || 0) + ' HR';
  }
  function pitLine(S, id, C) {
    const x = S.pit[id];
    if (!x || !x.outs) return 'no games yet';
    const r = B3.stats.pit(x, C, 1);
    return (x.W || 0) + '-' + (x.L || 0) + ', ' + r.ERA.toFixed(2) + ' ERA, ' + r.IP + ' IP' + (x.SV ? ', ' + x.SV + ' SV' : '');
  }
  function ovr(n, title) { const b = el('b', 'ml-ovr', String(Math.round(n))); b.title = title; return b; }
  const hurt = (S, id) => B3.staff.out(S, id, S.day);
  const dayName = (d) => B3.calendar.label(d, 'short').split(',')[0];
  const dateName = (d) => B3.calendar.label(d, 'short');

  // ======================= Lineup =======================
  // The card shown: yours against that hand, else the staff's (the same nine for both hands).
  function cardOf(L, S, o, hand) {
    if (B3.staff.mine(S, S.user).lineup && o.cards) return o.cards[hand] || o.cards.R;
    return B3.staff.staffCard(L, o);
  }
  // The bench for a card: the hitters on hand not in it, in the bench order (one order for both cards), the rest after.
  function benchOf(L, S, o, card) {
    const inCard = {};
    for (const x of card) inCard[x.id] = true;
    const hit = o.active.filter((id) => o.il.indexOf(id) < 0 && !P(L, id).pitches && !inCard[id]);
    return o.bench.filter((id) => hit.indexOf(id) >= 0).concat(hit.filter((id) => o.bench.indexOf(id) < 0));
  }
  // The days off ahead (Claude's default, approximate): each regular owes (1 - his share of starts) of a game for each he
  // plays and sits when he owes a full one (B3.staff.REST), so his next day off is in about (1 - owed) / (1 - share) games.
  // At most one besides the catcher sits a game, so two due the same day spread over the next few.
  function daysOff(L, S, card, sat) {
    const out = [];
    for (const x of card) {
      const p = P(L, x.id);
      if (!p || hurt(S, x.id)) continue;
      if (sat.indexOf(x.id) >= 0) { out.push({ id: x.id, pos: x.pos, n: 0 }); continue; }
      const sh = B3.staff.share(L, p), owed = S.debt[x.id] || 0;
      if (sh >= 1) continue;
      out.push({ id: x.id, pos: x.pos, n: owed >= 1 ? -1 : Math.max(1, Math.ceil((1 - owed) / (1 - sh) - 1e-9)) });
    }
    return out.sort((a, b) => a.n - b.n || (a.id < b.id ? -1 : 1)).slice(0, 4);
  }

  function lineup(view, route, F) {
    sel = null; // every drawing starts with no pick (the M3 review, Session 60: a pick made before a redraw swapped on one tap)
    const L = F.league, S = F.season, o = S.org[S.user];
    const hand = route.parts[1] === 'vs-left' ? 'L' : 'R';
    const b = B3.mt.page(view, 'lineup');
    b.classList.add('ml');
    b.append(B3.mt.yours('lineup', 'The lineup'));
    const T = B3.manage.today(L, S);
    b.append(B3.lib.views([['R', 'vs right-handers', '#/manage/lineup'], ['L', 'vs left-handers', '#/manage/lineup/vs-left']], hand, 'Lineup cards'));
    const card = cardOf(L, S, o, hand).map((x) => ({ id: x.id, pos: x.pos }));
    const bench = benchOf(L, S, o, card);
    const C = B3.stats.constants(L, S);
    const today = T.game && T.hand === hand;
    const sat = today ? T.me.info.sat : [];

    const nm = (w) => {
      if (w.part === 'pos') return card[w.i].pos;
      const id = w.kind === 'card' ? card[w.i].id : bench[w.i];
      return P(L, id).name;
    };
    const commit = (newCard, benchIds) => {
      const res = B3.staff.setCard(L, S, S.user, hand, newCard);
      if (!res.ok || !benchIds) return B3.mt.changed(res);
      const want = benchIds.filter((id) => o.bench.indexOf(id) >= 0).concat(o.bench.filter((id) => benchIds.indexOf(id) < 0));
      return B3.mt.changed(B3.staff.setBench(L, S, S.user, want));
    };
    const pick = picker('lineup-' + hand, nm, (a, z) => {
      if (a.part === 'pos' || z.part === 'pos') {
        if (a.kind !== 'card' || z.kind !== 'card') { B3.mt.toast('Tap two positions in the lineup card to swap them.'); return; }
        const c = card.map((x) => Object.assign({}, x));
        const t = c[a.i].pos; c[a.i].pos = c[z.i].pos; c[z.i].pos = t;
        commit(c);
        return;
      }
      if (a.kind === 'card' && z.kind === 'card') {
        const c = card.slice(); const t = c[a.i]; c[a.i] = c[z.i]; c[z.i] = t;
        commit(c);
      } else if (a.kind === 'bench' && z.kind === 'bench') {
        const x = bench[a.i], y = bench[z.i];
        if (o.bench.indexOf(x) < 0 || o.bench.indexOf(y) < 0) { B3.mt.toast('One of them starts against right-handers: set the bench order on the card vs right-handers.'); return; }
        const ids = o.bench.slice(), i = ids.indexOf(x), j = ids.indexOf(y);
        ids[i] = y; ids[j] = x;
        B3.mt.changed(B3.staff.setBench(L, S, S.user, ids));
      } else {
        const ci = a.kind === 'card' ? a.i : z.i, bi = a.kind === 'bench' ? a.i : z.i;
        const out = card[ci].id, inn = bench[bi];
        const c = card.slice(); c[ci] = { id: inn, pos: card[ci].pos };
        const bs = bench.slice(); bs[bi] = out;
        commit(c, hand === 'R' ? bs : null);
      }
    });

    // The card.
    const cc = B3.paper.card('ml-card', 'The lineup card vs ' + (hand === 'L' ? 'left' : 'right') + '-handers');
    if (T.game) {
      const sp = P(L, T.them.pitcher);
      cc.append(h('p', { class: 'note ml-today' + (today ? ' on' : '') }, today ? 'Today\'s card: ' : 'Not today\'s card: ',
        B3.mt.plink(L, sp.id), ' (' + sp.throws + ') starts for the ' + T.game.oppName + ' today. '),
        today ? '' : link('See the card vs ' + (T.hand === 'L' ? 'left' : 'right') + '-handers ›', '#/manage/lineup' + (T.hand === 'L' ? '/vs-left' : ''), 'mt-act'));
    }
    cc.append(hintLine('Tap a player, then another, to swap their places in the order; tap two positions to swap positions; tap a bench player and a starter to put the bench player in.'));
    const ol = el('ol', 'ml-list ml-nine');
    card.forEach((x, i) => {
      const p = P(L, x.id), cost = B3.staff.moveCost(p, x.pos);
      const li = el('li');
      const num = button(String(i + 1), 'lu-' + i, null, 'ml-num');
      num.setAttribute('aria-label', 'Swap ' + p.name + ' (batting ' + (i + 1) + ')');
      const pos = button(x.pos, 'lu-pos-' + i, null, 'ml-pos');
      pos.setAttribute('aria-label', 'Swap ' + p.name + '\'s position (' + POSN[x.pos] + ')');
      tappable(li, num, { kind: 'card', i: i }, pick);
      pos.setAttribute('aria-pressed', 'false');
      pos.addEventListener('click', (e) => { e.stopPropagation(); pick({ kind: 'card', i: i, part: 'pos' }, li, pos); });
      const tags = [];
      if (hurt(S, x.id) || o.il.indexOf(x.id) >= 0) tags.push(el('span', 'mt-tag bad', 'hurt: put someone in'));
      else if (o.active.indexOf(x.id) < 0) tags.push(el('span', 'mt-tag bad', (p.released !== undefined ? 'released' : 'sent down') + ': put someone in'));
      else if (sat.indexOf(x.id) >= 0) tags.push(el('span', 'mt-tag', 'rests today'));
      if (cost === null) tags.push(el('span', 'mt-tag bad', 'can\'t play ' + x.pos));
      const v = cost === null ? null : B3.staff.overallAt(L, p, x.pos, cost);
      li.append(num, pos, h('span', { class: 'ml-who' }, B3.mt.plink(L, x.id), el('span', 'mt-bt', p.bats), tags),
        v === null ? el('b', 'ml-ovr', '—') : ovr(v, 'Overall at ' + POSN[x.pos]), el('span', 'ml-line', batLine(S, x.id, C)));
      ol.append(li);
    });
    cc.append(ol);
    cc.append(el('p', 'note ml-foot', 'The number is the player\'s overall at that position (a move off the main position costs fielding points). The line is the player\'s season (AVG/OBP/SLG); lines by the pitcher\'s hand are not kept yet.'));

    // The bench.
    const bc = B3.paper.card('ml-bench', 'The bench');
    bc.append(el('p', 'note', 'In order: the first who can play the spot comes in when a starter rests or is hurt.' + (hand === 'L' ? ' One order for both cards.' : '')));
    const bl = el('ol', 'ml-list ml-benchlist');
    bench.forEach((id, i) => {
      const p = P(L, id), li = el('li');
      const num = button(String(i + 1), 'bench-' + i, null, 'ml-num');
      num.setAttribute('aria-label', 'Swap ' + p.name + ' (bench ' + (i + 1) + ')');
      tappable(li, num, { kind: 'bench', i: i }, pick);
      const v = B3.staff.overallAt(L, p, p.pos, 0);
      li.append(num, el('span', 'ml-pos ro', p.pos), h('span', { class: 'ml-who' }, B3.mt.plink(L, id), el('span', 'mt-bt', p.bats),
        hurt(S, id) ? el('span', 'mt-tag bad', 'day-to-day') : ''), ovr(v, 'Overall at ' + POSN[p.pos]), el('span', 'ml-line', batLine(S, id, C)));
      bl.append(li);
    });
    if (!bench.length) bl.append(el('li', 'muted', 'Nobody on the bench.'));
    bc.append(bl);

    // The days off ahead.
    const dc = B3.paper.card('ml-off', 'Days off ahead');
    const offs = daysOff(L, S, card, sat);
    const ul = el('ul', 'list ml-offlist');
    for (const x of offs) {
      ul.append(h('li', null, el('span', 'ml-pos ro', x.pos), B3.mt.plink(L, x.id),
        el('span', 'ml-when', x.n === 0 ? 'today' : x.n < 0 ? 'due now' : x.n === 1 ? 'next game' : 'in about ' + x.n + ' games')));
    }
    if (!offs.length) ul.append(el('li', 'muted', 'Nobody is due a day off soon.'));
    dc.append(ul, el('p', 'note', 'Approximate: regulars rest on planned days off, catchers about one game in five and the others about one in twenty, more from age 34; at most one besides the catcher sits a game. Your bench order picks who plays.'));

    const grid = el('div', 'ml-grid');
    const side = el('div', 'ml-side');
    side.append(bc, dc);
    grid.append(cc, side);
    b.append(grid);
  }

  // ======================= Pitching =======================
  // The rotation's next starts (Claude's default, approximate): your upcoming games played out by the game's turn rule
  // (B3.staff: the next man in turn who has had 4 days' rest and is healthy starts; nobody: a bullpen game), relief rest
  // left out; today's starter as the preview has him.
  function nextStarts(L, S, o, T) {
    const id = S.user, n = o.rot.length, at = {};
    if (!n) return at;
    const games = L.schedule.games.filter((g) => g.day >= S.day && (g.home === id || g.away === id) && !S.results[g.id]).map((g) => g.day);
    const last = {};
    for (const pid of o.rot) last[pid] = S.start[pid] === undefined ? -Infinity : S.start[pid];
    let k = o.next, gi = 0;
    if (T.game && games[0] === S.day) {
      const sp = T.me.pitcher, i = o.rot.indexOf(sp);
      if (i >= 0) { at[sp] = S.day; last[sp] = S.day; k = (i + 1) % n; }
      gi = 1;
    }
    for (; gi < games.length && gi < 60 && Object.keys(at).length < n; gi++) {
      const d = games[gi];
      for (let j = 0; j < n; j++) {
        const pid = o.rot[(k + j) % n];
        if (d - last[pid] >= B3.staff.REST.starter && !B3.staff.out(S, pid, d)) {
          if (at[pid] === undefined) at[pid] = d;
          last[pid] = d; k = (k + j + 1) % n;
          break;
        }
      }
    }
    return at;
  }
  function penRest(S, id) {
    const day = S.day, recent = (S.use[id] || []).filter((u) => u[0] >= day - 3).map((u) => u[1]);
    const ok = B3.staff.ready(S, id, day), out = hurt(S, id);
    let back = day;
    if (!ok) { back = Math.max(day + 1, B3.staff.readyDay(S, id)); while (!B3.staff.ready(S, id, back) && back < day + 6) back++; }
    return { ok: ok && !out, out: out, recent: recent, back: back };
  }

  function pitching(view, route, F) {
    sel = null;
    const L = F.league, S = F.season, o = S.org[S.user];
    const b = B3.mt.page(view, 'pitching');
    b.classList.add('ml');
    b.append(B3.mt.yours('pitching', 'The pitching'));
    const T = B3.manage.today(L, S);
    const rot = o.rot.slice(), pen = o.pen.slice();
    const C = B3.stats.constants(L, S);
    const nm = (w) => P(L, w.kind === 'rot' ? rot[w.i] : pen[w.i]).name;
    const pick = picker('pitching', nm, (a, z) => {
      if (a.kind === 'rot' && z.kind === 'rot') {
        const r = rot.slice(); const t = r[a.i]; r[a.i] = r[z.i]; r[z.i] = t;
        B3.mt.changed(B3.staff.setRotation(L, S, S.user, r));
      } else if (a.kind === 'pen' && z.kind === 'pen') {
        const r = pen.slice(); const t = r[a.i]; r[a.i] = r[z.i]; r[z.i] = t;
        B3.mt.changed(B3.staff.setPen(L, S, S.user, r));
      } else {
        const ri = a.kind === 'rot' ? a.i : z.i, pi = a.kind === 'pen' ? a.i : z.i;
        B3.mt.changed(B3.staff.swapJobs(L, S, S.user, rot[ri], pen[pi])); // one step: the reliever takes the turn, the starter his place
      }
    });

    // The rotation.
    const rc = B3.paper.card('ml-rot', 'The rotation');
    rc.append(hintLine('Tap a pitcher, then another, to swap them: two starters trade turns, two relievers trade roles, and a starter with a reliever trade jobs.'));
    const at = nextStarts(L, S, o, T);
    const ol = el('ol', 'ml-list ml-rotlist');
    rot.forEach((id, i) => {
      const p = P(L, id), li = el('li');
      const num = button(String(i + 1), 'rot-' + i, null, 'ml-num');
      num.setAttribute('aria-label', 'Swap ' + p.name + ' (starter ' + (i + 1) + ')');
      tappable(li, num, { kind: 'rot', i: i }, pick);
      const last = S.start[id];
      const rest = last === undefined ? 'no start yet' : 'last ' + B3.calendar.label(last, 'md') + ' (' + (S.day - last) + (S.day - last === 1 ? ' day ago' : ' days ago') + ')';
      const next = hurt(S, id) ? el('span', 'mt-tag bad', 'hurt') : at[id] === undefined ? el('span', 'ml-when', 'later') :
        el('span', 'ml-when' + (at[id] === S.day ? ' now' : ''), at[id] === S.day ? 'today' : dateName(at[id]));
      li.append(num, el('span', 'ml-pos ro', p.throws + 'HP'), h('span', { class: 'ml-who' }, B3.mt.plink(L, id), p.role !== 'SP' ? el('span', 'mt-tag', 'reliever') : '',
        el('span', 'ml-sub', rest)), ovr(B3.staff.value(L, id, 'SP'), 'Overall as a starter'), h('span', { class: 'ml-line' }, next, el('span', 'ml-sub', pitLine(S, id, C))));
      ol.append(li);
    });
    rc.append(ol, el('p', 'note ml-foot', 'Next starts are approximate: each starter in turn takes your next game after 4 days\' rest. The number is the pitcher\'s overall as a starter.'));

    // The bullpen by role: the order's first is the closer, the next two the setup men, then middle relief; the long man keeps
    // his role wherever he is (B3.staff.gameTeam). Today's roles move past a tired arm.
    const pc = B3.paper.card('ml-pen', 'The bullpen');
    const tp = {};
    if (T.game && T.pen) for (const r of T.pen) tp[r.id] = r;
    const bl = el('ol', 'ml-list ml-penlist');
    let k = 0;
    pen.forEach((id, i) => {
      const p = P(L, id), li = el('li');
      const role = p.role === 'LR' ? 'LR' : k === 0 ? 'CL' : k <= 2 ? 'SU' : 'MR';
      if (p.role !== 'LR') k++;
      const num = button(ROLE[role], 'pen-' + i, null, 'ml-num ml-role');
      num.setAttribute('aria-label', 'Swap ' + p.name + ' (' + ROLE[role].toLowerCase() + ')');
      tappable(li, num, { kind: 'pen', i: i }, pick);
      const r = penRest(S, id);
      const last = r.recent.length ? r.recent.join('+') + ' pitches in 3 days' : 'no pitches in 3 days';
      const today = r.out ? el('span', 'mt-tag bad', 'hurt') : r.ok ? el('span', 'ml-when ok', 'ready') : el('span', 'ml-when tired', 'resting until ' + dayName(r.back));
      if (!r.ok) li.classList.add('tired');
      li.append(num, el('span', 'ml-pos ro', p.throws + 'HP'), h('span', { class: 'ml-who' }, B3.mt.plink(L, id), p.role === 'SP' ? el('span', 'mt-tag', 'starter') : '',
        el('span', 'ml-sub', last)), ovr(B3.staff.value(L, id, 'RP'), 'Overall as a reliever'), h('span', { class: 'ml-line' }, today, el('span', 'ml-sub', pitLine(S, id, C))));
      bl.append(li);
    });
    pc.append(bl, el('p', 'note ml-foot', 'Today the roles go to the rested arms in this order: a tired closer\'s job goes to the next reliever for the day.'));
    const rules = el('p', 'ml-rules');
    rules.append('The rest rules: no reliever pitches three days in a row; over 20 pitches needs a day off, over 35 two, over 50 three; a starter needs 4 days\' rest. ',
      link('Bullpen rest ›', '#/library/reference/rules/bullpen', 'mt-act'));
    pc.append(rules);

    const grid = el('div', 'ml-grid even');
    grid.append(rc, pc);
    b.append(grid);
  }

  B3.mt.register('lineup', lineup);
  B3.mt.register('pitching', pitching);
})(typeof globalThis !== 'undefined' ? globalThis : this);
