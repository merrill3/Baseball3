# 7b2r5h, the runner's clock, second try: the build sheet

**For a session that has read nothing else.** You will add four numbers to a lever that is already in `js/` (`BALL.clock`, off), and check that the game does there what the scratch copy did here. *You aren't asked to choose a number.* (Written Dec 28, 2026. Rulings: `state.md` 577a, 580a, 585a, 587a. Report: 589.)

## Read this first
- **No gated row sits within its own error of its gate.** The least room is 2.6 errors on a try's row, 1.6 on a team-game's doubles.
- 🚩 **Three things are wrong inside averages that come right.** Nobody tunes at them.
  1. **The runner's speed: slow runners go 76 of 100 (MLB 81), fast ones 87 (MLB 83).** The two cancel.
  2. **Catches made running across: ours go 63 of 100 near the price, MLB 74.**
  3. **Second to third is untouched:** its outs are 1.0 of 100 tries (MLB 3.7).
- 🚩 **"What the runner sees" is a name, not a proof.** A runner who only misjudges twice as much (.40 s for .23) fits MLB's plays within a point, but then the throw home needs .99 s more and .66 s of luck, which nobody believes. That is why it is the seen kind here.

## In plain words
Today a throw home hardly varies, so our runners are nearly always right: they go or stay as one, and are thrown out only on hopeless tries. MLB's plays vary. So:
- **How cleanly the outfielder caught it** changes when he throws. The runner sees it and decides by it.
- **What happens after** (the exchange, the throw, the hop, the tag) also varies. The runner can't see it. It makes outs on tries that looked good.
- **The throw home takes a little longer, and the runner asks for more** before he goes. These two go with the luck above: sized together.

## 1. The reader's control (`control.py`, `out/control.txt`)
Our own 8,217 caught flies (seeds 549 to 554) read with the game's true seconds and as MLB's are read.

| | left | center | right | all | with a guess for the season arm's and speed's own errors |
|---|---|---|---|---|---|
| the reader's error, s | .066 | .068 | .068 | **.068 (.001)** | .086 |

- **Of MLB's "seen" .338, .331 is left** (.327 with the guess). *The fielder's true spot is .050 of it, the runner's start .045.*
- **The reader gives back what is there.** Our seasons as played: `home` .43 (the game holds .42), seen .03, unseen .00, asks +.01. Lucks of known size put on our flies, at MLB's number of flies: put in .33 and .34, read **.34 (.03) and .35 (.09)**, `home` .43 (.09), asks +.01 (.09). Put in none, it reads none.
- **What it can't show:** an error MLB's data has and our game doesn't (a wrong point on the chart, an arm hurt that week). *So .33 is the most that is real, not a proof of it.*
- **577's "ours .00, .24" was read with the reader, not the truth.** The truth gives -.00 and .232 against -.00 and .237. No harm done.

## 2. The fit, once (`fit.py`, `out/fit.txt`; 2024-25, 3,017 flies, 60 outs)
| | `home` | seen | unseen | asks more, home |
|---|---|---|---|---|
| **2024-25** (error) | **.53 (.11)** | **.34 (.05)**, .33 in the game | **.34 (.09)** | **+.25 (.11)** |
| 2026, its own | .52 | .34 | .28 | +.20 |

*Seen before this fit: it is 585's own two-luck reading, run again; no gate chose it.* The asking by outs: nothing more with none out (+.01, .03).

**The trade: never mend one alone.** `home`, unseen and asks move as one (.96 to 1.00).

| unseen held at | `home` | seen | asks | points under the best | MLB's flies through the game's parts: none out, one out; left center right | outs of tries |
|---|---|---|---|---|---|---|
| 0 | .32 | .37 | +.04 | 5.3 | 78.7 83.7; 79.5 89.8 75.6 | 2.5 |
| .15 | .37 | .36 | +.08 | 2.7 | 78.7 83.8; 79.6 89.9 75.6 | 2.4 |
| **.34** | **.53** | **.34** | **+.25** | 0 | 78.7 83.8; 79.5 89.9 75.5 | 2.4 |
| .55 | .80 | .33 | +.52 | 2.6 | 78.8 83.8; 79.6 90.0 75.5 | 2.3 |
| *MLB* | | | | | *79.3 83.4; 79.5 88.2 77.4* | *2.3* |

