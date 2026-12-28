# 7b2r5e, the score habit: the build sheet
**For a session that has read nothing else.** One new word in a lever that is already in `js/` (`BALL.clock`, off), and one number beside it moved by .02. *You aren't asked to choose a number.* (Dec 28, 2026. Rulings: `state.md` 580a, 600a. Report: 603. Gates written first: `plan.md`.)

## In plain words
MLB's runner on third is more careful when his side is **behind by 3 or more from the 4th inning on**: one run won't tie it, and an out costs a rally. He asks for **.18 s** more before he goes. Our runner asks the same at every score.

## Read this first
- 🚩 **Seasons can hardly see this habit; MLB's flies can.** It falls on 1 tag-up in 8 and changes about 1 decision in 20 of those. Gate E2 passes with the habit **and without it**. So a pass in seasons is no proof. The proofs are the asking itself (unit tests) and proof 3.
- 🚩 **The usual checksum can't see it.** `gametest.js 1000 7` gives the same with the habit and without. Use seed 8 (below).
- 🚩 **Three open questions are the architect's** (section 5). The build is the ruled form.

## What changes in `js/`
```
clock: { .., plate: 0.23, clean: 0.33, luck: 0.34, behind: { by: 3, from: 4, more: 0.18 } }     arms/h8.json
```
| Word | Value | What it is | If it isn't there |
|---|---|---|---|
| `behind` | **by 3, from inning 4, .18 s** | more a runner on third asks when his side is that far behind, that late | nothing |
| `plate` | **.23** (was .25) | more he asks at any score. It was sized on every fly, these included: with the habit on top they would count twice (.18 on 10.1 of 100 flies is .018; the reading itself gives .228 for the rest) | as before |

`tune.js` keeps `clock: null`. **One function, `ball.js` `tagupAsk`** (`clock83.py` holds the old and new lines): runner on third, `g.inning >= from`, the other side's score less his at least `by`. **No draw,** and nothing in `tagTimes`, `tagup` or `manager.js`. A runner on second is untouched.

## Proofs the builder must show (each seen on the scratch copy)
1. Checksums (`node tools/gametest.js 1000 SEED`; every rule check passed):

| | seed 7 | seed 8 |
|---|---|---|
| lever off | `7aa3cff8` | |
| `a8.json`, `g8.json` | `0798a1eb`, `eb4c1a9b` | `5dc8ff24` (`a8`) |
| `arms/h8.json` | `51818263` | **`3e9e5df1`** |
| `arms/h8-keep.json` (`a8` and the habit, `plate` left at .25) | `0798a1eb`, *the same as `a8`* | **`829c2fd5`** |
| `arms/h8-zero.json` (the habit at 0) | `0798a1eb` | |

2. **What he asks, seconds** (unit tests, `tools/tests/ball.test.js`):

| | none out | one out |
|---|---|---|
| tag-up home (`a8` today .407, .203) | **.387** | **.183** |
| ... behind by 3 or more, from the 4th | **.567** | **.363** |
| tag-up third, any score, unchanged | .293 | .449 |

   Also: behind by 2 in the 9th, behind by 3 in the 3rd, ahead by 5, tied: no habit. Home side and visitors alike. A clock without `behind` is as today. Asked twice, the same; no draw.
3. MLB's 4,508 flies through the built game's parts (`told.py`, last table):

| tries of 100 | behind by 3+, 4th on | every other score | all |
|---|---|---|---|
| **MLB** | **80.1** (luck 1.8) | **82.5** | **82.2** |
| `a8` | 84.4 | 82.2 | 82.4 |
| **`h8`** | **80.0** | **82.7** | **82.4** |
| the habit with `plate` left at .25 | 79.4 | 82.2 | 81.9 |

4. Seasons 104 to 107 with `arms/h8.json` file for file (`out/hashes-104-107.txt`). *`a8`'s from the patched copy are the old ones, all 32 files.*
5. `node tools/test.js`, `node tools/e2e/boot-check.js`.

## Gates (scratch, seeds 104 to 107; also what I tell for any later seasons)
| Gate | MLB | without (`a8`) | **`h8`** (error) | within | room, in errors | |
|---|---|---|---|---|---|---|
| E1 asks more at that score, read as MLB's is | +.18 | +.05 (.04) | **+.13** (.03) | .10 | 1.6 | pass |
| E2 tries, behind by 3+ from the 4th | 80.1 | 78.0 | **77.2** (2.0) | 6 | 1.6 | pass, *proves nothing* |
| E3 other scores: none out, one out | 79.9 83.5 | 78.7 82.8 | **79.4 83.0** (1.1 .6) | 5 | 4.2 7.0 | pass |
| E4 all tries less `a8` | 0 | | **+.2** (.3) | 1.5 | 4 | pass |
| A1 none out, one out | 79.3 83.5 | 78.1 82.4 | **78.5 82.5** | 5 | 4.2 6.6 | pass |
| A2 left center right | 79.6 88.3 77.4 | 80.1 88.3 74.1 | **79.5 88.6 75.3** | 6 | 6.2 6.8 3.9 | pass |
| A3 outs of tries | 2.3 | 2.2 | **2.2** | 2 | 8.6 | pass |
| A4; A5 third, none out | 39.2; 13.7 45.9 53.4 | 39.0; 12.5 48.9 54.0 | **38.7; 12.7 49.1 53.3** | 5; 6 | 5.8; 2.9 2.1 3.9 | pass |
| A6 hits less `a8` | 0 | | **+1.0 +.2 -.5** | 3 | 3.8 5.7 3.0 | pass |
| A7 less `a8`: singles, doubles, triples, double plays | 0 | | **-.011 -.001 -.004 +.004** | .06 .03 .012 .03 | 1.5 2.8 3.0 4.0 | pass |

**What could cancel:** the habit against the level of tries. Leave `plate` at .25 and every runner's tries fall .5 of 100, which would look like a small shortage at all scores. With .23 the level stays (+.2, and 82.4 on MLB's flies both ways).

## 5. For the architect
1. **Ahead by 3 or more: MLB's runner may ask more there too,** +.10 s (.04) on 2024-25, 2.8 points better for one more number. On 2026 +.07 (.06), .6 points. One size for both sides from the 4th (+.155) beats the ruled form by 2.3 points on 2024-25 and loses by 1.8 on 2026. *My plan's rule (2 points on 2024-25) would take it. I haven't: the ruling says no other score, 2026 doesn't back it, and it is the best of about 18 forms I looked at.* 580 read +.04 there against every fly; here it is against the scores within 2.
2. **Third too:** behind by 3+ from the 4th, MLB's runners on second go **2.9 of 100 less** (1.1) on the same fly; ours 0 (.4). Told, not built. It isn't why ours go too often with one out (33 against 27).
3. **The 4th inning can't be told from any inning** (.1 points on 2024-25; only 75 of MLB's flies are earlier). Dropping `from` is one word less.

## What the builder must not do
Move `plate` without `behind`, or `behind` without `plate`. Put the habit on third, on hits or on steals. Draw anything.
