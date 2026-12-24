# Computer clubs and trends (roadmap C): the plan

*Being written in the owner's talk session, from Dec 24, 2026. Every line is labelled **owner's choice**, **Claude's default** or **suggested** (not decided). What was settled before this talk is in `docs/plan.md`, roadmap row C and backlog items 23 and 24.*

## How strong the best club gets
- **If the best computer club comes out too strong (110 wins almost every year), fix the game's rules, not the brain** (owner's choice, Dec 24). Its strength is a sign that something is too easy to exploit (trades, prices, the luxury tax); the hole is closed for everyone, the player included.
- **The other clubs' weaknesses can also be made smaller to compensate** (owner's choice, Dec 24: "We could lower the nerfs on the leagues other clubs").
- The yardstick (suggested): the Dodgers averaged about 102 wins over the six full seasons from 2019 to 2025 (106, 106, 111, 100, 98, 93; [LA Almanac](https://www.laalmanac.com/sports/sp06c.php)). How far above that is still fine is open.
- The limit on making other clubs smarter (suggested): the league's spread of wins must stay MLB's.

## Skill and luck in the front office
- **The owner wants to know how much of a front office's results is luck and how much is skill** (owner's request, Dec 24), and expects it to be hard: front offices come and go, careers are long, and our own data covers about six years.
- **What MLB research says** (both read at the source, Dec 24):
  - Pete Palmer: over a season, luck moves a club's record by about 6.4 wins (one standard deviation) and real differences between clubs by about 9 ([SABR](https://sabr.org/journal/article/calculating-skill-and-luck-in-major-league-baseball/)). The 9 holds everything: money, players already there, and the front office.
  - Lewis Pollis's 2014 thesis: one standard deviation of a general manager's skill at trades and free agency is worth up to 7.6 wins a year, 4.2 by the most conservative count; it says it can't fully separate skill from luck ([PDF](https://sabr.org/sites/default/files/Pollis-Lewis-If_You_Build_It-2014-04.pdf)).
  - *Claude's reading:* 7.6 is too high (it adds the two skills as if they always came together, and leaves almost no room for money or young players inside Palmer's 9). About **3 to 5 wins** is a sensible starting range. A judgment, not a finding.
- **How we measure it** (suggested), in two halves:
  - **In the game, exactly:** give one club a sharper front office, replay the same league many times with different luck, and compare. MLB can't rerun its winters; we can.
  - **Against MLB, by fingerprint:** from decades of standings, measure how wins spread and how long good clubs stay good (next year, after 3, 5 and 10 years). Measure the same in our league, and set the size of front-office skill where the two match. Front offices changing and long careers don't spoil it, because our league has both too.
  - **Its limit:** money, skill and young talent can leave a similar fingerprint. Money is pinned first from payrolls; what is left for skill is a range, not one number.

## Brains and money
- **The smartest front office at a small-market club makes a contender, not a giant** (owner's choice, Dec 24): about 90 wins year after year. The giant appears when a great front office has a rich club's money.

## How brains change (being discussed)
- MLB's pace: 146 people ran the other 29 clubs' baseball operations since Brian Cashman took over the Yankees before 1998 (MLB.com, [longest-tenured GMs](https://www.mlb.com/news/longest-tenured-mlb-general-managers); read in a search summary, page not opened, its date to check). *Claude's arithmetic:* about five years each, so roughly 4 or 5 changes a year across the league. A few stay for decades.
- **Suggested: front offices are people who move.** A small pool of invented executives, each carrying the same few settings (what they believe, how sharp, how patient) from club to club.
  - Let go after several years of winning less than the club's money should buy; hired away by a richer club after winning more; now and then retiring.
  - Five years is short enough for luck to mislead: a good one is sometimes let go, a poor one sometimes kept.
  - A new one inherits the roster and contracts, so the club changes over a few years, not overnight.
  - Cost: no new screen; one news line when it happens. The news names who came and went, never their habits.
- Other ways offered: a clock (each brain lasts some years, then a random new one); no people at all, the club's own settings drift.

## Open questions
- How far above 102 wins is acceptable.
- What "the same fog" means: in today's design ratings are exact and computer clubs see true ones (DESIGN.md section 5; `docs/gameplay/charter.md` section 3).
