# 7b2pt1: the plan, written before `js/` is touched. STOPPED at step 2 for the architect
**Nothing in `js/`, `tools/lib/gamecheck.js` or `tools/tests` is changed yet.**

## Step 1, done (`copies.sh`: both copies from nothing; all by `gametest.js 1000 7`, all checks passed)
| copy | levers off | its arm |
|---|---|---|
| the ground ball's, `/root/w/c49` | `7aa3cff8` | `t16f` `d367397a` |
| the steal's, `/root/w/p684` | `7aa3cff8` | `e4` `d86d3bda` |

`gametest.js` doesn't read `LEVERS` by itself: without a `B3_TWEAK` file that applies them it plays levers off and says nothing. Each arm above was played through its chain's own file (`rec40.js`; `r24arch/tweak.js`).

## 🚩 The stop: one key is held by both arms with different values (the sorting: `out/keys.txt`)
- **`BALL.two.pick`, `at.P[0]` only:** `t16f` **.823** s, `e4` **1.0** s. All its other words are the same.
- Where they come from: 1.0 is step 7b2q3's (629), in the base both chains began from. .823 is the ground ball chain's own, from step 7b2f34 (703, arm `t10`), and in every arm of that chain since, up to `t16f`. The steal's chain never touched the key.
- It doesn't bear on the three checksums (each arm alone carries its own value), only on `arms/joined.json` and part 6. With .823 in the joined arm, joined beside `e4` also holds this change, like the ground ball's other keys.
- **Not chosen here. The architect names the value.**
- The rest: 58 keys the same in both, 21 the ground ball's own, 17 the steal's own; no key sits inside another.

## The two conflicts (both `ball.js`): both can be kept
They appear only against the steal's copy WITH recorders (`r684c`). Against its plain copy (`p684`, the one the brief's `e4` checksum is proved on) `ball.js` and `game.js` merge with none.
1. **`groundBall`, after the choice of base:** the ground ball's side is `clean` and the recorders `G675`, `L15`, `A30`; the steal's is the recorder `hook623` and its helper `twoAt`. No play changes on the steal's side.
2. **`playOut`'s call of `hot`:** the ground ball's side is `see66` (a recorder) and the real change, `&& !B.misplay`; the steal's is the recorder `hot614`. Keep the ground ball's condition.
`r684c`'s change to `pitch.js` (4 lines) is recorders too: `p684` has none and plays the same `e4`.

## A point to settle with the key: recorders
`c49` has no plain copy: about 30 recorder names (`B3.G675`, `B3.S40` and so on) are mixed with its levers, and a few (`B3.X19`, the ball's flight asked again) act when a reader sets them.
**Proposed:** merge from `c49` and `p684`; leave every recorder out of `js/`, each removal proved by the three checksums; for part 6, play from a scratch copy of the merged `js/` with the recorders put back, its checksums shown equal to the repository's. The brief asks for the arms to be played in the repository, so this is the architect's to confirm.

## After the answer
Steps 3 to 5 as the brief has them, then 6 and 7. `BALL.misplay.P.airLost` and 692a's deflection marked as stand-ins. New levers absent or off in `tune.js`, one line each. From c49 outside `ball.js`: a fielder's choice with no out (`game.js`, `play.noOut`) and its error (`gamecheck.js`).

## The architect's answers (16:07 UTC, before `js/` is touched)
1. The joined arm takes `BALL.two.pick.at.P[0]` **.823**. **The sorting's rule: a key is an arm's own if that arm's chain changed it from the common base; the other arm's copy of the base value is not a claim.** `e4` alone still plays with 1.0.
2. Recorders stay out of `js/`, proved by the three checksums; part 6 is played on a scratch copy of the merged `js/` with the recorders put back, its four checksums shown equal first.
