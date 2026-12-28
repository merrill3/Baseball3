# 7b2r5, the runner's clock: the build sheet

**For a session that has read nothing else.** You will move a patch that already works in a scratch copy into `js/`, in two steps, and check that it does there what it did here. *You aren't asked to choose a number.* (Written Dec 28, 2026. Reports: `state.md` 561, 566, 570, 570g; rulings 566a, 570a, 570h.)

## In plain words
Today our fielders are too quick and our runners are too quick, and each hides the other. The patch puts both right, and changes how a runner decides.
- **The runner** takes longer to get up to speed, and loses more at each base he rounds.
- **The outfielder** takes longer to pick a ball up off the ground, always turns before he throws, and his throw home takes longer.
- **The choice:** he judges his seconds to spare with an error, and goes if they beat what the score of the inning says he should ask.

**Part A** is caught flies (tag-ups). **Part B** is hits. A can ship alone; **B never without A** (the lever is built so it can't be).

## The lever
One new word in `js/core/tune.js`, in `BALL`, after `pickTurn` : **`clock: null`** (off; the game must then be byte for byte what it is).
```
clock: { tau: 0.74, turn: { from: 30, to: 120, least: 0, most: 0.45 }, home: 0.42, third: 0.15, sure: 0.2, hits: null }     part A   (arms/a5.json)
  hits: { pick: 0.33, round: 0.33, unsure: 0.5, care: 0.3, wait: 0.4, front: 0.65, see: 0.5 }                              part B   (arms/b6.json)
```
All are seconds but `turn.from` and `turn.to` (degrees). `clock` holds all it needs: with it on, `pickTurn` and `catchTurn` aren't read where it acts.

**The base is arm `g4`** (`../r24-07b2h4/arms/g4.json`; copied as `arms/g4.json`). The levers stay off by default; the arms turn them on.

## Part A: caught flies
| Word | Value | What it is | Where it was measured | Sure of it? |
|---|---|---|---|---|
| `tau` | .74 s | how he gets up to speed: a curve, not a steady push | 561 part 2: 1,573 batter-seasons of Savant's 90-ft splits (.65 to .85) | measured |
| `turn.most` | .45 s | an outfielder's turn before he throws, when he ran straight away from the base; none under 30 degrees, all of it from 120 | size 570 (fit .41; 2026 .49), ruled 570a. The 30 and 120 are 548's | size measured; **the 30 and 120 are a choice** |
| `home` | .42 s | more on an outfielder's throw to the plate | 561, 570, 570g: six ways, .38 to .43 | size measured; **the cause is a guess** (570h) |
| (third) | 0 | nothing more on a throw to third | 570g: .00 (.03) | measured |
| `third` | .15 s | more a runner asks before he tags for third | 570: .13 to .23 | measured; why, a guess |
| `sure` | .20 s | his error in judging (the price is struck at hypot(.2, .12) = .23 s: +.16 s none out, -.05 s one out) | 561 part 3 (the fit says .17 home, .33 third) | measured, rounded |
| the price | by outs **after** the catch | how sure he must be to go | 570 (561 read it with the outs before: a slip, mended) | worked out from the run table |
| catch to release | .95 .90 .95 | **not changed:** `POS`'s own | 570: MLB asks 1.03 (2026 .89) | measured |

**What changes, function by function.** The old and new lines are what `clock75.py` puts in; `diff` its copy against `js/` to see them in place.

1. **`ball.js`, new helpers before `arrive`:** `clockDist`, `clockRun` (the curve and its inverse), `clockAsk` (what he asks), `clockErr` (his error, scaled by his Baserunning), `clockTurn`.
   - *What he asks for base b:* `hypot(sd, .12) x z`, z being how sure he must be: second .583 (72 of 100); third .613 .613 1.282 (73 73 90); home 1.476 .674 -.202 (93 75 42), by 0, 1, 2 outs. Third and home are `BALL.breakEven`'s own chances; second's 72 is from the run table (561).
2. **`ball.js`, `tagTimes`, his run:**
   - old `const tRun = leave + runTime(90, run.speed, 0);`
   - new: `clockRun(90, run.speed, 0, clock.tau)` in place of `runTime(..)`.
3. **`ball.js`, `tagTimes`, the throw leaves:**
   - old `free.t + fd.xfer + (the turn, only home, only with catchTurn)`
   - new `free.t + fd.xfer + (the turn, to home and to third, if the outfielder who caught it throws) + (home, if an outfielder throws to the plate)`.
   - *Not on* an infielder's throw or a steal of home: no play of MLB's measured those (570h).
4. **`ball.js`, new `tagupAsk(g, from, run)`,** exported: `{ ask, sd }`, with `g.outs + 1` (the game asks before it counts the catch).
5. **`manager.js`, `cpu.tagup`:**
   - old `tagupOdds(.., his judge error) >= need`
   - new `tagupOdds(.., an error of sd) >= the chance that ask is worth`, that is 1 / (1 + e^(-ask / playSd)).
   - `need` stays above it: with none for his base he still can't go. *It isn't read for its value any more.*
6. **`ball.js`, `tagup`'s drawing:** a runner put out is drawn where the new curve has him (`clockDist` for `runDist`). Looks only.

**What it replaces:** `CPU.tagup.need` (.8 and .6), `BALL.catchTurn` (home only), and on tag-ups `accel` and `RUN.judge`'s size.

## Part B: hits
🚩 **Changed after the sheet was first accepted (570j):** `home` goes on a hit **only at a runner who started on second.** It was on every throw to the plate (arm `b5`, gone). *Why:* only flies from third and singles from second measured it; a double's throw home is a relay in MLB, and 561 read such plays as asking about .4 s less. No number changed. The arm is **`b6`**; everything below is played with it.

| Word | Value | What it is | Where it was measured | Sure of it? |
|---|---|---|---|---|
| `pick` | .33 s | more to pick a ball up off the ground than to throw a caught one | 561 part 2; 566 on `g4` (.32 to .37) | measured |
| (the arm) | whole | he throws as hard on a hit as on a fly | 561 part 2, Savant's throws | measured |
| `round` | .33 s | lost at each base rounded | 561 part 2: two published runs (.29, .34) | **thin:** two runs, one fast player |
| `unsure` | .50 s | his error under two out, or two bases ahead | 561 part 3 | measured; .4 fits as well |
| `care` | .30 s | more asked at third under two out, and by the batter always | 561 part 3 | measured, not fitted again; why, a guess |
| `wait` | .40 s | the runner on second goes later on a ball in the air | 561 (.45), 566 (.40) | measured on paper; why, a guess |
| `front` | .65 s | ... and sooner on a grounder in front of him | 561 part 3 | measured; why, a guess |
| `see` | .50 s | ... and waits to see any other grounder through | 561 part 3 | measured; why, a guess |
| already moving | 5 ft/s | **not changed:** `shuffleV` | 561b | **a guess**, our own number |

**What changes:**
1. **`arrive`:** old `t0 + runTime(d, speed, v0) + bases rounded x turn`; new `t0 + clockRun(d, speed, v0, tau) - (batter only: tau - speed / (2 accel)) + bases rounded x round`. *The batter's part keeps home to first as long as it was (3.957 s against 3.960 at 27.5 ft/s).* 🚩 **Every runner on every ball in play uses `arrive`,** so force plays and double plays move too.
2. **`runTrack`, drawing:** the same swap as A6.
3. **`hit`, `readyFor`:** an outfielder's throw to any base, at any runner: `tp + xfer + pick + his turn + (home, to the plate, only at a runner who started on second: who === 2)`. The old rules (`gather` less `chargeGain`, and `pickTurn` on some throws) stay for infielders and for the lever off.
4. **`hit`, `eff`:** an outfielder's arm is whole (old: `ofEffort`, 55 of 100 on a short throw).
5. **`hit`, `start`:** the runner on second only: `+ wait` on both kinds of ball in the air; `- front` on a grounder in front; `+ see` on any other. Not when he is going, nor with two out.
6. **`hit`, runners:** the error is `clockErr(run, sd)` for `RUN.judge`; the ask is `clockAsk(..) + care` for `dareFor`. `sd` is `unsure` under two out and first to home, else `sure`.
7. **`hit`, the batter:** `sure` going to second or home, `unsure` and `care` going to third, with any outs. The old first test (`margin > dB * .5`) goes. *He is still never thrown out stretching.*

**What it replaces:** `BALL.turn`, `accel` for runners, `ofEffort`, `gather` and `chargeGain` for outfielders, `pickTurn`, `dareBat3`, `dare` for the batter, `dareFor`. **Leave them all in `tune.js`:** the lever off still needs them.

**Not moved, on purpose:** steals and leads (`runTime` in `stealMargin`), a runner going back to his base, the infield's own choices, `RUN.read`, `halfway`, `dropRead`, `throwLong`.

## Three choices of mine (Claude's defaults) you may meet
1. **`breakEven`'s own chances price a tag-up,** not the finer run table of 570 (third 67 and 89, home 74 and 33). One table for both parts; it moves what he asks by .05 s at most. It is what 570 played.
2. **The turn is .45 on hits too.** 570a ruled it "on both bases"; 561 and 566 had .50 on hits. One outfielder, one turn.
3. **`home` on hits only at a runner from second:** the architect's ruling (570j), in place of my first choice. A runner from third on a hit doesn't get it either; it doesn't matter (1 of 6,671 held at third).

Choices 1 and 2 were ruled on in 570j: kept.

## How to build it
1. Start from the work branch. Read `gates.md`: the misses named there are **left open: don't tune at them.**
2. `sh copy75.sh /root/w/copy75; python3 -I clock75.py /root/w/copy75` makes the scratch game. `clock75.py` also takes a clean copy of the game, which is the cleanest thing to `diff`.
3. **Part A into `js/`:** items A1 to A6, with `hits` in the lever but not acting. Put the comments in the game's own words. Then part B in a session or commit of its own.
4. **Prove it is the same game:** lever off, `node tools/gametest.js 1000 7` gives **`7aa3cff8`**. Lever on, a season from your `js/` must be the scratch copy's file for file (same seed; only `manifest.json` differs).
   `sh copy75.sh /root/w/built` then takes your built `js/` (don't run `clock75.py` on it again).
   **The quickest proof: 1,000 games with the lever on must print these checksums** (the scratch copy's own; every rule check passes on both):
   `LEVERS="$(cat tools/lib/audit/r24-07b2r5/arms/a5.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7` gives **`76e46f2a`** (part A); with `b6.json`, **`9bf12b7e`** (A with B; it was `a1139e8c` with `b5`).
5. **Tests to write** (`tools/tests/ball.test.js`; 7b2r3's test there is the pattern):
   - off: tag-up odds as today;
   - A: running away from the base, the throw leaves .45 s later to third and .45 + .42 to home; coming in, 0 and .42; an infielder, 0 and 0;
   - the values below.
6. Run `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`.

**Values to test against**
| | 25 ft/s | 27.5 | 30 |
|---|---|---|---|
| 90 ft from a standing start: new (old) | 4.338 (4.225) | 4.009 (3.960) | 3.735 (3.750) |
| 70 ft (off a 20 ft lead), already at 5 ft/s | 3.386 (3.200) | 3.142 (3.006) | 2.938 (2.854) |

| What he asks, seconds | none out | one out | two out |
|---|---|---|---|
| Tag-up to third (outs before the catch) | .293 | .449 | |
| Tag-up home | .157 | -.047 | |
| On a hit, one base on: third | .615 | .615 | .299 |
| On a hit, home from second | .759 | .347 | -.047 |
| First to home | .759 | .347 | -.104 |
| The batter: second | .136 | .136 | .136 |
| The batter: third | .615 | .615 | .959 |

## How to play and score it
```
for a in g4 a5 b6; do COPY=/root/w/copy75 sh ../r24-07b2r2/play50.sh /root/w/r75 $a arms/$a.json 104 105 106 107; done     (twelve seasons, about 7 minutes on 4 processes)
python3 -W ignore season75.py /root/w/r75 a5        python3 -W ignore season75.py /root/w/r75 b6        python3 -W ignore sea75.py b6 a5 g4
```
The readers need MLB's plays on the machine (`/root/w9/m.pkl`, `/root/w/bip`, `/root/w/outparks`); without them, your numbers must match `out/season-a5.txt`, `out/season-b6.txt` and `out/second.txt`, which hold everything asked: tries and outs of every running play by outs and field, and a team-game's runs, doubles, triples, double plays and sacrifice flies. **Same seeds, same code: they match exactly, or the build differs.**

## Not in this build
- **Only the lead runner may tag up** (`game.js`): a runner on second never moves up behind one on third. MLB's do. That is the next step, 7b2r6.
- The low balls at the lines, the gaps, the wall: 7b2f5.

## What the scratch build scored (seeds 104 to 107; gates written and pushed first; none moved, nothing tuned)
**Part A: every gate passes.** In brackets, `g4` without it.
| Of 100 | MLB | Part A | A with B |
|---|---|---|---|
| Third to home, tries: none out, one out | 79 83 | 84 88 (77 76) | 83 88 |
| ... by field, left center right | 80 88 77 | 85 93 81 (74 86 69) | 85 92 82 |
| ... outs of tries | 2.3 | 2.6 (2.9) | 2.3 |
| Second to third, tries: none out, one out | 39 27 | 37 **33** (33 34) | 38 **31** |
| ... none out, by field | 14 46 53 | 12 47 51 (7 43 49) | 12 49 51 |
| ... outs of tries | 3.7 | **.8** (5.0) | **1.2** |

*Nearly all of home's tries are 3 to 6 high. Inside the gates, but one way.*

**A with B: three gates miss.** B2 and B5 were named beforehand. 🚩 **B6 is new: it passed with `b5` and misses with the changed rule.**
| Of 100 | MLB | A with B (`b6`) | `b5` | `g4` | |
|---|---|---|---|---|---|
| B1 first to third by field | 16 37 45 | 15 35 45 | 15 35 46 | 34 66 74 | pass |
| **B2** ... under two out: in the air, on the ground | 27 33 | **19** 30 | 19 30 | 40 69 | **miss, 7.5 short (5)** |
| B3 second to home by outs (2026) | 47 61 93 | 43 61 98 | 43 61 98 | 66 72 96 | pass |
| B4 first to third; second to home | 34 71 | 32 74 | 33 73 | 59 81 | pass |
| **B5** outs of tries, the same | 2.0 3.1 | **4.1** 1.7 | 4.5 2.0 | 3.4 1.7 | **miss, 2.1 over (2)** |
| **B6** first to home on a double, outs of tries | 7.1 | **11.0** | 7.3 | 3.5 | **miss, 3.9 over (3)** |
| B7 extra bases, 10 to 20 degrees: gaps, center | 19 15 | 19 13 | 20 13 | 21 14 | pass |
| B8 under 10 degrees: gaps, center | 3 2 | 2 2 | 2 2 | 2 3 | pass |
| *open:* first to home on a double, tries | 43 | **44** | 56 | 50 | |
| ... by outs | 28 35 60 | 22 32 63 | 33 47 74 | 38 40 65 | |
| *open:* extra bases at the lines: under 10; 10 to 20; 20 up | 60 78 66 | 38 68 56 | 38 69 56 | 47 75 67 | |

- **First to home on a double: he now goes as often as MLB's and is thrown out too often** (slow runners 26 of 100 tries, MLB 12; hits to right 16, MLB 7). *The extra time had hidden that: too many tries, but safe ones. Why the outs are high isn't measured. A guess: his .5 s error, which sends him on plays he should hold. Left open.*
- *First to third under two out is where B5's outs are: 7 of 100 tries (MLB 2 to 3).*

**A team-game** (less `g4`; in brackets the error from four seasons)
| | `g4` | Part A | A with B | MLB 2024 25 26, Denver out |
|---|---|---|---|---|
| Runs | 4.312 | 4.335, +.023 (.032) | 4.184, **-.127** (.033) | |
| Singles | 5.116 | +.006 (.016) | +.177 (.030) | 5.30 5.33 5.35 |
| Doubles | 1.410 | +.009 (.001) | 1.303, -.106 (.007) | 1.59 1.58 1.52 |
| Triples | .090 | +.007 (.002) | .048, -.042 (.002) | .14 .12 .13 |
| Double plays | .578 | -.019 (.003) | -.029 (.006) | .72 .71 .73 |
| Sacrifice flies | .226 | **+.025** (.004) | +.005 (.004) | .26 .27 .26 |

- 🚩 **Those brackets are too small to trust alone:** four seasons happened to agree. By counting, two arms' double plays differ by .008 from luck, triples by .003.
- **The rule's own change, `b6` less `b5`:** runs +.028 (.024), doubles +.001 (.012). *Nothing outside luck.*
- **Part A's double plays (-.019) I hadn't told.** They fall on grounders with only a runner on first (31.6 to 30.6 of 100), where part A changes nothing. *So I read it as luck (2.6 of its errors); not proven.*
- **With B, double plays with first and second on fall from 21 to 18 of 100:** a slower lead runner is taken too gladly by the infield (561 part 6). Known; it belongs to the infield's step.
- **What I told and missed, first time:** sacrifice flies in A (told 0 to +.02), triples in B (about -.03), doubles 1.303 (1.31 to 1.33). For `b6`: in `plan.md`.
- **Whole tables:** `out/season-a5.txt`, `out/season-b6.txt`, `out/second.txt` (the batter by launch and lines), `out/dp.txt`; `out/season-b5.txt` is the old rule's, kept to compare.
