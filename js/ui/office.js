// The Front Office's placeholder (M3 step 3.3 task 10, Session 59; the page map is docs/look/improve/notes.md, Session 52, and
// Finances' is docs/look/finances/notes.md, Session 56). Owner's choices: the tab renamed Front Office ("Office" on phones);
// Finances folds into it (four tabs). Every wording and layout here is Claude's default: the page bar, a line a page saying
// what it holds and when it comes, the Calendar chip with the days to the trade deadline.
//
//   #/office                       the overview: what each page will hold and when it comes
//   #/office/<page>                trades, free-agency, draft, development: the page's line
//   #/office/finances[/<view>]     Finances, with its switch (Overview · Contracts · League), a line each (M7.1)
//   #/improve, #/finances[/...]    old addresses: sent on to #/office and #/office/finances[/...] (the router's `to`)
//   B3.office.PAGES, .FIN, .deadline(S)  the page bar's pages, Finances' views, the trade deadline's season day
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const { el, link, h } = B3.dom;

  const PAGES = [
    { k: '', name: 'Overview', when: 'M7', line: 'Which way to go this season (sell, hold or buy), what you can\'t fix from inside, who could fix it, the year\'s key dates and your contracts.' },
    { k: 'trades', name: 'Trades', when: 'M7', line: 'The trade desk: pick a team, put players on both sides, see each side\'s value and their answer with a reason. Offers from CPU teams, your trade block, and CPU teams trading with each other. The deadline is July 31.' },
    { k: 'free-agency', name: 'Free agency', when: 'M7', line: 'The market, day by day on the offseason calendar (M6): every free agent with his asking price and how many teams are in, your offers, and the day\'s signings.' },
    { k: 'draft', name: 'Draft', when: 'M7', line: 'The draft at the All-Star break: the class with your scouts\' ranking, your picks and the draft room. Draftees join your Prospects.' },
    { k: 'development', name: 'Development', when: 'M6', line: 'How your players grow: your prospects, your big-leaguers\' outlook and what you can ask of them, retirements and farewell seasons.' },
    { k: 'finances', name: 'Finances', when: 'M7.1', line: 'The books: payroll against your budget, what you owe in the years ahead, every contract, and the league\'s payrolls.' }
  ];
  const FIN = [
    { k: '', name: 'Overview', line: 'This season\'s payroll, budget and room; the years ahead; your biggest contracts; the league\'s payrolls. Your budget follows your market: small markets can\'t pass it, big markets may and pay a luxury tax.' },
    { k: 'contracts', name: 'Contracts', line: 'Every contract in your organization: the 26, the injured list, the reserves and released players still being paid, each season\'s salary to free agency.' },
    { k: 'league', name: 'League', line: 'Every team\'s market, budget, payroll, room, record and payroll per win.' }
  ];
  const WHEN = { M6: 'Comes in M6, with the offseason', M7: 'Comes in M7', 'M7.1': 'Comes in M7.1' };

  // The trade deadline: July 31 of the season's year (DESIGN.md section 9; Claude's default for the placeholder's chip).
  function deadline() { return B3.calendar.dayOf({ y: B3.calendar.date(0).y, m: 7, d: 31 }); }
  function chipText(S) {
    if (S.phase === 'done' || S.phase === 'tiebreak' || S.day >= S.days) return 'Season over';
    const n = deadline() - S.day;
    return n > 1 ? 'Deadline in ' + n + ' days' : n === 1 ? 'Deadline tomorrow' : n === 0 ? 'Deadline today' : 'Deadline passed';
  }

  // The page bar (every Front Office page) and the Calendar chip beside it. The chip isn't a link until the offseason
  // calendar is built (M6): Claude's default, so no address leads nowhere.
  function bar(cur) {
    const F = B3.franchise.get();
    const wrap = el('div', 'fo-top');
    const nav = el('nav', 'lib-bar fo-bar');
    nav.setAttribute('aria-label', 'Front Office');
    for (const p of PAGES) {
      const a = link(p.name, '#/office' + (p.k ? '/' + p.k : ''), 'lib-bar-a');
      if (p.k === cur) a.setAttribute('aria-current', 'page');
      nav.append(a);
    }
    const cal = el('div', 'fo-cal');
    cal.append(el('span', 'fo-cal-k', 'Calendar'), el('span', 'fo-cal-v', chipText(F.season)));
    cal.title = 'The trade deadline is July 31. The offseason calendar opens here in M6.';
    wrap.append(nav, cal);
    // Keep the current page in view in the bar (phones scroll it sideways), as the Library's bar does.
    const lit = nav.querySelector('[aria-current]');
    if (lit && cur) setTimeout(() => {
      if (lit.isConnected) nav.scrollLeft = Math.max(0, nav.scrollLeft + lit.getBoundingClientRect().left - nav.getBoundingClientRect().left - 24);
    }, 0);
    return wrap;
  }

  function when(k) { return el('span', 'fo-when', k); }

  function overview(view) {
    const F = B3.franchise.get(), t = F.league.byId(F.season.user);
    const body = B3.paper.page(view, 'Front Office', 'The ' + t.full + ': trades, free agency, the draft, development and the books.');
    body.classList.add('fo');
    body.append(bar(''));
    const c = B3.paper.card('fo-plan', 'What comes here');
    c.append(el('p', 'note', 'The Front Office is a placeholder for now: each page below says what it will hold and when it comes. Lineups, call-ups and send-downs are in Manage Team.'));
    const ul = el('ul', 'list fo-list');
    for (const p of PAGES) {
      const li = el('li');
      const head = el('div', 'fo-li-head');
      head.append(p.k ? link(p.name, '#/office/' + p.k, 'fo-li-name') : el('strong', 'fo-li-name', p.name), when(p.when));
      li.append(head, el('p', null, p.line));
      ul.append(li);
    }
    c.append(ul);
    body.append(c);
  }

  function sub(view, p, route) {
    const body = B3.paper.page(view, p.name, null, { crumb: ['Front Office ›', '#/office'] });
    body.classList.add('fo');
    body.append(bar(p.k));
    if (p.k === 'finances') return finances(body, route.parts[1] || '');
    const c = B3.paper.card('fo-plan');
    c.append(h('p', { class: 'fo-li-head' }, el('strong', null, WHEN[p.when]), when(p.when)), el('p', null, p.line));
    body.append(c);
  }

  function finances(body, k) {
    const v = FIN.find((x) => x.k === k) || FIN[0];
    const sw = el('nav', 'fo-switch');
    sw.setAttribute('aria-label', 'Finances');
    for (const x of FIN) {
      const a = link(x.name, '#/office/finances' + (x.k ? '/' + x.k : ''));
      if (x === v) a.setAttribute('aria-current', 'page');
      sw.append(a);
    }
    body.append(sw);
    const c = B3.paper.card('fo-plan');
    c.append(h('p', { class: 'fo-li-head' }, el('strong', null, v.name === 'Overview' ? 'Finances' : v.name), when('M7.1')),
      el('p', null, v.line), el('p', 'note', 'Comes in M7.1, with contracts on every player. Trades, signings, extensions and releases stay on the Front Office\'s other pages.'));
    body.append(c);
  }

  B3.router.page('office', {
    title: 'Front Office', tab: 'office',
    render: (view, route) => {
      const p = PAGES.find((x) => x.k && x.k === route.parts[0]);
      if (p) sub(view, p, route); else overview(view);
    }
  });
  // Old links (Claude's default): Improve Team's and Finances' addresses go on to the new ones.
  B3.router.page('improve', { to: () => '#/office' });
  B3.router.page('finances', { to: (r) => '#/office/finances' + (r.parts.length ? '/' + r.parts.map(encodeURIComponent).join('/') : '') });

  B3.office = { PAGES: PAGES, FIN: FIN, deadline: deadline };
})(typeof globalThis !== 'undefined' ? globalThis : this);
