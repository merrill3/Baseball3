# 7b2q8: the man on second on a ground ball: the reach check, then (only if it reaches) the third and last candidate. What I expect, before each part is read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2q8-third-candidate.md`. Nothing in `js/` or `tools/tests`. **Seen before, so not blind:** all of 642, and its paper check (`../r24-07b2q7/out/clock.txt`): the clock over ALL balls at -.59 took outs from 58 to 52 on paper and left the failed throw where it was (14.6 to 14.5). The clock at short alone was not put on paper there.
**The rebuild is proved** (`gametest 1000 7`): off `7aa3cff8`, `hbfw` `8044a012`, `second2` `2e192668`, `second2s` `a117a4ae`, `second2n` `cf18c7d9`; all rule checks pass. The branch `claude/r24-07b2q7` has the same hand-off as the work branch. Seeds 643 to 650 are replayed (spent: counted, never judged); 647 to 650 are checked against 642's hashes.

## Part 1. The reach check (`reach643.py`)
**How a play is re-weighted.** The log has, for each ground ball with the man on second not forced: where the ball was had, his speed and Baserunning, the seconds the ball beats him by (F), whether he went, whether the fielder threw at him, and what came of it. In the game his going is one draw at a chance p, and the throw one draw at a chance q (the look, then the ask beaten). So:
- he went: weight = p(new)/p(old); he held: (1-p(new))/(1-p(old)). p is the runner's own: his habit is a fixed draw from his id, speed and judge, so it is drawn again exactly (`habitdraw.js`). *(Changed before anything was read: I first wrote that the log doesn't have it; without it the spread between runners couldn't come back.)*
- he went and was thrown at: times q(new)/q(old); not thrown at: times (1-q(new))/(1-q(old)). Used for the proof and part 2b only.
- Every other play weighs 1. What a changed play does to the rest of the game is left out.
**Beside it, the same with less luck in it:** each play's expected count (p times q times the chance of the tag), from the same logged F.
**The proof, first:** `second2` to `second2s` (the habit out: only p moves) and `second2` to `second2n` (looks and ask: only q moves), each row of this play against the arm as played on the same eight seeds, within two errors of the pair. **Gate: the own outs and the failed throw both, in both arms, and no more than three of the other 28 rows outside in either arm.** *(Changed before anything was read, from one: at two errors chance alone puts 1.4 of 28 outside.)* If it fails I stop and say so.
**The change:** at short only, z gets -1.15 times F (the seconds the ball beats him by, as the game has them), and short's own line by direction is moved so that his share at short on these plays is the old rule's at every knot. One number from MLB, nothing fitted to an out or a throw. His speed's own +.132 stays (nothing else moves), though the clock carries some speed too: shown.
**Reaches:** own outs within two errors of 56 (4) and the failed throw within two errors of 7.2 (1.8), the error the pair's as 642 gated; and no other row of 642's gates lost that `second2` passes on these seeds. *628a's, A and B: only rows that hold these plays can move by a weight; the others stay as played, and I say which.*
**Told (chance):**
- The proof passes (4 in 5). `second2n` is the harder half (few plays carry its weight).
- Own outs fall by 5 to 10, to 54 to 60 (3 in 5); inside two errors (9 in 10).
- 🚩 **The failed throw hardly moves: 0 to 2 fewer, to 11.5 to 14 (4 in 5).** Why: a throw fails when the ball doesn't beat him, and that is where the clock sends him more, not less. **So it doesn't reach (4 in 5).**
- Direction, by who, held and up, fast less slow: all kept (4 in 5). *The likeliest to be lost: none.*

## Part 2. Read only (`beside643.py`, `hides643.py`)
- **(a) The clock over all balls (-.59):** own outs 3 to 7 fewer; the failed throw within 1 of part 1's (4 in 5).
- **(b) The ask's spread from 0 to .55, looks held:** outs fall and failed throws rise steadily; the failed throw crosses 7.2 near .2 to .3 s, where the outs are 70 to 85 (3 in 5). **No spread puts both inside with the looks as they are (3 in 4).** With the looks read again from MLB at each spread, the same (2 in 3). Over each look's own years: short's two and the pitcher's move the failed throw most, by 3 or less each (3 in 5).
- **(c) MLB's 21:** short and the pitcher have most (known by who: 6 and 1). Infield hits with second alone where he took third (148 a season): a sign of a first play at third in the code or the words on under 10 of 100 (3 in 5); a floor can be counted, a ceiling can't honestly (3 in 5).

## Part 3. Only if part 1 reaches. Told then, before a season is played.

**How short's line is moved (written before the reading):** his share is held at each knot of the line (the score over the knots), second alone, at his own habit's spread; the seconds are the game's own F at the moment the fielder has it. MLB's -1.15 was read on seconds foretold from what Savant shows, so it is a slope on the true seconds and needs no widening for our exact ones.
