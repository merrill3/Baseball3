// Roster player development, a sample for M3's planning session (d4) (Session 55). It runs inside the real shell on the
// Library sample's real season (../library/data.js: seed 1, the New York Bodegas on Sunday, July 4, 2027), with the (d2)
// Development sample (../develop/develop.js) and the (d3) Prospects sample (../prospects/prospects.js), and draws:
//   #/office/development        the Development page (Your 40) with this session's parts: the Fading rows (how each is
//                               aging, his retirement word, Ask), the staff's asks, the retirement watch, how players age
//   #/library/players/<id>      a big-leaguer's Development block with this session's parts: his next three years, how each
//                               part of him is aging, retirement, lasting marks, and what you can ask (a prospect keeps (d3)'s)
// ?phase=winter shows the Development page on a made-up November day: this winter's retirements and the staff's asks for
// next season. Nothing in the game's code changes. Every wording, number and layout is Claude's default.
//
// Invented for the sample: the season's veteran changes (three monthly chances for every player 28 and up, plus, so each kind
// shows on the Bodegas, a cliff for their oldest regular and a 2026 Tommy John surgery for one pitcher), the final seasons
// announced in spring, and the winter's retirements (each player's decision rolled once on the sample's ratings).
(function (root) {
  'use strict';
  const B3 = root.B3, G = B3.growthDraft, PR = B3.prospectsDraft, RD = B3.rosterDraft, DV = B3.dvSample, PS = B3.prSample;
  const { el, link, h } = B3.dom;
  const WINTER = /[?&]phase=winter/.test(location.search);
  const POS_NAME = { C: 'catcher', '1B': 'first base', '2B': 'second base', '3B': 'third base', SS: 'shortstop', LF: 'left field', CF: 'center field', RF: 'right field', DH: 'designated hitter' };
  const POS_ONE = { C: 'a catcher', '1B': 'a first baseman', '2B': 'a second baseman', '3B': 'a third baseman', SS: 'a shortstop', LF: 'a left fielder',
    CF: 'a center fielder', RF: 'a right fielder', DH: 'a hitter', SP: 'a starter', RP: 'a reliever' };

  let BY = null, TEAM = null, NOTES = null, RETIRED = null, ASKED = {};
  const ANS_RNG = B3.rng.create('roster-answers:1');
  const posOf = (p) => (p.pos === 'P' ? (p.role === 'SP' ? 'SP' : 'RP') : p.pos);
  const plink = (id, cls) => link(BY[id].name, '#/library/players/' + id, cls || 'dv-p');
  const ovr = (p) => B3.overall.of(p);
  function mine(S) { const o = S.org[S.user]; return Array.from(new Set(o.active.concat(o.il, o.reserves))); }
  function job(S, id) { return true; }
  function rc(S, id) { const p = BY[id]; return { ovr: ovr(p), job: job(S, id), hurt: !!(S.inj[id] && S.inj[id].season) }; }

  // ---- The sample's season so far for the veterans ----
  function prepare(L, S) {
    if (BY) return;
    PS.prepare(L, S); // (d2)'s development numbers and monthly steps, (d3)'s farms
    BY = {}; TEAM = {}; NOTES = {};
    for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p;
    for (const t of L.teams) { const o = S.org[t.id]; for (const id of new Set(o.active.concat(o.reserves, o.il))) TEAM[id] = t.id; }
    const rng = B3.rng.create('roster-sample:1');
    // Three monthly chances at a veteran's lasting change (May, June, July: a twelfth of a year each).
    for (const when of ['May 1', 'Jun 1', 'Jul 1']) for (const id in TEAM) {
      const p = BY[id];
      if (p.age < 28 || !p.dev) continue;
      const n = RD.vetEvent(p, rng, 1 / 12);
      if (n) (NOTES[id] = NOTES[id] || []).push({ when: when, kind: n.kind, text: n.text });
    }
    // So each kind shows on the Bodegas: their oldest regular hitter (32+) lost a step on June 1, and a pitcher 27+ came back
    // this spring from a 2026 Tommy John surgery.
    const o = S.org[S.user], regs = Object.values(o.reg).map((id) => BY[id]).filter((p) => p.age >= 32).sort((a, b) => b.age - a.age);
    if (regs[0] && !(NOTES[regs[0].id] || []).some((n) => n.kind === 'cliff')) {
      const p = regs[0], parts = [];
      for (const [k, d] of [['speed', 5], ['range', 4]]) if (p.ratings[k] !== undefined) { p.ratings[k] = Math.max(20, p.ratings[k] - d); parts.push('-' + d + ' ' + G.label(k)); }
      p.dev.age = Math.round(p.dev.age * RD.VET.cliff.ageAfter * 100) / 100;
      (NOTES[p.id] = NOTES[p.id] || []).push({ when: 'Jun 1', kind: 'cliff', text: 'Lost a step: ' + parts.join(', ') });
    }
    const tj = o.rot.concat(o.pen).map((id) => BY[id]).filter((p) => p.age >= 27 && !NOTES[p.id]).sort((a, b) => b.age - a.age)[0];
    if (tj) {
      tj.ratings.velocity = Math.max(20, tj.ratings.velocity - 2); tj.ratings.command = Math.max(20, tj.ratings.command - 1);
      tj.dev.log.push({ age: tj.age - 1, kind: 'injury', text: 'After the Tommy John surgery (2026): -2 Velocity, -1 Command' });
      tj.tjBack = true;
    }
    // Final seasons announced in spring: every player 35+ in the league rolled once (RD.decide's 'final'); the Bodegas' oldest
    // 35+ for certain, so the sample shows one.
    for (const id in TEAM) { const p = BY[id]; if (p.age >= 35 && RD.decide(p, rng, rc(S, id)) === 'final') p.finalSeason = true; }
    const old = mine(S).map((id) => BY[id]).filter((p) => p.age >= 35).sort((a, b) => b.age - a.age)[0];
    if (old) old.finalSeason = true;
    // The winter (a made-up November day): each player's decision at the season's end.
    if (WINTER) {
      RETIRED = { retire: [], final: [] };
      for (const id in TEAM) {
        const p = BY[id], d = RD.decide(p, rng, rc(S, id));
        if (d === 'retire') RETIRED.retire.push(id); else if (d === 'final') RETIRED.final.push(id);
      }
    }
  }

  // ---- Small parts ----
  function retireChip(S, id) {
    const w = RD.retireWord(BY[id], rc(S, id));
    if (!w || w.k === 'later') return null;
    const c = el('span', 'rs-ret ' + w.k, w.k === 'final' ? 'Final season' : 'Could retire');
    c.title = w.text;
    return c;
  }
  // The group fading fastest, in words ("Legs and arm going first, about -1.9 a year").
  function fastest(p) {
    const g = RD.groups(p).sort((a, b) => a.perYear - b.perYear)[0];
    return g && g.perYear < 0 ? g.name + ' going first (' + g.perYear.toFixed(1) + ' a year)' : 'Holding on';
  }
  function askLabel(a, p) {
    if (a.kind === 'move') return 'Move to ' + POS_NAME[a.pos] + ' for good';
    if (a.kind === 'pen') return 'Move to the bullpen';
    if (a.kind === 'rotation') return 'Move to the rotation';
    return 'Rest more';
  }
  function askWhy(a, p) {
    if (a.kind === 'move') return a.here <= RD.ASK.floor ? 'His glove no longer plays at ' + POS_NAME[p.pos] + ' (' + a.here + ' runs a season there); about ' + a.there + ' at ' + POS_NAME[a.pos] + '.'
      : 'Fielding ' + a.here + ' runs a season at ' + POS_NAME[p.pos] + ', about ' + a.there + ' at ' + POS_NAME[a.pos] + '.';
    if (a.kind === 'pen') return 'Stamina ' + p.ratings.stamina + ': short outings suit him now (' + a.then + ' as a reliever).';
    if (a.kind === 'rotation') return 'He could start: ' + a.then + ' as a starter.';
    return 'At ' + p.age + ', more days off keep him healthier.';
  }
  // The staff's asks for a player of yours (the moves it would make), and every ask open to him.
  function staffAsks(S, id) {
    const p = BY[id];
    if (ASKED[id]) return [];
    return RD.asks(p, teamCtx(S)).filter((a) => a.staff);
  }
  function teamCtx(S) {
    const o = S.org[S.user];
    return { rotationLow: Math.min(...o.rot.slice(0, 5).map((id) => ovr(BY[id]))) };
  }

  // ---- The ask popup (a short choice: DESIGN.md section 9's rule) ----
  function askPopup(S, id, a, done) {
    const p = BY[id];
    B3.popup.open({
      title: askLabel(a, p) + ': ' + p.name + '?',
      build: (body, pop) => {
        const t = h('table', { class: 'table rs-cmp' });
        const tr = (k, now, then, later) => h('tr', null, el('th', null, k), el('td', 'num', String(now)), el('td', 'num rs-then', String(then)), later === undefined ? null : el('td', 'num', String(later)));
        if (a.kind === 'move') {
          t.append(h('thead', null, h('tr', null, el('th'), el('th', 'num', 'Now (' + p.pos + ')'), el('th', 'num', 'At ' + a.pos), el('th', 'num', 'Once learned'))));
          t.append(h('tbody', null,
            tr('Fielding, runs a season', a.here, a.there, a.thereLearned),
            tr('Range, Hands, Arm', '–', '−' + a.cost + ' each', '−' + Math.round(a.cost * (1 - RD.ASK.learn)) + ' each'),
            tr('His overall', a.now, a.then, a.learned)));
          body.append(t, el('p', 'note', 'He pays the move at once and learns half of it back over about 100 games at ' + POS_NAME[a.pos] + '. Moves go only down the ladder: he won\'t come back to ' +
            POS_NAME[p.pos] + '. Each position\'s overall is measured against that position\'s average, so compare the fielding runs.'));
        } else if (a.kind === 'pen' || a.kind === 'rotation') {
          const pen = a.kind === 'pen';
          t.append(h('thead', null, h('tr', null, el('th'), el('th', 'num', pen ? 'Starting' : 'Relieving'), el('th', 'num', pen ? 'Relieving' : 'Starting'))));
          t.append(h('tbody', null, tr('Velocity', p.ratings.velocity, p.ratings.velocity + (pen ? RD.ASK.pen.velo : RD.ASK.rot.velo)),
            tr('Stamina', p.ratings.stamina, pen ? 'doesn\'t count' : Math.max(p.ratings.stamina, RD.ASK.rot.stamina)), tr('His overall', a.now, a.then)));
          body.append(t, el('p', 'note', pen ? 'Short outings add a little velocity; his overall moves to the relievers\' scale (an average reliever about 50, an elite closer 75–80). He can move back while he still has a starter\'s Stamina.'
            : 'He starts at Stamina ' + RD.ASK.rot.stamina + ' (about five innings) and builds it as a starter grows.'));
        } else {
          body.append(el('p', null, 'He sits about one start in 8 instead of one in 22. His chance of getting hurt from age is halved; it doesn\'t slow his aging.'));
        }
        const x = RD.refuseChance(p, a);
        if (x >= 0.2) body.append(el('p', 'rs-proud', x >= 0.45 ? 'A proud veteran: he may well say no.' : 'He may say no.'));
        const row = el('div', 'rs-pop-b');
        const yes = h('button', { type: 'button', class: 'btn primary' }, 'Ask him'), no = h('button', { type: 'button', class: 'btn' }, 'Not now');
        yes.addEventListener('click', () => {
          const ans = RD.answer(p, a, ANS_RNG, 2027);
          if (ans === 'yes') { ASKED[id] = askLabel(a, p); pop.close('yes'); done(); return; }
          ASKED[id] = 'Said no to ' + askLabel(a, p).toLowerCase();
          body.replaceChildren(el('p', 'rs-no', p.name + ' said no: ' + (a.kind === 'move' ? 'he wants to stay at ' + POS_NAME[p.pos] : a.kind === 'pen' ? 'he wants to keep starting' : a.kind === 'rest' ? 'he wants to play every day' : 'he wants to stay in the bullpen') + '.'),
            el('p', 'note', 'You can ask again next season. Until then he plays where he is; his staff\'s suggestion stays on the page.'));
          const ok = h('button', { type: 'button', class: 'btn' }, 'OK');
          ok.addEventListener('click', () => { pop.close('no'); done(); });
          body.append(ok);
        });
        no.addEventListener('click', () => pop.close('no'));
        row.append(yes, no);
        body.append(row, el('p', 'note', 'A veteran who still plays well may refuse; a refusal stands until next season. Your staff asks these itself at the season\'s end while Auto-manage\'s Roster is the staff\'s.'));
      }
    });
  }
  function askMenu(S, id, done) {
    const p = BY[id], list = RD.asks(p, teamCtx(S));
    B3.popup.open({
      title: 'Ask ' + p.name,
      build: (body, pop) => {
        const ul = el('div', 'dv-pick');
        for (const a of list) {
          const b = h('button', { type: 'button', class: 'menu-pick dv-pick-b' }, el('b', null, askLabel(a, p) + (a.staff ? ' · the staff suggests' : '')), el('span', 'muted', askWhy(a, p)));
          b.addEventListener('click', () => { pop.close('pick'); setTimeout(() => askPopup(S, id, a, done), 0); });
          ul.append(b);
        }
        if (!list.length) ul.append(el('p', 'muted', 'Nothing to ask him now.'));
        body.append(el('p', 'note dv-pop-note', 'Beside his development focus, you can ask a player to change his position or role for good, or to rest more.'), ul);
      }
    });
  }

  // ---- The Development page: this session's parts on (d2)'s page ----
  function fadingCard(L, S, view, Fr) {
    const c = el('section', 'card dv-fading rs-fading');
    c.append(el('h2', 'card-title', 'Fading'));
    c.append(el('p', 'note', 'Past their peak: each loses a little every year, some faster than others. Plan who takes over, and what to ask of them.'));
    const ids = mine(S).filter((id) => G.outlook(BY[id]).phase === 'fading' && !(WINTER && RETIRED.retire.indexOf(id) >= 0)).sort((a, b) => G.outlook(BY[a]).next - G.outlook(BY[b]).next);
    const ul = el('ul', 'list dv-rows');
    for (const id of ids) {
      const p = BY[id], o = G.outlook(p);
      const ask = h('button', { type: 'button', class: 'dv-focus rs-ask' + (ASKED[id] ? ' mine' : '') }, el('span', 'dv-focus-k', ASKED[id] ? 'Asked' : staffAsks(S, id).length ? 'The staff suggests' : 'Ask'),
        el('span', 'dv-focus-v', (ASKED[id] || (staffAsks(S, id)[0] ? askLabel(staffAsks(S, id)[0], p) : 'Ask him')) + ' ▾'));
      ask.addEventListener('click', () => askMenu(S, id, () => rerender(view, Fr)));
      const notes = (NOTES[id] || []).map((n) => n.when + ': ' + n.text);
      const line = el('div', 'rs-line');
      line.append(el('span', null, fastest(p)));
      const chip = retireChip(S, id); if (chip) line.append(chip);
      if (notes.length) line.append(el('span', 'rs-note', notes.join(' · ')));
      ul.append(h('li', { class: 'dv-row fade rs-row' }, h('div', { class: 'dv-who' }, plink(id), el('span', 'dv-line', posOf(p) + ' · ' + p.age)),
        DV.look(o, 'bar'), ask, line, link('Find ' + POS_ONE[posOf(p)] + ' ›', '#/office/trades/find/' + posOf(p).toLowerCase(), 'dv-act rs-find')));
    }
    if (!ids.length) ul.append(el('li', 'muted', 'Nobody on your 40 is fading yet.'));
    c.append(ul);
    const peak = mine(S).filter((id) => G.outlook(BY[id]).phase === 'peak').sort((a, b) => ovr(BY[b]) - ovr(BY[a]));
    const pk = el('p', 'dv-peak');
    pk.append(el('b', null, 'At their peak (' + peak.length + '): '));
    peak.forEach((id, i) => pk.append(i ? ', ' : '', plink(id), ' ' + ovr(BY[id])));
    c.append(pk);
    return c;
  }
  function staffCard(L, S, view, Fr) {
    const c = el('section', 'card rs-staff');
    c.append(el('h2', 'card-title', WINTER ? 'The staff\'s asks for next season' : 'The staff suggests'));
    const list = [];
    for (const id of mine(S)) {
      if (WINTER && RETIRED.retire.indexOf(id) >= 0) continue;
      for (const a of staffAsks(S, id)) if (a.kind !== 'rest' || BY[id].age >= 34) list.push({ id: id, a: a });
    }
    const ul = el('ul', 'list rs-asks');
    for (const x of list.slice(0, 6)) {
      const p = BY[x.id], b = h('button', { type: 'button', class: 'btn rs-askb' }, 'Ask him…');
      b.addEventListener('click', () => askPopup(S, x.id, x.a, () => rerender(view, Fr)));
      ul.append(h('li', null, h('div', null, h('b', null, askLabel(x.a, p) + ': '), plink(x.id), el('span', 'muted', ' · ' + posOf(p) + ' · ' + p.age), el('p', 'rs-why', askWhy(x.a, p))), b));
    }
    for (const id in ASKED) if (TEAM[id] === S.user) ul.append(h('li', { class: 'muted' }, h('span', null, plink(id), ': ' + ASKED[id].toLowerCase() + ' (asked today)')));
    if (!ul.children.length) ul.append(el('li', 'muted', 'Nothing to ask right now.'));
    c.append(ul, el('p', 'note', WINTER ? 'With Auto-manage\'s Roster part the staff\'s, it asks these before spring training; ask or say no here first.'
      : 'With Auto-manage\'s Roster part the staff\'s, it asks these at the season\'s end; ask now to do it today. Every player\'s asks are on his page.'));
    return c;
  }
  function watchCard(L, S) {
    const c = el('section', 'card rs-watch');
    c.append(el('h2', 'card-title', 'Retirement watch'));
    const ul = el('ul', 'list rs-wl');
    const yours = mine(S).filter((id) => { const w = RD.retireWord(BY[id], rc(S, id)); return w && w.k !== 'later'; }).sort((a, b) => BY[b].age - BY[a].age);
    for (const id of yours) ul.append(h('li', null, h('span', null, plink(id), el('span', 'muted', ' · ' + posOf(BY[id]) + ' · ' + BY[id].age + ' · ' + ovr(BY[id]))), retireChip(S, id)));
    if (!yours.length) ul.append(el('li', 'muted', 'Nobody on your 40 is near the end.'));
    c.append(el('h3', 'it-sub', 'Yours'), ul);
    const farewells = Object.keys(TEAM).filter((id) => TEAM[id] !== S.user && BY[id].finalSeason).sort((a, b) => ovr(BY[b]) - ovr(BY[a])).slice(0, 5);
    const ul2 = el('ul', 'list rs-wl');
    for (const id of farewells) ul2.append(h('li', null, h('span', null, plink(id), el('span', 'muted', ' · ' + L.byId(TEAM[id]).name + ' · ' + BY[id].age)), el('span', 'rs-ret final', 'Final season')));
    if (!farewells.length) ul2.append(el('li', 'muted', 'No farewell seasons announced.'));
    c.append(el('h3', 'it-sub', 'Farewell seasons around the league'), ul2,
      el('p', 'note', 'Players decide at the season\'s end, by age, how good they still are, a serious injury and whether anyone wants them. A few announce in spring that the coming season is their last.'));
    return c;
  }
  function winterCard(L, S) {
    const c = el('section', 'card rs-winter');
    c.append(el('h2', 'card-title', 'On your desk: this winter\'s retirements'));
    const yours = RETIRED.retire.filter((id) => TEAM[id] === S.user), fin = RETIRED.final.filter((id) => TEAM[id] === S.user);
    const ul = el('ul', 'list rs-wl');
    for (const id of yours) ul.append(h('li', null, h('span', null, plink(id), el('span', 'muted', ' · ' + posOf(BY[id]) + ' · ' + BY[id].age + ' · ' + ovr(BY[id]))), el('span', 'rs-ret gone', 'Retired')));
    for (const id of fin) ul.append(h('li', null, h('span', null, plink(id), el('span', 'muted', ' · ' + posOf(BY[id]) + ' · ' + BY[id].age)), el('span', 'rs-ret final', 'One more, then done')));
    if (!ul.children.length) ul.append(el('li', 'muted', 'Nobody on your 40 retired.'));
    const forty = mine(S).length - yours.length;
    c.append(el('h3', 'it-sub', 'Yours'), ul, el('p', 'pr-room', 'Your 40: ' + forty + ' of 40 after the retirements · room for ' + (40 - forty) + '.'));
    const lg = RETIRED.retire.filter((id) => TEAM[id] !== S.user).sort((a, b) => ovr(BY[b]) - ovr(BY[a]));
    const ul2 = el('ul', 'list rs-wl');
    for (const id of lg.slice(0, 6)) ul2.append(h('li', null, h('span', null, plink(id), el('span', 'muted', ' · ' + L.byId(TEAM[id]).name + ' · ' + posOf(BY[id]) + ' · ' + BY[id].age))));
    c.append(el('h3', 'it-sub', 'Around the league (' + lg.length + ' in all)'), ul2, link('All moves in Transactions ›', '#/library/transactions', 'more'));
    return c;
  }
  function howCard() {
    const c = el('section', 'card rs-how');
    c.append(el('h2', 'card-title', 'How players age'));
    const ul = el('ul', 'dv-how-l');
    for (const [b, t] of [
      ['Bodies go first.', 'Speed, Range, Arm and Velocity fade from about 28; power from 30; the eye and Command last, from about 32.'],
      ['Some age faster.', 'A few lose a step all at once in their 30s, and age faster after it. A few find something and take a step forward.'],
      ['Injuries leave marks.', 'After Tommy John surgery, a torn labrum, ACL or Achilles a player can come back a little less, more so past 32.'],
      ['Retirement.', 'Players decide at the season\'s end: the old, the fading and the badly hurt go first; stars play on longer.'],
      ['What you can ask.', 'A new position for good, a move to the bullpen, more rest, and his focus. A proud veteran may say no until next season.']
    ]) ul.append(h('li', null, el('b', null, b), ' ' + t));
    c.append(ul, link('How to play: Aging ›', '#/how-to-play', 'more'));
    return c;
  }
  function rerender(view, Fr) { if (/^#\/office\/development\/?$/.test(location.hash)) devPage(view, Fr); else if (/^#\/library\/players\//.test(location.hash)) playerPage(view, Fr, location.hash.split('/').pop()); }
  function devPage(view, Fr) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    view.replaceChildren();
    PS.devPage(view, Fr);
    const fad = view.querySelector('.dv-fading');
    if (fad) fad.replaceWith(fadingCard(L, S, view, Fr));
    const main = view.querySelector('.it-main'), side = view.querySelector('.it-side');
    const fadNew = view.querySelector('.rs-fading');
    fadNew.after(staffCard(L, S, view, Fr));
    const how = view.querySelector('.dv-how');
    if (how) how.after(howCard());
    if (WINTER) {
      main.prepend(winterCard(L, S));
      const ch = view.querySelector('.dv-changes'); if (ch) ch.remove();
      const cal = view.querySelector('.it-cal-v'); if (cal) cal.textContent = 'Free agency opens Nov 6';
    } else {
      const ch = view.querySelector('.dv-changes');
      (ch || side.firstChild).after(watchCard(L, S));
    }
  }

  // ---- A big-leaguer's Development block: this session's parts on (d2)'s block ----
  function chart(rows, now, age) {
    const W = 360, H = 150, ages = [age].concat(rows.map((r) => r.age));
    const lo = Math.max(20, Math.min(now, ...rows.map((r) => r.lo)) - 4), hi = Math.min(99, Math.max(now, ...rows.map((r) => r.hi)) + 4);
    const x = (i) => 40 + i * (W - 60) / (ages.length - 1), y = (v) => 14 + (hi - v) * (H - 40) / Math.max(1, hi - lo);
    const NS = 'http://www.w3.org/2000/svg', mk = (tag, at) => { const e = document.createElementNS(NS, tag); for (const k in at) e.setAttribute(k, at[k]); return e; };
    const svg = mk('svg', { viewBox: '0 0 ' + W + ' ' + H, class: 'rs-chart', role: 'img', 'aria-label': 'His overall over the next three years: ' + rows.map((r) => 'at ' + r.age + ' about ' + r.mid + ' (' + r.lo + '–' + r.hi + ')').join(', ') });
    for (let v = Math.ceil(lo / 10) * 10; v <= hi; v += 10) { svg.append(mk('line', { x1: 34, x2: W - 14, y1: y(v), y2: y(v), class: 'dv-grid' })); const t = mk('text', { x: 28, y: y(v) + 4, class: 'dv-gl', 'text-anchor': 'end' }); t.textContent = v; svg.append(t); }
    const band = [[x(0), y(now)]].concat(rows.map((r, i) => [x(i + 1), y(r.hi)])).concat(rows.slice().reverse().map((r, i) => [x(rows.length - i), y(r.lo)])).concat([[x(0), y(now)]]);
    svg.append(mk('polygon', { points: band.map((p) => p.join(',')).join(' '), class: 'rs-band' }));
    svg.append(mk('polyline', { points: [[x(0), y(now)]].concat(rows.map((r, i) => [x(i + 1), y(r.mid)])).map((p) => p.join(',')).join(' '), class: 'rs-mid' }));
    svg.append(mk('circle', { cx: x(0), cy: y(now), r: 5, class: 'rs-now' }));
    ages.forEach((a, i) => { const t = mk('text', { x: x(i), y: H - 6, class: 'dv-gl', 'text-anchor': 'middle' }); t.textContent = i ? 'at ' + a : 'now'; svg.append(t); });
    rows.forEach((r, i) => { const t = mk('text', { x: x(i + 1), y: y(r.mid) - 8, class: 'rs-lab', 'text-anchor': 'middle' }); t.textContent = r.mid; svg.append(t); });
    return svg;
  }
  function playerPage(view, Fr, id) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const p = BY[id];
    view.replaceChildren();
    PS.playerPage(view, Fr, id);
    if (!p || !p.dev || view.querySelector('.pr-block')) return; // a prospect keeps (d3)'s scouting report
    const blk = view.querySelector('.dv-block');
    if (!blk) return;
    const anchor = blk.querySelector('.dv-block-row');
    const box = el('div', 'rs-vet');
    // His next three years.
    const rows = RD.project(p, B3.rng.create('project:' + id), 3, 60);
    const fut = el('div', 'rs-fut');
    fut.append(el('h3', 'it-sub', 'The next three years'), chart(rows, ovr(p), p.age),
      el('p', 'note', 'About ' + rows[0].mid + ' next year. The band holds eight in ten of the ways his next seasons can go (luck, a step forward, a sudden decline), in today\'s league.'));
    // How each part of him is aging.
    const gs = el('div', 'rs-groups');
    gs.append(el('h3', 'it-sub', 'How he is aging'));
    for (const g of RD.groups(p)) {
      const v = g.perYear, w = Math.min(50, Math.abs(v) * 15);
      const bar = el('div', 'rs-gbar'), fill = el('span', 'rs-gfill ' + (v > 0.2 ? 'up' : v < -0.2 ? 'down' : 'flat'));
      fill.style.width = w + '%'; fill.style[v >= 0 ? 'left' : 'right'] = '50%';
      bar.append(fill, el('span', 'rs-gmid'));
      gs.append(h('div', { class: 'rs-g' }, el('span', 'rs-gn', g.name), bar, el('span', 'rs-gv ' + (v > 0.2 ? 'up' : v < -0.2 ? 'down' : 'flat'), (v > 0 ? '+' : '') + v.toFixed(1) + ' a year')));
    }
    gs.append(el('p', 'note', 'Each group\'s expected change a year at his age, against the league (which itself moves about half a point a year).'));
    box.append(h('div', { class: 'rs-two' }, fut, gs));
    // Retirement, an injury's mark, this season's lasting changes.
    const facts = el('dl', 'rs-facts');
    const add = (k, v) => facts.append(h('div', null, el('dt', null, k), h('dd', null, v)));
    const w = RD.retireWord(p, rc(S, id));
    add('Retirement', w ? h('span', null, w.k === 'later' ? '' : retireChip(S, id), ' ' + (w.k === 'final' ? 'He has said he will retire after this season.' : w.k === 'maybe' ? 'He may decide to go when the season ends.' : 'He plans to play on.')) : 'Years away');
    const inj = S.inj[id];
    if (inj && RD.LASTING[inj.name]) add('His injury', inj.name + ': may cost him a little on his return');
    else if (p.tjBack) add('His injury', 'Back from Tommy John surgery: the mark is in the notes');
    box.append(facts);
    // What you can ask.
    const ak = el('div', 'rs-askbox');
    ak.append(el('h3', 'it-sub', 'What you can ask'));
    if (TEAM[id] === S.user) {
      const list = RD.asks(p, teamCtx(S)).filter((a) => a.kind !== 'move' || a.pos !== 'DH' || a.staff);
      const ul = el('ul', 'list rs-asks');
      for (const a of list.slice(0, 5)) {
        const b = h('button', { type: 'button', class: 'btn rs-askb' }, 'Ask…');
        b.addEventListener('click', () => askPopup(S, id, a, () => rerender(view, Fr)));
        ul.append(h('li', null, h('div', null, h('b', null, askLabel(a, p)), a.staff ? el('span', 'rs-sug', 'The staff suggests') : null, el('p', 'rs-why', askWhy(a, p))), b));
      }
      if (ASKED[id]) ul.prepend(h('li', { class: 'muted' }, 'Asked today: ' + ASKED[id].toLowerCase() + '.'));
      if (!ul.children.length) ul.append(el('li', 'muted', 'Nothing beyond his focus.'));
      ak.append(ul, el('p', 'note', 'His development focus is above. A veteran who still plays well may say no; a move goes only down the ladder.'));
    } else ak.append(el('p', 'muted', 'His team\'s staff decides his position, role and rest.'));
    box.append(ak);
    // This season's veteran notes join (d2)'s notes.
    const n = NOTES[id] || [];
    if (n.length) {
      const ul = el('ul', 'list dv-notes');
      for (const x of n) ul.append(h('li', null, el('span', 'dv-when', x.when), el('span', null, x.text)));
      box.append(el('h3', 'it-sub', 'This season'), ul);
    }
    anchor.after(box);
  }

  B3.rsSample = { prepare: prepare, devPage: devPage, playerPage: playerPage, by: () => BY, team: () => TEAM };
})(typeof globalThis !== 'undefined' ? globalThis : this);
