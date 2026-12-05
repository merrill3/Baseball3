// The Front Office's Development page and the player page's Development block: a sample for M3's planning session (d2),
// the player development system (Session 53). It runs inside the real shell (the top bar, the tabs, Settings, each Home
// style's header band) on the Library sample's real season (../library/data.js: seed 1, the New York Bodegas on Sunday,
// July 4, 2027) and draws two addresses: #/office/development (the page) and #/library/players/<id> (only the player page's
// Development block; the rest of that page is the Library's, step 3.2). Every other address shows its entry in the page map.
// Nothing in the game's code changes. Every wording, number and layout here is Claude's default, for the owner to keep or
// change.
//
// Invented for the sample: the season's growth so far. The draft growth function (growth.js) runs three in-season monthly
// steps (May 1, June 1, July 1) on every player in the league from the season's ratings, as if those were Opening Day's,
// and the staff's focuses; the changes and notes on the page come from that run (M6 builds the real thing).
(function (root) {
  'use strict';
  const B3 = root.B3, G = B3.growthDraft;
  const { el, link, h } = B3.dom;

  const PAGES = [
    { k: '', name: 'Overview', line: 'Which way to go, what you need from outside, who is out there, and the dates that matter (Session 52\'s sample).' },
    { k: 'trades', name: 'Trades', line: 'The trade desk, offers to you, your trade block. Built in M7.' },
    { k: 'free-agency', name: 'Free agency', line: 'The market, day by day through the winter. Built in M7.' },
    { k: 'draft', name: 'Draft', line: 'The class, your picks and the draft room at the All-Star break. Built in M7.' },
    { k: 'development', name: 'Development', line: '' }
  ];
  const POS_ONE = { C: 'a catcher', '1B': 'a first baseman', '2B': 'a second baseman', '3B': 'a third baseman', SS: 'a shortstop',
    LF: 'a left fielder', CF: 'a center fielder', RF: 'a right fielder', DH: 'a hitter', SP: 'a starter', RP: 'a reliever' };
  const PHASE = { rising: 'Rising', peak: 'At his peak', fading: 'Fading' };
  const STEPS = [{ day: '2027-05-01', label: 'May 1' }, { day: '2027-06-01', label: 'Jun 1' }, { day: '2027-07-01', label: 'Jul 1' }];

  // ---- The season so far (invented: three monthly steps of the draft growth function) ----
  let BY = null, TEAM_OF = null, OD = null, SEASON = null, PLAY = null, MINE = null;
  const pl = (id) => BY[id];
  const plink = (id, cls) => link(pl(id).name, '#/library/players/' + id, cls || 'dv-p');
  const posOf = (p) => (p.pos === 'P' ? (p.role === 'SP' ? 'SP' : 'RP') : p.pos);
  function copyRatings(p) { return { r: Object.assign({}, p.ratings), a: p.pos === 'P' ? JSON.parse(JSON.stringify(p.arsenal)) : null, pitches: p.pitches ? p.pitches.slice() : null }; }
  function withRatings(p, snap) { return Object.assign({}, p, { ratings: snap.r, arsenal: snap.a, pitches: snap.pitches }); }

  // The staff's focus (Claude's default): Balanced, unless one focus adds clearly more to his overall over the next two
  // years (1+ point), as long as he is still rising; fading players keep Balanced.
  function staffFocus(p) {
    if (G.riseAhead(p) * p.dev.grow < 2) return 'balanced';
    const two = (focus) => {
      const d = G.expected(p, 2, { focus: focus, reps: 1 }), q = withRatings(p, copyRatings(p));
      for (const k in d) {
        if (k[0] === '@') q.arsenal[k.slice(1)].grade = Math.max(20, Math.min(99, Math.round(q.arsenal[k.slice(1)].grade + d[k])));
        else q.ratings[k] = Math.max(20, Math.min(99, Math.round(q.ratings[k] + d[k])));
      }
      return B3.overall.of(q);
    };
    const set = G.FOCUS[p.pos === 'P' ? 'pitcher' : 'hitter'];
    let best = 'balanced', v = two('balanced') + 1;
    for (const f in set) { if (f === 'balanced') continue; const x = two(f); if (x > v) { v = x; best = f; } }
    return best;
  }

  function prepare(L, S) {
    if (BY) return;
    BY = {}; TEAM_OF = {}; OD = {}; SEASON = {}; PLAY = {}; MINE = {};
    for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p;
    const rng = B3.rng.create('develop-sample:1');
    for (const t of L.teams) {
      const o = S.org[t.id];
      const regs = Object.values(o.reg), lead = o.rot.slice(0, 5).concat(o.pen.slice(0, 3));
      for (const id of new Set(o.active.concat(o.reserves, o.il))) {
        TEAM_OF[id] = t.id;
        PLAY[id] = o.reserves.indexOf(id) >= 0 ? 0 : regs.indexOf(id) >= 0 || lead.indexOf(id) >= 0 ? 1 : 0.5;
      }
    }
    for (const id in TEAM_OF) {
      const p = pl(id);
      G.setup(p, rng);
      p.dev.focus = staffFocus(p);
      OD[id] = copyRatings(p);
      SEASON[id] = { od: B3.overall.of(p), notes: [] };
    }
    // Three monthly steps (the in-season half of the year spread over six months: 1/12 of a year each), with the in-season
    // lasting changes at their rates (M6 triggers them from hot and cold form).
    for (const st of STEPS) {
      for (const id in TEAM_OF) {
        const r = G.step(pl(id), rng, { share: 1 / 12, reps: PLAY[id] });
        if (r.note) SEASON[id].notes.push({ when: st.label, kind: r.note.kind, text: r.note.text });
      }
    }
    // Small lasting steps (DESIGN.md section 8: a few players a season take a small step forward or back) for the sample's
    // own team, so the notes show each kind: the player who grew most and the one who fell most since Opening Day.
    const mine = Array.from(new Set(S.org[S.user].active.concat(S.org[S.user].reserves, S.org[S.user].il)));
    const delta = (id) => B3.overall.of(pl(id)) - SEASON[id].od;
    const by = mine.slice().sort((a, b) => delta(b) - delta(a));
    const say = (id, sign) => {
      const before = OD[id], p = pl(id), parts = [];
      for (const k of G.keys(p)) {
        const was = k[0] === '@' ? (before.a[k.slice(1)] || {}).grade : before.r[k], now = k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k];
        if (was !== undefined && (now - was) * sign >= 2) parts.push((now > was ? '+' : '') + (now - was) + ' ' + G.label(k));
      }
      return parts.slice(0, 3).join(', ');
    };
    if (!SEASON[by[0]].notes.length && say(by[0], 1)) SEASON[by[0]].notes.push({ when: 'Jun 1', kind: 'step', text: 'Step forward: ' + say(by[0], 1) });
    const low = by[by.length - 1];
    if (!SEASON[low].notes.length && say(low, -1)) SEASON[low].notes.push({ when: 'Jul 1', kind: 'back', text: 'Step back: ' + say(low, -1) });
  }

  // ---- The one look (DESIGN.md section 9: potential is drawn by one shared function, the same everywhere) ----
  // size 'cell' (a table cell or a line of text), 'bar' (a list row), 'full' (the player page). Rising: the solid bar to his
  // overall now, a tick at his potential with the scouts' range as a soft band around it; at his peak: the bar alone; fading:
  // the bar with next year's expected loss marked in red at its end.
  const LO = 20, HI = 90;
  const pctOf = (v) => (100 * (Math.max(LO, Math.min(HI, v)) - LO) / (HI - LO)).toFixed(1) + '%';
  function look(o, size) {
    if (size === 'cell') {
      const s = el('span', 'pl-cell ' + o.phase);
      s.append(el('b', null, String(o.now)));
      if (o.phase === 'rising') s.append(el('span', 'pl-arrow', ' ▸ '), el('span', 'pl-pot', String(o.potential)));
      else if (o.phase === 'fading') s.append(el('span', 'pl-arrow', ' ▾ '), el('span', 'pl-pot', String(o.now + o.next)));
      else s.append(el('span', 'pl-arrow', ' · peak'));
      s.title = lookText(o);
      return s;
    }
    const w = el('div', 'pl-look pl-' + size + ' ' + o.phase);
    w.setAttribute('role', 'img');
    w.setAttribute('aria-label', lookText(o));
    const track = el('div', 'pl-track');
    if (size === 'full') for (const [v, name] of [[38, 'replacement'], [50, 'average regular'], [70, 'all-star'], [80, 'MVP type']]) {
      const t = el('span', 'pl-mark'); t.style.left = pctOf(v); t.dataset.name = name; track.append(t);
    }
    const fill = el('span', 'pl-fill'); fill.style.width = pctOf(o.now); track.append(fill);
    if (o.phase === 'rising') {
      const band = el('span', 'pl-band'); band.style.left = pctOf(o.low); band.style.width = 'calc(' + pctOf(o.high) + ' - ' + pctOf(o.low) + ')';
      const tick = el('span', 'pl-tick'); tick.style.left = pctOf(o.potential);
      track.append(band, tick);
    } else if (o.phase === 'fading') {
      const loss = el('span', 'pl-loss'); loss.style.left = pctOf(o.now + o.next); loss.style.width = 'calc(' + pctOf(o.now) + ' - ' + pctOf(o.now + o.next) + ')';
      track.append(loss);
    }
    const nums = el('div', 'pl-nums');
    nums.append(h('span', { class: 'pl-now' }, el('b', null, String(o.now)), el('small', null, ' now')));
    if (o.phase === 'rising') nums.append(h('span', { class: 'pl-to' }, el('small', null, 'potential '), el('b', null, String(o.potential)),
      size === 'full' && o.high > o.low ? el('small', null, ' (scouts: ' + o.low + '–' + o.high + ')') : null));
    else nums.append(el('span', 'pl-to ' + o.phase, o.phase === 'fading' ? 'next year about ' + (o.now + o.next) : 'at his peak'));
    w.append(size === 'full' ? nums : track, size === 'full' ? track : nums);
    return w;
  }
  function lookText(o) {
    return o.phase === 'rising' ? 'Overall ' + o.now + ', potential ' + o.potential + (o.high > o.low ? ' (the scouts say ' + o.low + ' to ' + o.high + ')' : '')
      : o.phase === 'fading' ? 'Overall ' + o.now + ', fading: about ' + (o.now + o.next) + ' next year' : 'Overall ' + o.now + ', at his peak';
  }

  // ---- Small parts ----
  function delta(n) {
    const s = el('span', 'dv-d ' + (n > 0 ? 'up' : n < 0 ? 'down' : 'flat'), n > 0 ? '▲' + n : n < 0 ? '▼' + -n : '–');
    s.title = (n > 0 ? '+' + n : n) + ' since Opening Day';
    return s;
  }
  function playing(id, S) {
    const o = S.org[S.user], p = pl(id);
    if (o.il.indexOf(id) >= 0) return 'Injured';
    if (o.reserves.indexOf(id) >= 0) return 'Reserves';
    if (p.pos === 'P') return o.rot.slice(0, 5).indexOf(id) >= 0 ? 'Rotation' : 'Bullpen';
    return Object.values(o.reg).indexOf(id) >= 0 ? 'Plays every day' : 'Bench';
  }
  function focusName(p) { return G.FOCUS[p.pos === 'P' ? 'pitcher' : 'hitter'][p.dev.focus].name; }
  function focusButton(p, onChange) {
    const b = h('button', { type: 'button', class: 'dv-focus' + (MINE[p.id] ? ' mine' : ''), 'aria-label': 'Focus for ' + p.name + ': ' + focusName(p) });
    const fill = () => { b.replaceChildren(el('span', 'dv-focus-k', MINE[p.id] ? 'Your focus' : 'Staff\'s focus'), el('span', 'dv-focus-v', focusName(p) + ' ▾')); };
    fill();
    b.addEventListener('click', () => focusPopup(p, () => { fill(); if (onChange) onChange(); }));
    return b;
  }
  // The focus is a short choice, so a popup (DESIGN.md section 9's rule); a hand change makes it yours, as Auto-manage does.
  const FOCUS_LINE = {
    balanced: 'Every rating at its usual pace.', contact: 'Contact and Timing.', power: 'Raw Power and Launch.', eye: 'Recognition and Discipline.',
    glove: 'Range, Hands, Arm (and Framing for a catcher).', legs: 'Speed and Baserunning.', stuff: 'Velocity and every pitch grade.',
    command: 'Command.', deception: 'Deception.', stamina: 'Stamina (starters).', pitch: 'His best pitch\'s grade.'
  };
  function focusPopup(p, done) {
    B3.popup.open({
      title: 'Development focus: ' + p.name,
      build: (body, pop) => {
        body.append(el('p', 'note dv-pop-note', 'A focus shapes his growth, it doesn\'t add to it: its ratings grow half again as fast, the others a little slower (fading, its ratings fade slower). The staff\'s pick: ' +
          G.FOCUS[p.pos === 'P' ? 'pitcher' : 'hitter'][staffFocus(p)].name + '.'));
        const ul = el('div', 'dv-pick');
        const set = G.FOCUS[p.pos === 'P' ? 'pitcher' : 'hitter'];
        for (const f in set) {
          const b = h('button', { type: 'button', class: 'menu-pick dv-pick-b', 'aria-pressed': String(p.dev.focus === f) }, el('b', null, set[f].name), el('span', 'muted', FOCUS_LINE[f]));
          b.addEventListener('click', () => { p.dev.focus = f; MINE[p.id] = true; pop.close(f); done(); });
          ul.append(b);
        }
        body.append(ul);
        const back = h('button', { type: 'button', class: 'btn dv-staff' }, 'Let the staff set it');
        back.addEventListener('click', () => { p.dev.focus = staffFocus(p); delete MINE[p.id]; pop.close('staff'); done(); });
        if (MINE[p.id]) body.append(back);
      }
    });
  }

  // ---- The Development page ----
  function bar(cur) {
    const wrap = el('div', 'it-top');
    const nav = el('nav', 'lib-bar it-bar');
    nav.setAttribute('aria-label', 'Front Office');
    for (const p of PAGES) {
      const a = link(p.name, '#/office' + (p.k ? '/' + p.k : ''), 'lib-bar-a');
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const cal = link('', '#/offseason', 'it-cal');
    cal.append(el('span', 'it-cal-k', 'Calendar'), el('span', 'it-cal-v', 'Deadline in 27 days'));
    wrap.append(nav, cal);
    return wrap;
  }

  function mine(S) { const o = S.org[S.user]; return Array.from(new Set(o.active.concat(o.il, o.reserves))); }

  // The organization's shape: every player of the 40 by age and overall; a rising player's line runs up to his potential.
  function shapeCard(L, S, OUT) {
    const c = el('section', 'card dv-shape');
    c.append(el('h2', 'card-title', 'Your 40 by age'));
    const ids = mine(S), n = { rising: 0, peak: 0, fading: 0 };
    for (const id of ids) n[OUT[id].phase]++;
    const gain = ids.reduce((s, id) => s + OUT[id].now - SEASON[id].od, 0);
    const ranks = L.teams.map((t) => { const o = S.org[t.id]; return { id: t.id, g: o.active.concat(o.il, o.reserves).reduce((s, id) => s + B3.overall.of(pl(id)) - SEASON[id].od, 0) }; })
      .sort((a, b) => b.g - a.g);
    const rank = 1 + ranks.findIndex((x) => x.id === S.user);
    const sum = el('div', 'dv-sum');
    for (const [k, name] of [['rising', 'Rising'], ['peak', 'At their peak'], ['fading', 'Fading']]) sum.append(h('div', { class: 'dv-sum-x ' + k }, el('b', null, String(n[k])), el('span', null, name)));
    sum.append(h('div', { class: 'dv-sum-x gain' }, el('b', null, (gain > 0 ? '+' : '') + gain), el('span', null, 'overall points since Opening Day · ' + B3.home.ord(rank) + ' of 30')));
    c.append(sum);
    // The chart (SVG): ages 20-40 across, overall 20-90 up.
    const W = 640, H = 230, x = (a) => 34 + (a - 20) * (W - 44) / 20, y = (v) => 12 + (90 - Math.max(20, Math.min(90, v))) * (H - 36) / 70;
    const NS = 'http://www.w3.org/2000/svg', mk = (tag, at) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); return e; };
    const svg = mk('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'dv-chart', role: 'img', 'aria-label': 'Your 40 players by age and overall; rising players reach up to their potential' });
    for (const [v, name] of [[38, 'replacement'], [50, 'average regular'], [70, 'all-star']]) {
      svg.append(mk('line', { x1: x(20), x2: x(40), y1: y(v), y2: y(v), class: 'dv-grid' }));
      const t = mk('text', { x: x(40), y: y(v) - 4, class: 'dv-gl', 'text-anchor': 'end' }); t.textContent = v + ' ' + name; svg.append(t);
    }
    for (let a = 20; a <= 40; a += 5) { const t = mk('text', { x: x(a), y: H - 6, class: 'dv-gl', 'text-anchor': 'middle' }); t.textContent = a; svg.append(t); }
    const peakBand = mk('rect', { x: x(26.5), y: 8, width: x(31.5) - x(26.5), height: H - 30, class: 'dv-peakband' });
    svg.insertBefore(peakBand, svg.firstChild);
    const pt = mk('text', { x: (x(26.5) + x(31.5)) / 2, y: 22, class: 'dv-gl', 'text-anchor': 'middle' }); pt.textContent = 'most peak'; svg.append(pt);
    for (const id of ids) {
      const p = pl(id), o = OUT[id], jx = x(p.age + ((parseInt(id.slice(1), 10) % 7) - 3) * 0.08);
      if (o.phase === 'rising') svg.append(mk('line', { x1: jx, x2: jx, y1: y(o.now), y2: y(o.potential), class: 'dv-reach' }));
      const dot = mk('circle', { cx: jx, cy: y(o.now), r: 5, class: 'dv-dot ' + o.phase });
      const t = mk('title', {}); t.textContent = p.name + ', ' + p.age + ': ' + lookText(o); dot.append(t);
      svg.append(dot);
      if (o.phase === 'rising') svg.append(mk('circle', { cx: jx, cy: y(o.potential), r: 2.5, class: 'dv-potdot' }));
    }
    c.append(svg);
    c.append(el('p', 'note', 'Each dot is a player (the line up from it: his potential). Most players peak from about 27 to 31; bodies first, judgment last.'));
    return c;
  }

  function risingCard(L, S, OUT) {
    const c = el('section', 'card dv-rising');
    c.append(el('h2', 'card-title', 'Rising'));
    c.append(el('p', 'note', 'Room to grow, by potential. Young players grow a little faster when they play every day.'));
    const ids = mine(S).filter((id) => OUT[id].phase === 'rising').sort((a, b) => OUT[b].potential - OUT[a].potential);
    const ul = el('ul', 'list dv-rows');
    ids.forEach((id, i) => { const r = row(id, S, OUT); if (i >= 8) r.hidden = true; ul.append(r); });
    c.append(ul);
    if (ids.length > 8) c.append(more(ul, ids.length));
    return c;
  }
  function row(id, S, OUT) {
    const p = pl(id), o = OUT[id];
    const li = el('li', 'dv-row');
    li.append(h('div', { class: 'dv-who' }, plink(id), el('span', 'dv-line', posOf(p) + ' · ' + p.age + ' · ' + playing(id, S))),
      look(o, 'bar'), delta(o.now - SEASON[id].od), focusButton(p));
    return li;
  }

  // The list's first rows, then 'All N' to show the rest (in place; Back is unchanged).
  function more(ul, n) {
    const b = h('button', { type: 'button', class: 'btn dv-more' }, 'All ' + n + ' ▾');
    b.addEventListener('click', () => { [...ul.children].forEach((li) => { li.hidden = false; }); b.remove(); });
    return b;
  }
  function fadingCard(L, S, OUT) {
    const c = el('section', 'card dv-fading');
    c.append(el('h2', 'card-title', 'Fading'));
    const ids = mine(S).filter((id) => OUT[id].phase === 'fading').sort((a, b) => OUT[a].next - OUT[b].next || OUT[b].now - OUT[a].now);
    c.append(el('p', 'note', 'Past their peak; each loses a little every year, some faster than others. Plan who takes over.'));
    const ul = el('ul', 'list dv-rows');
    for (const id of ids) {
      const p = pl(id), o = OUT[id];
      ul.append(h('li', { class: 'dv-row fade' }, h('div', { class: 'dv-who' }, plink(id), el('span', 'dv-line', posOf(p) + ' · ' + p.age + ' · ' + playing(id, S))),
        look(o, 'bar'), delta(o.now - SEASON[id].od), link('Find ' + POS_ONE[posOf(p)] + ' ›', '#/office/trades/find/' + posOf(p).toLowerCase(), 'dv-act')));
    }
    if (ids.length > 6) { [...ul.children].forEach((li, i) => { if (i >= 6) li.hidden = true; }); c.append(ul, more(ul, ids.length)); } else c.append(ul);
    const peak = mine(S).filter((id) => OUT[id].phase === 'peak').sort((a, b) => OUT[b].now - OUT[a].now);
    const pk = el('p', 'dv-peak');
    pk.append(el('b', null, 'At their peak (' + peak.length + '): '));
    peak.forEach((id, i) => pk.append(i ? ', ' : '', plink(id), ' ' + OUT[id].now));
    c.append(pk);
    return c;
  }

  function changesCard(L, S, OUT) {
    const c = el('section', 'card dv-changes');
    c.append(el('h2', 'card-title', 'This season\'s changes'));
    const ids = mine(S);
    const notes = [];
    for (const id of ids) for (const n of SEASON[id].notes) notes.push(Object.assign({ id: id }, n));
    const order = { 'May 1': 1, 'Jun 1': 2, 'Jul 1': 3 };
    notes.sort((a, b) => order[b.when] - order[a.when]);
    const ul = el('ul', 'list dv-notes');
    for (const n of notes) ul.append(h('li', { class: n.kind }, el('span', 'dv-when', n.when), h('span', null, plink(n.id), ': ' + n.text.replace(/^[^:]+: /, '')), el('span', 'dv-kind', n.text.replace(/:.*$/, ''))));
    if (!notes.length) ul.append(el('li', 'muted', 'No lasting changes yet this season.'));
    c.append(ul);
    const moved = ids.map((id) => ({ id: id, d: OUT[id].now - SEASON[id].od })).filter((x) => x.d);
    const up = moved.filter((x) => x.d > 0).sort((a, b) => b.d - a.d).slice(0, 3), down = moved.filter((x) => x.d < 0).sort((a, b) => a.d - b.d).slice(0, 3);
    const line = (list, name) => { const p = el('p', 'dv-moved'); p.append(el('b', null, name + ': ')); list.forEach((x, i) => p.append(i ? ', ' : '', plink(x.id), ' ', delta(x.d))); if (!list.length) p.append('nobody'); return p; };
    c.append(line(up, 'Most grown since Opening Day'), line(down, 'Most slipped'));
    c.append(el('p', 'note', 'Ratings move a little on the first of each month in the season and the rest in the offseason; breakouts, busts and steps leave a note on the player\'s page.'));
    return c;
  }

  function prospectsCard() {
    const c = el('section', 'card dv-prospects');
    c.append(el('h2', 'card-title', 'Prospects'));
    c.append(el('p', null, 'Your draftees and youngest players outside the 40 will be here after the draft at the All-Star break: how each is growing and when he could come up.'));
    c.append(el('p', 'note', 'Planned in its own session (prospect development, (d3)).'), link('The draft ›', '#/office/draft', 'more'));
    return c;
  }

  function howCard() {
    const c = el('section', 'card dv-how');
    c.append(el('h2', 'card-title', 'How players grow'));
    const ul = el('ul', 'dv-how-l');
    for (const [b, t] of [
      ['Age sets the curve.', 'Bodies (Speed, Velocity, Range, Arm) peak first, about 25; skills about 27–29; the eye and Command last, about 30, and they fade slowest.'],
      ['Potential is how far he can go.', 'The scouts read it as a range that narrows as he ages.'],
      ['Playing helps the young.', 'Under 27, a player who plays every day grows about 15% faster.'],
      ['A focus shapes him.', 'Pick what he works on; it moves his growth, not its total.'],
      ['Luck.', 'Most years go about as expected; a few players break out, a few young ones bust, and a pitcher sometimes learns a new pitch in the winter.']
    ]) ul.append(h('li', null, el('b', null, b), ' ' + t));
    c.append(ul, link('How to play: Development ›', '#/how-to-play', 'more'));
    return c;
  }

  let OUT = null;
  function outlooks(S) {
    if (OUT) return OUT;
    OUT = {};
    for (const id of mine(S)) OUT[id] = G.outlook(pl(id));
    return OUT;
  }

  function devPage(view, Fr) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const C = B3.home.content(L, S), O = outlooks(S);
    const body = B3.dvSample.paperPage(view, 'Development', 'The ' + C.team.full + ': who is rising, who is fading, and what each is working on.', true);
    body.classList.add('it', 'dv');
    body.append(bar('development'));
    const grid = el('div', 'it-grid');
    const main = el('div', 'it-main'), side = el('div', 'it-side');
    main.append(shapeCard(L, S, O), risingCard(L, S, O), fadingCard(L, S, O));
    side.append(changesCard(L, S, O), prospectsCard(), howCard());
    grid.append(main, side);
    body.append(grid);
  }

  // ---- The player page's Development block (the Library's page, step 3.2, gets it) ----
  function playerPage(view, Fr, id) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const p = pl(id);
    if (!p) { B3.dvSample.paperPage(view, 'No such player', id); return; }
    const o = G.outlook(p), t = L.byId(TEAM_OF[id]);
    const body = B3.dvSample.paperPage(view, p.name, posOf(p) + ' · ' + t.city + ' ' + t.name + ' · age ' + p.age + ' · bats ' + p.bats + ', throws ' + p.throws, 'Library ›');
    body.classList.add('dv');
    const c = el('section', 'card dv-block');
    c.append(el('h2', 'card-title', 'Development'));
    c.append(h('p', { class: 'dv-phase ' + o.phase }, el('b', null, PHASE[o.phase]), el('span', 'muted', ' · ' + (o.phase === 'rising' ? 'still growing' : o.phase === 'fading' ? 'losing about ' + -o.next + ' a year' : 'holding steady'))));
    c.append(look(o, 'full'));
    const row1 = el('div', 'dv-block-row');
    row1.append(h('div', null, el('span', 'dv-k', 'This season'), delta(o.now - SEASON[id].od), el('span', 'muted', ' since Opening Day (' + SEASON[id].od + ')')));
    if (TEAM_OF[id] === S.user) row1.append(focusButton(p, () => playerPage(view.isConnected ? view : view, Fr, id)));
    else row1.append(h('div', null, el('span', 'dv-k', 'Focus'), el('span', null, focusName(p) + ' (his team\'s)')));
    c.append(row1);
    // Each rating: now, since Opening Day, and where its group is in its curve.
    const tab = h('table', { class: 'table dv-rt' });
    tab.append(h('thead', null, h('tr', null, el('th', null, 'Rating'), el('th', 'num', 'Now'), el('th', 'num', 'Season'), el('th', null, 'Stage'))));
    const tb = el('tbody');
    const stage = (k) => {
      const g = k[0] === '@' ? 'skill' : G.GROUP[k], v = G.CURVES[g][Math.max(0, Math.min(27, p.age - 18))];
      return v > 0.3 ? 'rising' : v < -0.3 ? 'fading' : 'steady';
    };
    const foc = G.FOCUS[p.pos === 'P' ? 'pitcher' : 'hitter'][p.dev.focus].r;
    for (const k of G.keys(p)) {
      const now = k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k];
      const was = k[0] === '@' ? (OD[id].a[k.slice(1)] || {}).grade : OD[id].r[k];
      const inFocus = foc.indexOf(k) >= 0 || (k[0] === '@' && foc.indexOf('*grades') >= 0);
      tb.append(h('tr', inFocus ? { class: 'focus' } : null, h('th', null, G.label(k), inFocus ? el('span', 'dv-fmark', ' focus') : null), el('td', 'num', String(now)),
        h('td', { class: 'num' }, was === undefined ? el('span', 'dv-d up', 'new') : delta(now - was)), el('td', 'dv-stage ' + stage(k), stage(k))));
    }
    tab.append(tb);
    c.append(h('div', { class: 'dv-rt-box' }, tab));
    const notes = SEASON[id].notes.concat((p.dev.log || []).filter((n) => !SEASON[id].notes.some((x) => x.text === n.text)).map((n) => ({ when: 'age ' + n.age, text: n.text })));
    if (notes.length) {
      const ul = el('ul', 'list dv-notes');
      for (const n of notes) ul.append(h('li', null, el('span', 'dv-when', n.when), el('span', null, n.text)));
      c.append(el('h3', 'it-sub', 'Notes'), ul);
    }
    c.append(el('p', 'note', 'The player page\'s other blocks (ratings in full, the season, WAR, injuries, moves) are the Library\'s (step 3.2); this sample draws only Development.'));
    body.append(c);
    body.append(h('p', { class: 'note' }, link('‹ Development', '#/office/development')));
  }

  function mapPage(view, route) {
    const k = route.parts[0];
    const p = PAGES.find((x) => x.k === k) || { name: k, line: '' };
    const body = B3.dvSample.paperPage(view, p.name, p.line, true);
    body.classList.add('it');
    body.append(bar(k));
    const c = el('section', 'card');
    c.append(el('h2', 'card-title', 'A sample'), el('p', null, 'This sample draws the Development page and a player\'s Development block. Address: ' + route.path),
      link('Development ›', '#/office/development', 'more'));
    body.append(c);
  }

  B3.dvSample = { devPage: devPage, playerPage: playerPage, mapPage: mapPage, look: look, prepare: prepare };
})(typeof globalThis !== 'undefined' ? globalThis : this);
