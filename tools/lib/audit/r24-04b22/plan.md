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
