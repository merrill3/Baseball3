# Step 7b2u6: the steal's race, rebuilt on what MLB measures (a build on a scratch copy; no verdict)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 668. **Scratch copies only: nothing in `js/` or `tools/tests`. Build seeds 675 to 678 only; the judged seeds 679 to 682 are NOT played by this session, whatever the rows say.** Four parts; commit and push after each. Write `plan.md` (what is built, what is fitted on which row, your own told lines) before any season is played.*

## Why
663, 663a, 663b (read 663b whole: it is the form). MLB's race is about .27 s wide after the catch, ours .17; a foot of jump and a tenth of the catcher's time are worth twice in ours what they are in MLB; nothing in ours differs from one try to the next for the same players. 662's arm `who` (runners' habit, leads, tables) is the base. Hold (the pitcher's side) is the NEXT session's, not this one's.

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 663a and 663b only (grep); `docs/overhaul/r24/gemini/steal-race-width.md` from "Tested by the architect" down; `tools/lib/audit/r24-07b2u4/HANDOFF.md` and `r24-07b2u5/HANDOFF.md` (copies, proofs, players, readers, traps); in the scratch copy's `js/core/ball.js` the functions `stealMargin`, `steal`, `stealOdds`, `clockRun` and `clockDist`, and in `manager.js` the CPU's steal (**read each whole before saying what it does**). Savant's tables as the hand-offs fetch them, one request at a time, a plain generic User-Agent. Downloaded tables hold names: outside the repository; **counts only in anything committed or printed.**

## Part 1. Two readings before building (MLB)
1. **The curve's shape.** On single tries of second (661's 632), men caught of 100 by fifths of the gain at release, and by fifths of the runner's distance from second at the catch where the catcher page gives it. Does one even spread (a normal's curve) fit within two errors in every fifth, or is it lopsided (caught too rare at small gains for an even spread)? **Build the even form unless this rejects it; if it does, build the lopsided one and say so.**
2. **The anchor.** MLB's runner gains 10.8 ft from first move to release on tries (10th, 90th: 9.3, 13.1), from a lead of 11.8 ft. By 561's curve (`BALL.clock`'s `tau`), how many seconds of running is that, at the runners' speeds on tries? That number, not 1.05 s, sets "delivery less the runner's start".

## Part 2. Build, behind levers, on top of 662's patch (`patch668.py`)
All off by default; with all off the copy still plays `7aa3cff8`, `39096a04` (`hbfw2`), `dab3db07` (`when`), `2dae6f0f` (`who`), all checks passed.
1. `STEAL.clock`: the steal's runner runs on 561's curve (`clockRun`), not the steady push.
2. `STEAL.run`: the seconds of running before release for a runner whose jump is the middle one (part 1's anchor); the delivery itself stays 1.05 s on the ball's side, so only the runner's start moves.
3. `STEAL.try: { sd, seen }`: a jump drawn on each pitch, in seconds; `seen` is the share of it the runner knows before he decides (it enters the chance the CPU and the manager's light judge by), the rest falls on the try. Sized so one runner's gain at release varies by MLB's 3.8 ft from try to try **among his tries** (661).
4. `STEAL.sd` and `BALL.playSd` as they are become **one spread after the catch**, a lever of its own (`STEAL.after`), with `STEAL.level` (seconds, either side) as the level's remainder.
Draws are made only when a lever is on. Third base takes the same form with its own level and spread.

## Part 3. Fit on the build seeds (675 to 678), on these rows and no others
| Lever | Fitted on (MLB) |
|---|---|
| `STEAL.level` | caught of 100 tries of second, 21.7 |
| `STEAL.after` | a foot at release on the same tries, 3.4 to 3.6 men caught of 100 |
| `STEAL.try.seen` | slow runners' gain on tries less fast ones', 1.6 ft (11.8 and 10.2, thirds by speed) |
| the tables and `green` (662's way) | tries of second of 100 chances 8.14; by score, inning and outs as 659 |
| third's level, spread and rate | caught 19.1 of 100; tries as 662 |
Use `emu662.py` and `luck662.py` to work sets out on seasons already played before playing a round; at most eight rounds.

## Part 4. Read on the build seeds: the rows NOT fitted
Each with its error, MLB beside it: **the catcher's tenth with the runner's distance at the catch and the runners' speed held (10.7 (1.2)); caught by fifths of catchers (27.9 22.9 21.9 18.1 16.0); a foot farther from second at the catch (3.2 (.8)); the same season's foot with speed held (-2.83 (.60)); our runner's distance from second at the catch (MLB 56.1 ft; 10th, 50th, 90th by catcher 55.0 56.1 57.3)**; thirds by gain (24.8 20.6 15.5); runners' tries 10th, 50th, 90th (0, 1.4, 4.9); the habit (.67) and what lead and gain explain (17 of 100); third base (two out 12.3; first and third 8.4); 614's rows with `r24-07b2u2/sd614.json`; runs a game against `who`. **Say which of these are past two errors and past three.** No verdict is given here: the verdict needs Hold and the judged seeds.

## Told by the architect (each with what would overturn it)
1. On 561's curve with the anchor, our runner's distance from second at the catch reads within 1 ft of MLB's 56.1: 7 in 10.
2. A spread after the catch of .22 to .30 s brings the same-tries foot to MLB's with caught at 21.7 (within 1): 7 in 10.
3. The catcher's tenth, distance and speed held, then reads 8 to 13: 3 in 5. *If it stays above 14 with the foot right, one even spread isn't the form: the catcher's own spread from throw to throw, or a lopsided ending, is missing.*
4. With `seen` fitted, slow runners gain .8 ft or more beyond fast ones on tries, and the same season's foot with speed held falls to between -2 and -4.5: 3 in 5.
5. Third base still gives too many caught with two out (above 18 of 100 for 12.3): 3 in 5.

## Report (section 668)
Lead with part 4's unfitted rows (ours, MLB, errors), then the fitted levers and what each was fitted on, then part 1's two readings. The whole spread where a row is one (10th, 50th, 90th). What cancels (the catchers' .10 s, the level's remainder: say how large `STEAL.level` came out and which way). Told and got. What was chosen after rows were seen. The checksums and the patched files' hashes. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md so a fresh session can go on from the fitted arm**). Branch `claude/r24-07b2u6` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
