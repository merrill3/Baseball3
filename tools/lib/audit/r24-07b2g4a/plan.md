# 7b2g4a (report 728): plan, written before any row of ours or MLB's was read. Measuring only, no verdict, nothing fitted
**Arm:** `joined` (`6f906e00`), levers off `7aa3cff8`; both shown on the repository and on the recorder copy `/root/w/rpt` (`../r24-07b2pt1/reccopy.sh`, then `see728.sh`, one line that draws nothing). Seasons 631 to 634. MLB: Savant's balls in play 2024 to 2026 (`fetch.sh`), bunts out. Colorado's and our high parks out on both sides in every part.

## What each quantity is in the code (`js/core/pitch.js`, `resolve` and `steer`, read whole)
| Quantity | In our engine under `joined` | Savant's column |
|---|---|---|
| attack angle | `climb` (place met, pitch height and rise, his loft, his Launch rating's noise) | `attack_angle` |
| attack direction, to pull | `points` (`SWING.bat`: 1.51 degrees an inch of `meets` x turn x speed^.21, pitch inside, height, rise, his lean, its own draw of 3.1) | minus `attack_direction` |
| depth | `meets`, inches out front, where the bat meets it (direction and climb hang on it); `depth` is the older place, which misses and the place along the bat hang on | `intercept_ball_minus_batter_pos_y_inches` |
| bat speed | `bat`, this swing's | `bat_speed` |
| **tilt** | 🚩 **None per swing or hitter.** `SWING.dir.tilt` is a formula of the pitch's height only (15 to 45 degrees). The direction used it in the old rule; under `SWING.steer` it is computed and **not read**. It lives on only in the roll of balls glanced back (`hit.graze`) | `swing_path_tilt` |
| the ball's direction | `steer`: 1.396 x points + 9.09 x feet inside - .65 x u - (.895 - .65) x soft(u) + Swing Path, a draw, then the field's map; u = launch less climb. **No bat speed and no pitch speed in it** | `hc_x`, `hc_y` |

So the flat, middle and steep thirds can't be made of ours. **No stand-in is invented.** Part 1 reads: MLB's three thirds again; ours as one slope beside MLB's one slope; and both sides cut by thirds of the *pitch's height*, a cut that exists on both (Claude's default; named as another cut, not as tilt).

## The readings (fixed here)
- **Cut of 1 and 2:** ad24b's: launch -15 to 35, bat 60 mph up, every reading present. Regression: ball to pull on direction, bat speed - 72, attack less launch (part 1, ad24b's own form); with pitch speed - 90 and feet inside added (part 2). Ad24's narrow cut too (launch 4 to 10, -10 to 0, 10 to 25; within .25 ft of the middle).
- **Between hitters:** hitters' means (100 balls up in the cut, a hitter a year), weighted by balls, and inside hitters: everything less his own mean. Part 2 gives pooled as 660 did, hitters' means, and inside.
- **Camera's error:** ours raw, and with 3.8 (direction) and 3.6 (climb) degrees drawn on, the repository's own numbers (`../r24-07b2g4/tie.py`). 587's second answer guesses less (1.5 to 2.5), so the truth is taken to lie between the two. Seed 4.
- **Ball's direction, ours:** where it was fielded (`o.sp`, as Savant has it). MLB's from the written marks, (126, 205) feet by 2.375.
- **3:** direction by `meets` inside hitters, fastballs 91 up within .35 ft of the middle (ad24's cut), and all; the ball's direction by the bat's from the same regressions.
- **4:** fair balls: share with launch under -10 and under 0, by fifths of each side's OWN direction (a fixed-degree cut beside it would lean on the level, which 660 bars), each batter's side; top fifth less bottom. Fouls are not in MLB's file here, so this is among fair balls; ours with fouls beside it shows what that choice does.
- **5:** launch under 10 (and 10 to 25, 25 up), ten-degree bins of pull from the line, by side and speed. Two rulers: the plain written mark (all tables); and for 692a's four groups 692's own ruler (`../r24-07b2f23/part3.py`: tracked place for infielders' balls, scaled to the full count; right 85 up, right 95 up, left 85 up, left 95 up).
- **6:** hitters with 100 or more grounders (launch under 10) in a year: pull share = past 15 degrees to the pull side; also past 0. 10th to 90th raw, and with luck taken off (variance less binomial).
- **Errors:** the larger of the count's and the years' (ours: seasons').
- **Proof first:** balls in play a game, both sides.

## Told by me
1. **Ours has no rise:** by thirds of height our slope moves under .10 and MLB's own rises at least .10 from high pitches to low: 7 in 10. Ours as one slope .60 to .95 raw: 7 in 10, above MLB's: 6 in 10.
2. Bat speed at the same direction: ours within .10 of zero, pooled and inside: 8 in 10. (MLB's +.3, +.55 repeat on three years: 9 in 10.)
3. Direction by depth inside hitters, ours 1.3 to 1.7: 8 in 10. Ball by bat 1.2 to 1.6 raw: 7 in 10.
4. 610's tie: ours under half MLB's (under 0, top fifth less bottom): 6 in 10.
5. Hard low balls up the middle 1.08 to 1.20 in all four groups: 7 in 10.
6. Hitters' pull share on grounders, 10th to 90th, luck off: ours .8 to 1.1 of MLB's: 5 in 10.
