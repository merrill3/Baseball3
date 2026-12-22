# R2.4a, try 2 of 2: the changed rule, written before any season of the new design is played

`phase2-r24.md` 3.4f, then 3.4e, over `fork.md` and `fork2.md` (with its rulings, sections 7 and 8). What isn't named here stands as written there.
**(D)** marks a detail the packet leaves open (Claude's default). No gate or band changes after this file is committed.
Read before it was written: the head's seasons 104-124 (for the bands of 3a and 3b and for `mMid`), everything in `state.md` 418-430, and a
code check of `spinRide` (section 6). No build season of the new design.

## 1. Seeds
| Use | Seeds |
|---|---|
| Fit and the chance to pass, salted by seed (`104-` ...), head and build | 104-124 |
| Judge, once, no refit | 125-130 |
| The changeup's hanger, judged | 125-136 |
| Ladders | 58 |
Gate 5's six samples: `r24a-125` to `r24a-130`, not salted.

## 2. The build
`build.patch` + `r24arch/spinworth/spinride.patch`. Levers; nothing else moves (h and g are dropped, CH as built but for `mMid` and `playC`):
| Lever | Range | Start | Fitted to |
|---|---|---|---|
| `spinRide.FF`, inches a z of the own spin draw | 0.15 to 0.35 | .25 | gate 10 |
| `spinPlay.FF` | 0.010 to 0.0165 | .0145 | 8, 8b |
| f, `TYPE.FF.usualSd` = f x [0.3, 0.8] | 0.10 to 0.30 | .15 | 1, 8, 9 |
| `play.FF` | 0.05 to 0.08 | .07 | 2, 5 |
| `mMid` | set once from the head's 104-124 (`mmid.js`): FF -.097, SI -.053, FC -.140, SL -.053, CU -.253, CH -.072, FS -.143 | | 3a, 3b |
| `playC`, each type | free | build.patch's, corrected **(D)** by the whiff gap already read on 113-124 | each type's league whiff % at the head's |

## 3. Gates that change
- **3a and 3b.** Band: 0.05 in, or 2 standard errors of a six-league mean where wider, never over 0.15. The standard error: 3a's seed SD over the 21
  leagues / sqrt(6) (`out/bands3.txt`); 3b uses the same. **All 14, the same for 3a and 3b, inches:**

| | FF | SI | FC | SL | CU | CH | FS |
|---|---|---|---|---|---|---|---|
| ivb | **0.064** | 0.05 | 0.05 | 0.05 | **0.052** | **0.057** | **0.140** |
| hb | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |

  3b's rest stays 0.05 on all 14. On the fitting leagues 3a is about zero by construction: no evidence.
- **New 10, ride through spin:** the four-seamer's inches of ivb per SD of the unit's mean rpm, velocity and arm angle held: **0.44 to 0.74** (MLB 0.59 +- 0.15).
  **(D)** The SD is the plain one within a season, as `read2.py` had it when it read MLB's 0.59; with the SD of the part that velocity and arm angle don't
  explain (gates 8, 8b, 9's scale) it is printed beside, not judged, because no MLB number was read that way.
- **Unchanged:** 1, 2, 3's SD and share lines, 3c, 4, 5, 6 (CH's hanger at most 2.51), 7, 8, 8b, 9. The noise factor stays 1.1 on the lines `fork2.md` section 8 names; it
  isn't computed again.

## 4. The fit and the chance to pass
- **At most five points are played, the start being the first (D, the stricter reading of "five rounds").** A point may be read on 8 seasons first (104, 107, 110, 113, 116, 119, 122, 124);
  the decision is on all 21, with the zeroed runs (3b) on all 21 as well.
- **Season-read gates:** 1, 2, 3 (SD, share, 3a, 3b, 3b's rest, 3c), 4, 6's league lines and hanger rows (CH's with twelve seasons), 8, 8b, 9, 10.
- **10,000 trials.** Each: (a) draw 21 seasons with replacement from the 21; (b) draw six from those with replacement, the same seeds for head, build and both zeroed
  sides; (c) six more the same way: CH's hanger is read on the twelve. Every statistic is worked out again on the set's pooled units (each season centred on its
  own mean, as `reads.py` does), not averaged over seasons; the league lines and hangers are means over seasons, as in `gates.py`.
- **Bands fixed first.** Those with a standard error in them (2, 3's SD, 3c) use **(D)** the bootstrap error on all 21 seasons x sqrt(21 / 6).
- **The chance** is the share of trials in which every season-read line passes. Printed: that share; each line alone; 8, 8b and 9 together. Seed of the random draws 20261222.
- **80 % or more: the judge. Under 80 % after the last point: stop, no strike,** the report says which lines hold it down. The 80 % doesn't move.
- **(D)** Before the judge the point must also pass gate 5 on the fitting samples `r24a-104` to `r24a-109` (worth) and in all seven directions, and the tests; a failure there is a
  point that doesn't pass.
- Said beforehand: the share is optimistic, because the point is fitted on the same seasons, and 3a and 3b are centred on them.

## 5. The judge and the fork
As `fork2.md` section 6 and `fork.md` section 7, on section 1's seeds. All pass: ship on the branch. Any miss: try 2 used, `js/` and the tests back at the head, the build kept as a patch.

## 6. `spinRide`, checked before the fit (it had no second reader)
Measured on the patched copy: at 0, `gametest.js 1000 7` gives build.patch's own checksum (64473da7). At 0.25 and own spin draw +1.3: ivb +0.325 in (0.273 at 5,200 ft), rpm +130, hb 0:
**the sign is right** (more spin, more ride). The same inches on the quality line in the pitch's hook, its usual hook, `moveOwn` and the CPU's `moveExpect` (+0.2906 at the mean
park); the pitch card draws from `breakOf` and `moveExpect`, so it shows them. **Budget:** the SD of ivb over 200,000 own draws is 1.647 in at 0, 0.15, 0.25 and 0.35 alike; the
own vertical draw gives up the room (variance left 1.97 to 1.85).
