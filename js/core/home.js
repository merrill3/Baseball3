// Home's content (M3 step 3.1 task 1, Session 45; docs/plan.md "Step 3.1"): everything Home shows on a given morning, in one
// place, so every Home style draws the same thing and Node can test it. Logic file: no DOM.
//
//   B3.home.content(L, S, id)   Home for team id (S.user if left out) on the morning of S.day:
//     { team: { id, city, name, full, colors },
//       phase, day, date ('Thursday, March 25'), dateShort ('Thu, Mar 25'),
//       record: { W, L, pct ('.512'), streak ('W3', 'L2' or ''), last10 ('6-4'), RS, RA, diff },
//       place: { rank, ord ('2nd'), division ('United League East'), gb (games behind, 0 for the leader), text
//                ('2nd in the United League East, 3 back' / '1st ..., 2 up' / 'tied for 1st ...'), short (text without
//                the division: '2nd, 3 back'; B3.home.placeWords),
//                wild: { rank, gb (+ ahead of the line) } or null for a division leader },
//       today: { kind: 'game' | 'off' | 'break' | 'waiting' | 'tiebreak' | 'over', text, game (today's or the next: below) },
//       number (today's game number, the next one's on an off day, the last one's when no game is left: jersey A's number),
//       played, left,
//       games: the 162 [{ n, day, date (iso), home, opp, rs, ra }] (rs and ra null until played),
//       extra: your tiebreaker games [{ day, date, home, opp, rs, ra }],
//       reach: { today, week, month, end }: each { to, games, last, lastLabel } or null when it can't run (below),
//       alerts: B3.home.alerts(...).length, alertParts: { injured, moves } (the count split),
//       news: B3.home.news(L, S),
//       division: [{ id, city, name, W, L, pct, GB, gb ('–' for the leader), streak, last10, recent (the last ten games,
//                  oldest first: [{ rs, ra }]), me }],
//       verdict: once the season is over { kind: 'division' | 'wild' | 'missed', seed, behind (games behind the last wild
//                card when missed; 0 after a tiebreaker), text } else null }
//     A game is { n, day, date, dateLabel, time ('7:05 PM', B3.calendar.firstPitch), home (bool), opp, oppName, oppRecord
//     ('40-38'), park, series: { game, of } }.
//   B3.home.reach(L, S, id, to)  the sim that plays every day before day `to`: { to, games (your games in it), last (the last day
//                                it plays), lastLabel }
//   B3.home.alerts(L, S, id)     your team's alerts, for Manage Team's list: the injured now ({ kind: 'injury', id, name, text,
//                                list, back, backLabel }) and the staff's moves of the last ALERT_DAYS days ({ kind: 'move', day,
//                                id, text }), injuries first
//   B3.home.news(L, S, opts)     the league's news, newest first, at most opts.max (NEWS_MAX): [{ day, kind, text, team, player,
//                                game }] (player and game: the ids an item is about, or null; the Library links them, step 3.2)
//   B3.home.ord(n)               '1st', '2nd', ...
//
// Every rule here is Claude's default (Session 45) unless marked:
// - The sims (docs/plan.md "Step 3.1"): "today" plays through your next game day (on an off day, the off days before it too:
//   Session 44's note); "a week" the next 7 days; "a month" every day before the same date next month (B3.calendar.monthLater:
//   the calendar month, Session 44's note); week and month stop at the regular season's last day; "to the end" plays the rest,
//   tiebreakers included (to: Infinity). Once your team has no game left, "today" plays one day.
// - Alerts (Session 41's default: they live in Manage Team, Home shows the count): every injured player of yours (the injured
//   lists and day-to-day), then the staff's moves for your team of the last ALERT_DAYS days.
// - News: the season's moments (Opening Day, the break, the last day, tiebreakers, the season over), then the last NEWS_DAYS days'
//   items from the kept box scores, the injuries and the moves: no-hitters, three-homer games, cycles, 14-strikeout games,
//   milestones (season totals passing MILESTONES), streaks of STREAK or more, injured-list trips for regulars, the rotation and the
//   closer (at most NEWS_INJURIES, so injuries don't fill the list), and emergency signings. Ordered by day, then weight.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const ALERT_DAYS = 3;
  const NEWS_DAYS = 3;
  const NEWS_MAX = 6;
  const STREAK = 6;
  const NEWS_INJURIES = 2;
  const MILESTONES = {
    bat: { HR: [20, 30, 40, 50, 60], H: [100, 150, 200], RBI: [100, 125], SB: [30, 40, 50] },
    pit: { K: [150, 200, 250, 300], W: [15, 20], SV: [30, 40, 50] }
  };
  const WORDS = { HR: 'home run', H: 'hit', RBI: 'RBI', SB: 'stolen base', K: 'strikeout', W: 'win', SV: 'save' };

  function fail(msg) { throw new Error('B3.home: ' + msg); }
  function ord(n) {
    const t = n % 100;
    return n + (t >= 11 && t <= 13 ? 'th' : n % 10 === 1 ? 'st' : n % 10 === 2 ? 'nd' : n % 10 === 3 ? 'rd' : 'th');
  }
  function pctText(w, l) {
    if (!w && !l) return '.000';
    const p = Math.round(w / (w + l) * 1000);
    return p >= 1000 ? '1.000' : '.' + String(p).padStart(3, '0');
  }
  function streakText(s) { return s > 0 ? 'W' + s : s < 0 ? 'L' + (-s) : ''; }
  function last10(s) { let w = 0; for (const c of s) if (c === 'W') w++; return w + '-' + (s.length - w); }
  function half(x) { return x === Math.floor(x) ? String(x) : (Math.floor(x) ? Math.floor(x) : '') + '½'; }
  // A team's place in its division in words, the one way every page says it (the M3 review, Session 60: Manage Team and the
  // Library had their own, which called a team tied for first "3rd"): text 'tied for 1st in the United League East',
  // '1st in the …, 2½ up', '3rd in the …, 4 back'; short the same without the division. rows: the division's standings rows
  // in order (each with GB); rank 1-based. Before any game every team is tied for 1st.
  function placeWords(rows, rank, division) {
    const up = rank === 1 && rows[1] ? rows[1].GB : 0, gb = rows[rank - 1].GB;
    const short = (rank === 1 ? !up : !gb) ? 'tied for 1st' : rank === 1 ? '1st, ' + half(up) + ' up' : ord(rank) + ', ' + half(gb) + ' back';
    const k = short.indexOf(',');
    return { short: short, text: k < 0 ? short + ' in the ' + division : short.slice(0, k) + ' in the ' + division + short.slice(k) };
  }

  // A team's 162 games and the schedule's series by id, kept per league.
  const memo = new WeakMap();
  function sched(L) {
    let m = memo.get(L);
    if (!m) {
      m = { mine: {}, series: {}, gameDays: {} };
      for (const s of L.schedule.series) m.series[s.id] = s;
      for (const gm of L.schedule.games) {
        for (const id of [gm.away, gm.home]) (m.mine[id] = m.mine[id] || []).push(gm);
      }
      memo.set(L, m);
    }
    return m;
  }
  function team(L, id) { const t = L.byId(id); if (!t) fail('unknown team ' + id); return t; }
  function recText(S, id) { const r = S.teams[id]; return r.W + '-' + r.L; }
  function pname(L, id) { const p = B3.staff.player(L, id); return p ? p.name : id; }

  function gameInfo(L, S, id, gm, n) {
    const home = gm.home === id, opp = home ? gm.away : gm.home, s = sched(L).series[gm.series];
    return { n: n, day: gm.day, date: B3.calendar.iso(gm.day), dateLabel: B3.calendar.label(gm.day), time: B3.calendar.firstPitch(gm.day).label, home: home, opp: opp,
      oppName: team(L, opp).full, oppRecord: recText(S, opp), park: team(L, gm.home).park.name,
      series: { game: gm.game, of: s ? s.games : gm.game } };
  }

  // The sim that plays every day before `to`.
  function reach(L, S, id, to) {
    id = id || S.user;
    const mine = sched(L).mine[id] || [];
    let games = 0;
    for (const gm of mine) if (gm.day >= S.day && gm.day < to && !S.results[gm.id]) games++;
    const lastDay = to === Infinity ? null : to - 1;
    return { to: to, games: games, last: lastDay, lastLabel: lastDay === null ? null : B3.calendar.label(lastDay) };
  }

  function alerts(L, S, id) {
    id = id || S.user;
    const out = [];
    const o = S.org && S.org[id];
    const mine = {};
    if (o) for (const x of o.active.concat(o.reserves, o.il)) mine[x] = true;
    const hurt = Object.keys(S.inj || {}).filter((pid) => (S.inj[pid].team === id || mine[pid]) && S.inj[pid].back > S.day);
    hurt.sort((a, b) => S.inj[a].back - S.inj[b].back);
    for (const pid of hurt) {
      const x = S.inj[pid], last = x.back - 1;
      out.push({ kind: 'injury', id: pid, name: pname(L, pid), text: B3.injury.text(x), list: x.list, back: x.back,
        backLabel: x.season ? 'out for the season' : last < S.days ? 'back ' + B3.calendar.label(x.back, 'md') : 'out past the season' });
    }
    // The staff's moves only: your own (hand: true) are not news to you (the M3 review, Session 60).
    const moves = (S.moves || []).filter((m) => m.team === id && !m.hand && m.day >= S.day - ALERT_DAYS && m.day < S.day + 1);
    for (let i = moves.length - 1; i >= 0; i--) {
      const m = moves[i];
      out.push({ kind: 'move', day: m.day, id: m.id, text: moveText(L, m) });
    }
    return out;
  }

  // A move in words: B3.library's (step 3.2 moved it there, so the Library and Manage Team's alerts share it).
  function moveText(L, m) { return B3.library.moveText(L, m); }

  // ---- News ----
  function notable(S, tid) {
    const o = S.org && S.org[tid];
    if (!o) return {};
    const out = {};
    for (const pos in o.reg) out[o.reg[pos]] = true;
    for (const x of o.rot) out[x] = true;
    if (o.pen[0]) out[o.pen[0]] = true;
    return out;
  }

  function news(L, S, opts) {
    opts = opts || {};
    const max = opts.max === undefined ? NEWS_MAX : opts.max;
    const out = [];
    const add = (day, kind, text, tm, w, more) => out.push(Object.assign({ day: day, kind: kind, text: text, team: tm || null, w: w || 0, player: null, game: null }, more || {}));
    const brk = L.schedule.breakDays || [];
    const regEnd = S.days - 1;

    // The season's moments.
    if (S.phase === 'done') add(S.day, 'season', 'The regular season is over.' + postText(L, S), null, 100);
    else if (S.day >= S.days || S.phase === 'tiebreak') add(S.day, 'season', 'Tiebreaker games decide the last places in the postseason.', null, 100);
    else if (S.day === 0) add(0, 'season', 'Opening Day: all 30 teams play today.', null, 100);
    else if (brk.indexOf(S.day) >= 0) add(S.day, 'season', 'The All-Star break: no games until ' + B3.calendar.label(brk[brk.length - 1] + 1, 'long') + '.', null, 100);
    else if (S.day === regEnd) add(S.day, 'season', 'The last day of the regular season.', null, 90);

    const from = S.day - NEWS_DAYS;
    // Game feats and milestones from the kept box scores, newest day first (season totals walked back day by day).
    const after = { bat: {}, pit: {} };
    const tot = (k, pid, key) => {
      if (!after[k][pid]) after[k][pid] = Object.assign({}, (k === 'bat' ? S.bat : S.pit)[pid] || {});
      return after[k][pid];
    };
    for (let b = (S.boxes || []).length - 1; b >= 0; b--) {
      const dayBox = S.boxes[b];
      const recent = dayBox.day >= from;
      for (const gm of dayBox.games) {
        const teams = gm.box.teams;
        teams.forEach((bt, side) => {
          const code = bt.code || bt.id, opp = teams[1 - side];
          if (recent && bt.H === 0 && opp.pitching.reduce((a, p) => a + p.outs, 0) >= 27) {
            const ps = opp.pitching;
            add(dayBox.day, 'feat', (ps.length === 1 ? ps[0].name + ' (' + (opp.code || opp.id) + ') threw a no-hitter' : 'A combined no-hitter by ' + team(L, opp.id).full) + ' against ' + team(L, bt.id).full + '.', opp.id, 80, { game: gm.id, player: ps.length === 1 ? ps[0].id : null });
          }
          for (const l of bt.batting) {
            if (recent) {
              const singles = l.H - l['2B'] - l['3B'] - l.HR;
              if (l.HR >= 3) add(dayBox.day, 'feat', l.name + ' (' + code + ') hit ' + l.HR + ' home runs in a game.', bt.id, 60, { player: l.id, game: gm.id });
              else if (singles > 0 && l['2B'] > 0 && l['3B'] > 0 && l.HR > 0) add(dayBox.day, 'feat', l.name + ' (' + code + ') hit for the cycle.', bt.id, 70, { player: l.id, game: gm.id });
            }
            const t = tot('bat', l.id, 'bat');
            for (const k in MILESTONES.bat) {
              const now = t[k] || 0, before = now - (l[k] || 0);
              if (recent) for (const m of MILESTONES.bat[k]) if (before < m && now >= m) add(dayBox.day, 'milestone', l.name + ' (' + code + ') reached ' + m + ' ' + WORDS[k] + (WORDS[k] === 'RBI' ? '' : 's') + '.', bt.id, 40 + m / 10, { player: l.id, game: gm.id });
              t[k] = before;
            }
          }
          for (const l of bt.pitching) {
            if (recent && l.K >= 14) add(dayBox.day, 'feat', l.name + ' (' + code + ') struck out ' + l.K + '.', bt.id, 55, { player: l.id, game: gm.id });
            const t = tot('pit', l.id);
            for (const k in MILESTONES.pit) {
              const now = t[k] || 0, before = now - (l[k] || 0);
              if (recent) for (const m of MILESTONES.pit[k]) if (before < m && now >= m) add(dayBox.day, 'milestone', l.name + ' (' + code + ') reached ' + m + ' ' + WORDS[k] + 's.', bt.id, 40 + m / 10, { player: l.id, game: gm.id });
              t[k] = before;
            }
          }
        });
      }
    }

    // Streaks now.
    if (S.day > 0) {
      for (const t of L.teams) {
        const s = S.teams[t.id].streak;
        if (Math.abs(s) >= STREAK) add(S.day - 1, 'streak', 'The ' + t.full + (s > 0 ? ' have won ' : ' have lost ') + Math.abs(s) + ' in a row.', t.id, 30 + Math.abs(s));
      }
    }

    // Injuries and signings of the last days.
    const hurt = [];
    for (const x of S.injLog || []) {
      if (x.day < from || x.list === 'DTD' || !notable(S, x.team)[x.id]) continue;
      const big = x.list === 'IL60' || x.season;
      hurt.push({ day: x.day, text: pname(L, x.id) + ' (' + x.team + '): ' + B3.injury.text(x).replace(/^./, (c) => c.toLowerCase()) + '.', team: x.team, w: big ? 35 : 20, id: x.id });
    }
    hurt.sort((a, b) => b.day - a.day || b.w - a.w);
    for (const x of hurt.slice(0, NEWS_INJURIES)) add(x.day, 'injury', x.text, x.team, x.w, { player: x.id });
    for (const m of S.moves || []) {
      if (m.day < from || m.kind !== 'sign') continue;
      add(m.day, 'move', 'The ' + team(L, m.team).full + ' signed ' + pname(L, m.id) + ' (an emergency signing).', m.team, 15, { player: m.id });
    }

    out.sort((a, b) => b.day - a.day || b.w - a.w);
    return out.slice(0, max).map((x) => ({ day: x.day, kind: x.kind, text: x.text, team: x.team, player: x.player, game: x.game }));
  }

  function postText(L, S) {
    if (!S.post || !S.user) return '';
    const v = verdict(L, S, S.user);
    return v ? ' ' + team(L, S.user).full + ': ' + v.text.charAt(0).toLowerCase() + v.text.slice(1) + '.' : '';
  }

  function verdict(L, S, id) {
    if (S.phase !== 'done' || !S.post) return null;
    const t = team(L, id), lg = S.post.leagues[t.league];
    if (!lg) return null;
    const st = B3.season.standings(L, S).leagues.find((x) => x.id === t.league);
    const d = st.divisions.find((x) => x.id === t.division);
    if (lg.division.indexOf(id) >= 0) return { kind: 'division', seed: null, behind: 0, text: 'Won the ' + st.name + ' ' + d.name };
    const w = lg.wild.indexOf(id);
    if (w >= 0) return { kind: 'wild', seed: w + 1, behind: 0, text: 'Won the ' + ord(w + 1) + ' wild card' };
    const row = st.wild.find((x) => x.id === id);
    const behind = row ? Math.max(0, row.GB) : 0;
    return { kind: 'missed', seed: null, behind: behind,
      text: 'Missed the postseason' + (behind ? ' by ' + half(behind) + (behind === 1 ? ' game' : ' games') : ' in a tiebreaker') };
  }

  // ---- Home ----
  function content(L, S, id) {
    id = id || S.user;
    if (!id) fail('content needs a team (S.user is not set)');
    const t = team(L, id), r = S.teams[id], m = sched(L);
    const mine = m.mine[id] || [];
    const brk = L.schedule.breakDays || [];

    const games = mine.map((gm, i) => {
      const res = S.results[gm.id], home = gm.home === id;
      return { n: i + 1, day: gm.day, date: B3.calendar.iso(gm.day), home: home, opp: home ? gm.away : gm.home,
        rs: res ? res[home ? 1 : 0] : null, ra: res ? res[home ? 0 : 1] : null };
    });
    const extra = (S.extra || []).filter((x) => x.away === id || x.home === id).map((x) => {
      const res = S.results[x.id], home = x.home === id;
      return { day: x.day, date: B3.calendar.iso(x.day), home: home, opp: home ? x.away : x.home,
        rs: res ? res[home ? 1 : 0] : null, ra: res ? res[home ? 0 : 1] : null };
    });
    let played = 0;
    for (const g of games) if (g.rs !== null) played++;
    const nextIdx = mine.findIndex((gm) => !S.results[gm.id]);
    const next = nextIdx >= 0 ? gameInfo(L, S, id, mine[nextIdx], nextIdx + 1) : null;

    // Standings.
    const st = B3.season.standings(L, S);
    const lg = st.leagues.find((x) => x.id === t.league);
    const dv = lg.divisions.find((x) => x.id === t.division);
    const rank = dv.teams.findIndex((x) => x.id === id) + 1;
    const recent = (tid) => {
      const out = [];
      for (const gm of m.mine[tid] || []) {
        const res = S.results[gm.id];
        if (!res) continue;
        const h = gm.home === tid;
        out.push({ rs: res[h ? 1 : 0], ra: res[h ? 0 : 1] });
      }
      return out.slice(-10);
    };
    const division = dv.teams.map((row) => {
      const tm = team(L, row.id);
      return { id: row.id, city: tm.city, name: tm.name, W: row.W, L: row.L, pct: pctText(row.W, row.L), GB: row.GB,
        gb: row.GB ? half(row.GB) : '–', streak: streakText(row.streak), last10: last10(row.last10), recent: recent(row.id), me: row.id === id };
    });
    const divName = lg.name + ' ' + dv.name;
    const myRow = dv.teams[rank - 1];
    const words = placeWords(dv.teams, rank, divName);
    const wrow = lg.wild.findIndex((x) => x.id === id);
    const wild = wrow >= 0 ? { rank: wrow + 1, gb: -lg.wild[wrow].GB } : null; // + ahead of the third wild card

    // Today.
    let today;
    if (S.phase === 'done') today = { kind: 'over', text: 'The regular season is over.', game: null };
    else if (S.phase === 'tiebreak' || S.day >= S.days) {
      const inIt = !!(S.tb && S.tb.groups.some((gp) => !gp.done && ((gp.pool || []).indexOf(id) >= 0 || gp.champ === id)));
      today = { kind: inIt ? 'tiebreak' : 'waiting', text: inIt ? 'Tiebreaker game: your place in the postseason is at stake.' : 'Tiebreaker games decide the last places in the postseason.', game: null };
    } else if (next && next.day === S.day) today = { kind: 'game', text: (next.home ? 'vs ' : 'at ') + next.oppName, game: next };
    else if (brk.indexOf(S.day) >= 0) today = { kind: 'break', text: 'The All-Star break.', game: next };
    else if (next) today = { kind: 'off', text: 'An off day.', game: next };
    else today = { kind: 'waiting', text: 'Your season\'s games are done; the regular season ends ' + B3.calendar.label(S.days - 1, 'long') + '.', game: null };

    // The sims.
    const live = S.phase !== 'done';
    const inRegular = live && S.phase === 'regular' && S.day < S.days;
    const reaches = {
      today: live ? reach(L, S, id, (next && inRegular ? next.day : S.day) + 1) : null,
      week: inRegular ? reach(L, S, id, Math.min(S.day + 7, S.days)) : null,
      month: inRegular ? reach(L, S, id, Math.min(B3.calendar.monthLater(S.day), S.days)) : null,
      end: live ? reach(L, S, id, Infinity) : null
    };

    const dshow = S.day; // the morning's date (tiebreaker days follow on)
    const al = alerts(L, S, id);
    return {
      team: { id: t.id, city: t.city, name: t.name, full: t.full, colors: t.colors.slice() },
      phase: S.phase, day: S.day, date: B3.calendar.label(dshow, 'long'), dateShort: B3.calendar.label(dshow),
      record: { W: r.W, L: r.L, pct: pctText(r.W, r.L), streak: streakText(r.streak), last10: last10(r.last), RS: r.RS, RA: r.RA, diff: r.RS - r.RA },
      place: { rank: rank, ord: ord(rank), division: divName, gb: myRow.GB, text: words.text, short: words.short, wild: rank === 1 ? null : wild },
      today: today,
      number: next ? next.n : played,
      played: played, left: games.length - played,
      games: games, extra: extra,
      reach: reaches,
      alerts: al.length,
      alertParts: { injured: al.filter((a) => a.kind === 'injury').length, moves: al.filter((a) => a.kind === 'move').length },
      news: news(L, S),
      division: division,
      verdict: verdict(L, S, id)
    };
  }

  B3.home = { content: content, reach: reach, alerts: alerts, news: news, verdict: verdict, ord: ord, placeWords: placeWords,
    ALERT_DAYS: ALERT_DAYS, NEWS_DAYS: NEWS_DAYS, NEWS_MAX: NEWS_MAX, MILESTONES: MILESTONES };
})(typeof globalThis !== 'undefined' ? globalThis : this);
