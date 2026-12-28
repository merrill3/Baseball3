# 7b2g1m: the build sheet for the working bat, m9

Owner's choice (581b, Dec 28, 2026): build m9 as the working bat. It goes behind a lever, off by default, and is recorded as **not passed, far better, with named misses**. This sheet stands alone. Report: `state.md` 586. *Everything here was run on a scratch copy outside the repository. `js/` is untouched.*

> 🚩 **Corrected Dec 28, 2026, after the build began. `m9.patch` has a fault, found by the builder:** `inputs` in `tune.js` keeps only the names listed in the placeholder `PIT`, and `usual` isn't one. So no pitcher carried `pit.usual` into a game, and every gap was measured from `pit.velo`. I checked my own season: 0 of 613 pitchers had it.
> - **Use the builder's branch (`claude/r24-07b2g1n`), not this patch.** With the mend, m9's checksum should be `02534c8c`, not `a2292052` (rerun by me).
> - **Part 5's told numbers were written again from the mended build,** before seeds 567 to 572 were read.
> - **Proof 3 couldn't see it,** because `proof.js` set `usual` by hand. It now goes through the game's own `inputs`, stops if `usual` is lost, and passes on the mended build. The bench numbers in part 4 don't use the patch and stand.

**Read first**
1. **The code is written and proven: `m9.patch` in this folder.** Apply it, add the tests in part 3, run the read in part 5.
   - On 200,000 of MLB's pitches it gives the bench's m9 swing by swing: 99.99 of 100 end the same way (`out/proof.txt`).
   - With the lever off, `gametest.js 1000 7` prints `7aa3cff8`.
