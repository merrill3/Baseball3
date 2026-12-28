# 7b2r5b, the runner's choice on hits (part B of the clock): the build sheet
**For a session that has read nothing else.** You move a patch that already works in a scratch copy into `js/`, off by default, and show that it plays the same there. *You aren't asked to choose a number.* (Dec 28, 2026. Rulings: `state.md` 570j, 609a. Reports: `report.md`, 611. Gates written first: `../r24-07b2r5/gates.md`.)

## In plain words
Part A (caught flies) is in `js/` as `BALL.clock`. This is the same clock on **hits**. The runner takes longer to get up to speed and loses time at each base he rounds. The outfielder takes longer to pick a ball up, and turns before he throws. New since the first sheet (`../r24-07b2r5/sheet.md`, its part B): **every runner sees how cleanly the outfielder picked the ball up, and chooses by it.** That replaces a big error of judging (`unsure`, gone).

## The lever: `clock.hits` (null today)
```
hits: { pick: 0.33, round: 0.33, care: 0.3, wait: 0.72, front: 0.44, see: 0.5, clean: 0.72, dear: 0.11 }     arms/b10.json (on a8), arms/hb10.json (on h8: with the score habit)
```
| Word | Value | What it is | Sure of it? |
|---|---|---|---|
| `pick` | .33 s | more to pick a ball up than to throw a caught one | measured (561, 566) |
| `round` | .33 s | lost at each base rounded | thin: two published runs |
| `care` | .30 s | more asked at third under two out, and by the batter always | measured; why, a guess |
| `see` | .50 s | the runner on second sees any other grounder through | measured; why, a guess |
| **`wait`** | **.72** (was .40) | he goes later on a ball in the air | sized with `front` and `dear`; why, a guess |
| **`front`** | **.44** (was .65) | he goes sooner on a grounder in front of him | the same |
| **`clean`** | **.72 s** | one draw a ball: how cleanly the outfielder picked it up. All see it. | size measured, an upper limit; **the name is a guess** |
| **`dear`** | **.11 s** | more the runner **on second** asks for **home**, under two out | sized on paper, chosen by like against like (611) |
| `clock.sure`, `clock.luck` | .2, .34 | his error; what nobody could see, on the throw he makes | part A's own numbers, now on hits too |

`wait`, `front`, `dear` go together: never one alone. With `hits` on, all eight words must be there. *`clock.clean` (.33) is the catch of a fly, `hits.clean` (.72) the pick-up of a hit: two words, two draws.*

## What changes: `ball.js` only (`build87.py` holds every old and new line; 35 lines of `diff`)
1. **`arrive`:** `clockRun` for `runTime`, `round` for `BALL.turn`; the batter's way to first stays as long as it was.
2. **`runTrack`:** `clockDist` for `runDist` (drawing only).
3. **`hit`, the draw:** `clean`, once a play, only when an outfielder has the ball. **`readyFor`:** he can't throw before he has it (`Math.max(0, xfer + pick + clean)`), then his turn, then `home` at a runner from second going to the plate. His arm is whole (`eff`).
4. **`hit`, `start`:** the runner on second only: `wait`, `front`, `see`.
5. **`hit`, `askOf`** and the runners' choice: error `sure`; ask `clockAsk` with `care` or `dear`.
6. **`hit`, the batter:** error `sure`; ask `clockAsk`, and `care` at third.
7. **`hit`, the throw he makes:** `luck` on its arrival (never under .5 s after he lets go), and in the race.

`BALL.turn`, `ofEffort`, `gather`, `chargeGain`, `dareBat3`, `dareFor` stay in `tune.js` for the lever off.