🚩 *So A1 to A3 can't tell these rows apart: a pass on them says nothing about the size of the unseen luck. Only where the outs come does.*

## 3. What changes in `js/`
The lever, part A's own words first (**one new value, `home`; three new words**):
```
clock: { tau: 0.74, turn: { from: 30, to: 120, least: 0, most: 0.45 }, home: 0.53, plate: 0.25, clean: 0.33, luck: 0.34, third: 0.15, sure: 0.2, hits: null }     arms/a7.json
```
| Word | Value | What it is | If it isn't there |
|---|---|---|---|
| `home` | **.53** (was .42) | more on an outfielder's throw to the plate | as before |
| `plate` | **.25** | more a runner asks before he tags for home | 0 |
| `clean` | **.33** | how cleanly it was caught: one draw's sd, seconds on that throw's start; **he sees it** | no draw |
| `luck` | **.34** | everything after: one draw's sd, seconds on the ball's arrival; **he doesn't** | no draw |

`tune.js` keeps `clock: null`. An arm without the new words must be part A as it is today: that is what keeps `76e46f2a`.

**Function by function** (`clock78.py` holds every old and new line):
1. **`ball.js`, new `cleanCatch(g, play, from)`,** exported. With `clock.clean`, a runner on third and an outfielder with the ball: `play.meta.clean = g.rng.normal(0, clean)`. Nothing otherwise.
2. **`game.js`, `inPlay`:** call it just before `g.pending = { kind: 'tagup', ..`. *There and nowhere else:* `tagupOdds` may be asked any number of times (the screen, the CPU) and must never draw.
3. **`ball.js`, `tagTimes`:** the outfielder's throw to the plate leaves `max(-xfer, home + clean)` later, for `home`. Both the asking and the race read it.
4. **`ball.js`, `tagup`:** the ball's arrival, only here: `max(tRel + .5, cover's time, tBall + g.rng.normal(0, luck))`, only on an outfielder's throw to the plate. The drawing uses the same number.
5. **`ball.js`, `tagupAsk`:** `+ (from === 2 ? third : plate || 0)`.

**Not on:** throws to third, an infielder's throw, steals, hits. No play of MLB's measured the lucks there.
**Random stream:** both draws come from the game's own `g.rng`, and only with the word there. So the lever off, and part A, move nothing.

## 4. Proofs the builder must show
1. Lever off: `node tools/gametest.js 1000 7` gives **`7aa3cff8`**. `arms/a5.json`: **`76e46f2a`**. `arms/a7.json`: **`6292362e`**. *All three seen on the scratch copy (a clean copy of `js/` with `clock78.py`), every rule check passed.*
2. **MLB's flies through the game's own parts, before a season of 555 to 560** (`fit.py`, last table), less MLB: none out -.6, one out +.4, left 0, center +1.7, right **-1.9**. All within 2. 🚩 *Right is a tenth from that line, and MLB's own luck there is 1.1. It isn't a gate; if a rerun says -2.1, say so and ask, don't tune.*
3. Seasons 104 to 107 from your `js/` are the scratch copy's, file for file (`copy75.sh`, then `play50.sh` with `arms/a7.json`; only `manifest.json` differs). *Part A's season 104 played again this way was the old one, file for file.*
4. **Unit tests** (`tools/tests/ball.test.js`): off, tag-up odds as today and no draw; a clock without the new words draws nothing (the stream's next number is the same); `tagupOdds` asked twice gives the same; `clean` moves the odds and the throw alike; `luck` moves the race and never the odds; a runner on second: no draw, ask as before; an infielder's catch: no draw.

| He asks, seconds | none out | one out |
|---|---|---|
| tag-up home, now (part A) | **.407** (.157) | **.203** (-.047) |
| tag-up third, unchanged | .293 | .449 |

5. `node tools/test.js`, `node tools/e2e/boot-check.js`.

## 5. The gates and the reads (scratch, seeds 104 to 107: `told.py`, `out/told.txt`, `out/season-a7.txt`)
*These four seasons are also what I tell for 555 to 560; six seasons' errors are a fifth smaller.*

| Gate | MLB | **told** (error) | part A | within | room, in errors |
|---|---|---|---|---|---|
| A1 home, none out | 79.3 | **78.0** (1.1) | 83.8 | 5 | 3.4 |
| A1 home, one out | 83.5 | **83.5** (.6) | 87.6 | 5 | 8.4 |
| A2 left | 79.6 | **80.8** (.9) | 84.7 | 6 | 5.2 |
| A2 center | 88.3 | **89.5** (1.3) | 93.0 | 6 | 3.7 |
| A2 right | 77.4 | **74.7** (1.0) | 81.2 | 6 | 3.2 |
| A3 home, outs of tries | 2.3 | **2.4** (.2) | 2.6 | 2 | 8.5 |
| A4 third, none out | 39.2 | **37.5** (.8) | 37.2 | 5 | 4.2 |
| A5 left center right | 13.7 45.9 53.4 | **12.2 46.9 52.6** (.9 1.8 1.4) | 11.9 47.0 51.0 | 6 | 4.8 2.8 3.6 |
| A6 hits, less `g4` | 0 | **-.0 +.2 +.3** (.7 .6 1.0) | | 3 | 4.1 4.6 2.6 |
| A7 a team-game, less `g4`: singles, doubles, triples, double plays | 0 | **-.015 +.013 +.004 -.012** (.025 .011 .002 .008) | | .06 .03 .012 .03 | 1.8 1.6 3.7 2.2 |

**Reads beside them (told; not gates)**
| | MLB | told | part A |
|---|---|---|---|
| **where the outs come, of 100:** under -.2, -.2 to .2, .2 to .4, .4 to .8, over .8 | 9 22 41 24 4 | 7 35 20 25 13 | 14 79 7 1 0 |
| the same as one line, chance by luck of a gap as large | | **.26** (109 outs against 85) | under 1 in 1,000 |
| the choice: half go at, width | +.12, .41 | +.13, .43 | .00, .22 |
| 🚩 tries, runners under 27 ft/s; 27 to 28.3; 28.3 up | 81.1 82.6 83.1 | **76.4 82.2 87.1** | 80.5 87.1 91.9 |
| ... outs of their tries | 2.1 2.7 2.0 | 2.5 2.3 2.5 | 3.3 2.9 1.5 |
| 🚩 tries across (60 to 90 degrees), within .6 s | 74.3 | **62.9** (2.8) | 84.7 |
| tries, caught 220 to 260 ft; 260 to 300 | 35.7; 87.4 | 42.3; 86.5 | 53.4; 96.8 |
| outs of tries, left center right | 2.5 1.2 3.7 | 2.6 2.0 2.7 | 3.3 1.4 3.4 |
| *open:* third, one out; third, outs of tries | 26.6; 3.7 | 31.1; 1.0 | 32.7; .8 |

**Told, a team-game against part A:** sacrifice flies -.018 (.005); runs -.02 (.03); nothing else past luck.

**The verdict** (after the build, once): `SEEDS=555,556,557,558,559,560 python3 -W ignore told.py DIR a7 g4`, with `g4` and `a5` played on the same seeds in DIR.

## 6. What stays wrong and is named
- **Speed's worth:** MLB's plays .07 to .10 s a ft/s, Savant's splits .11, our clock .12. It is the first flagged row above.
- **Feet the outfielder ran in:** worth 24 points no cause explains (587).
- **Across:** MLB's runners go more than ours.
- **Center a little high, right a little low,** both inside the gates.
- **The width inside a distance** now matches (.58 against .56), so nothing is left there.
- **A bump of MLB's outs at .2 to .4 s** (41 of 100 against our 20): as one line it is inside luck; by bands it isn't (587).

## What the builder must not do
Change one of `home`, `plate`, `clean`, `luck` alone. Draw inside `tagTimes` or `tagupOdds`. Put either luck on a throw to third or on hits. Touch `tau`, the turn or `sure`. Tune at speed or at right field. Play 555 to 560 before the proofs are shown, or twice.
