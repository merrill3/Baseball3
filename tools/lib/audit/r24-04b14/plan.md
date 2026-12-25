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
