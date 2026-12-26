# R2.4 step 4b25: hard flies that stay in, and the doubles that hide them (the brief)

*Dec 26, 2026; the architect, session 3; Claude's defaults. Report 521. Branch `claude/r24-04b25-1`. You are the only session changing `js/`.*

**The question:** why do hard flies that stay in the park fall for hits half as often as MLB's, and can that be mended with its cause while doubles stay right **by kind of ball**, not only in total?
**Read:** `state.md` 518a (point 2), 520, 520a, 515, 515a, 511c; `tools/lib/audit/r24arch/flysplit.py`, `deepflies.py`, `doubleskind.py`; `r24-04jb4/` (`read.py`, `wall.py`, `hard.py`, `hang.js`).

## Part 1: port 4b24 alone (in `js/`)
Apply `r24-04b24/port.diff` on today's `js/` (4e's managers are in it now). Prove it pitch for pitch: patched, without 4e, season 104 is `m1`'s; then with 4e. The one test that fails by luck gets more pitches, not a looser limit. Mend the comment on glanced fouls. All tests pass, new checksum, push. **Write to me then;** I check and merge it while you go on.

## Part 2: measure, on a copy
**What is known** (MLB 2024 to 2026 beside `m1`, seasons 341 to 344):

| Launch | Doubles a team-game, MLB / ours | Hits a ball that stays in |
|---|---|---|
| 0 to 20 degrees | .871 / **.959** | .470, .766, .638 / .468, .788, .609 |
| 20 to 30 | .506 / .464 | .452, .262 / .428, .233 |
| 30 to 60 | .109 / .085 | .111, .039 / .084, .023 |

So **the total is right by two faults that hide each other:** low liners become doubles too often (the soft ones most: 70 to 90 mph, .241 / .304), and flies too seldom. Straightaway to slightly pulled: .231 / .286. Triples: .137 / .152, too many from 95 mph and up.
Hard flies (95+ mph, 25 to 50 degrees) that stay in: .112 / .061. MLB's parks run from .054 to .251 (true spread .047, middle park .097); ours .036 to .084 (.005). At 35 to 50 degrees ours are simply always caught.

1. **MLB's own hard flies through our field first.** 515 found MLB's balls right on the whole; read these cells. If our field gives MLB's balls MLB's hits there, the fault is in where our balls come down; if not, it is the field.
2. **Causes to tell apart, one number each, expected size first:**
   - catches at the wall that are too sure (`wallReach` 10.5 ft for everyone; `legs.wall`); balls off the wall and how fast they are played;
   - carry that varies too little from ball to ball. MLB's needs 16 to 20 ft of it, contact gave ours about 3 then; **now about 10** with the drag and spin draws, MLB 14.9 with parks and weather in it (520c): wind, weather and spin. *Is it enough without wind, which comes after R?*
   - flies nobody catches at 35 degrees and up (sun, two fielders, misjudged): MLB .041 and .016, ours .004 and .000;
   - tall walls and odd corners in single parks: **size it, but don't build it;** it is 12c's.
3. **Low liners:** why does a soft one become a double: where the outfielder picks it up, how fast, or runners who are too bold? MLB's infield and outfield plays are in `fitof`'s data.
4. **Then one arm** with the levers that have a cause.

## Gates (part 2)
- **Changed by 520d.** Hits on hard flies that stay in, MLB's plain-park balls through our field: .072 to .090 in all; by launch .208 and .068 within .015, 35 to 40 at .018 or more, 40 to 50 at .004 or more. *(It was .085 to .105, from parks with tall walls in them.)* And no catch after the ball touched the wall.
- Doubles by launch, by side and by exit speed: each row of `doubleskind.py` within .025 a team-game of MLB's (now up to .054); their total 1.50 to 1.60 (520d: odd walls add about .04 in 12c); triples .1225 to .1513.
- MLB's own balls through our field keep MLB's homers and doubles as 515 has them; catches by time and distance no worse than its 32 of 36 cells.
- Homers 1.104 to 1.185, hits on grounders .2633 to .2741; whole curves typical 2.1 x, 13 of 66 over 4 x or fewer; game time within 5 %.
**A field or flight change is judged on MLB's own balls** (515a). Contact is closed: don't touch what 4b24 set.
**Seasons:** fit on 104 to 127 and 333 to 344 (341 to 344 are read now); whole curves on 104 to 106; judge once on 345 to 348. 353 to 400, 425 to 472 and 537 up stay unplayed. Never Montreal's park.
**Stop and write to me** if doubles by kind can't be mended without runners or fielders MLB doesn't have, or if carry's spread needs the wind.
**The report:** verdict first; the lever as a patch; what failed; defaults; what isn't verified; next prompt. Short and plain. No model names.
