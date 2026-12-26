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