2. 🚩 **In our own seasons m9 fails about 10 of the 60 pair gates, not the bench's 2 to 5.** Today's bat (r1) fails 30 on the same seeds. The bench swings at MLB's pitches and the game at ours. The code is the same, so the difference is our pitches.
3. 🚩 **Homers rise from 1.20 to 1.31 a team-game** (510c's check: 1.10 to 1.19), and runs by about .09. Part 4 says why.
4. **One number isn't the bench's, by an earlier ruling** (notes after 564 and 568a): the left-hander number is .13, our own league's, not MLB's 1.44.

## 1. What changes, rule by rule
Lines are `js/core/pitch.js` at `6d431557` unless another file is named. "Fitted in 572" means m8's point (`r24-07b2g1b/out/door-m8.json`), fitted there with the rest held; the section beside it is where the rule itself was found.

**A. When he swings (`cpuTiming`, l.626)**
Today he times the fastball unless he reads the pitch, so how early he is depends on the read. The error is a normal around that, in whole ms, with late errors softened.
m9 (`TIMING.off`, new `offTiming`) sets him for the pitcher's usual fastballs. The read no longer moves his timing. It still moves his swing choice (`look`) and where he aims (`expect`).

| Part | Number | Sized in |
|---|---|---|
| `gap`: mph under his usual fastball | -4 0 3 6 11 17 | 547 |
| `mid`: ms at each gap (+ late) | 24.5336 11.2539 1.2941 -12.3282 -23.514 -43.6253 | 547, fitted in 572 |
| `sd`: ms at each gap, x his own spread and what he has seen of the pitcher | 16.7577 16.7577 17.4558 18.1539 19.3173 20.7135 | 547, fitted in 572 |
| `late`: ms for each ms this fastball makes him late | .3131 | 547, fitted in 572 |
| `left`: mph a left-hander's fastball counts more | **.13** (bench 1.44) | 562; .13 by the notes after 564 |
| `up`: ms an inch of rise over 8 [near the fastball, 6.5 mph under] | -.4779, -.6512 | 547b, 558, fitted in 572 |
| `toward`: ms an inch of break toward him | .5663, .0785 | the same |
| `side`: ms a foot of release toward his side | -2.5665, -1.1289 | the same |
| `angle`, `bend`, `slow`: the ball's sideways angle, x feet inside | 1.42, .0992, .095 | 568, 572 |
| `change`: ms on change-ups and splitters | -7.1632 | 547b, fitted in 572 |
| `count`: x today's `wait`, by [fastballs, cutters, breaking, offspeed] | 1.217 1.183 .959 1.5 | **581** (m8: 1.6156 for all) |
| `keep`: ms that hold each class's own middle | -.126 -.271 .287 .055 | **581** |

**B. What bad timing costs the reach (`resolve`, l.518: `L.at[i]`, `L.cost[i]`)**
Today there is one center and one cost for fastballs and one for slow pitches. In m9 the center is one number and the early side's cost goes by gap. `late` (who swings, 4b10f) still multiplies it.

| Part | Number | Sized in |
|---|---|---|
| `at` | -20.1114 | 547, fitted in 572 |
| `early`, at each gap | 9.7787 9.7787 16.7771 23.7754 18.0371 11.1511 | the same |
| `lateCost` | 2.4195 | the same |
| `TYPE.*.reach` FF SI FC SL ST CU CH FS (`tune.js` l.714) | 1.92199 2.24395 1.76665 .77125 .98115 .82269 .81227 .84680 (today 1.4755 1.5379 1.349 .8524 1.0317 .852 .7951 .9776) | the same |
| `SWING.veloSd` (`tune.js` l.795) | 8.6208 (3.6) | the same |

**C. Where it is met (`resolve`: `front`, `meets`, l.525 to 534)**

| Lever | m9 (r1) | Sized in |
|---|---|---|
| `SWING.along.reach.pow`: does a ms count for fewer inches on a slower pitch | 0 (.8857) | 547 |
| `SWING.along.reach.inside`: inches a foot inside | 4.409 (1.9935) | 572 |
| `SWING.along.reach.low` | 1 (.3652) | 547 |
| `SWING.hit.deep`: FF and SI; all others | 2.8089; 5.3824 (by type, 2.8 to 8.7) | 547, fitted in 572 |
| `SWING.along.per`, `at`, `foot`: where along the bat | .37612, 35.6087, 10.61853 (.753, 36.3, 9.71) | 547, fitted in 572; read in 578 |

**D. How the bat points and climbs (`points` l.535, `climb` l.550; `SWING.bat`)**
r1 has no `SWING.bat`; its direction comes from `SWING.steer` alone. 546 built the lever and m9 uses it with its by-type tables all at 0. The last four rows are new code.

| Part | Number | Sized in |
|---|---|---|
| `ms`, `pow`; `same`, `other`, `left` | 1, 0; all 0 | 547 |
| `per` x (mph / 88) to the `fast` | 1.513, **.21** | 554; **.21 in 581** (m8 .55) |
| `foot`, `up`, `mean`, `sd`, `lean` | 3.03, -.99, -1.0812, 3.1, 1.2 | 554 (`mean` fitted in 572; `sd`, `lean` 547b) |
| `climb`: `at`, `per`, `up`, `foot`, `noise` | 9.5155, .892, 2.34, -1.86, 0 | 554 (`at` fitted in 572) |
| **`rise`**: degrees by inches of rise; `climb` an inch over 6 | -14.8 -5.8 9.4 18.6 gives -1.96 -1.41 .03 1.45; .077 | 554 |
| **`side`**: the turn an inch, a share more a foot inside [fastballs, cutters, slow] | .1705 .1243 .0859 | 564, by class 572 |
| **`high`**: the same, a foot over 2.4 | .1289 .1262 .1031 | 568, by class 572 |
| **`tie`**: climb x the bat's own draw of direction | .59 | 547b |

**E. The exit speed's level**

| Lever | m9 (r1) | Sized in |
|---|---|---|
| `SWING.hit.top` | 1.027566 (1.0319) | 554, fitted in 572 |
| `SWING.hit.keep`, second and fourth numbers | 1.52908, 1.675849 (1.469, 1.61) | the same |

**The same in both:** `SWING.steer`, `hit.broad`, `graze`, `whole`, `slip`, `edge` and `off`; the pitch speeds; `RATE.deal`. *The bench ran on v3's hitters. r1 is v3 with the hidden draws dealt by league and five small pitch-speed numbers moved. Part 4 uses r1's hitters.*

🚩 **Not in the game, ever:** the camera's scatter (3.8 and 3.6 degrees) and the stance (3.1 in). They are how MLB's instrument reads a swing. `read.py` adds them when it compares. In the ball's physics they would be a fault.

## 2. The levers
| Lever | Where | Default |
|---|---|---|
| `TIMING.off` | `js/core/tune.js`, after `wait` | `null` |
| `SWING.bat`'s `rise`, `side`, `high`, `tie` | the same file, comment above `bat: null` | left out, so 546's arms play as before |
| `pit.usual` | `js/core/ratings.js`, after `pit.putAway` | only worked out with `TIMING.off` on |

- The comments are in the patch. **`arms/m9.json` is r1 with the working bat on.** `7b2g1n` in the comments is my guess at your step's name; change it to the real one.
- **`pit.usual`** is his four-seamer and sinker, weighted by how often he throws each. The bench used each pitcher's season average of the two. *(The .18 mph once given here compared `pit.velo`, not `usual`: wrong.)* *Don't use `fastball()` for this:* it is the four-seamer alone and moves with the day and with fatigue.

## 3. Proofs to show
1. **Lever off:** `node tools/gametest.js 1000 7` prints `7aa3cff8`.
2. **Lever on, the game's rules:** `node tools/lib/audit/r24-07b2g1m/gameson.js tools/lib/audit/r24-07b2g1m/arms/m9.json` prints `checksum 02534c8c; problems 0`. With r1: `c8aedf25`.
3. **Lever on, the bench's m9:** `proof.py` (needs MLB's files and `dump-v3.json`; commands in part 7).
   - Same end on 99.99 of 100 swings.
   - 99 of 100 apart by no more than: timing .005 ms, place .003 in, direction .004 degrees, climb 0, exit speed .1 mph, launch .1.
   - *It sets `left` to 1.44, because those are MLB's pitches.*
