# R2.4 step 4e: two manager faults, the dry bullpen and the DH (the brief)

*Dec 26, 2026; the architect, session 3; Claude's defaults. **Ships in `js/`.** Report 519. Branch `claude/r24-04e-1`.*

**The question:** can a club always get through a game without a pitcher left in to walk 20, and does the best spare bat get the DH spot, with the league's totals unmoved?
**Read:** `CLAUDE.md`, `state.md` 518 and 518a; `js/core/manager.js` (`change`, `done`, `pickReliever`), `staff.js` (`gameTeam`, `jobCheck`, `hitValue`, the shuttle); `tools/lib/audit/r24-review1/drypen.js`.

## What is wrong
1. **`change` returns nothing when the bullpen is empty,** so the last pitcher finishes, however tired. Season 501: 166 team games empty it; one pitcher threw 176 pitches, walked 22 and gave up 19. Season 528: 306 pitches, 40 walks, 50 runs. Some games also start with only 3 or 4 relievers ready (192 of 4,860).
2. **`jobCheck` skips the DH** ("each position but DH"), so whoever got the job first keeps it: in 15 of 30 clubs a bench bat is truly better.

**MLB, 2024 to 2026 (a season):** the most pitches by anyone in a game 118 to 126; the most walks 7 or 8; relief outings over 50, 60, 75, 90 pitches: 326 to 458, 164 to 286, 59 to 120, 17 to 29; seven or more pitchers used in 185 to 210 team games, nine or more in 4 to 6. A position player pitches in 76 to 133 team games.

## Build (small, in this order)
1. **A bullpen that is running low lasts.** With few arms left for the innings left, a reliever stays in longer (toward MLB's long outings above) instead of leaving after his role's inning.
2. **When it is empty anyway,** the last pitcher comes out at a tiredness limit and the least tired of the club's resting arms comes in, at a cost he carries to the next days. Never someone for whom it would be a third day in a row; then the last one goes on.
3. **A club that starts a day with too few ready arms** uses the shuttle first, inside its rules.
4. **The DH joins the weekly job check,** judged by `hitValue`, with the same kind of margin as the others.
*No position player pitches: parked for the owner. The user's own lineups and calls stay the user's.* `state.bullpen` and a user's `change` choice must still work; an emergency arm must be a legal answer in `game.js` and in the log check.

## Gates (spent seasons 501 to 504, before and after, paired)
- No pitcher over 126 pitches or 9 walks in a game, but for at most one a season; no more than MLB's count of relief outings over 75 and 90 pitches.
- A bench bat truly better than the DH: 5 clubs or fewer of 30, on average.
- Runs, homers, walks, strikeouts a team game within 1 % of before; saves, starters' innings and relievers used a game as before; injuries within 5 %.
- `node tools/test.js`, `gametest.js 1000 7`, `seasontest.js` and the boot check pass. A new game check: no pitcher past the limit while an arm is there. Give the new checksum.
**Stop and write to me** if the totals move more than that, or if it needs the after-R bullpen pass (more pitchers used, closers changing jobs): name it and leave it.
**Not here:** computer managers judging by results, pinch hitters, mop-up roles, ratings, contact.
**The report:** verdict first, before and after beside MLB, what failed, your defaults, what isn't verified, next prompt. Short and plain. No model names; players are "they".
