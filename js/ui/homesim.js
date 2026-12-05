// Home's sim controls (M3 step 3.1 task 7, Session 46; owner's choice, Session 41: the sims live on Home only, in Today):
// Sim today, a week, a month, to a date (a popup), to the end; Stop; the progress; autosave (B3.franchise saves after every
// sim, at most every 4 s during a long one, and when the page is hidden). Every Home style uses these controls and restyles
// them; the style shows the progress from state().
//
//   B3.homeSim.state()          { running, kind, from (the day it started), to, total (your games in it), startPlayed,
//                               stopping }
//   B3.homeSim.run(kind, to)    plays every day before day `to` (Infinity: to the end, tiebreakers included); kind names the
//                               button ('today', 'week', 'month', 'date', 'end'). Promise of { stopped }
//   B3.homeSim.stop()           ends the sim after the current day
//   B3.homeSim.buttons(c, cls)  the sim buttons for Home's content c, in an element with class cls: each a button with
//                               data-sim (its kind) and data-act ('sim-today' ...); while a sim runs, Stop (data-act 'stop')
//                               and the others disabled; once the season is over, links to the final standings and leaders
//   B3.homeSim.datePicks(c)     Sim to a date's quick picks: [{ key, label, day }] (the days they play through)
//   B3.homeSim.dateSum(c, day)  what playing through `day` means: { games, home, road, off, day, label, text }
//   B3.homeSim.datePopup(c)     opens Sim to a date (a bottom sheet on phones, centered on desktops)
//
// Claude's defaults (Session 46): Stop acts on press (the page redraws as days are played, Session 44's note) and ends after
// the day being played; Sim to a date plays through the chosen day; its quick picks are the end of this series, the next off
// day, the day before the All-Star break, the end of this month and of next month, and the regular season's last day (each
// offered only while it is ahead and not the same day as one before it); the date field takes any day from today to the last.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, button } = B3.dom;

  let st = { running: false };
  const plural = (n, one, many) => n + ' ' + (n === 1 ? one : many || one + 's');

  function run(kind, to) {
    const F = B3.franchise.get();
    if (!F || B3.franchise.busy()) return Promise.resolve({ stopped: false, skipped: true });
    const c = B3.home.content(F.league, F.season);
    const r = B3.home.reach(F.league, F.season, null, to);
    st = { running: true, kind: kind, from: F.season.day, to: to, total: r.games, startPlayed: c.played + c.extra.filter((g) => g.rs !== null).length, stopping: false };
    return B3.franchise.sim(to).then((x) => { st = { running: false }; return x; }, (e) => { st = { running: false }; throw e; });
  }
  function stop() { if (st.running) { st.stopping = true; B3.franchise.stop(); } }

  function reachText(r) { return plural(r.games, 'game') + (r.lastLabel ? ' · through ' + r.lastLabel : ''); }

  function buttons(c, cls) {
    const box = el('div', cls || 'sims');
    const F = B3.franchise.get();
    if (c.today.kind === 'over') {
      const a = el('div', 'after');
      a.append(B3.dom.link('Final standings ›', '#/library/standings', 'btn go'), B3.dom.link('Season leaders ›', '#/library/leaders', 'btn'));
      box.append(a);
      return box;
    }
    const busy = st.running || (F && B3.franchise.busy());
    const add = (kind, label, r, extra) => {
      const b = button('', 'sim-' + kind, null, 'sim' + (extra ? ' ' + extra : ''));
      b.dataset.sim = kind;
      b.append(el('span', 'sim-label', label));
      if (r) b.append(el('small', null, reachText(r)));
      else if (kind === 'date') b.append(el('small', null, 'pick a day ›'));
      if (busy) b.disabled = true;
      box.append(b);
      return b;
    };
    if (st.running) {
      box.setAttribute('aria-busy', 'true');
      const s = button(st.stopping ? 'Stopping…' : 'Stop', 'stop', null, 'go stop');
      // Marked, not disabled, once pressed: a disabled button would drop the keyboard's focus.
      if (st.stopping) s.setAttribute('aria-disabled', 'true');
      // On press, since the page redraws as each day is played (Session 44's note).
      const doStop = (e) => { e.preventDefault(); stop(); s.setAttribute('aria-disabled', 'true'); s.textContent = 'Stopping…'; };
      s.addEventListener('pointerdown', doStop);
      s.addEventListener('click', doStop);
      box.append(s);
    } else if (c.reach.today) add('today', 'Sim today', c.reach.today, 'go');
    const r = c.reach;
    if (r.week) add('week', 'A week', r.week);
    if (r.month) add('month', 'A month', r.month);
    if (r.week) add('date', 'To a date', null);
    if (r.end) add('end', 'To the end', r.end);
    return box;
  }

  // ---- Sim to a date ----
  function datePicks(c) {
    const F = B3.franchise.get(), S = F.season, L = F.league;
    const last = S.days - 1, today = S.day;
    const out = [];
    const add = (key, label, day) => {
      if (day === null || day === undefined || day < today || day > last) return;
      if (out.some((x) => x.day === day)) return;
      out.push({ key: key, label: label, day: day });
    };
    const g = c.today.game;
    if (g) {
      // The end of this series: the last day of the series your next game belongs to.
      const mine = c.games.filter((x) => x.day >= g.day);
      let end = g.day;
      for (let i = 1; i < mine.length && i < g.series.of - g.series.game + 1; i++) end = mine[i].day;
      add('series', 'End of this series', end);
      // The next off day: the first day with no game of yours after your next game (on an off day, not today itself,
      // which would sim nothing).
      const busy = {};
      for (const x of c.games) busy[x.day] = true;
      let off = g.day;
      while (off <= last && busy[off]) off++;
      add('off', 'Next off day', off <= last ? off : null);
    }
    const brk = L.schedule.breakDays || [];
    if (brk.length) add('break', 'The All-Star break', brk[0] - 1);
    const me = B3.calendar.monthEnd(today);
    add('month', 'End of ' + B3.calendar.label(today, 'month'), Math.min(me, last));
    if (me < last) add('next', 'End of ' + B3.calendar.label(me + 1, 'month'), Math.min(B3.calendar.monthEnd(me + 1), last));
    add('last', 'The last day', last);
    return out;
  }

  function dateSum(c, day) {
    const F = B3.franchise.get(), S = F.season;
    const mine = c.games.filter((g) => g.day >= S.day && g.day <= day && g.rs === null);
    const home = mine.filter((g) => g.home).length;
    const off = (day - S.day + 1) - mine.length;
    const brk = F.league.schedule.breakDays || [];
    const after = day === brk[0] - 1 ? ' Then the All-Star break (four days).' : day === S.days - 1 ? ' That is the end of the regular season.' : '';
    return { games: mine.length, home: home, road: mine.length - home, off: off, day: day, label: B3.calendar.label(day, 'long'),
      text: plural(mine.length, 'game') + ' (' + home + ' at home, ' + (mine.length - home) + ' on the road)' + (off > 0 ? ' and ' + plural(off, 'off day') : '') + '.' + after };
  }

  function datePopup(c) {
    const F = B3.franchise.get();
    if (!F || B3.franchise.busy()) return;
    const S = F.season, last = S.days - 1;
    const picks = datePicks(c);
    let pick = picks.length ? picks[0].day : last;
    const style = B3.look.style();
    B3.popup.open({
      title: 'Sim to a date', wide: true,
      build: (body, p) => {
        p.el.classList.add('wide');
        const pic = el('div', 'date-band');
        const opts = el('div', 'date-opts');
        const field = el('label', 'date-pick');
        const input = el('input');
        input.type = 'date';
        input.min = B3.calendar.iso(S.day);
        input.max = B3.calendar.iso(last);
        input.dataset.act = 'date-input';
        field.append(el('span', null, 'Or pick a day'), input);
        const sum = el('p', 'date-sum');
        const row = el('div', 'popup-actions');
        const go = button('', 'date-go', null, 'primary');
        row.append(button('Cancel', 'no', () => p.close(false)), go);
        body.append(pic, opts, field, sum, row);
        const btns = picks.map((x) => {
          const b = button('', 'date-' + x.key, () => { pick = x.day; draw(); }, 'date-opt');
          b.append(el('span', null, x.label), el('small', null, B3.calendar.label(x.day)));
          opts.append(b);
          return [b, x];
        });
        input.addEventListener('change', () => {
          let d;
          try { d = B3.calendar.dayOf(input.value); } catch (e) { return; }
          if (d >= S.day && d <= last) { pick = d; draw(); }
        });
        go.addEventListener('click', () => {
          const to = pick + 1;
          B3.popup.closeAllThen(() => {
            B3.shell.say('');
            run('date', to).then((x) => { if (x.stopped) B3.shell.say('Stopped. Saved.'); }, (e) => B3.shell.say(e && e.message ? e.message : String(e), true));
          });
        });
        function draw() {
          for (const [b, x] of btns) b.setAttribute('aria-pressed', x.day === pick ? 'true' : 'false');
          input.value = B3.calendar.iso(pick);
          const s = dateSum(c, pick);
          sum.replaceChildren('Through ', el('b', null, s.label), ': ', el('b', null, plural(s.games, 'game')), ' ' + s.text.replace(/^\d+ games? /, ''));
          go.textContent = s.games ? 'Sim ' + plural(s.games, 'game') : 'Sim ' + plural(pick - S.day + 1, 'day');
          if (style && style.preview) style.preview(pic, c, S.day, pick);
        }
        // Drawn once the popup is in the page (the picture needs its width).
        setTimeout(draw, 0);
        draw();
      }
    });
  }

  // The sim is over before its promise settles: the pages that redraw on 'simEnd' see it over (this runs first: it subscribed
  // before any page).
  B3.franchise.on((kind) => { if (kind === 'simEnd') st = { running: false }; });

  B3.homeSim = { state: () => Object.assign({}, st), run: run, stop: stop, buttons: buttons, datePicks: datePicks, dateSum: dateSum, datePopup: datePopup };
})(typeof globalThis !== 'undefined' ? globalThis : this);
