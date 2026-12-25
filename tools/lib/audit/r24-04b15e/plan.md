# 4b15e: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 511.*

## Part 1, the ruler (written before `ruler15e.py` was run)
MLB's misses (Savant's one-inch steps, all balls hit, by type) are taken as a true miss cut at the edge of ball and bat (2.7 in), read with one blur and one zero for all types. Each is sent through the collision with MLB's own bats and set beside MLB's launch of every ball hit.
| | Expected | Odds |
|---|---|---|
| Blur that fits launch best | .4 to .8 in | 65 % |
| One zero for all types, off by less than | .4 in | 65 % |
| Launch by 10-degree steps, average gap | under 1 point | 55 % |
| Ruler and launch disagree by more than blur explains (stop) | no | 75 % |

**Read:** the ruler holds, better than I expected. Savant's miss is square to the way bat and ball close on each other, not up and down: taken so, the fair balls' launch gives Savant's middle within .05 in for every type and its spread within .07, nothing fitted, blur 0 to .3 (a level miss reads .3 in too high, more for slow pitches). Forward, all balls hit: MLB has 6.7 points more than told where told is short, 6.7 % of hit balls have no launch, no 10-degree step is over 2.1 points. No stop.

## Part 2 and 3, the arithmetic (written before `sim15e.py` was run)
The place on the bat becomes: middle by type less c1 x what the swing says (`mean`), one spread, cut at 2.7 in, square to the closing path. The chance in play is one curve of that place, less what the lines take.
| | Expected | Odds |
|---|---|---|
| One spread for all types gives Savant's steps within 2 points each (its own 1.18 for four-seamers comes from the cut) | yes | 60 % |
| Homers told for 100 fair balls with nothing else fitted | 4.2 to 4.6 | 55 % |
| Balls at 20 to 40 degrees 25 % or more | yes | 60 % |
| The topped side's extra loss (`over`) can go, as the old zero was .35 in off | yes | 50 % |
| `near.loss` can go | no | 70 % |

**Read (fits a0 to k0):** one bell and one spread fit every type; four-seamers' 1.18 comes from the cut (`bell15e.py`: spread 1.5, blur .4 to .6, all steps within 1.2 points). Homers told 4.46 (with nothing for topped balls 4.21), balls at 20 to 40 25.0 % (MLB 25.0 without caught fouls), fouls 51.6 % of hit balls (51.5). `over` (topped balls' extra loss) is needed, 1.0; `near.loss` is needed (curves 3 mph too soft without). A tie of the miss to the bat's rise fits to nothing: out. c1 .74 keeps e3's size on balls in play (.213, e3 .207).
**One told gate fails:** balls hit at 10 to 20 degrees, fouls too: 9.0 %, MLB 11.4 (2.4 short, 2 allowed); fair ones 14.5 (15.0). MLB's own misses with MLB's own bats give 9.1 to 9.6 there: it is fouls that go nearly straight back, not the fit.

