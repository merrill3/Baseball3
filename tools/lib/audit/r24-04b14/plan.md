# The swing by height: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b14-uppercut.md`. Known to me when I wrote this: the brief's own tables, 496b to 499a, 498, `plan-review.md`, the code of `expect()` and `resolve()` in `p2c`'s copy. No MLB pitch counted, no game played by me.*

## 1. Method
1. **MLB again first:** `uppercut.py`, `highlow.py` run as they stand; then my own reader for the six places at flat, middle and steep hitters (10th, 50th, 90th of attack angle), and the gap up less down at the same three of its own spread.
2. **One recording of `p2c`** (104 to 106, used seeds). Each swing's miss is a formula of numbers the recorder keeps (mean, spread, timing, reach). So a lever's effect on every place is **arithmetic on real swings**, no games.
3. **Levers** (all in the bat's spread `sd`, none in `sd50`, so contact quality stays the league's):
   - `SWING.pathMiss`: the spread x e^(size x Swing Path x shape), the shape by height and by fast or slow. *Physical reason:* a bat that climbs steeply crosses the ball's line instead of travelling along it. High fastballs come in flattest, so the crossing is sharpest there. On slow pitches a steep bat turns being early into being too high, and that costs most on the low ones.
   - `SWING.highLow`: the spread x e^(t x feet above the middle), `t` one hidden number a hitter from the player's id (499, part 7).
   - Both centred, so the average hitter and the league's misses stay.
4. **Reach check:** the six places, the total and B's gap by arithmetic; homers by paired loose games (one SD of Swing Path for everyone, as 498 did). If it can't be done: stop and write.
5. **Before fitting B:** why do our hitters who miss more miss less up high (499a.2)?
6. **Play:** 104 to 106, two settings at most; then 473 to 480 once, with today's engine beside it for the rule's lines.

## 2. Predictions
| | Odds |
|---|---|
| MLB's six places come back within .05 of the brief's | 90 % |
| The levers reach A's six places, the total and B's gap together by arithmetic | 85 % |
| One number for all places fails A by place (low fastballs over high ones) | 85 % |
| Homers for one SD stay +.20 to +.26 with the spread's cost in | 75 % |
| Homers per SD fall inside +.17 to +.27 | 85 % |
| `t` needs .22 to .32 a foot for one SD on `p2c` | 65 % |
| The league's misses move less than .15 point before centring | 60 % |
| A and B don't disturb each other (either's numbers move less than a tenth) | 80 % |
| Swing Path ends worth -.05 to +.08 runs an SD | 60 % |
| Spread of general misses rises from 6.6 to 7.0 or more | 75 % |
| Spot the fake falls under .70 for hitters | 60 % |
| Misses on high breaking balls (a checkpoint, 32.9, MLB 26.9) mended by this | 10 % |
| 104 to 106: every gate holds on the first setting | 45 % |
| 473 to 480: every gate holds | 40 % |

## 3. The reach check (Dec 25, before any season of the new point): it can be done
*By arithmetic on `p2c`'s 1.03 million swings of 104 to 106 (`out/reach-p2c.txt`, `out/fit-u1.txt`) and by 2,000 paired games (`out/path-loose-u1.txt`).*
- **A trap found on the way:** the hidden number came out 0 for every hitter. `tune.js`'s `merge` drops any name `BAT` doesn't list, without a word. A row in `BAT` mends it; `reach.py` prints the number's spread, so it shows.
- **The shape needs four numbers, not one:** fastballs .045 up to 2.5 ft, rising to .142 at 3.2 ft; slow pitches .080 from 2.5 ft up, rising to .154 at 1.75 ft. One number for all places gives low fastballs +2.8 and high ones +2.1, against MLB's order.
- MLB's cost is taken 5 % up (+0.72 a degree), the middle of +0.69 (between hitters) and +0.75 (the same hitter a year apart).
- **`t` is .286 a foot for one SD**, counted from 2.42 ft, the middle of the pitches swung at, and at most 1.5 ft either way.
- **Centring:** a wider spread costs a bit more than a tighter one saves (+0.25 of a point for both levers together), so the two count as x - .256 x squared.
- **Why our hitters who miss more miss less up (499a.2):** not Contact alone (r -0.33). A point of general misses costs +1.18 down and only +0.90 up, because our bat's fixed place (`SWING.meet`) puts it well under high fastballs (1.9 inches): there a miss comes from where the bat is, and a hitter's own spread matters less. `t` doesn't mend it but drowns it: r -0.60 to about -0.2 (*arithmetic*; MLB +0.15 to +0.21).

