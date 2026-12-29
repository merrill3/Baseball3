# 7b2u2, set before the fit was done (Dec 29, 2026). The steal, when we try: one candidate, on a copy
Brief: `docs/overhaul/r24/07b2u2-steal-when.md`. Build seeds 667 to 670, judged 671 to 674 (once).

## How the brief was read where it left room (Claude's defaults)
- **The arm.** Each round's table is MLB's cell over ours on every round so far but the first, pooled (a try counts for what the new tables would make of it), because one round's four seasons carry an error of their own. If a round has all 24 cells within one error, that round is the arm. If six rounds go by without it, the arm is the table fitted on rounds 2 to 6 together (`r7`), whatever round 6 happened to read. *Written after round 2 was read and before round 3 was.*
- **The three tables overlap** (outs, score and hand each move the level), so each round solves them together. The early score table is fitted on innings 1 to 6; the judged cells are all innings and the 7th on, as the brief has them. Third has no score of its own: it takes second's.
- **Errors:** on each side the larger of counting's and the seasons' own; a cell's error is the two sides' together.
- **Outs of 100 tries of second:** every try, as 658 counted them; judged against the brief's own numbers, 20.4 with an error of 1.0 (so 18.4 to 22.4 passes, 17.4 to 23.4 is inside three). The same seeds' `hbfw2` is printed beside it.
- **614's 37 rows:** the arm less `hbfw2` on the same seeds, in errors of the pair, as 650b judged them; "a runner only" and "errors" are printed and not judged there, and here too. The choice's own rows are seven: first out at third (2), at home, double plays (3), infield hits.

## Found on the build seeds, settled before 671 to 674 are played
- 🚩 **The check on 614's rows, as 650b ran it, fails a lever that does nothing 65 times in 100** (`out/null614.txt`: 28 build seasons, fours against fours; some row past three errors 47.5 in 100, one of the choice's own past two 41.9). Its error is four pairs' own scatter and nothing else, though its header says "or the counting, the larger". The brief reckoned 97 in 100. **So a row's error is the pair's own scatter or the build seasons' (`sd614.json`, 28 seasons), the larger** (Claude's default); the lines stay the brief's (four past two, none past three, none of the choice's own past two). It then passes a do-nothing lever 75 in 100; what is left is mostly the clause on the choice's own seven rows (21.6). **650b's way is counted and printed beside it, and both verdicts will be reported.**
- The dry run of the judge was on round 6 (build seeds): 26 of 26 cells inside two errors; one row of 614's, outs of tries second to home, read 3.4 errors 650b's way.

## The arm
`arms/when.json` (`hbfw2` and `arms/w7.json`): no round had all 24 cells within one error (22, 6, 4, 1, 9, 3 past it), so it is the table on rounds 2 to 6 together. `gametest 1000 7` `dab3db07`, seed 8 `aedb4742`, all checks passed; `manager.js` d180db2ae722b89b, `tune.js` 64ae004eb8f29817.

## Told (before 671 to 674)
- **Every judged row's range:** `out/told.txt` (two errors of a four-season mean, from 20 build seasons). About 25 of 26 should fall inside.
- **The 26 cells pass: 9 in 10.** The 24 are inputs read back. *Overturned by outs of 100 tries.*
- **Outs of 100 tries of second: 19.8 to 23.5, middle 21.6**, over the architect's 19.4 to 21.4 (his line 3: 1 in 2). Past 22.4 (two errors): 1 in 5. *Why up: the tries are more often with two out and by slower runners.*
- **614's rows pass: 3 in 4** as judged, 1 in 3 counted 650b's way. **So a sheet: 2 in 3.**
- Outs by score, second (21 cells): no more than three past two errors, 4 in 5. *Third by score, -3 and -2: ours too few (.9 for 1.4), because third takes second's score table.*
- By speed: the slowest two fifths over by about .8 and 1.5 of 100; the fastest two under by about 1.5 and 1. First and third: tries near MLB's (8.8 for 10.1), outs still 23 for 8.
- Runs: within .03 a team-game, 4 in 5.
