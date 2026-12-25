# 04jb-hang, the ball's time in the air with MLB's outfielders: the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 515.*

## Before arm `h1` is played (`w1` + the new flight, MLB's spots and legs, 512's patch out, the wall, the infielders' turn, a slower pick-up; 901 to 904)
Told on 48,000 of MLB's own balls in the air, for 100: singles 20.5 (MLB 21.3), doubles 8.8 (8.95), triples .8 to .9 (.80), homers 8.1 (8.06); `w1`: 20.7, 9.8, .6, 7.8.
| A team-game | `w1` | Expected | Gate | Odds in the gate |
|---|---|---|---|---|
| Homers | 1.141 | 1.17 to 1.21: told homers rise 5 % | 1.104-1.185 | 40 % |
| Doubles | 1.540 | 1.42 to 1.52: told doubles fall 10 %, a slower pick-up gives some back on grounders | 1.516-1.642 | 25 % |
| Triples | .133 | .15 to .20 | .1225-.1513 | 35 % |
| Hits on grounders | .2688 | .266 to .271 (grounders' flight hardly changes) | .2633-.2741 | 90 % |
| Double plays | .648 | .64 to .66 | .70-.78 | 3 % |
| Runs (read, not aimed at) | 4.28 | 4.30 to 4.45 | | |
If doubles or homers leave their gates while MLB's own balls are told right, the cause is our batted balls (contact), and I say so rather than bend the field.

## `h1` played, then before `h2`
`h1`, 901 to 904: homers 1.156, triples .142 in; **doubles 1.401, hits on grounders .2628, double plays .628 out**; runs 4.13. Only doubles were expected out. `balls.py`: MLB's own hitters would get 5.28 doubles for 100 fair balls on our balls (theirs 5.94), so the short part is our balls. Pop-ups staying fair rose to 9.0 for 100 (MLB 8.1): side spin levelled off on high balls.
`h2` = `h1` with levelling on lift alone (`pops.json`, "side unlevelled"). Expected, 901 to 904: fair pop-ups 8.4 to 8.8, doubles 1.40 to 1.46 (out), homers 1.13 to 1.18, hits on grounders .262 to .266, runs 4.13 to 4.22.

## `h2` played (905 to 908 had been seen by `q3` and `w1`)
| A team-game | Expected | 901 to 904 | 905 to 908 |
|---|---|---|---|
| Homers | 1.13 to 1.18 | 1.159 | 1.146 |
| Doubles | 1.40 to 1.46 (out) | 1.416 out | 1.396 out |
| Triples | | .142 | .146 |
| Hits on grounders | .262 to .266 | .2634 | .2653 |
| Runs | 4.13 to 4.22 | 4.179 | 4.167 |
| Fair pop-ups for 100 fair balls (MLB 8.1) | 8.4 to 8.8 | 8.5 | |
