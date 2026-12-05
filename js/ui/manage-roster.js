// Manage Team's Roster and Injuries (M3 step 3.3 task 4, Session 58; the page map is docs/look/manage/notes.md, rows "Roster"
// and "Injuries"). The roster is one component, shared with the Library's team page (read-only there, your team's). Moves by
// hand go through B3.staff (callUp, sendDown, swap; canMove says why not before you tap) and are saved at once (B3.mt.changed).
// Every wording and layout here is Claude's default.
//
//   B3.mt.roster(L, S, tid, opts)  the roster as a node: the 26 in groups (the lineup's regulars, the bench, the rotation, the
//                                  bullpen), the injured list, the reserves; each player's position, bats/throws, age, overall
//                                  and potential (B3.libPages.ovr), this season's key line and status. opts: readOnly (no
//                                  moves), reserves (false leaves them out)
//   #/manage/roster                the roster with the moves (tap-to-swap: tap one, then another; Escape cancels)
//   #/manage/roster/reserves       the same page opened at the reserves
//   #/manage/injuries              your injured list (the Library's columns, with who fills in for each), then this season's
//                                  injuries for your team
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h, button } = B3.dom;

  const ROLE = { CL: 'Closer', SU: 'Setup', MR: 'Middle relief', LR: 'Long relief' };
  const LIST_NAME = { DTD: 'Day-to-day', IL10: '10-day IL', IL15: '15-day IL', IL60: '60-day IL' };
  const md = (d) => B3.calendar.label(d, 'md');
  const P = (L, id) => B3.staff.player(L, id);
  const avg = (x) => (x === null || x === undefined || !isFinite(x) ? '–' : x.toFixed(3).replace(/^0\./, '.'));
  const pLink = (L, id, name) => link(name || (P(L, id) || {}).name || id, '#/library/players/' + id, 'mt-p');

  // The picked player (tap-to-swap): { id, up } (up: a reserve). Cleared when the page is drawn anew or a move is made.
  let sel = null;

  // ---- This season's key line ----
  function keyLine(D, p, id) {
    if (p.pitches) {
      const x = D.pit[id];
      if (!x || !x.line.outs) return 'no games yet';
      const era = x.rate.ERA.toFixed(2) + ' ERA', ip = x.rate.IP + ' IP';
      if (x.line.GS >= x.line.G / 2) return x.line.W + '-' + x.line.L + ', ' + era + ', ' + ip;
      return era + (x.line.SV ? ', ' + x.line.SV + ' SV' : '') + ', ' + ip;
    }
    const x = D.bat[id];
    if (!x || !x.line.PA) return 'no games yet';
    return avg(x.rate.AVG) + '/' + avg(x.rate.OBP) + '/' + avg(x.rate.SLG) + ', ' + x.line.HR + ' HR';
  }

  // ---- Status: hurt, resting, today's starter, a fill-in, the option clock ----
  function status(L, S, o, T, id, where) {
    const out = [];
    const inj = S.inj && S.inj[id] && S.inj[id].back > S.day ? S.inj[id] : null;
    if (inj) {
      const back = inj.season ? 'out for the season' : inj.back - 1 < S.days ? 'back ' + md(inj.back) : 'out past the season';
      out.push({ cls: 'hurt', text: (inj.list === 'DTD' ? 'day-to-day' : LIST_NAME[inj.list]) + ' · ' + back, title: B3.injury.text(inj) });
    }
    if (where !== 'res' && o.fill[id]) {
      const f = P(L, o.fill[id]);
      out.push({ cls: 'fill', text: 'in for ' + (f ? f.last : o.fill[id]), title: 'Up while ' + (f ? f.name : o.fill[id]) + ' is hurt; goes back down when ' + (f ? f.last : 'the injured player') + ' returns.' });
    }
    if (where === 'res' && o.down[id] !== undefined && !inj) {
      const back = o.down[id] + (P(L, id).pitches ? B3.staff.MOVES.clock.pit : B3.staff.MOVES.clock.hit);
      if (back > S.day) out.push({ cls: 'clock', text: 'down until ' + md(back), title: 'MLB\'s option clock: sent down ' + md(o.down[id]) + '; can come up sooner only for an injured player.' });
    }
    if (T && T.game && !inj && where === 'on') {
      if (T.me.pitcher === id) out.push({ cls: 'today', text: 'starts today' });
      if (T.me.info.sat.indexOf(id) >= 0) out.push({ cls: 'rest', text: 'resting today', title: 'A planned day off.' });
      const r = T.pen.find((x) => x.id === id);
      if (r && !r.ok && !r.hurt) out.push({ cls: 'rest', text: 'resting until ' + B3.calendar.label(r.back, 'short').split(',')[0], title: 'Recent outings: ' + r.recent.join(' + ') + ' pitches.' });
    }
    return out;
  }

  // A refusal in two or three words (the full reason is the row's title and the toast).
  function short(why) {
    if (/option clock/.test(why)) return 'option clock';
    if (/is hurt/.test(why)) return 'hurt';
    if (/13 pitchers/.test(why)) return '13 pitchers';
    if (/catchers/.test(why)) return 'two catchers';
    if (/26/.test(why)) return 'roster full';
    return 'not allowed';
  }

  // ---- The component ----
  function roster(L, S, tid, opts) {
    opts = opts || {};
    const box = el('div', 'mr' + (opts.readOnly ? ' mr-ro' : ''));
    draw(box, L, S, tid, opts);
    return box;
  }
  function draw(box, L, S, tid, opts) {
    const R = B3.library.team(L, S, tid).roster, o = S.org[tid];
    const D = B3.library.day(L, S);
    const T = tid === S.user ? B3.manage.today(L, S) : null;
    const edit = !opts.readOnly && tid === S.user;
    if (sel && !edit) sel = null;
    box.replaceChildren();
    if (!R) { box.append(el('p', 'muted', 'No roster.')); return; }
    const onHand = R.active;
    const pit = o.active.filter((id) => o.il.indexOf(id) < 0 && P(L, id).pitches).length;
    box.append(el('p', 'mr-count', onHand + ' on the active roster (' + pit + ' pitchers, ' + (onHand - pit) + ' hitters) · ' + R.il.length + ' injured · ' + R.reserves.length + ' in the reserves'));
    if (edit) box.append(el('p', 'note mr-how', sel ? '' : 'To make a move, tap Move on a player, then Move on another: one up from the reserves, one down. Moves follow MLB\'s rules (26 active, at most 13 pitchers, the option clock).'));
    const resOrder = (x) => { const k = ['C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF', 'DH', 'SP', 'RP'].indexOf(x.pos); return k < 0 ? 99 : k; };
    const groups = [
      ['lineup', 'Lineup', 'The regulars by position', R.lineup, (x) => x.slot, 'on'],
      ['bench', 'Bench', null, R.bench, (x) => x.pos, 'on'],
      ['rotation', 'Rotation', 'In order', R.rotation, (x, i) => 'SP' + (i + 1), 'on'],
      ['bullpen', 'Bullpen', null, R.bullpen, (x) => x.slot, 'on'],
      ['il', 'Injured list', 'Off the active roster until healthy; the staff brings each back', R.il, (x) => x.pos, 'il'],
      ['reserves', 'Reserves', 'Ready to come up', opts.reserves === false ? [] : R.reserves.slice().sort((a, b) => resOrder(a) - resOrder(b) || (b.overall - a.overall)), (x) => x.pos, 'res']
    ];
    const pickedName = sel ? (P(L, sel.id) || {}).name : '';
    for (const [k, name, sub, list, role, where] of groups) {
      if (!list.length && k !== 'il') continue;
      const c = el('section', 'card mr-group mr-' + k);
      c.id = 'mr-' + k;
      const t = h('h2', { class: 'card-title' }, name, el('span', 'mr-n', String(list.length)));
      if (sub) t.append(el('span', 'mr-sub', sub));
      c.append(t);
      if (!list.length) { c.append(el('p', 'muted', 'Nobody is hurt.')); box.append(c); continue; }
      const ul = el('ul', 'mr-list');
      ul.setAttribute('aria-label', name);
      list.forEach((x, i) => {
        const p = P(L, x.id), r = role(x, i);
        const li = el('li', 'mr-row' + (sel && sel.id === x.id ? ' picked' : ''));
        li.dataset.id = x.id;
        const rc = el('span', 'mr-pos', r);
        if (ROLE[r]) rc.title = ROLE[r];
        const who = el('div', 'mr-who');
        const nm = el('div', 'mr-name');
        nm.append(pLink(L, x.id, x.name));
        if (x.pos !== r && k !== 'rotation' && k !== 'bullpen') nm.append(el('span', 'mr-alt', x.pos));
        who.append(nm);
        const st = status(L, S, o, T, x.id, where);
        if (st.length) {
          const sl = el('div', 'mr-status');
          for (const s of st) { const tag = el('span', 'mr-tag ' + s.cls, s.text); if (s.title) tag.title = s.title; sl.append(tag); }
          who.append(sl);
        }
        who.append(el('div', 'mr-line', keyLine(D, p, x.id)), el('div', 'mr-meta', (x.bats || '–') + '/' + (x.throws || '–') + ' · age ' + (x.age === null ? '–' : x.age)));
        const ovr = el('span', 'mr-ovr');
        ovr.append(B3.libPages.ovr(x.overall, x.potential));
        li.append(rc, who, el('span', 'mr-bt', (x.bats || '–') + '/' + (x.throws || '–')), el('span', 'mr-age', x.age === null ? '–' : String(x.age)), ovr);
        if (edit && where !== 'il') li.append(moveBtn(L, S, tid, x.id, where === 'res', box, opts));
        else if (edit) li.append(el('span', 'mr-act-none'));
        ul.append(li);
      });
      c.append(h('div', { class: 'mr-head', 'aria-hidden': 'true' }, el('span', null, k === 'bullpen' ? 'Role' : 'Pos'), el('span', null, 'Player · this season'),
        el('span', 'mr-bt', 'B/T'), el('span', 'mr-age', 'Age'), el('span', 'mr-ovr', 'Ovr'), edit ? el('span', null, '') : null));
      c.append(ul);
      box.append(c);
    }
    if (edit && sel) box.append(actionBar(L, S, tid, box, opts, pickedName));
  }

  // The row's button: Move (nothing picked), Picked, or Swap with the picked player (or why not).
  function moveBtn(L, S, tid, id, up, box, opts) {
    const redraw = (focusId) => {
      draw(box, L, S, tid, opts);
      const b = box.querySelector('.mr-row[data-id="' + (focusId || id) + '"] .mr-move') || box.querySelector('.mr-bar .mr-cancel');
      if (b) b.focus({ preventScroll: true });
    };
    if (!sel) {
      const b = button('Move', 'move-' + id, () => { sel = { id: id, up: up }; redraw(); }, 'mr-move');
      b.setAttribute('aria-label', 'Move ' + P(L, id).name);
      return b;
    }
    if (sel.id === id) {
      const b = button('Picked', 'unpick-' + id, () => { sel = null; redraw(); }, 'mr-move on');
      b.setAttribute('aria-pressed', 'true');
      b.setAttribute('aria-label', P(L, id).name + ' picked: press to cancel');
      return b;
    }
    if (sel.up === up) { // the same side: pick this one instead
      const b = button('Move', 'move-' + id, () => { sel = { id: id, up: up }; redraw(); }, 'mr-move dim');
      b.setAttribute('aria-label', 'Pick ' + P(L, id).name + ' instead');
      return b;
    }
    const upId = up ? id : sel.id, downId = up ? sel.id : id;
    const why = B3.staff.canMove(L, S, tid, 'swap', upId, downId, S.day);
    const b = button(why ? 'Can\'t' : 'Swap', 'swap-' + id, () => {
      const res = B3.staff.swap(L, S, tid, upId, downId, S.day);
      if (res.ok) sel = null;
      B3.mt.changed(res);
    }, 'mr-move swap' + (why ? ' no' : ''));
    const lbl = 'Swap: ' + P(L, upId).name + ' up, ' + P(L, downId).name + ' down';
    b.setAttribute('aria-label', why ? lbl + '. Not allowed: ' + why : lbl);
    if (why) {
      b.title = why;
      const wrap = el('span', 'mr-swapwrap');
      wrap.append(b, el('span', 'mr-why', short(why)));
      return wrap;
    }
    return b;
  }

  // The bar while a player is picked: what the next tap does, his own move (call up or send down) or why not, and Cancel.
  function actionBar(L, S, tid, box, opts, name) {
    const bar = el('div', 'mr-bar');
    bar.setAttribute('role', 'region');
    bar.setAttribute('aria-label', 'The move');
    const kind = sel.up ? 'up' : 'down';
    const why = B3.staff.canMove(L, S, tid, kind, sel.id, null, S.day);
    const txt = el('p', 'mr-bar-t');
    txt.append(el('strong', null, name + ' picked. '), sel.up ? 'Tap Swap on a player on the active roster to send that player down in ' + P(L, sel.id).last + '\'s place.' : 'Tap Swap on a reserve to call that player up in ' + P(L, sel.id).last + '\'s place.');
    const acts = el('div', 'mr-bar-a');
    const one = button(sel.up ? 'Call up' : 'Send down', sel.up ? 'call-up' : 'send-down', () => {
      const res = sel.up ? B3.staff.callUp(L, S, tid, sel.id, S.day) : B3.staff.sendDown(L, S, tid, sel.id, S.day);
      if (res.ok) sel = null;
      B3.mt.changed(res);
    }, 'mr-one' + (why ? ' no' : ''));
    if (why) one.title = why;
    const cancel = button('Cancel', 'cancel-move', () => {
      const id = sel.id; sel = null; draw(box, L, S, tid, opts);
      const b = box.querySelector('.mr-row[data-id="' + id + '"] .mr-move');
      if (b) b.focus({ preventScroll: true });
    }, 'mr-cancel');
    acts.append(one, cancel);
    bar.append(txt, acts);
    if (why) bar.append(el('p', 'mr-bar-why', (sel.up ? 'Call up alone: ' : 'Send down alone: ') + why));
    return bar;
  }

  // Escape cancels a pick (anywhere on the Roster page).
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !sel) return;
    const box = document.querySelector('.mr:not(.mr-ro)');
    if (!box || document.querySelector('.popup-dialog, .popup-menu')) return;
    const F = B3.franchise.get(), id = sel.id;
    sel = null;
    draw(box, F.league, F.season, F.season.user, {});
    const b = box.querySelector('.mr-row[data-id="' + id + '"] .mr-move');
    if (b) b.focus({ preventScroll: true });
  });

  // ---- #/manage/roster ----
  function rosterPage(view, route, F) {
    const L = F.league, S = F.season;
    sel = null;
    const b = B3.mt.page(view, 'roster');
    b.classList.add('mr-page');
    b.append(B3.mt.yours('roster', 'Roster moves'));
    const res = route.parts[1] === 'reserves';
    b.append(B3.lib.views([['all', 'The roster', '#/manage/roster'], ['reserves', 'Reserves', '#/manage/roster/reserves']], res ? 'reserves' : 'all', 'Roster views'));
    b.append(roster(L, S, S.user, {}));
    b.append(h('p', { class: 'note mr-foot' }, 'Releases come with contracts (M7). ', link('Lineup ›', '#/manage/lineup', 'mt-act'), ' ', link('Pitching ›', '#/manage/pitching', 'mt-act'), ' ',
      link('Your moves in Transactions ›', '#/library/moves/team/' + S.user, 'mt-act')));
    if (res) {
      const go = () => { const r = document.getElementById('mr-reserves'); if (r) r.scrollIntoView({ block: 'start' }); };
      requestAnimationFrame(() => requestAnimationFrame(go));
    }
  }

  // ---- #/manage/injuries ----
  function injuriesPage(view, route, F) {
    const L = F.league, S = F.season, tid = S.user, o = S.org[tid];
    const b = B3.mt.page(view, 'injuries');
    b.classList.add('mr-page');
    // Who fills in for each injured player (o.fill: call-up id -> injured id).
    const fillOf = {};
    for (const up in o.fill) fillOf[o.fill[up]] = up;
    const now = B3.library.injured(L, S, tid);
    const c1 = B3.paper.card('mr-inj', 'Injured now');
    const rows = now.map((x) => ({ id: x.id, name: x.name, mine: false,
      v: { pos: x.pos, what: x.text.replace(/\s*\([^)]*\)\s*$/, ''), list: LIST_NAME[x.list] || x.list, since: md(x.since),
        back: x.backLabel.replace(/^back /, ''), fill: x.list === 'DTD' ? 'stays on the roster' : fillOf[x.id] ? P(L, fillOf[x.id]).name : 'nobody yet' } }));
    const cols = [{ k: 'name', label: 'Player', name: true }, { k: 'pos', label: 'Pos', text: true },
      { k: 'what', label: 'Injury', text: true }, { k: 'back', label: 'Back', text: true }, { k: 'fill', label: 'Filling in', text: true },
      { k: 'list', label: 'List', text: true, ref: 'rules/injuries' }, { k: 'since', label: 'Since', text: true }];
    c1.append(el('p', 'note', now.length ? now.length + (now.length === 1 ? ' player' : ' players') + ' hurt now. Day-to-day players stay on the roster and sit a few days; the staff calls up a fill-in for each player on an injured list and sends the fill-in back down when the injured player returns.' : 'Nobody is hurt.'));
    if (now.length) {
      const tb = B3.table.draw({ cols: cols, rows: rows, sort: null }, { limit: 0, label: 'Your injured list' });
      // The fill-in's name, linked to his page.
      const at = cols.findIndex((c) => c.k === 'fill');
      for (const tr of tb.querySelectorAll('tbody tr')) {
        const up = fillOf[tr.dataset.id];
        if (up && tr.children[at]) tr.children[at].replaceChildren(pLink(L, up));
      }
      c1.append(tb);
    }
    c1.append(h('p', { class: 'mr-links' }, link('Roster ›', '#/manage/roster', 'mt-act'), ' ', link('The league\'s injured list ›', '#/library/moves/injuries', 'mt-act')));
    b.append(c1);

    // This season's injuries for your team, newest first.
    const log = (S.injLog || []).filter((x) => x.team === tid).slice().reverse();
    const c2 = B3.paper.card('mr-inj-log', 'This season\'s injuries');
    const ils = log.filter((x) => x.list !== 'DTD').length;
    c2.append(el('p', 'note', log.length ? log.length + (log.length === 1 ? ' injury' : ' injuries') + ' this season: ' + ils + ' on an injured list, ' + (log.length - ils) + ' day-to-day.' : 'No injuries yet this season.'));
    if (log.length) {
      const lrows = log.map((x, i) => {
        const p = P(L, x.id);
        const out = x.back > S.day;
        return { id: x.id, name: p ? p.name : x.id, mine: false, key: i,
          v: { day: md(x.day), pos: p ? B3.library.posOf(p) : '', what: B3.injury.text(x).replace(/\s*\([^)]*\)\s*$/, ''), list: LIST_NAME[x.list] || x.list,
            days: x.season ? 'season' : String(x.days), back: x.season ? (out ? 'out for the season' : md(x.back)) : out ? 'out until ' + md(x.back) : md(x.back) } };
      });
      const lcols = [{ k: 'day', label: 'Date', text: true }, { k: 'name', label: 'Player', name: true }, { k: 'pos', label: 'Pos', text: true },
        { k: 'what', label: 'Injury', text: true }, { k: 'list', label: 'List', text: true, ref: 'rules/injuries' }, { k: 'days', label: 'Days', text: true },
        { k: 'back', label: 'Back', text: true }];
      c2.append(B3.table.draw({ cols: lcols, rows: lrows, sort: null }, { limit: 30, label: 'This season\'s injuries' }));
    }
    b.append(c2);
  }

  B3.mt.register('roster', rosterPage);
  B3.mt.register('injuries', injuriesPage);
  B3.mt.roster = roster;
})(typeof globalThis !== 'undefined' ? globalThis : this);