## 4. Expected on 104 to 106 (`arms/u1.json`), written before it is played
| | MLB | `p2c` | Expected | Gate |
|---|---|---|---|---|
| Misses, one SD of Swing Path | +2.2 to 2.5 | +0.1 | +2.3 | 2.1 to 2.9 |
| Fastballs high, middle, low | +2.7, +1.1, +1.3 | 0 | +2.7, +1.2, +1.3 | within half, high the most |
| Slow high, middle, low | +2.1, +1.8, +3.6 | 0 | +2.1, +2.0, +3.5 | within half, low the most |
| Homers, one SD | +.22 | +.25 | +.215 | .17 to .27 |
| Runs, one SD (recorded) | +.05 | +.21 | -.02 | |
| Gap up less down (`highlow.py`) | 9.4 to 9.8 | about 3 | 9.6 | 8 to 11 |

Misses at a flat (10th), a middle and a steep (90th) hitter:

| | Fast high | Fast middle | Fast low | Slow high | Slow middle | Slow low |
|---|---|---|---|---|---|---|
| Flat | 23.2 | 10.5 | 17.3 | 26.7 | 17.3 | 34.0 |
| Middle | 26.7 | 12.1 | 18.9 | 29.4 | 19.8 | 38.7 |
| Steep | 30.2 | 13.8 | 20.6 | 32.0 | 22.5 | 43.4 |

The gap up less down at a low-ball, a middle and a high-ball hitter: about +12, 0, -12 (10th, 50th, 90th).

**The league:** misses +0.15 of a point over `p2c` on these three seasons (their leagues hold a few more Lift hitters than usual, +0.06 SD, which is chance: 40 other leagues average 0.00). Homers 1.15 to 1.17, runs 4.45 to 4.50, strikeouts +0.1 of a point, flies .240, doubles 1.58, the rest as `p2c`. Pitch lines out: 5 to 7.

## 5. The first setting on 104 to 106, and what I expect on 473 to 480 (written before they are played)
Every gate holds, so there is no second setting. `u1` is frozen (`arms/u1.json`).

| | Gate | `p2c`, 104-106 | `u1`, 104-106 | Expected, 473-480 |
|---|---|---|---|---|
| Misses, one SD of Swing Path | 2.1 to 2.9 | 0.0 (.12) | +2.19 (.11); paired games +2.23 (.07) | +2.25 |
| Fastballs high, middle, low | half of +2.71, +1.11, +1.34 | 0 | +2.65, +1.27, +0.96 | +2.65, +1.2, +1.25 |
| Slow high, middle, low | half of +2.14, +1.78, +3.55 | 0 | +1.89, +2.03, +3.28 | +2.0, +2.0, +3.4 |
| Homers, one SD (paired games) | .17 to .27 | +.25 | +.215 (.010) | not read from seasons |
| Gap up less down | 8 to 11 | 2.7 | 10.0 | 9.7 |
| Flies' hits | 239 on | 241.2 | 242.6 | 241.5 |
| Grounders, liners | to 285; 633 to 653 | 281, 639 | 279, 643 | 280, 641 |
| Pop-ups, choppers | 4 on; to 170 | 4.9, 160 | 5.2, 154 | 5, 157 |
| BABIP | .287 to .295 | .2903 | .2897 | .291 |
| Doubles, triples | 1.538 to 1.618; .117 to .157 | 1.587, .140 | 1.588, .137 | 1.587, .138 |
| Homers, runs | 1.10 to 1.18; 4.35 to 4.55 | 1.171, 4.49 | 1.174, 4.49 | 1.150, 4.43 |
| Pitch lines out of 490 | 8 at most, none by over half its band | 6 | 6 | 5 to 8 |

- **How A's gate is read, fixed now:** the seasons' own number (hitters of 400 swings, Contact held). The paired games stand beside it.
- **Most likely to fail:** doubles or homers by chance (homers are .006 inside on 104-106), and one pitch line. Odds that all gates hold: 60 %.
- `rule14.json` is `rulej.json` with this step's seeds; no line or band differs. Today's engine is played on the same eight for the rule's lines.

## 6. After
473 to 480: every gate holds, 5 of 490 pitch lines out. The report is `state.md` 500.