## Before arm `p0` is played (fit k0, 901 to 904)
| | Expected | Odds |
|---|---|---|
| Lever off (`e3` on the new copy): 901 the same, ball for ball | yes | 97 % |
| The miss, each inch within 2 points; by type middle within .15, spread within .1 (read with Savant's blur, .5) | yes | 75 % |
| Homers a team-game (1.104 to 1.185) | 1.08 to 1.17 | 65 % |
| Doubles (1.516 to 1.642) | 1.36 to 1.46: fails | 75 % |
| Hits on grounders (.2633 to .2741) | .243 to .255: fails (infield is step 5) | 80 % |
| Strikeouts against `r11` (within .3) | -.6 to +.3 | 65 % |
| Fair balls at 50+ (7.8 to 8.7) and all in play (9.8 to 10.8) | 8.2 to 8.9; 10 to 11.2 | 60 % |
| Direction gap under 2.5, hard flies pulled 35 to 39 | both in | 80 % |
| Launch by height within 3, all types | yes | 65 % |

**Read (`p0`, 901 to 904):** the lever plays as told (place, launch, rise, depth to .1 to .2). The miss is in on every inch (most off .9) and every type. Homers 1.127, strikeouts -.29, triples .125: in, as expected. Doubles 1.382 and grounders .248 out, as expected. **Missed:** 50+ degrees 8.9 all, 7.1 fair (I told 8.6), and launch by height out for SL -4.3, ST, CH, FS -3.2. Two faults of the arithmetic: the line map counted caught fouls as fair (4b15d's `bendmap.py`), and the pitch's descent didn't change with height (1.1 degrees a foot). Both mended.

## Before arm `p1` is played (fit n1: c1 .74 to .80, the chance a little wider)
| 901 to 904 | Expected | Odds |
|---|---|---|
| Homers | 1.08 to 1.15 | 70 % |
| Strikeouts against `r11` | -.7 to -.1 (fouls 1 point fewer) | 65 % |
| 50+ fair; all in play | 8.0 to 8.7; 9.7 to 10.6 | 70 % |
| Launch by height, all types within 3 | yes | 70 % |
| Doubles, grounders | 1.34 to 1.42, .245 to .252: out | 80 % |

**Read (`p1`, 901 to 903 so far; 904 at the end):** launch by height mended, all types within 3; fair balls at 50+ 8.5, in. But fouls came out 49.6 % of contact (told 52.1; `p0` told 51.6, played 51.0), so strikeouts fell to -.91: **out**. Balls under 60 mph 5.7 %: out. All balls at 50+ 11.0: just out, from caught fouls (4.4 %, MLB 3.5). Homers 1.106 in, triples in, direction gap 2.1 in.

## Step 5, refit 1: the level of fouls. Before arm `p2` is played (fit q0: c1 held at .80; chance and exit losses refitted with fouls told 53.3 %, which `p1`'s offset makes 50.8 played)
| 901 to 904 | Expected | Odds |
|---|---|---|
| Fouls, % of contact (MLB 50.8) | 50.3 to 51.3 | 70 % |
| Strikeouts against `r11` | -.5 to .0: in | 65 % |
| Homers | 1.07 to 1.13; in (1.104 or more) | 45 % |
| 50+ fair; all in play | 8.0 to 8.6; 10.3 to 11.0 | 65 % |
| Balls under 60 mph | 4.6 to 5.4 % | 60 % |
| Launch by height, all types within 3 | yes | 70 % |
| Doubles, grounders | 1.34 to 1.42, .246 to .254: out | 85 % |

**Read (`p2`, 901 to 904; `p1` on four seasons reads the same):** fouls 50.65 %, launch by height, fair 50+ (8.37), miss, direction, exit: in. **Out: strikeouts -.54** (told in), homers 1.083 (just), all balls at 50+ 10.89 (just; caught fouls 4.4 %, MLB 3.5), doubles 1.388, grounders .253, balls under 60 mph 5.7 %.
**What trades:** `p0` has homers and strikeouts and lacks fair balls at 50+; `p2` the reverse. Told at c1 .77 with fouls and fair 50+ held: homers 4.36 to 4.40 (`p0` 4.54, `p2` 4.39 on the same tables). No fit has all three.

## The last arm, `p3` (fit s0: c1 .775, fouls told 53.8, fair 50+ told 8.0), with refit 2, the infield: `onRun` .0125 to .0145, `hot` .20 to .24
MLB's own balls through our field give .241 on grounders (MLB .267 to .269), so this part is the field's, not the contact's. A later first step fits too, but 507's table 6c says it is the wrong shape.
| 901 to 904 | Expected | Odds |
|---|---|---|
| Strikeouts against `r11` | -.40 to -.15: in | 65 % |
| Homers | 1.06 to 1.10: **out** | 75 % |
| Fair 50+; all | 7.8 to 8.3; 9.9 to 10.7: in | 65 % |
| Launch by height within 3, all types | yes, thinly | 55 % |
| Hits on grounders (.2633 to .2741) | .262 to .272 | 60 % |
| Doubles | 1.36 to 1.43: out | 85 % |
No drag refit follows: MLB's balls already give MLB's homers in our air (510), so it would hide a launch fault.

**Read (`p3`, 901 to 904):** as expected, two misses. In: strikeouts -.20, fair 50+ 8.11, all 10.52, grounders .2676 with every speed band, triples. Out: homers 1.067 and doubles 1.399 (both told out). **Missed:** splitters' launch by height -3.7 (told in; -2.6 in `p2`), hard flies pulled 40.0 % (39 allowed). Balls under 60 mph 5.9 %: still out. The contact doesn't hold on every gate, so 905 to 908 stay unplayed and drag alone.

# After the architect's three notes (fouls by exit speed, the tilt's turn, whole curves)
**Fouls by exit speed at 20 to 35 degrees, told (`foulev15e.py`):** out. 98+ mph 22 % foul (`e3` 49, MLB 13), 75 to 85 mph 38 (MLB 64). With no chance at all only 42 % of balls hit go foul (needed 53 on these tables), so the chance can't go.
**The tilt's turn on `p2`'s contact, told:** homers 4.27 (`rule8` 4.39), fair 50+ 9.6 %, direction gap 2.46 (2.16).

## Before arm `p5` is played (`p2`'s contact as it is, `rule8`, the infield as in `p3`; the architect's steer: no point between `p0` and `p2`)
| 901 to 904 | Expected | Odds |
|---|---|---|
| As `p2` within noise: homers 1.07 to 1.10; strikeouts -.65 to -.4 (both shown as misses); fair 50+ 8.2 to 8.6; launch by height all in | yes | 80 % |
| Hits on grounders | .264 to .271: in | 80 % |
| Doubles | 1.38 to 1.42: out | 85 % |

## Before arm `p4` is played (`p5` with the tilt's turn, 6 fitted numbers for 8; the chance refitted under it, fit t0)
| 901 to 904 | Expected | Odds |
|---|---|---|
| Direction gap under 2.5 (told 2.56, `rule8` 2.16; played about .15 lower) | 2.3 to 2.6 | 55 % in |
| Hard flies pulled (35 to 39) | 38 to 40.5 | 45 % in |
| Homers | 1.08 to 1.12 | 60 % |
| Fair 50+ | 8.0 to 8.8 | 65 % |

**Read (`p5`):** as expected (`p2` within noise; homers 1.069, just under what I told), grounders .267 in.
**Read (`p4`):** direction gap 2.43 and hard flies pulled 38.3, both in; homers 1.097 (gate 1.104), strikeouts -.16, fair 50+ 8.31, all 10.18, caught fouls 3.65 %. The best arm on the gates. Changeups' launch by height -3.1: just out. Whole curves on 104 to 106: typical x 2.6, 16 over 4 (`p5` 2.5 and 15; `g7` 2.1 and 12).
