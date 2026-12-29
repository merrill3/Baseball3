# Step 7b2z: Daring across plays. Told first (Dec 29, 2026; pushed before any number of this step is read)
Brief: `docs/overhaul/r24/07b2z-daring-across-plays.md`. Report: `state.md` 649. MLB only, 2024 to 2026, regular season. Nothing in `js/`.

## How each lean is read (Claude's defaults, set before reading)
- **A chance** is one play where the runner had a choice. **A try** is a go, safe or out. The three things kept apart: tried, put out trying, held.
- **The situation taken out:** the chance an average runner tries on that ball in that state, fitted on the other runners' plays only (five groups of runners; a runner is never in the fit that judges that runner). In it: where the ball went, how far, how hard and high, who fielded it, outs, the other bases, the score, the inning. **Not in it:** the runner's speed (taken out afterwards, as a second reading), the fielder's own arm, the club.
- **The lean** is on the log-odds: (tries less expected) over the sum of p(1-p). Its own error is one over the root of that sum. A play everybody goes on weighs almost nothing.
- **Corrected for noise:** the products of one runner's leans, each weighted by how much is known of it; a lean's own variance less its known error. Errors: whole runners (all their seasons together) drawn again. Years alone beside; the larger error used.
- **The control:** planted runners (known sizes, known links, the true counts of chances) read by the same reader before MLB's correlations are believed.
| Lean | Chance | Try | Who scored it |
|---|---|---|---|
| Grounder | 642's: man on second alone, under two out, an infielder's grounder | past second or put out going | Savant's words |
| First to third | man on first, second empty, a single | reached third or more, or out at third | Retrosheet's codes |
| Second to home | man on second, a single | scored, or out at home | the same |
| First to home | man on first, a double | scored, or out at home | the same |
| Tag from third | under two out, an outfielder's catch | scored, or out at home | the same |
| Tag from second | the same, man on second | reached third, or out there | the same |
| Steal | a plate appearance with the man on first and second open | stolen, caught or picked off going, of second | the same |
| Going mark | a pitch hit or fouled in that state, under two out, not on a full count | the pitch string's going mark | the same; no steal can be in it |
| Leads | Savant's feet off first and second at release | | Savant's tracking |

## Told
**Part 1, sizes** (one sd between runners, log-odds, beyond chance)
- The rebuild gives 642's 5,474 plays and 8.7 of 100 again: 9 in 10.
- Every play has some lean beyond chance; the steal's is by far the largest (1.0 or more), the grounder's next (.8 to .9), the hits' .4 to .7, the tag from third the smallest or not told from nothing.
- Speed takes a third or more off the hits' leans; off the grounder's under a tenth.

**Part 3, links** (corrected; in brackets with speed out)
- First to third with second to home: .6 or more (.4). Grounder with first to third: .3 (.2). Grounder with steal: .25 (.1). First to third with steal: .5 (.2). Going mark with steal: .8 (.7). Tag from second with first to third: .4 (.3).
- Sprint speed with steal .6, with first to third .6, second to home .5, grounder .2.
- Savant's extra-base runs with first to third: .6; with the grounder .2.
- Age: older goes less on every play; with steals -.3; mostly speed (under -.15 with speed out).
- Leads off first go with steals (.5) and hardly with the grounder (.1).
- Most cells' errors are .15 or more, so few pairs with the grounder will be told from nothing.

**Part 4, one or several**
- With speed out, one factor carries over half of what the leans share: 1 in 2. The steal and the going mark sit outside it with each other: 3 in 4.
- The steal's lean lasts from year to year (.8) and is a little the club's (two men of one club share under a tenth of its variance); a runner who changes clubs keeps most of it.

**Part 5, who isn't in it**
- Half the runner-seasons have under 5 chances on any one play but the steal. Regulars who are slow have fewer steal tries but as many chances on hits.
- After being put out on a play the same runner goes less next time: not told apart from nothing, 7 in 10.

**Part 6**
- What it will come to: a shared part and a part for each play; the steal kept apart, 3 in 5.

## Added after parts 1 to 4 were read once (told before the next numbers)
What I saw: the leans' links fall by half once speed is out, and hits and steals follow speed so closely (.87, .73) that a little noise left in sprint speed could still carry a link. Three more readings:
- **Speed's own noise out too** (`partial.py`): the partial link from the corrected numbers, with sprint speed's steadiness read from seasons one and two apart. Told: hits with steal falls from .41 to .2 to .3; grounder with hits stays .3 to .4.
- **The burst** (Savant's running splits, time over the first 30 ft, sprint speed out): goes with steals (.2 to .4), with the grounder not told from nothing.
- **Who isn't in it** (`missing.py`): links among regulars and among the rest, fast half and slow half, flat weights; the next chance after being put out. Told: the links hold within .15 of each other; after an out the runner goes no less, inside two errors.
