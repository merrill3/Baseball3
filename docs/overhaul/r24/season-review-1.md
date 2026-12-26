# The first season review (the brief)

*Dec 26, 2026; the architect, session 3. What it reads is the owner's choice (504c, 504d); how it is read is Claude's default. Report 518. It measures and changes nothing: no `js/`, no numbers. It starts when the second port (517) is merged.*

**The question:** reading 32 whole seasons as a fan would, what has MLB never seen, and what does MLB have that we never show?
**Read:** `state.md` 504c, 504d, 516a, 517, 517a, 517b; `r24arch/wide.py`, `whole.py`, `airsplit.py`, `r24-rule2/`.
**Seasons:** 505 to 536 from `js/` as it is, once, no trial tools. MLB: 2021 to 2026, each season apart, so that MLB's own swings from year to year are the ruler. The game's own schedule, 162 games. **MLB's side:** what the pitch files hold first (`rule`'s caches; every plate appearance is in them), then the caches from MLB's own stats service, then Baseball-Reference's and FanGraphs' season pages if they let you read them. A number with no source is left blank, never written from memory.

## Read, each as a whole list or spread, never only an average
1. **The leaderboard page:** first, tenth, median and last place for the usual hitting and pitching numbers (average, on-base, slugging, homers, doubles, steals, strikeouts, walks; earned runs, innings, strikeouts, homers allowed, saves). How many .300 hitters, 40-homer hitters, 200-strikeout pitchers, starters under 3.00.
2. **Clubs:** wins from first to last; runs for and against; wins above and below what runs say.
3. **Games:** scores as a whole spread; one-run games, blowouts, extra innings, shutouts, no-hitters, comebacks; best and worst single games; winning and losing streaks.
4. **Break it on purpose:** a club of all power, one of all contact, nine speedsters, all gloves; steal every chance, pull the starter after two innings. 200 games or more each, against an average club. Anything silly that would win 110 of 162 is a hole (504d).
5. **Skill or luck:** the same league twice with other seeds: how much of a player's line repeats, by number. MLB's repeat from year to year also holds real change, so ours should be a little higher.
5b. **Regulars and the bench** (517a point 4, 517b): already found, playing time follows hitting in MLB and hardly in ours, while ratings separate regulars as well as MLB's do. Finish it: how well our lineups follow ratings and gloves; days off and injuries (regulars take 33 % of plate appearances in both, but our bench has too few hitters); the same for starters by innings and relievers by role. Read on-base, slugging and wOBA beside average, always.
6. **Situations:** bases empty or not, two outs, late and close, times through the order, by count.
7. **Matchups:** hitters in four groups against pitchers in four groups: strikeouts, walks, homers, hits on balls in play in all sixteen.
8. **Whole curves, once more** (`whole.py --where`), `wide.py`, and **the big test read as a rehearsal** on these same seasons. *The unplayed 353 to 400 and 425 to 472 stay for the judge.*
9. **Real or fake:** 20 nameless season lines, 10 of MLB's and 10 of ours, picked by a draw and not by looks: hitters and pitchers, same columns, same rounding. The key goes in its own file (`out/real-or-fake-key.md`), never in the report. MLB lines without names, clubs or years.

## How it is told
**One list, worst first:** what a fan would notice, how far out it is in MLB's own year-to-year steps, the likely cause, and the step that owns it (`map.md`) or "nobody". A cause is *found* or *guessed*, and says which. Then what is right, in a few lines. Anything MLB can't answer (item 4) comes to me as a question for the owner.
**Limits:** scripts of about a minute, 4 processes; push before each long run. No sub-agents. Montreal: its own games are left out of any reading by park; it plays on in the league.
**The report:** short and plain; tables in files. No model names.
