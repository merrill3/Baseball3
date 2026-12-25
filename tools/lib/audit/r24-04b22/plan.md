# What a steep swing does to the ball: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b22-steep-ball.md`. Known to me when I wrote this: the brief's tables, 500, 500a, 502, 502a, 503 part 1, the code of `uppershape.py`, `steep.py` and of `resolve()` in `v2`'s copy. No MLB ball counted, no game read by me. (`v2`'s seasons 104 to 106 were being replayed in the background as the starting point.)*

## 1. Method
1. **The cause, on MLB 2024 to 2026** (bat speed held, hitters of 150+ balls in play):
   - Launch per SD of angle by how well the ball is met (five fifths of the hitter's own balls), by place (high, middle, low) and pitch type (fast, slow), and for the same hitter a year apart. The hypothesis fails if the rise from worst to best isn't there within places, or goes a year apart.
   - "How well met" is read from exit speed over the most the swing could give, so launch and quality share a ball. A check that doesn't lean on exit speed alone: Savant's miss distance, if it is filled on balls in play.
   - **Which balls or harder balls?** Take the middle hitters' balls, turn each one's launch by the measured degrees for its quality, leave its exit speed alone, and read exit speed at 20 to 40 degrees and 95+ mph in the air again. That is the part from which balls go there; the rest is left over (error by drawing hitters again).
2. **Ours, by arithmetic on `v2`'s recorded balls** (104 to 106): each ball's own off-centre share is on file, so its launch can be redone with the tilt fading by it: `pathLA x path x (1 - fade x share)`. Two numbers, `pathLA` and `fade`; `fade` 0 is `v2` to the byte. Read the gates' table again; homers, hits and doubles through a table of our own field's results by exit speed and launch.
   - If the off-centre share alone can't make the five fifths (a ball can also be badly met along the bat or badly timed), say which part is missing before adding anything.
3. **Where ours gets 4.1 degrees from a `pathLA` of 3.2:** the parts named one by one (contact depth, height, the misses' shape) before anything is refitted.
4. **The spread between hitters' own mean launch,** chance taken out by split halves on both sides, before and after. A hidden trait only if ours is more than 15 % short.
5. **Expected numbers here, then 104 to 106** (two settings at most), paired games for runs, then 489 to 496 once.

## 2. Predictions
| | Odds |
|---|---|
| The rise from worst to best is there in all six places (fast, slow x high, middle, low) | 75 % |
| It is there for the same hitter a year apart, though noisy | 70 % |
| Moving balls alone explains more than half of the +.95 mph at 20 to 40 degrees | 60 % |
| It explains all of it, within the error | 30 % |
| Something is left over: steep hitters' balls in the air are also met better | 60 % |
| The off-centre share alone brings all five fifths within .6 | 40 % |
| `pathLA` for the best-met balls stays 3.0 to 3.8, `fade` .7 to 1 | 55 % |
| Pop-ups a SD fall into the gate (+.8 to +1.6) with no other lever | 60 % |
| Grounders a SD fall into the gate (-2.6 to -4.0) with no other lever | 55 % |
| Exit speed at 20 to 40 degrees reaches +.75 by itself | 50 % |
| 95+ in the air reaches +1.9 by itself | 40 % |
| Homers a SD stay in .17 to .27 | 65 % |
| Runs a SD come out between 0 and +.10 | 50 % |
| The spread between hitters' mean launch ends more than 15 % short, so a hidden trait is needed | 55 % |
| Doubles go up a little (0 to +.03 a team-game) | 50 % |
| 104 to 106: every gate holds on the first setting, doubles aside | 25 % |
| 489 to 496: every gate holds, doubles aside | 25 % |

## 3. The cause tested on MLB, and the reach check (before any lever is built or any season of a new point): the brief's lever can't do it; two small ones can
*MLB: measured. Ours: arithmetic on `v2`'s 347,000 recorded balls of 104 to 106. Tables: `out/mlb-cause.txt`, `mlb-share.txt`, `mlb-left.txt`, `ours-v2.txt`, `reach.txt`, `own-launch.txt`.*
- **The pattern is real:** launch a SD rises from the worst-met fifth to the best in all six places, in each season, and for the same hitter a year apart (+0.4, 0.2, 2.4, 2.6, 3.7). On low slow pitches the worst fifth goes the other way (-2.1, .4).
- **How much of the harder contact is only which balls go there:** at 20 to 40 degrees 53 to 78 % (two ways of turning the balls), 95+ mph in the air 49 to 60 %, grounders 95 %. **Something is left over.** Of the 95+ part, holding the side of the field takes 1.0 of 2.6 points: steep hitters pull their flies, and pulled flies are hit harder.
- **The brief's lever is wrong in one word: "off-centre".** Our worst-met fifth is no more off centre than the next (.64 and .60 of the core); it is badly met along the bat (22 % of the exit speed lost there, 9 % in the next). So a fade by the off-centre share, at any size, leaves 5 or more of 9 gates out, and makes contact in the air SOFTER (+.64 to +.37).
- **A fade by all the exit speed the ball lost does it,** still one number: launch + `pathLA` x path x (1 - fade x share lost), `pathLA` 3.5, fade 3.5. Everything lands in its gate except 95+ in the air (+1.3, gate +1.9).
- **What is left is MLB's own small gain:** a SD steeper, bat speed held, is met .19 (.06) points of the most better (the same hitter a year apart .50). `SWING.pathEv` .0022 (that size) brings 95+ in the air to +2.1 and exit speed at 20 to 40 to +.95. Not known: why.
- **The spread between hitters' launch** falls from 4.49 to 3.16 degrees (MLB 4.25), 26 % short: a hidden trait is needed (step 3).

## 4. After the architect's rulings (fade by exit speed lost: yes, but not below zero unless MLB's goes there; no exit-speed gain, 95+ in the air recorded; the hidden trait: yes): two gates now fail by arithmetic
*Nothing built or played. Tables: `out/floor.txt`, `foul-line.txt`, `side.txt`.*
- **MLB's tilt does not go below zero.** Worst-met twentieth +0.2 (.5), next twentieth -0.2 (.5), worst tenth 0.0 (.4); a year apart +0.2 (1.2). So the floor stays, and the 3.5 / 3.5 of part 3 had been fitting the worst fifth with a tilt MLB doesn't show.
- **Without sorting by exit speed the pattern holds:** launch a SD at the 10th, 25th, 50th, 75th, 90th: MLB 2.8, 2.6, 2.5, 2.5, 2.1; `v2` 4.3, 4.0, 4.0, 4.2, 4.1; floor 3.5 / 3.5: 2.7, 3.0, 3.1, 3.0, 2.2. By place grounders are still off: high fastballs -3.0 (MLB -3.8), low slow pitches -4.0 (-1.8).
- **With the floor, launch of the worst-met fifth can't get under +1.8** (gate 1.32), at any size tried. The tilt there is already near zero. 1.3 of the 1.8 is the foul line: a topped ball is pulled more by a steep swing, so it goes foul more often and isn't counted (a SD costs 3 to 4 points of the balls struck far over, none of those struck far under). With that taken out: +0.6. MLB's steep hitters also foul off more (+1.2 points of contact, ours +0.8), but its fouls carry no launch, so whether MLB's topped balls do the same can't be read.
- **Exit speed at 20 to 40 gets .64 to .74** (gate .75) at the sizes that hold the other gates. **With the side of the field held MLB's own number is +.64 (.10), and `v2`'s .60 (.06):** the same cause that moved 95+ in the air to 4b15 (side held 1.65 (.29) and 1.25 (.16)).
- **MLB's better-met balls, for 4b15:** +.19 (.06) points of the most as it is; depth held +.17 (.07), side held +.18 (.06), place, depth and side held +.11 (.07).

## 5. Rehearsed by arithmetic, then what I expect on 104 to 106 (`arms/w1.json`), written before it is played
*The owner said yes to going on (Dec 25). Gates as changed: launch percentiles a SD within .6; the worst-met fifth recorded, stop +2.0; exit speed at 20 to 40 with the side held, +.64 within .20; 95+ in the air recorded; all before any game of a new point.*
- **Fitted together** (`rehearse22.py`): `pathLA` 3.5, `pathFade` 4.23 with a floor at zero, `loft` 1.32 + 11.14 x share lost. No gate that stored balls can give fails. The rehearsal draws the hidden trait four times.

| | MLB | `v2`, stored | Expected | Gate |
|---|---|---|---|---|
| Launch a SD, 10 25 50 75 90 | 2.8 2.6 2.5 2.5 2.1 | 4.3 4.0 4.0 4.2 4.1 | 2.5 2.8 2.9 2.7 1.9 | .6 |
| Launch a SD, met 1 to 5 | .7 1.8 2.7 3.3 3.5 | 5.0 4.5 4.0 3.6 3.4 | 1.8 1.9 2.5 2.9 3.4 | stop 2.0; .6 |
| Grounders; pop-ups a SD | -3.3; +1.2 | -5.0; +2.5 | -3.5; +1.2 | .7; .4 |
| Exit speed 20 to 40, side held (raw) | +.64 (+.95) | +.60 (+.64) | +.58 (+.62) | .44 to .84 |
| 95+ in the air | +2.7 | +1.3 | +1.2 | recorded |
| Hitters' mean launch apart | 4.25 | 4.49 | 4.4 | 3.61 to 4.89 |
| the rest by fifth, 1 to 5 | 6.4 5.1 3.5 2.3 1.9 | 2.9 2.5 2.0 1.4 1.0 | 6.0 4.3 3.3 2.4 1.8 | |
| Runs a SD, paired | +.05 | -.014 | +.026 | 0 to +.10 |
| Misses; homers a SD | 2.2 to 2.5; +.22 | 2.20; .221 | 2.20; .212 | 2.1 to 2.9; .17 to .27 |
| Homers; BABIP; doubles | 1.14; .2907; 1.578 | 1.170; .2901; 1.595 | 1.172; .2904; 1.595 | 1.10 to 1.18; .287 to .295; stop 1.65 |
| Grounders; liners; flies hits | .269; .643; .254 | .281; .644; .240 | .282; .643; .239 | to .285; .633 to .653; .239 on |
| Pitch lines out | | 7 | 7 to 9 | 8 |

- **The likeliest to fail:** flies (at the edge, -.001 by arithmetic), pitch lines (four-seamers' homers sit on their limit, 6.10 against 6.09), runs a SD (the error is .02).
- **Not readable from stored balls:** misses (no lever touches them, so as `v2`), triples, where the ball goes (launch moves spray a little, so fouls over the line and doubles too), the side-held number (from the raw one's change), pitch lines but homers and ground balls by type, runs' second-order parts.
- Odds: every gate on 104 to 106 on this setting, doubles aside: 45 %. On 489 to 496: 40 %.

## 6. The first setting on 104 to 106, and the second (written before the second is played)
- **One gate fails: homers 1.1835 (.0104), ceiling 1.18.** All launch gates hold, 8 pitch lines out of 8 allowed, 31 of 114 checkpoints out (`v2` 33). Everyone's swing a SD steeper is worth +.083 runs (.028); `v2` on the same games -.041 (.019).
- **Why homers:** through one table of homers by exit speed and launch, `w1`'s balls are worth +.003 more than `v2`'s, as rehearsed; the other +.010 isn't in the balls' speed or launch. In 6,000 paired games `w1` hits +.014 (.009) more. So mostly chance, but the gate is the gate.
- **The second setting (`arms/w2.json`):** the usual swing .05 mph slower (`SWING.slow.up`; *arithmetic:* homers -.010, exit speed 88.55 to 88.50, MLB 88.4). Lower launch would have cost four-seamers' ground balls (35.29, limit 35.35). With it `pathLA` 3.35 (the median was .54 over, limit .6) and `loft` 1.2 + 10.8 x lost (hitters stood a little too far apart, 4.49 against 4.25).

**Expected on 104 to 106:** homers 1.173, runs 4.48, flies .2393, grounders .282, liners .645, BABIP .291, doubles 1.595; launch a SD at the five percentiles 2.4, 2.8, 2.8, 2.5, 1.7; grounders -3.6, pop-ups +1.1; exit speed at 20 to 40, side held, +.57; mean launch apart 4.35; runs a SD +.06 (24 paired runs, error .02), homers +.21; pitch lines 7 to 9. **The likeliest to fail:** flies (.0003 to spare), pitch lines, homers. Odds every gate holds: 35 %. If one fails, the step stops here.

## 7. The second setting on 104 to 106, and what I expect on 489 to 496 (written before they are played)
Every gate holds on 104 to 106, 8 pitch lines out of 8 allowed. `w2` is frozen (`arms/w2.json`). Runs a SD, 12,000 paired games: `out/pair-v2-w2.txt`.

| | Gate | `v2`, 104-106 | `w2`, 104-106 | Expected, 489-496 |
|---|---|---|---|---|
| Launch a SD, 10 25 50 75 90 | 2.8 2.6 2.5 2.5 2.1, .6 | 4.3 4.0 4.0 4.2 4.1 | 2.6 2.8 2.9 2.6 1.6 | 2.5 2.8 2.8 2.6 1.75 |
| Launch a SD, met 2 to 5 (worst: stop 2.0) | 1.8 2.7 3.3 3.5, .6 | 4.5 4.0 3.6 3.4 (5.0) | 1.8 2.3 2.9 3.4 (1.84) | 1.9 2.4 2.9 3.3 (1.85) |
| Grounders; pop-ups a SD | -4.0 to -2.6; +.8 to +1.6 | -5.0; +2.5 | -3.6; +1.0 | -3.5; +1.1 |
| Hitters' mean launch apart | 3.61 to 4.89 | 4.49 | 4.20 | 4.25 |
| Misses a SD; gap | 2.1 to 2.9; 8 to 11 | 2.24; 9.9 | 2.22; 10.0 | 2.25; 9.9 |
| Homers; runs | 1.10 to 1.18; 4.35 to 4.55 | 1.170; 4.48 | 1.173; 4.50 | 1.160; 4.48 |
| BABIP; doubles; triples | .287 to .295; stop 1.65; .117 to .157 | .2901; 1.595; .140 | .2903; 1.584; .142 | .2930; 1.615; .144 |
| Grounders; liners; flies hits | to .285; .633 to .653; .239 on | .281; .644; .240 | .281; .641; .240 | .2845; .645; .241 |
| Pitch lines out | 8 | 7 | 8 | 7 to 10 |

- `v2` on 481 to 488 read higher than on 104 to 106 in BABIP, doubles and grounders' hits, so I expect the same of `w2` on eight seasons.
- **Not readable from these seasons:** exit speed at 20 to 40 with the side held, the slow swings (the recorder writes no bat speed or side for every swing in this form), runs and homers a SD (paired games).
- **The likeliest to fail:** pitch lines, grounders' hits. Odds: pitch lines 55 %, grounders 60 %, flies 85 %, homers 85 %, the launch gates 85 %; every gate 30 %.

## 8. 489 to 496, played once
**One gate fails: 10 pitch lines out, 8 allowed.** Every other gate holds; doubles 1.627, recorded, under the stop. Nothing is retuned after this. The report is `state.md` 504.