4. **The table of touched balls:** `out/bench.txt`, last block. Direction, place, off-center and exit speed at 10 25 50 75 90, by kind and pair, with how far one draw of 100,000 moves, then r1 and MLB. It is there for reading. Proof 3 is stronger, since it compares each swing.
5. **New unit tests:**
   - `TIMING.off` null: `cpuTiming` gives today's number and leaves the rng in the same state, on 1,000 pitches.
   - On: the middle for a plain pitch (0-0, no break, rise 8, over the plate) is `mid` at each gap, less the count's part, within .5 ms over 20,000 draws.
   - On: `p.read` true or false gives the same timing for the same draw.
   - On: a left-handed hitter against a left-hander, with x, hx and rx mirrored, gets the right-handed pair's timing less `left`'s part. *My first try had the release's sign wrong, and only proof 3 caught it.*
   - `pit.usual`: a sinkerballer's sits at his sinker's speed; a pitcher with neither fastball gets `pit.velo`; absent with the lever off.
   - `SWING.bat` without `rise`, `side`, `high` and `tie` (546's `a.json`) plays as before, by checksum.
   - `tie`: with everything else held, one degree of the bat's own draw moves the climb .59.
6. `node tools/test.js` and `node tools/e2e/boot-check.js`. On the scratch copy the 391 existing tests all pass with the patch in and the lever off.

## 4. What else m9 moves against r1
**On the bench** (MLB's 2024 and 2025 pitches, 6 draws of 100,000; `out/bench.txt`. 2026 agrees: `out/bench26.txt`)

| Of 100 swings | FF | SI | FC | SL | ST | CU | CH | FS | All |
|---|---|---|---|---|---|---|---|---|---|
| Missed: MLB | 22.0 | 13.8 | 23.1 | 33.7 | 31.7 | 31.9 | 31.2 | 34.6 | 25.5 |
| ... r1 | 23.3 | 14.5 | 23.6 | 35.4 | 32.0 | 35.9 | 30.3 | 30.6 | 26.4 |
| ... **m9** | 21.9 | 14.3 | 23.4 | 33.7 | 31.9 | 32.1 | 31.7 | 33.5 | **25.6** |
| Foul, m9 less r1 | -1.1 | -2.2 | -.8 | +.3 | +.8 | +2.4 | +1.5 | +.3 | -.3 |
| Fair, m9 less r1 | +2.5 | +2.4 | +1.0 | +1.3 | -.7 | +1.4 | -2.9 | -3.2 | +1.1 |
| Squared up of 100 fair: MLB | 72.0 | 65.1 | 62.0 | 63.7 | 60.8 | 67.7 | 58.9 | 61.3 | 65.8 |
| ... r1 | 70.1 | 68.0 | 68.9 | 67.6 | 63.9 | 63.7 | 63.3 | 65.4 | 67.4 |
| ... **m9** | 73.9 | 70.3 | 70.7 | 69.9 | 64.2 | 65.4 | 61.7 | 63.7 | **69.5** |

| Fair balls, all kinds | MLB | r1 | m9 |
|---|---|---|---|
| Exit speed 10 50 90 | 69.1 91.4 104.6 | 68.2 91.4 104.9 | 69.3 91.9 104.7 |
| 95 mph up, of 100 | 39.2 | 39.7 | **40.9** |
| Launch 10 50 90 | -22.0 14.0 50.3 | -22.4 13.9 50.8 | -22.2 14.7 51.7 |

**Pairs that cancel** (measured; `out/cancel.txt`; the corner is over .3 ft inside and 3 ft up)

| | | MLB | r1 | m9 |
|---|---|---|---|---|
| Four-seamers, corner | missed, foul, squared up | 28.3 45.7 50.2 | 29.4 42.2 62.7 | 26.2 43.1 61.0 |
| ... everywhere else | the same | 21.2 45.1 74.0 | 22.7 45.1 71.1 | 21.5 44.0 75.2 |
| Own-hand sinkers, corner | the same | 18.1 46.6 30.3 | 25.1 37.7 56.4 | 22.9 37.2 51.6 |

1. **Misses against fouls in the corner:** own-hand sinkers get 4.8 too many misses and 9.4 too few fouls. Added together the swing looks nearer right than it is.
2. **Four-seamers in and out of the corner:** 2.1 too few misses inside it, .3 too many outside. The kind's total reads -.1.
3. **Exit speed in and out of the corner:** 5.1 mph too hard on corner four-seamers, .2 too soft elsewhere.
4. 🚩 **Homers against hard flies.** r1 hits fewer balls 95 up at 20 to 40 degrees than MLB (11.4 of 100 fair, MLB 12.1). m9 hits 12.4, and 36.5 balls fair of 100 swings to r1's 35.6. **So r1's homers were near right partly because it had too few hard flies.** *That m9 has the balls is measured. Why MLB's share of them gives us too many homers (the flight, the parks, or the hardest ones: 4.5 of 100 fair at 103 up, MLB 4.2) isn't.*

## 5. The read (not a try): seeds 567 to 572, m9 and r1
`COPY=<checkout> sh play.sh m9 arms/m9.json 567 568 569 570 571 572`, the same for `r1` with `../r24-07b2p2/arms/r1.json`, then `SEEDS="567 568 569 570 571 572" python3 read.py m9 r1`, and once more with `2026`.
*An arm's name must start with `m9` for `read.py` to add the camera to it.*

**My told numbers, written again Dec 28, 2026 from the mended build** (`claude/r24-07b2g1n`, `8104f3c3`, seeds 104 to 107; `out/paper-seasons.txt`, `out/paper-seasons26.txt`), pushed before any season of 567 to 572 was read (they had been played by then: my first try at this edit failed, and only the raw outputs were pushed before the play, `fd476227`). *Nothing was fitted to them.* The third column is what 586 first told, from the faulty patch.

| | **Told, m9** | 586's | Told, r1 | MLB, or the gate |
|---|---|---|---|---|
| **60 pair gates failed, all six seasons together** | **10 (8 to 13)** | 11 | 30 (28 to 32) | 0 |
| ... past luck | 8 | 8 | 29 | 0 |
| ... one season alone | 9 to 17 | 10 to 18 | 29 to 32 | |
| ... right-handed hitters against left-handers | 5 | 6 | 9 or so | 0 |
| ... against 2026 (past luck) | 10 (6) | 12 | 30 (28) | |
| **The four once-named misses, less MLB** | | | | |
| ... right v left slider, 10th | +.1: passes | +.7 | +4.5 | 2.0 |
| ... left v right curve, 10th | +1.6: passes | +1.8 | +7.8 | 2.0 |
| ... right v right curve, middle | -.2: passes | +.1 | +.4 | 1.0 |
| ... left v left sinker (set aside) | +3.5 +1.1 +.1 | +4.0 +1.5 +.3 | +3.4 +3.2 +4.9 | 2 1 2 |
| **Misses that take their place** | | | | |
| ... right v left slider, middle and 90th | -2.4, -2.8 | -2.2, -2.4 | -.6, -3.5 | 1, 2 |
| ... right v left sinker, 10 50 90 | +1.9 +1.7 +2.2 | +2.4 +1.9 +2.9 | -.2 +1.3 +4.2 | 2 1 2 |
| ... right v left curve, middle | -1.4 | -.9 | +1.8 | 1.0 |
| ... left v right change-up, middle and 90th | +1.5, +2.6 | +1.6, +2.7 | -1.5, -1.5 | 1, 2 |
| **Old 72: directions failed, of 36** | 2 or 3 | 3 | 21 | 0 |
| ... climb and tie rows failed | 2 (1 to 3; span at 35, line to line) | 3 | 12 | 0 |
| ... low balls wrong, right and left; above 10 | 8.7, **8.3**; 6.4 | 8.9, 7.8; 6.4 | 8.7, 7.3; 6.2 | no worse than r1: **left fails** |
| ... exit speed wrong; launch wrong | **3.0; 3.2: both fail** | 3.0; 3.1 | 2.1; 2.8 | 1.8; 3.0 |
| ... fouls of 100 touched | 51.2 | 51.3 | 51.8 | 50 to 51.5 |
| **Missed of 100 swings, all** | 25.3 | 25.2 | 26.2 | 25.5 |
| ... FF SI FC SL | 20.6 13.9 23.2 32.7 | 20.6 13.6 23.2 32.6 | 22.4 14.5 22.8 34.4 | 22.0 13.8 23.1 33.7 |
| ... ST CU CH FS | 32.9 32.7 **34.2** 34.2 | 33.4 32.4 34.4 34.0 | 34.5 35.5 32.5 31.3 | 31.6 32.0 31.2 34.6 |
| **Strikeouts** | 22.8 | 22.7 | 23.7 | 21.8 to 22.9 |
| Walks | 8.5 | 8.5 | 8.6 | 7.9 to 8.6 |
| **Checks only (510c):** homers | 🚩 **1.31** (1.28 to 1.34) | 1.32 | 1.20 | 1.10 to 1.19 |
| ... runs (the rise is firmer than the level) | 4.65 | 4.65 | 4.56 | 4.30 to 4.60 |
| ... singles, doubles, triples | 5.30 1.52 .137 | 5.27 1.53 .132 | 5.41 1.52 .124 | |
| **True spread between hitters:** direction | **4.05** | 4.1 | 1.6 | 3.9 |
| ... climb; misses | 3.3; 5.85 | 3.35; 5.8 | 3.3; 6.25 | 3.3; 6.0 |
| ... exit speed; launch | 1.9; 4.1 | 1.9; 4.0 | 1.95; 3.7 | 2.3; 4.2 |

**What moved against 586:** very little, most of it inside luck. One pair gate fewer fails; sinkers against left-handers come .2 to .7 nearer; right v left curves' middle now fails; left-handers' low balls land .5 worse. `pit.usual` now sits .10 mph (sd) from the bench's own number, where `pit.velo` sat .18.

**The infield's row** (583; added by 586a; `read.py` prints it, `infield.py` alone gives it too). Low balls (launch under 10) hit 85 mph up; degrees, toward right field plus; seeds 104 to 107.

| | 5 | 10 | 25 | 50 | 75 | 90 | 95 |
|---|---|---|---|---|---|---|---|
| Right-handed bat, MLB | -40.7 | -37.8 | -29.1 | -17.1 | +1.0 | +18.3 | +27.7 |
| ... r1 less MLB | +.3 | +1.2 | +1.6 | +2.4 | +1.0 | +.1 | -.6 |
| ... **told, m9 less MLB** | +.5 | +1.6 | +2.2 | 🚩 **+3.1** | +1.9 | +.9 | -.1 |
| Left-handed bat, MLB | -24.3 | -16.1 | +.4 | +17.7 | +30.3 | +37.8 | +40.7 |
| ... r1 less MLB | -.3 | +.4 | +.1 | -.5 | -.5 | +.4 | +.8 |
| ... **told, m9 less MLB** | -1.1 | -.9 | -1.0 | **-1.4** | -1.3 | +.1 | +.7 |

| True spread between batters of the mean direction | MLB | r1 | told, m9 |
|---|---|---|---|
| All low balls, degrees | 3.5 (2026: 3.6) | 2.1 | **3.3** |

- **m9 mends the spread between batters and not the middle.** Right-handers' hard low balls stay about 3 degrees too much up the middle (told 2.5 to 3.5). *So don't expect the infield's extra singles to go with this bat.*
- **`read.py` also names the failing gates of right-handed hitters against left-handers:** told 5 of the 10.

- **The owner's rule on misses and strikeouts:** I expect it met. Misses and strikeouts are nearer MLB, and curves and splitters much nearer. **Change-ups get worse** (3.0 over, r1 1.3), four-seamers swing from .4 over to 1.4 under, and sliders from .7 over to 1.0 under.
- **Why the seasons differ from the bench.** The code is the same, so it is what is thrown (measured as a whole; `play.sh`'s pitches). Two parts I can name: our left-handers throw every kind .8 to 2.1 mph harder than MLB's (7b2p3's job), and our pitches' side of the plate hardly goes with their break (r .02 on four-seamers, MLB .20). *How much each is worth is a guess.*
- **If 7b2p3 is built first,** measure `left` again: it is our league's own gap between the hands.
- If the read misses these numbers, report it. Don't mend it.

## 6. What you must not do
- Open any other term, add a rule, or change a number in `arms/m9.json`. **That includes the homers.**
- Fit anything, or play a second arm to see if it reads better.
- Touch seeds 449 to 452.
- Put the camera or the stance in the game.
- Call the bat's goal passed, or move a gate.
- Re-fit the ratings' step tables. m9 raises what Velocity is worth (`veloSd` 8.6), so the tables will read off; that belongs to R2.5.

**Risky places**
- **Draw order in `resolve`:** the bat's own draw must come where `points` draws today, so 546's arms don't move.
- **Handedness:** inside, toward and side are each minus the game's x, hx and rx for a right-handed hitter, and `line` takes minus `side`.
- **A tired pitcher** is now read as slower than his usual, so hitters are early on him. That follows from the rule; nobody has checked it against MLB.
- **Tools that read timing** (`batladder.js`, `timingdraw.js`) still describe today's bat.

## 7. Commands
MLB's files stay outside the repository.
- `. r24-07b2g1d/env.sh; export SWEEP=1 BENCH=/root/w/b80 MEAS=<r24-07b2g1l/out/meas-m9.json, absolute>`
- `COPY=<checkout with the build> python3 -W ignore proof.py`
- `DUMP=<r1's hitters, by r24-07b2g1b/dump.js under r1> python3 -W ignore bench.py [2026]`; `cancel.py` the same way
