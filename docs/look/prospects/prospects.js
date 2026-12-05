// Prospect development, a sample for M3's planning session (d3) (Session 54). It runs inside the real shell on the Library
// sample's real season (../library/data.js: seed 1, the New York Bodegas on Sunday, July 4, 2027), with the (d2)
// Development sample (../develop/develop.js) for the Development page and the one look, and draws:
//   #/office/development/prospects          your prospects (the Prospects page)
//   #/office/development/prospects/top-100  the league's top 100
//   #/office/development                    (d2)'s Development page with its Prospects card filled in
//   #/library/players/<id>                  a prospect's Development block (the scouting report), or (d2)'s block
// ?phase=winter shows the Prospects page on a made-up November day (protection day ahead). Nothing in the game's code
// changes. Every wording, number and layout is Claude's default, for the owner to keep or change.
//
// Invented for the sample: every organization's Prospects group (B3.prospectsDraft.startFarm: 24 players drafted in the
// last five summers, their rounds and years), the season's growth so far (three monthly steps, as (d2)'s sample, with the
// young's wander), option years used before 2027, and the draft order (reverse of today's records).
(function (root) {
  'use strict';
  const B3 = root.B3, G = B3.growthDraft, PR = B3.prospectsDraft, DV = B3.dvSample;
  const { el, link, h } = B3.dom;
  const YEAR = 2027, WINTER = /[?&]phase=winter/.test(location.search);
  const POS_NAME = { C: 'catcher', '1B': 'first baseman', '2B': 'second baseman', '3B': 'third baseman', SS: 'shortstop', LF: 'left fielder',
    CF: 'center fielder', RF: 'right fielder', DH: 'hitter', SP: 'starter', RP: 'reliever' };

  let FARM = null, TEAM = null, BY = null, OD = null, OUT = null, BAR = null, PICK = null, RANK = null, OPT = null;
  const posOf = (p) => (p.pos === 'P' ? (p.role === 'SP' ? 'SP' : 'RP') : p.pos);
  const grp = (p) => (p.pos !== 'P' ? 'H' : p.role === 'SP' ? 'SP' : 'RP');
  const plink = (id, cls) => link(BY[id].name, '#/library/players/' + id, cls || 'pr-p');

  // ---- The sample's farms and the season so far ----
  function prepare(L, S) {
    if (FARM) return;
    DV.prepare(L, S); // (d2): the 40s' development numbers and their three monthly steps
    FARM = {}; TEAM = {}; BY = {}; OD = {}; OUT = {}; OPT = {};
    for (const t of L.teams) for (const g in t.org) for (const p of t.org[g]) BY[p.id] = p;
    const rng = B3.rng.create('prospects-sample:1'), ctx = B3.players.context();
    ctx.seq = 90000;
    for (const t of L.teams) {
      FARM[t.id] = PR.startFarm(rng, ctx, YEAR - 1);
      for (const p of FARM[t.id]) { PR.setupAmateur(p, rng); BY[p.id] = p; TEAM[p.id] = t.id; }
      const o = S.org[t.id];
      for (const id of new Set(o.active.concat(o.reserves, o.il))) TEAM[id] = t.id;
    }
    // The 40's young (25 and under) who are still rookies (MLB's limits: 130 at-bats, 50 innings; the days on the 26 aren't kept).
    // Their record: the sample invents when and where they were drafted.
    for (const id in TEAM) {
      const p = BY[id];
      if (p.home) continue;
      if (p.age <= 25 && rookie(S, id)) p.home = { round: 1 + (parseInt(id.slice(1), 10) % 6), year: YEAR - Math.max(1, p.age - 20), age: Math.min(22, p.age - 2), forty: true };
    }
    // Opening Day's outlook, then the farms' three monthly steps (May, June, July: a twelfth of a year each, with the wander).
    for (const id of prospects()) OD[id] = PR.outlook(BY[id]).potential;
    for (let m = 0; m < 3; m++) for (const t of L.teams) for (const p of FARM[t.id]) { PR.walk(p, rng, 1 / 12); G.step(p, rng, { share: 1 / 12, reps: 0.5 }); }
    for (const id of prospects()) OUT[id] = PR.outlook(BY[id]);
    // Ready: the league's typical last man of his kind on a 26 (the median over the 30 teams of each team's weakest).
    const lows = { H: [], SP: [], RP: [] };
    for (const t of L.teams) {
      const o = S.org[t.id], act = o.active.filter((id) => o.il.indexOf(id) < 0).map((id) => BY[id]);
      for (const g of ['H', 'SP', 'RP']) { const v = act.filter((p) => grp(p) === g).map((p) => B3.overall.of(p)).sort((a, b) => a - b); if (v.length) lows[g].push(v[0]); }
    }
    BAR = {};
    // never below 40 (just above replacement, 38), so a weak bench's last man doesn't make a prospect "ready".
    for (const g in lows) { const v = lows[g].sort((a, b) => a - b); BAR[g] = Math.max(40, v[Math.floor(v.length / 2)]); }
    // The draft order: reverse of today's records (M7 decides a lottery).
    const rec = L.teams.map((t) => ({ id: t.id, pct: S.teams[t.id].W / Math.max(1, S.teams[t.id].W + S.teams[t.id].L) })).sort((a, b) => a.pct - b.pct);
    PICK = {}; rec.forEach((x, i) => { PICK[x.id] = i + 1; });
    // The league's ranking.
    RANK = prospects().sort((a, b) => PR.score(BY[b]) - PR.score(BY[a]));
    // Option years used before 2027 (invented: none at 23 and under), and this season's (an option this season uses one).
    for (const id in TEAM) {
      const p = BY[id];
      if (!S.org[TEAM[id]].active.concat(S.org[TEAM[id]].reserves, S.org[TEAM[id]].il).includes(id)) continue;
      const before = p.age <= 23 ? 0 : Math.min(3, (parseInt(id.slice(1), 10) * 7) % 4);
      const now = S.moves.some((m) => m.id === id && m.kind === 'option') ? 1 : 0;
      OPT[id] = { used: Math.min(3, before + now), thisYear: !!now };
    }
  }
  function rookie(S, id) {
    const b = S.bat[id], q = S.pit[id];
    return (!b || b.AB < PR.RULES.rookie.ab) && (!q || q.outs < 3 * PR.RULES.rookie.ip);
  }
  // Every prospect in the league: the Prospects groups and the 40's rookies 25 and under.
  function prospects() { return Object.keys(TEAM).filter((id) => BY[id].home && (BY[id].home.forty ? BY[id].age <= 25 : true)); }
  function mine(S) { return RANK.filter((id) => TEAM[id] === S.user); }
  function where(S, id) {
    const o = S.org[TEAM[id]];
    if (o.il.indexOf(id) >= 0) return 'Injured';
    if (o.active.indexOf(id) >= 0) return 'On the 26';
    if (o.reserves.indexOf(id) >= 0) return 'Reserves (on the 40)';
    return 'Prospects';
  }
  const on40 = (S, id) => where(S, id) !== 'Prospects';
  function etaText(id) {
    const p = BY[id], y = PR.eta(p, BAR[grp(p)], YEAR);
    return y === null ? { k: 'long', t: 'Long shot' } : y <= YEAR ? { k: 'now', t: 'Ready now' } : { k: 'eta', t: 'ETA ' + y };
  }
  function draftLine(p) { return p.home ? 'R' + p.home.round + ' ' + p.home.year : ''; }
  function protectBy(p) { const w = PR.winters(p, YEAR); return w === null ? null : YEAR + Math.max(0, w); }

  // ---- Small parts ----
  function stock(id) {
    const n = OUT[id].potential - OD[id];
    const s = el('span', 'pr-stock ' + (n > 0 ? 'up' : n < 0 ? 'down' : 'flat'), n > 0 ? '▲' + n : n < 0 ? '▼' + -n : '–');
    s.title = 'Potential ' + (n > 0 ? '+' + n : n) + ' since Opening Day';
    return s;
  }
  function chip(id) { const e = etaText(id); return el('span', 'pr-eta ' + e.k, e.t); }
  function bar(cur) {
    const wrap = el('div', 'it-top');
    const nav = el('nav', 'lib-bar it-bar');
    nav.setAttribute('aria-label', 'Front Office');
    for (const [k, name] of [['', 'Overview'], ['trades', 'Trades'], ['free-agency', 'Free agency'], ['draft', 'Draft'], ['development', 'Development']]) {
      const a = link(name, '#/office' + (k ? '/' + k : ''), 'lib-bar-a');
      if (k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const cal = link('', '#/offseason', 'it-cal');
    cal.append(el('span', 'it-cal-k', 'Calendar'), el('span', 'it-cal-v', WINTER ? 'Protection day Nov 20' : 'Draft in 8 days'));
    wrap.append(nav, cal);
    return wrap;
  }
  // Development's own switch: the 40 (d2's page), Prospects, the league's top 100.
  function sub(cur) {
    const nav = el('nav', 'pr-sub');
    nav.setAttribute('aria-label', 'Development');
    for (const [k, name] of [['', 'Your 40'], ['prospects', 'Prospects'], ['prospects/top-100', 'League top 100']]) {
      const a = link(name, '#/office/development' + (k ? '/' + k : ''), 'pr-sub-a');
      if (k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    return nav;
  }

  // ---- The Prospects page ----
  function farmCard(L, S) {
    const c = el('section', 'card pr-farm');
    c.append(el('h2', 'card-title', 'Your farm'));
    const ids = mine(S), inGroup = FARM[S.user].length, rookies = ids.filter((id) => on40(S, id)).length;
    const top100 = RANK.slice(0, 100).filter((id) => TEAM[id] === S.user).length;
    const sys = L.teams.map((t) => ({ id: t.id, v: RANK.filter((id) => TEAM[id] === t.id).slice(0, 10).reduce((s, id) => s + PR.score(BY[id]), 0) })).sort((a, b) => b.v - a.v);
    const rank = 1 + sys.findIndex((x) => x.id === S.user);
    const sum = el('div', 'dv-sum');
    for (const [b, t, k] of [[inGroup + ' / ' + PR.RULES.cap, 'in the Prospects group', ''], [String(rookies), 'rookies on the 40', ''],
      [B3.home.ord(rank), 'farm system of 30', 'gain'], [String(top100), 'in the league\'s top 100', 'gain']]) sum.append(h('div', { class: 'dv-sum-x ' + k }, el('b', null, b), el('span', null, t)));
    c.append(sum);
    c.append(el('p', 'note', 'Prospects play no games until minor leagues come (after the release): outside the 26 a young player grows at a bench player\'s pace, and the scouts\' read of him moves every month.'));
    return c;
  }
  function row(S, id, i) {
    const p = BY[id], o = OUT[id];
    const li = el('li', 'pr-row');
    li.append(el('span', 'pr-rank', '#' + (i + 1)),
      h('div', { class: 'dv-who' }, plink(id), el('span', 'dv-line', posOf(p) + ' · ' + p.age + ' · ' + where(S, id) + (draftLine(p) ? ' · ' + draftLine(p) : ''))),
      DV.look(o, 'bar'), stock(id), chip(id));
    return li;
  }
  function topCard(S) {
    const c = el('section', 'card pr-top');
    c.append(el('h2', 'card-title', 'Top prospects'));
    c.append(el('p', 'note', 'Your scouts\' ranking: the potential first, then how close he is. ▲▼: his potential since Opening Day. ETA: the season he should be good enough for a 26.'));
    const ids = mine(S), ul = el('ul', 'list pr-rows');
    ids.forEach((id, i) => { const r = row(S, id, i); if (i >= 10) r.hidden = true; ul.append(r); });
    c.append(ul);
    if (ids.length > 10) {
      const b = h('button', { type: 'button', class: 'btn dv-more' }, 'All ' + ids.length + ' ▾');
      b.addEventListener('click', () => { [...ul.children].forEach((x) => { x.hidden = false; }); b.remove(); });
      c.append(b);
    }
    return c;
  }
  function decideCard(L, S) {
    const c = el('section', 'card pr-decide');
    c.append(el('h2', 'card-title', WINTER ? 'On your desk: protection day, Nov 20' : 'Coming up'));
    const o = S.org[S.user], forty = o.active.length + o.reserves.length - o.il.filter((id) => S.inj[id] && S.inj[id].list === 'IL60').length;
    const ids = mine(S);
    // Ready now: better today than your weakest of his kind on the 26.
    if (!WINTER) {
      const weakest = {};
      for (const id of o.active) { const p = BY[id], v = B3.overall.of(p); if (weakest[grp(p)] === undefined || v < weakest[grp(p)].v) weakest[grp(p)] = { id: id, v: v }; }
      const ready = ids.filter((id) => !on40(S, id) && weakest[grp(BY[id])] && OUT[id].now > weakest[grp(BY[id])].v);
      c.append(el('h3', 'it-sub', 'Ready for a look'));
      const ul = el('ul', 'list pr-todo');
      for (const id of ready.slice(0, 3)) {
        const w = weakest[grp(BY[id])];
        ul.append(h('li', null, h('span', null, plink(id), ' ' + OUT[id].now + ', better now than ', plink(w.id, 'pr-p2'), ' ' + w.v + ' on your 26'),
          link('Call him up in Roster ›', '#/manage/roster', 'it-act')));
      }
      if (!ready.length) ul.append(el('li', 'muted', 'Nobody in the group beats your 26 yet.'));
      c.append(ul);
    }
    // Protection: who must join the 40 this winter or be exposed.
    const due = ids.filter((id) => !on40(S, id) && PR.winters(BY[id], YEAR) === 0);
    c.append(el('h3', 'it-sub', WINTER ? 'Exposed unless you add them' : 'Protect this winter (by Nov 20)'));
    const ul2 = el('ul', 'list pr-todo');
    for (const id of due) ul2.append(h('li', null, h('span', null, plink(id), ' ', el('span', 'muted', posOf(BY[id]) + ' · ' + BY[id].age + ' · '), DV.look(OUT[id], 'cell')),
      link('Add to the 40 in Roster ›', '#/manage/roster', 'it-act')));
    if (!due.length) ul2.append(el('li', 'muted', 'Nobody comes due this winter.'));
    c.append(ul2);
    c.append(el('p', 'pr-room', 'Your 40: ' + forty + ' of 40 · room for ' + Math.max(0, 40 - forty) + '. A prospect left off is exposed: any team may take him if it keeps him on its 26 all season.'));
    if (!WINTER) {
      c.append(el('h3', 'it-sub', 'The draft'));
      const lab = B3.calendar.label(L.schedule.breakDays[0], 'md');
      c.append(h('p', { class: 'pr-draftline' }, el('b', null, lab + ', at the All-Star break'), ' · you pick ' + B3.home.ord(PICK[S.user]) + ' in each of 10 rounds · ',
        link('Draft ›', '#/office/draft', 'it-act')));
    }
    return c;
  }
  function rulesCard() {
    const c = el('section', 'card pr-rules');
    c.append(el('h2', 'card-title', 'The 40 and the option clock'));
    const ul = el('ul', 'dv-how-l');
    for (const [b, t] of [
      ['The 40.', 'Only players on the 40 can come up: 26 active and the reserves (the 60-day injured list doesn\'t count). Adding a prospect takes a spot; with none free, someone goes.'],
      ['Option years.', 'Each player on the 40 has three. A season in which he is sent down 20 days or more uses one. Out of options, he can\'t be sent down without being let go.'],
      ['The clock.', 'Sent down, he stays down 10 days (15 for pitchers) unless he replaces an injured player.'],
      ['Protection.', 'Drafted at 18, a prospect must join the 40 by his 5th winter; older, his 4th. If not, other teams may take him.'],
      ['Seven seasons.', 'A prospect still off the 40 after seven seasons becomes a free agent; the group holds ' + PR.RULES.cap + ', the weakest let go when the draft would overfill it.']
    ]) ul.append(h('li', null, el('b', null, b), ' ' + t));
    c.append(ul);
    return c;
  }
  function howCard() {
    const c = el('section', 'card pr-how');
    c.append(el('h2', 'card-title', 'How prospects grow'));
    const ul = el('ul', 'dv-how-l');
    for (const [b, t] of [
      ['Young and raw.', 'A draftee at 18 is years away; one at 21 or 22, from college, is closer but has less room.'],
      ['The scouts\' range.', 'Their potential is a careful guess: the band is widest at 18 (±8) and narrows each year.'],
      ['Stock rises and falls.', 'No one knows how a 19-year-old turns out: his potential moves a little each month, and a few break out or bust.'],
      ['Playing time.', 'Off the 26 he grows at a bench player\'s pace; called up to play every day, about 7% faster.']
    ]) ul.append(h('li', null, el('b', null, b), ' ' + t));
    c.append(ul, link('How to play: Prospects ›', '#/how-to-play', 'more'));
    return c;
  }
  function prospectsPage(view, Fr) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const C = B3.home.content(L, S);
    const body = DV.paperPage(view, 'Prospects', 'The ' + C.team.full + '\'s farm: who is coming, how fast, and the decisions ahead.', true);
    body.classList.add('it', 'dv', 'pr');
    body.append(bar('development'), sub('prospects'));
    const grid = el('div', 'it-grid'), main = el('div', 'it-main'), side = el('div', 'it-side');
    if (WINTER) main.append(decideCard(L, S), farmCard(L, S), topCard(S));
    else main.append(farmCard(L, S), topCard(S));
    side.append(WINTER ? rulesCard() : decideCard(L, S), WINTER ? howCard() : rulesCard());
    if (!WINTER) side.append(howCard());
    grid.append(main, side);
    body.append(grid);
  }

  // ---- The league's top 100 ----
  function top100Page(view, Fr) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const body = DV.paperPage(view, 'League top 100', 'Every organization\'s prospects as your scouts rank them.', true);
    body.classList.add('it', 'dv', 'pr');
    body.append(bar('development'), sub('prospects/top-100'));
    const c = el('section', 'card pr-league');
    const tab = h('table', { class: 'table pr-t' });
    tab.append(h('thead', null, h('tr', null, el('th', 'num', '#'), el('th', null, 'Prospect'), el('th', null, 'Team'), el('th', null, 'Pos'), el('th', 'num', 'Age'),
      el('th', null, 'Potential'), el('th', 'num', '▲▼'), el('th', null, 'ETA'))));
    const tb = el('tbody');
    RANK.slice(0, 100).forEach((id, i) => {
      const p = BY[id], t = L.byId(TEAM[id]);
      tb.append(h('tr', TEAM[id] === S.user ? { class: 'mine' } : null, el('td', 'num', String(i + 1)), h('th', null, plink(id)), el('td', null, t.name),
        el('td', null, posOf(p)), el('td', 'num', String(p.age)), h('td', null, DV.look(OUT[id], 'cell')), h('td', { class: 'num' }, stock(id)), h('td', null, chip(id))));
    });
    tab.append(tb);
    c.append(h('div', { class: 'pr-t-box' }, tab), el('p', 'note', 'Your prospects are striped. In the game this is the Library\'s player table with a Prospects filter (one table everywhere); the page links it.'));
    body.append(c);
  }

  // ---- The Development page's Prospects card ((d2)'s page, the placeholder filled in) ----
  function devCard(S) {
    const c = el('section', 'card dv-prospects');
    c.append(el('h2', 'card-title', 'Prospects'));
    const ids = mine(S).slice(0, 5), ul = el('ul', 'list pr-mini');
    ids.forEach((id, i) => ul.append(h('li', null, el('span', 'pr-rank', '#' + (i + 1)), h('span', { class: 'pr-mini-who' }, plink(id), el('span', 'dv-line', ' ' + posOf(BY[id]) + ' · ' + BY[id].age)),
      DV.look(OUT[id], 'cell'), chip(id))));
    const due = mine(S).filter((id) => !on40(S, id) && PR.winters(BY[id], YEAR) === 0).length;
    c.append(ul, el('p', 'note', due ? due + ' to protect this winter.' : 'Nobody to protect this winter.'), link('All prospects ›', '#/office/development/prospects', 'more'));
    return c;
  }
  function devPage(view, Fr) {
    prepare(Fr.league, Fr.season);
    DV.devPage(view, Fr);
    const old = view.querySelector('.dv-prospects');
    if (old) old.replaceWith(devCard(Fr.season));
    const top = view.querySelector('.it-top');
    if (top) top.after(sub(''));
  }

  // ---- A prospect's Development block on the player page (the scouting report) ----
  function playerPage(view, Fr, id) {
    const L = Fr.league, S = Fr.season;
    prepare(L, S);
    const p = BY[id];
    if (!p || !p.home || !OUT[id]) { DV.playerPage(view, Fr, id); return; }
    const o = OUT[id], t = L.byId(TEAM[id]);
    const body = DV.paperPage(view, p.name, posOf(p) + ' · ' + t.city + ' ' + t.name + ' · age ' + p.age + ' · bats ' + p.bats + ', throws ' + p.throws, 'Library ›');
    body.classList.add('dv', 'pr');
    const c = el('section', 'card dv-block pr-block');
    c.append(el('h2', 'card-title', 'Development'));
    const teamRank = 1 + RANK.filter((x) => TEAM[x] === TEAM[id]).indexOf(id), lgRank = 1 + RANK.indexOf(id);
    c.append(h('p', { class: 'dv-phase rising' }, el('b', null, 'Prospect'), el('span', 'muted', ' · #' + teamRank + ' in the ' + t.name + '\'s farm' + (lgRank <= 100 ? ' · #' + lgRank + ' in the league' : ''))));
    c.append(DV.look(o, 'full'));
    const facts = el('dl', 'pr-facts');
    const add = (k, v) => facts.append(el('dt', null, k), h('dd', null, v));
    add('Drafted', p.home.year + ', round ' + p.home.round + ', at ' + p.home.age);
    add('Where', where(S, id));
    const e = etaText(id); add('ETA', el('span', 'pr-eta ' + e.k, e.t));
    add('Since Opening Day', h('span', null, stock(id), ' potential'));
    if (on40(S, id)) { const op = OPT[id] || { used: 0 }; add('Option years', h('span', { class: 'pr-opts', title: (3 - op.used) + ' left' }, '●'.repeat(3 - op.used) + '○'.repeat(op.used), ' ' + (3 - op.used) + ' left')); }
    else add('Protect by', 'the winter of ' + protectBy(p) + (protectBy(p) === YEAR ? ' (this one)' : ''));
    c.append(facts);
    // The scouting report: each tool now and at his peak, as the scouts see it.
    const tools = PR.tools(p);
    const rep = el('div', 'pr-report');
    rep.append(h('div', { class: 'pr-rep-h' }, el('span', null, 'Scouting report'), h('span', { class: 'pr-key' }, h('i', { class: 'k-now' }), ' now ', h('i', { class: 'k-fut' }), ' at his peak')));
    for (const x of tools) {
      const pct = (v) => (100 * (Math.max(20, Math.min(90, v)) - 20) / 70).toFixed(1) + '%';
      const tr = h('div', { class: 'pr-tool' + (x.future >= 65 ? ' plus' : x.future < 45 ? ' minus' : '') });
      const track = el('div', 'pr-tt'), fill = el('span', 'pr-tt-now'), fut = el('span', 'pr-tt-fut'), mid = el('span', 'pr-tt-avg');
      fill.style.width = pct(x.now); fut.style.left = pct(x.now); fut.style.width = 'calc(' + pct(x.future) + ' - ' + pct(x.now) + ')'; mid.style.left = pct(60);
      track.append(fut, fill, mid);
      tr.append(el('span', 'pr-tn', x.name), track, h('span', { class: 'pr-tv' }, el('b', null, String(x.now)), ' → ', el('b', 'pr-tf', String(x.future))));
      rep.append(tr);
    }
    c.append(rep, el('p', 'pr-say', sayOf(p, tools)));
    c.append(el('p', 'note', 'The line at 60 is an average big-leaguer\'s rating. "At his peak" is the scouts\' read in today\'s league; the range above says how sure they are.'));
    body.append(c, h('p', { class: 'note' }, link('‹ Prospects', '#/office/development/prospects')));
  }
  // The scouts' line: his two best tools to come and his weakest.
  function sayOf(p, tools) {
    const by = tools.slice().sort((a, b) => b.future - a.future), word = (v) => (v >= 70 ? 'plus-plus' : v >= 63 ? 'plus' : v >= 55 ? 'solid' : v >= 47 ? 'fringe' : 'weak');
    const low = by[by.length - 1];
    return 'The scouts: ' + word(by[0].future) + ' ' + by[0].name.toLowerCase() + ' and ' + word(by[1].future) + ' ' + by[1].name.toLowerCase() + '; the ' + low.name.toLowerCase() +
      ' is the question (' + low.now + ' now, ' + low.future + ' at best). ' + (p.age <= 19 ? 'Years away.' : p.age <= 21 ? 'A few years away.' : 'Close.') + ' A future ' + POS_NAME[posOf(p)] + '.';
  }

  B3.prSample = { prepare: prepare, prospectsPage: prospectsPage, top100Page: top100Page, devPage: devPage, playerPage: playerPage, rank: () => RANK, team: () => TEAM };
})(typeof globalThis !== 'undefined' ? globalThis : this);
