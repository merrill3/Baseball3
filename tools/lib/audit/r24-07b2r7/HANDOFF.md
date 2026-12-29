# Hand-off from the runner session (Dec 29, 2026): for 7b2r7b
Branch `claude/r24-07b2r6`; reports 632, 634, 635, 635b. Read `../r24-07b2q/HANDOFF.md` first; this says what it lacked. **Nothing under `/root` survives the machine.** I haven't run this list from nothing in one go.

## What the old hand-off lacked
- `copy61.sh` no longer runs on today's `js/`. Use `copy75.sh` alone, also for the tosses' copy.
- Don't run `build97.py` or `build100.py`: both are in `js/`. Only `build98.py` (the recorder's hook).
- 12 draws a hit is confirmed: 78,045 hits, `g4x.f32` 89,907,840 bytes.
- `mlb.py` runs without 2021 to 2023.
- `r24-07b2q2/gates.py`, `gb.py` and `runs.py` have their folder, seeds and arms written in. Copies set for `/root/w/r635`, 623 to 626, `hbf` and `hbm` are here.

## Rebuild, for 7b2r7b only
1. **MLB:** `r24-07b2f/fetch.sh bip` (balls in play); `r24-07b2f2b/fetch.sh` (sprint speeds, `lb`; its long `br` part isn't needed); then `python3 -I -W ignore r24-07b2r/mlb.py`, which writes `/root/w9/m.pkl`. **`behind.py` needs only that.**
2. **`/root/w/outparks`:** `node r24-07b2f2-turn/parks.js COPY > /root/w/outparks` (`both.py` and the gates need it).
3. **The scratch copy:** `sh r24-07b2r5/copy75.sh COPY`, then `python3 -I r24-07b2q/build98.py COPY`, then `python3 -I r24-07b2r6/build632.py COPY` (levers `one3`, `legs`: `hbm` needs them).
4. **Prove it,** in COPY: `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7` (then 8). Without `B3_TWEAK` the levers are silently ignored and you get the plain game.
5. **Seasons:** `COPY=/root/w/copyL sh r24-07b2q/play623.sh /root/w/r635 ARM ARM.json 623 624 625 626 </dev/null`. About 3 minutes an arm.
6. The tosses (`q-g4x.pkl`, `k.pkl`) are for the clock's readers only. 7b2r7b doesn't need them.

## Arms (`arms/`), run on the copy above, every rule check passed
| Arm | What | Seed 7 | Seed 8 |
|---|---|---|---|
| off | the game as it is | `7aa3cff8` | `7bb6f478` |
| `hbf` | the working arm | `d6d13505` | `b2d7bfc8` |
| `hbm` | `hbf` with `BALL.clock.one3` .17 and `legs` .05 | `d98c698d` | `833731b3` |

Season hashes, 623 to 626: `out/hashes.txt` (first 16 digits of sha256).

## How `out/behind.txt` is counted, so ours can be counted the same way
- **Plays:** an outfielder has the ball (`pos` 7 to 9), under two out, two or more on; events `field_out`, `sac_fly`, `sac_fly_double_play`, `double_play`; no bunt, no error in the words, not Denver. Leave Denver and Montreal out of ours (`both.OUT`).
- **Pairs (lead, behind):** second and third (3, 2); full (3, 2) and (2, 1); first and third (3, 1); first and second (2, 1).
- **The lead:** made it (ended past his base), stayed, or out advancing.
- **The one behind goes:** ended past his base, or was put out past it. **Out of tries:** put out past it.
- **Doubled off** (put out at the base he stood on): the pair is dropped and counted apart.
- **Most tables are over flies where the lead made it.** Depth is feet from home, cut at 260, 290, 320, 350; fifteen cells by field.
- **With one out, an out on the lead ends the inning** and MLB's words don't say whether the other went. Count ours so too.
- MLB's depth is Savant's mark (`hc_x`, `hc_y` times 2.375), ours the catch itself (`dist`).
- 🚩 **Our recorder can't count this yet.** `rec49.js` (`caught49`) writes rows for runners on third and second only, with none for the man on first and none for a runner doubled off. An arm where the one behind moves needs his row, his end and his out.

## The readers, and what their controls said
| Reader | Reads | Control |
|---|---|---|
| `r24-07b2r6/joint.py`, `joint2.py` | the clock's numbers together | **failed**, and again after its mend (632) |
| `r24-07b2r6/airlib.py`, `air2lib.py` | his error and the throw's luck, hits in the air | **failed**, twice (632) |
| `r24-07b2r6/savant.py` | Savant's own chance and a throw's mph | passed (634) |
| `r24-07b2r6/stand.py` | a stand-in for that chance | **failed** (.62, asked .93) |
| `behclock.py` | seconds to spare on a tag-up, his ask | a lone man on second passed after one mend; **noise control failed** |
| `cellfit.py` | the ask of the one behind, by counts | **failed** (0 reads .39) |
| `behind.py`, `thirdouts.py` | counts only | no control needed |

## Traps
- **`both.py`'s `out` and `tried` count a runner doubled off as an out on a try.** On tag-ups to third that is 40 of 83 outs. Use `ob >= to`.
- 78.9 and 80.3 are how often the *lead* made it. I got that wrong once.
- Say which arm a number of ours is from: I set `hbm` beside MLB where `hbf` belonged.
- Our own flies have the seconds exactly; MLB's carry noise (a lone man's width is .55 s against our .25). Don't put MLB's seconds on both sides of a fit.
- Savant's throw list has mph and a play id: no base, no time.
- Don't name a script `clock.py`: older ones import one of that name.
- The work branch is merged by squash, so merging it back gives false conflicts in `state.md`. Look, then check that nothing of either side is lost.
- Loading `m.pkl` and four seasons takes seconds; `gates.py` about a minute. Run slow parts side by side.

**Seeds:** 623 to 626 played (`hbf`, `hbm`). **627 to 630 unopened.** Never 585 to 590.