## Proofs the builder must show
1. `node tools/gametest.js 1000 SEED`, every rule check passed (all seen on the scratch copy of today's `js/`):

| | seed 7 | seed 8 |
|---|---|---|
| lever off | `7aa3cff8` | |
| `a8.json`, `h8.json` (hits null) | `0798a1eb`, `51818263` | `5dc8ff24`, `3e9e5df1` |
| **`arms/b10.json`** | **`1cd9ea9a`** | **`1654035a`** |
| **`arms/hb10.json`** | **`929c1c8b`** | **`b57b9d66`** |

2. Seasons 104 to 107 with `b10.json`, file for file (`out/hashes-try.txt`; `hb10.json`'s in `out/hashes-try-h8.txt`; `manifest.json`, `ok` left out).
3. **What he asks, seconds** (unit tests): 

| | none out | one out | two out |
|---|---|---|---|
| third, from first | .443 | .443 | .299 |
| home, from second | **.454** | **.267** | -.047 |
| home, from first | .344 | .157 | -.047 |
| the batter: second; third | .136; .443 | .136; .443 | .136; .599 |

   Also: one draw a ball an outfielder has, none on an infielder's; never a throw before he has it; `hits` null draws nothing.
4. `node tools/test.js`, `node tools/e2e/boot-check.js`.

## Gates (scratch, seeds 104 to 107; what I tell for 585 to 590)
**Judged on `h8`'s base (608a): `hb10`.** `b10` on `a8` beside it.
| Gate | MLB | **`hb10`** | `b10` | Within | Told, six seasons |
|---|---|---|---|---|---|
| B1 first to third, left center right | 16.5 37.3 44.7 | **18.2 39.1 47.7** | 18.5 37.8 48.2 | 6 | pass |
| B2 ... under two out, air, ground | 26.8 32.5 | **22.6 37.2** | 23.6 36.6 | 5 | 🚩 ground 36 to 38: **passes 4 in 5** |
| B3 second to home by outs (2026) | 47.5 60.7 93.2 | **50.2 57.8 93.8** | 49.1 58.7 93.5 | 6 | pass |
| B4 first to third; second to home | 33.8 70.5 | **35.7 71.9** | 35.6 72.0 | 5 | pass |
| B5 outs of those tries | 2.0 3.1 | **2.5 2.6** | 2.5 2.5 | 2 | pass |
| B6 outs, first to home on a double | 7.1 | **8.0** | 8.2 | 3 | pass |
| B7 extra bases, 10 to 20 degrees: gaps, center | 19 15 | **22 15** | 22 15 | 5 | pass |
| B8 under 10 degrees | 3 2 | **4 4** | 4 4 | 3 | pass |
| A1 to A5 | as written | pass | pass | | pass (A5 center has the least room, 49.5 against 45.9) |

**What could cancel (watch these):** see 611, "the pairs".

## For the architect
1. **The verdict:** `hb10` against `h8` (608a). B2 on the ground may miss by luck: rule beforehand how that is read.
2. B6 and doubles rest on a size read on singles (doubles can't size it).

## What the builder must not do
Move a number. Put `dear` on a runner from first, or `clean` on an infielder. Keep `unsure`.

# Added part, 7b2r5q (state.md 618, 620, 622; ruling 620a): three more words, for a second small build
*(It replaces the first added part, `loose` .16 and `tight` .09, never built: wrong kind of word, sized by a reader that hadn't passed its controls.)*

**In plain words:** three things about the **runner on first** only. On a ball in the air that clearly drops he leaves sooner. With two out he leaves almost at contact, and he asks more before he tries for third.

| Word in `clock.hits` | Value | What it is | Sure of it? |
|---|---|---|---|
| `jump` | .16 s | sooner, ball in the air that clearly drops, under two out | measured: .165 (.04); 2026 .184 |
| `quick` | .15 s | sooner, two out | measured: .159 (.035); 2026 .147; capped at .15, since his read is .2 |
| `tight` | .18 s | more asked at **third**, two out | measured with `quick`: .190 (.032), less .01 for the cap; 2026 .148. Why: a guess |

**On the ground under two out: no word.** Measured, both sizes inside their errors.

**What changes, `ball.js`, `hit` only** (`../r24-07b2r5q/build97.py` holds every old and new line; three lines):
```
start, two out:   t: Math.max(0, rn.run.read - (H && rn.from === 1 ? H.quick || 0 : 0))
start, clearly drops:   t: Math.max(0, rn.run.read * B.airRead + (from 2: wait) - (H && rn.from === 1 ? H.jump || 0 : 0))
askOf, with two out:   (nb === 3 && rn.from === 1 ? H.tight || 0 : 0)
```
- `jump` and `quick` act on every hit `hit()` handles, doubles too (he can't know yet). Not in `groundBall`. Not on halfway plays. The batter's ask isn't touched.
- **A word absent is 0, and does not stop the game** (unlike the eight): `hb10.json` must still play as it does.

**Proofs:** `gametest.js 1000 SEED`, every rule check passed on the merged build:

| | seed 7 | seed 8 |
|---|---|---|
| lever off; `h8.json` | `7aa3cff8`; `51818263` | |
| `hb10.json` (words absent) | `929c1c8b` | `b57b9d66` |
| **`../r24-07b2r5q/arms/hb15.json`** | **`e53d1a7f`** | **`6e11bc86`** |

Seasons 591 to 594 with `hb15.json`, file for file: `../r24-07b2r5q/out/hashes.txt`. Unit tests, average runner: asks at third from first .443 .443 **.479** (two out was .299), from second unchanged; starts: two out **.05 s**, clearly drops **.24 s**, on the ground .20 s, from second as before.

**Gates, eight seasons (591 to 598):** state.md 622. **The builder must not** move a number, add a word for the ground, or give these to the runner on second.
