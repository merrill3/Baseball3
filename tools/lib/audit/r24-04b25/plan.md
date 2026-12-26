# 4b25: hard flies that stay in, and doubles by kind: what I found and the numbers I expect
*Dec 26, 2026; Claude's defaults. Report: `state.md` 521. Copy: this branch's `js/` (4b24's patch and 4e in it) with `lever25.py`; levers off it plays `js/` ball for ball.*

**Today** is `js/` at 071cceeb. All rates leave out Denver, our New Mexico and Montreal.

## What the balls say (before any arm)
1. **MLB's own 342,000 balls through our field** (`toss25.js`, `read25.py`): hard flies that stay in fall .076 (MLB .108, our played balls .059). So of the gap of .049, .032 is the field's and .017 our balls' (more of ours at 35 to 50 degrees).
2. **Outfielders are too sure** (`spare.py`, MLB's 104,809 chances by seconds to spare). Away from the wall, .3 to .5 s to spare: MLB catches 92 %, ours 98; .5 to .75: 97 and 100. At the wall, .5 to .75: 84 and 97; .75 to 1: 91 and 100; 1.4 to 2: 96 and 100. Ours are certain from .35 s on. Lever `BALL.miss`, four numbers, read off that table.
3. **Low liners** (`soft.py`'s table in the report): with a runner on first a soft liner (65 to 80 mph, 10 to 20 degrees) is a double 7.7 times in 100, with nobody on 3.8; MLB 3.9 and 3.2. Cause: a batter who takes second only because the throw goes to third or home is given a double (and third, a triple). The scoring rule says single, and so does MLB's data. Lever `BALL.onThrow`. It moves no runner, only the name of the hit.

## Arm a2, told before playing (104 to 107)
| A team-game | Today | Gate | I expect |
|---|---|---|---|
| Hard flies that stay in | .059 | .085-.105 | .078: **out**, the rest is our balls and MLB's odd parks |
| 35 to 50 degrees | .002 | .013 | .007: out |
| Doubles | 1.58 | 1.516-1.642 | 1.57 (-.09 by the scoring, +.07 by the misses) |
| Triples | .150 | .1225-.1513 | .146 |
| Homers, hits on grounders | | | no change but luck |
| Runs | | | +.05 |

## Arm a2, played on 104–107 (today → a2)
Homers 1.152 → 1.179, doubles 1.566 → 1.541, triples .1489 → .1423, hits on grounders .2652 → .2654, runs 4.41 → 4.52. Hard flies that stay in: .0757 (gate .085–.105: out). Doubles by kind out of .025: launch 15–20 +.033 (today +.042), side 0..15 +.028 (today +.044), side 30..50 −.027, exit speed 100–105 −.050.

Foul lines: with games counted right, played doubles at the lines are .249 (MLB .251) and .617 (MLB .646); only corner triples are short (.035 against .056). No lever there without a cause.

## Arm a3: a2 + each outfielder's own first step
Center fielders start .1 s sooner than the corners (fit on MLB's own catches, steady 2024–26). Played steps: LF .678, CF .597, RF .694.
Expected on 104–107: doubles 1.52 (±.015), triples .122 (±.004), homers 1.18, runs 4.48, hard flies that stay .074; launch 15–20 +.022, side 0..15 +.015, side 30..50 −.027, exit speed 100–105 −.055. If triples land under .1225 the arm needs the corner cause.

### a3 played on 104–107
Doubles 1.562, triples .1401, homers 1.154, runs 4.50, hard flies that stay .0757–.080 (all parks), launch 15–20 +.038, side 0..15 +.023, 30..50 −.020, exit 70–80 +.026, 100–105 −.043. My expected fall didn't come: the league's center fielders already start sooner than its corners (.635), so the change was .055 s, and the corners' slower step gave it back.

### The lines, found: a rolling ball slowed at one rate
On MLB's balls, hits off grounders are picked up at 240–250 ft whatever their speed; ours at 200 (60–80 mph) to 280 (104+). `rollDecel` 17 (508: "fitted; no published figure") is one rate for every speed. A rolling ball also feels the air: at 100 ft/s about 13 ft/s² of drag, at 40 ft/s about 2. Lever `BALL.turf`: past the infield the grass takes `turf` ft/s² and the air the game's own drag. Tossed low balls (82,198): turf 10 puts soft balls at the lines at 222 / 233 / 234 / 241 ft (MLB 231 / 223 / 226 / 235; today 186 / 215 / 176 / 219), triples off low balls .29 → .44 for 100 (MLB .48), corner triples in right 0–5 → 1–13 (MLB 5–15), doubles even.

`grassOn` (share of speed kept on an air ball's first bounce) was fitted with the old roll: refitted with turf 10 on 54,373 liners, .68 → .60. Liners at 90+ mph are then picked up at 302 / 317 / 275 / 309 / 307 ft (middle, gap, corner man, left line, right line; MLB 305 / 315 / 278 / 299 / 298; at .68 325 / 318 / 323 at gap and lines), doubles 15.70 for 100 (MLB 15.77), triples 1.05 (1.20).

## Arm a4: a3 + turf 10 + grassOn .60
Expected on 104–107: doubles 1.52 (±.015), triples .140 (±.006), homers 1.155–1.18, hits on grounders .266, runs 4.47; launch 15–20 +.018, side 0..15 +.012, 30..50 −.03, exit 70–80 +.022, 100–105 −.055 (our balls there are fewer: .014 of it), hard flies that stay unchanged (.080).

### a4 played on 104–107, and a fault in the measure
Doubles 1.526, triples .1413, homers 1.157, hits on grounders .2644, runs 4.49: as expected. **Savant gives launch in whole degrees, ours has decimals**, so `doubleskind.py` and `deepflies.py` set MLB's 14.5–19.5 beside our 15–20. With ours rounded (`doubleskind25.py`, `deepflies25.py`) hard flies that stay are .0858 (today, rounded: see 521), 15–20 +.017, and a hidden one shows: 10–15 −.043 (today −.005).

On MLB's balls 8–14° liners want .68+ of their speed kept on the first bounce, 15–25° .60 or less: sliding friction. The engine has that law (`bounceFric` 1.07), but on outfield grass it always ends at its floor. Lever `BALL.grassFric`, the grass's own: .7 with floor `grassOn` .55 (54,373 liners: doubles 16.01 for 100, MLB 15.77; triples 1.16, 1.20; misfit over 75 cells 3.33 → 2.90).

## Arm a5: a4 with grassFric .7, grassOn .55, dareBat3 .40 (was .35: the longer roll gives more triples)
Expected: doubles 1.56 (±.015), triples .137 (±.006), homers 1.16, hits on grounders .2645, runs 4.50; launch 10–15 −.025, 15–20 +.015, side −30..−15 −.02, 30..50 −.02, exit 70–80 +.03, 100–105 −.045, 105+ −.02; hard flies that stay .086.

### a5 played on 104–107, tossed on all of MLB's balls
Doubles 1.550, triples .1316, homers 1.157, hits on grounders .2646, runs 4.51, hard flies that stay .0852; every launch and side row within .021. Exit speed out: 70–80 +.034 (+.028 is which balls we hit, `speedrows.py`), 100–105 −.049, 105+ −.029 (MLB's liners there, tossed, come out right). Whole curves typical 2.1x, 12 of 66 over 4x (today 2.2x, 13). MLB's balls: doubles 6.19 for 100 (MLB 6.31, today 6.05), homers unchanged, hard flies that stay .0973 (MLB .108, today .0786), 32 of 36 catch cells within 3 points (today 32).
At the wall with no time to spare ours still catch 23–26 %, MLB's 13: `legs.wall` .50 → .56 s balances the wall's cells (74,875 tossed flies: hard flies that stay +.003).

## Arm a6 = a5 + legs.wall .56: the final arm
Fresh fit seasons 108–111, then judged ONCE on 345–348. Expected: doubles 1.555 (±.02), triples .133 (±.008), homers 1.157 (±.02), hits on grounders .2645 (±.0025), runs 4.52, hard flies that stay .088 (±.003), 35–50° .011; launch and side rows inside .025 (nearest the edge: 10–15 and −15..0 at −.02, 0..15 at +.017); exit rows 70–80, 100–105 and 105+ out as above.

a6 on 108–111 (fresh): doubles 1.567, triples .1392, homers 1.133, hits on grounders .2637, runs 4.45, hard flies that stay .0885, every launch and side row within .023; exit rows +.029, −.047, −.026. As expected. Now judged once on 345–348.

## After the architect's 520d: the wall mended, plain parks, and a sixth cause (read after a6 was judged; 345–348 stay a6's reading)
`BALL.wallLive`: nobody catches a ball after it touched the wall. On the plain parks' balls (22,654 at 20–50° and 92+ mph, 3 draws each) a5 with the mend reads .100 (.261 .093 .024 .005): too many, most at 25–30.
**Our outfielders start too far from their usual spots.** `BALL.spot.of` 17 ft (498 fitted it so that some flies would drop). Read as MLB's chances give it (`jitter25.py`: the feet a ball asked of him less the feet from his usual spot), MLB's spread is 10.9 ft straight back, 13.5 back and across, 14.3 across; ours 17.4, 17.8, 18.1. At 11.5: 12.8, 13.4, 13.7. Ours had 6 to 10 ft more to go on balls to the wall, so too many low ones fell there. Not the cause: standing deeper for strong hitters (`depth25.py`: .65 ft for 1 mph of exit speed, 1.5 ft one SD).
With it (wall misses .14 to .15 fading over 1.3 to 1.5 s) plain parks read .083 (.223 .070 .019 .004): every gate. Cost: doubles 5.76 for 100 (MLB 6.31), triples .23 (.53): many of ours came from an outfielder who happened to stand far away.
