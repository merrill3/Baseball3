# R2.4 step 4b8, the fourth trial: the plan, written before any season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b8-types.md`, its last part (owner's OK). `js/` stays unchanged. Today = this branch's engine in a salted copy (41a7cf741c53); build = the same with `trial2/trial.patch`, `trial2/diagnostic.patch` and a set of levers. Everything here is Claude's default unless it says otherwise. What isn't named stands as in `../trial3/plan.md`.*

*Seasons played before this was pushed: none. What follows rests on stored seasons.*

## 1. What moves
**One number: `CPU.pitch.zoneType.FC`,** 0.0394 today: what is added to the chance that a cutter is aimed in the zone, in every count. The build starts from `trial3/point.json`. Cutters' own `lean`, `take` and `reach` move only if the new aim pushes a cutter line out of the middle. No other type and no share moves.

**Aim:** cutters' zone % behind in the count at 60.15 over 104 to 127. The third trial's point has 60.50 there, the limit is 60.65, MLB 59.65.

## 2. The rule
`rule.json`, written by `mkrule4.py`: **all 260 lines are the second trial's, byte for byte** (the script stops if one differs). New are only the title, the note, two levers' names, the folder, and the fitting seeds: 104 to 127. The read is 305 to 328; 281 to 304 stay reserved, and `play.sh` refuses them.

## 3. Can the brief work? Checked first, on stored seasons
The third trial's point on all 24 spent seasons, with only cutters' zone % behind moved in the files (10,000 trials):

| Cutters behind | The chance at 24 seasons |
|---|---|
| 60.50, as played | 86.9 % (86.5 in 486) |
| 60.25 | 96.6 % |
| **60.15** | **96.7 %** |
| 60.05 | 96.7 % |

So 92 % is within reach if nothing else is pushed, and turning further than 60.15 buys nothing. The next lines are whiffs on sweepers (98.2 % alone) and on cutters (99.4 %).

**MLB's cutters, 2024-25, by the gate's own definition** (`mlbfc.py`): in the zone 42.29 % of the time ahead in the count, 53.15 even, 59.65 behind; 2.42 hit batters a 1,000.

## 4. The fit
0. **Today's engine on 104 to 115 again with my copy.** The stored seasons carry another stamp than 116 to 127, and the judge refuses a mix. They must equal the stored ones to the last value; if not, I stop. 116 to 127 carry my copy's stamp and are used as stored.
1. **The slope, not a round:** the point with the lean at 0.0094 (0.03 lower) on 104 to 107. A big turn, because one season's zone % behind for cutters scatters by about 0.45: over 4 seasons a small one would be lost. Nobody could freeze this arm.
2. **Round 1:** the lean set once from that slope, on 104 to 127.
3. **Rounds 2 and 3** only if round 1 doesn't reach the bar: the same arithmetic on what the rounds showed. Cutters' `reach`, `lean` or `take` only if a cutter line (whiffs, run value, swings t1 to t3) is what holds the chance down.

**What it does to other cutter numbers** is printed each round (`fc.py`): zone % ahead and even, use, run value, whiffs, hit batters.

## 5. How a point is chosen
1. Only a point with **no line missed and 92.0 % or more**, two-stage, at 24 seasons on 104 to 127, 10,000 trials.
2. **The first round that has both is frozen.** No further round then, even if another might read higher.
3. If none has after three rounds: stop, no read, and say what holds it down.
4. `point.json` is committed and pushed before the read. `play.sh` refuses 305 to 328 before that.
5. **The read,** 305 to 328, both engines, once: `rule.js judge`. No refit after.
6. If it passes: `test.js`, `gametest.js 1000 7`, the ladders with the build's rehearsal, worth, the old save, season time. And the extras: called strikes by side of the plate, sinkers by the reader's own method, whiffs by place. MLB's pitches can be had here.

## 6. Predictions
- The slope: 0.01 of lean is 0.57 points of zone % behind (4b2's fits used 57). Measured 45 to 70: 80 %. So the lean ends at 0.031 to 0.035: 75 %.
- Round 1's cutters behind: 60.0 to 60.3: 80 %. (24 seasons carry a standard error of about 0.09.)
- **Round 1 has no line missed and 92 % or more: 80 %.** Some round: 88 %.
- Cutters ahead and even also fall, by 0.2 to 0.5 points each, toward MLB: 80 %. They stay above MLB's: 75 %.
- Cutters' run value rises by 0 to 0.03, staying under 0.05: 75 %. Whiffs move by less than 0.3: 85 %. No second cutter lever is needed: 85 %.
- Runs, walks and strikeouts within 0.03, 0.05 and 0.05 of the third trial's point: 75 % each. The change itself is tiny; most of what moves is luck.
- The tightest lines: whiffs on sweepers, whiffs on cutters.
- **If frozen, the read passes: 88 %.**
- In the guards, the ladder's two-strike whiff line moves out of its band: 70 %. Season time within 3 %: 80 %.
- **Everything passes, save ladder lines the build must redraw: 65 %.**

## Rounds (written as they are played)
**The slope** (seeds 104 to 107, lean 0.0094): cutters behind 58.95 against the third point's 60.79 on the same seeds, -1.84 (standard error 0.28). So 0.01 of lean is 0.61 points, standard error 0.09. The run value of cutters rose 0.11 for that big turn, so about 0.02 for the one needed.

**Round 1** (`f1`): the lean 0.0394 to **0.0337** (-0.35 / 61). Nothing else. Expected: cutters behind 60.15, no line missed, about 96 %.

**Round 1** (`out/f1.txt`, `f1-chance.txt`, `fc-fit.txt`): **no line missed, 95.1 %.** Cutters behind 60.22 (third point 60.50 on the same seeds, -0.28, standard error 0.09), ahead 46.21, even 55.90; their whiffs 22.73, run value -0.060. The lowest lines alone: whiffs on sweepers 97.1 %, hit batters 98.7 %.

**Frozen: round 1** (`point.json`), by the way of choosing written first. 60.22 is a hair over the 60.1 to 60.2 aimed at; another round would only draw new luck. No other cutter number moved.

**My odds before the read:** no line missed, 88 %, as written above.

**The read, 305 to 328, both engines, once** (`out/judge.txt`, `fc-read.txt`): **no line missed of 252.** Cutters behind 59.99 (today 60.33 on the same seeds). The guards follow.

**The guards** (`out/guards/`): gametest, old save, worth, page check, time (+1.6 %) pass; the tests pass with three mends (`tests.patch`); the season test passes, its cap apart when other jobs ran. The ladders: 17 values besides the 24 named, limit 12, 13 of them nearer MLB (`ladtab.txt`). The report is `state.md` section 487.
