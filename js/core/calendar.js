// The calendar (M3 step 3.1 task 1, Session 45; docs/plan.md "Step 3.1"): the season's days as calendar dates. Logic file:
// no DOM.
//
//   B3.calendar.OPENING           the Opening Day date: { y: 2027, m: 3, d: 25 } (a Thursday, as B3.schedule's day 0)
//   B3.calendar.date(day)         { y, m (1-12), d, wd (0 Monday ... 6 Sunday) } of a season day (day 0 is Opening Day;
//                                 days past the schedule's last, such as tiebreaker days, follow on)
//   B3.calendar.iso(day)          '2027-03-25'
//   B3.calendar.label(day, form)  the date as text: 'short' (default) 'Thu, Mar 25'; 'md' 'Mar 25'; 'long'
//                                 'Thursday, March 25'; 'month' 'March'; 'full' 'Thursday, March 25, 2027'
//   B3.calendar.dayOf(when)       the season day of a date ('2027-04-01' or { y, m, d }); may be negative or past the season
//   B3.calendar.monthEnd(day)     the season day of the last day of day's calendar month
//   B3.calendar.monthLater(day)   the season day of the same date a month later (Jan 31 -> Feb 28); "Sim a month" plays every
//                                 day before it (Session 44's note: a month is the calendar month, through the same date next
//                                 month, rather than 30 days)
//   B3.calendar.firstPitch(day)   the local time of a game's first pitch that day: { min (minutes after midnight), label
//                                 ('7:05 PM') }: 7:05 PM on weeknights, 4:05 PM on Saturdays, 1:35 PM on Sundays (Claude's
//                                 default, Session 46, from the look proposals; every game of a day starts at its park's
//                                 local time)
//   B3.calendar.MONTHS, B3.calendar.WEEKDAYS
//
// Opening Day is Thursday, March 25, 2027 (Claude's default, Session 41; docs/plan.md "Step 3.1"); day n is March 25 + n. The
// All-Star break stays where the schedule puts it (days 109-112: Monday, July 12 to Thursday, July 15). The year is fixed
// until the offseason (M6) moves the calendar on.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
  const WEEKDAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  const OPENING = { y: 2027, m: 3, d: 25 };
  const DAY_MS = 86400000;
  const BASE = Date.UTC(OPENING.y, OPENING.m - 1, OPENING.d);

  function fail(msg) { throw new Error('B3.calendar: ' + msg); }
  function int(day) {
    if (typeof day !== 'number' || !isFinite(day) || Math.floor(day) !== day) fail('a season day must be a whole number, got ' + day);
    return day;
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }

  function date(day) {
    const t = new Date(BASE + int(day) * DAY_MS);
    return { y: t.getUTCFullYear(), m: t.getUTCMonth() + 1, d: t.getUTCDate(), wd: (t.getUTCDay() + 6) % 7 };
  }
  function iso(day) { const x = date(day); return x.y + '-' + pad(x.m) + '-' + pad(x.d); }

  function label(day, form) {
    const x = date(day), mon = MONTHS[x.m - 1], wd = WEEKDAYS[x.wd];
    switch (form || 'short') {
      case 'short': return wd.slice(0, 3) + ', ' + mon.slice(0, 3) + ' ' + x.d;
      case 'md': return mon.slice(0, 3) + ' ' + x.d;
      case 'long': return wd + ', ' + mon + ' ' + x.d;
      case 'month': return mon;
      case 'full': return wd + ', ' + mon + ' ' + x.d + ', ' + x.y;
      default: return fail('unknown label form ' + form);
    }
  }

  function dayOf(when) {
    let y, m, d;
    if (typeof when === 'string') {
      const k = /^(\d{4})-(\d{2})-(\d{2})$/.exec(when);
      if (!k) fail('a date is written 2027-04-01, got ' + when);
      y = +k[1]; m = +k[2]; d = +k[3];
    } else if (when && typeof when === 'object') { y = when.y; m = when.m; d = when.d; } else fail('dayOf needs a date');
    const t = Date.UTC(y, m - 1, d);
    if (new Date(t).getUTCDate() !== d) fail('no such date ' + y + '-' + m + '-' + d);
    return Math.round((t - BASE) / DAY_MS);
  }

  function lastOfMonth(y, m) { return new Date(Date.UTC(y, m, 0)).getUTCDate(); } // m 1-12
  function monthEnd(day) { const x = date(day); return dayOf({ y: x.y, m: x.m, d: lastOfMonth(x.y, x.m) }); }
  function monthLater(day) {
    const x = date(day), y = x.m === 12 ? x.y + 1 : x.y, m = x.m === 12 ? 1 : x.m + 1;
    return dayOf({ y: y, m: m, d: Math.min(x.d, lastOfMonth(y, m)) });
  }

  const PITCH = { 5: 16 * 60 + 5, 6: 13 * 60 + 35 }; // Saturday, Sunday; other days 7:05 PM
  function firstPitch(day) {
    const min = PITCH[date(day).wd] || 19 * 60 + 5, h = Math.floor(min / 60), m = min % 60;
    return { min: min, label: ((h + 11) % 12 + 1) + ':' + pad(m) + (h < 12 ? ' AM' : ' PM') };
  }

  B3.calendar = { OPENING: OPENING, MONTHS: MONTHS, WEEKDAYS: WEEKDAYS, date: date, iso: iso, label: label, dayOf: dayOf,
    monthEnd: monthEnd, monthLater: monthLater, firstPitch: firstPitch };
})(typeof globalThis !== 'undefined' ? globalThis : this);
