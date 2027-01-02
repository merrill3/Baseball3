# 7b2q12 (report 756): home on a ground ball, sheet 1. Written before any season of the candidate
**Proof, done:** the repository gives off `7aa3cff8`, `joined4` `3465cbbb` and `5ace56cc`, `joined4n` `8dd628a9` and `5d2acdbb`. My copy, with the new lever in and absent and both recorders on, gives `7aa3cff8`, `3465cbbb`, `5ace56cc`, `8dd628a9`. MLB's readers gave back 738's counts (1,527 plays; 312 outs by both witnesses) and 639's shares in.
**Read from the code (not a comment), `groundBall` and `inPlay`, `js/core/ball.js`:** infielders stand by `BALL.spots.other` whoever is on second or third, with `BALL.spot.by`'s scatter; with the bases full `askAt` asks a margin at home that varies (`pick.home`, `homeSd`), less `late` from the 7th within a run; a runner at home is a sure out but for `safeBy`'s .07 s; a lost throw home is logged as a single.

## The inputs (MLB alone; tables `out/inputs.txt`, `out/corner.txt`, `out/fit.txt`; each year shown there)
1. **The plan: back, half way, in,** from the short or second baseman who had the ball (in: under 118 ft; 639's line). By bases and outs, and by the score (5) and inning (3). Three groups hold their own score and inning cells: third alone with second and third (910 plays), first and third (745), loaded (662); inside a group a (bases, outs) step on the log-odds. Joined, being under 30 plays: ahead by 3+ in innings 1 to 3 with 4 to 6 (all three groups); loaded ahead by 1 or 2 and behind by 3+, innings 1 to 3 with 4 to 6; first and third behind by 3+, the same.
2. **The corners follow the middle:** the first baseman is under 97 ft, the third baseman under 105, about as often as the middle is in OR half way, in every score cell (`out/corner.txt`). So both are in when the plan is in or half way. With a runner on first the first baseman holds the bag.
3. **Where each stands:** mean depth and angle and their spread by group, plan, batter's side. A cell under 30 plays takes the same plan from the other groups (starred).
4. **The choice, loaded: home or not** by who has it, outs and the plan. Short and second: back .01 and 0, half way .10 and .06, in .74 and .60. First: .14 and .10 back, .78 and .69 in. Third: .34 and .11, .75 and .54. Pitcher and catcher .63 and .56 whatever the plan (no start is tracked for them). Short with second pooled, pitcher with catcher, and the third baseman in with none out (22 plays) with the first baseman. All-safe choices have no start: their .44 at home (738's share) is put with those who are in.
5. **The runner out of 100 throws home on the force: 90.3** once the 4 named wild or dropped throws are out (our game draws its own), bounds 80.4 to 100. The bounds move the throws, not the outs: the more all-safe choices went home, the more throws.

## The candidate: one lever, `BALL.home` (`patch756.py`), null by default
The plan is drawn once a state for both clubs, off the game's stream; the men stand where 3 puts them; loaded, home or not by 4; the throw home gets the runner by 5; if it doesn't, a fielder's choice, all safe. **Decided before any candidate season (the architect agreed, Jan 2):**
- **Exit speed and the score are NOT in the choice,** though the brief's part 1 lists them: part 3 judges by both. The score enters only through who comes in.
- **When it isn't home, today's rule picks among the rest, untouched.** A table for second, first and third would be blind to the ball. Where those go is a read.
- A runner not forced: choice and runner as today.

**On MLB's own plays the table gives** (judged rows; MLB in brackets): home first by exit speed, one out 26, 19, 17, 15, 15 (28, 19, 20, 9, 8 on this count); none out 38, 31, 30, 27, 29 (35, 27, 25, 26, 32); level from the 7th 60 and 37 (69 and 43). So the hard ones with one out are the row most likely to miss.

## The reach check (631 to 634; ours and MLB's errors together; none past three, and no more past two than a sound build shows, counted by simulation)
| Row | MLB (error) |
|---|---|
| 1 to 3. Out at home of 100 loaded, by the runner's speed third | 21.3, 20.1, 19.9 (1.8 each) |
| 4 to 8. Home first of 100, one out: under 75, 75, 85, 95, 105 mph up | 26, 16, 18, 7, 6 (2.5, 2.7, 2.5, 1.7, 3.5) |
| 9, 10. Home then another, of 100 outs at home, none and one out | 23, 24 (3.6, 3.3) |
| 11, 12. Two elsewhere of 100, none and one out | 26, 34 (1.9, 1.5) |
| 13, 14. Home first, level from the 7th, none and one out | 67, 39 (8, 5.4) |
| 15. Outs at home on the force a league-season | 108 (6) |

MLB's home first is the NAMED throws; ours counts every throw home. So ours is shown two ways: as thrown, and less our all-safe throws home (what MLB's sources would name). **The second is the one beside MLB's number;** the first beside MLB's with .44 of its all-safe choices.
**Guards:** low balls that are hits with a runner on third by bases and outs, and by the plan at short and second (639: 28.3 in, 17.8 back); the 75 and the 30 against `joined4` and `joined4n` beside the null pair; double plays and balls in play a game; runs as a read.

## Told
*The architect's four stand in the brief.* Mine, each with what would overturn it:
1. Out at home by the thirds level within 4 (7 in 10). *Falls by 6 or more: the race still decides somewhere.*
2. One out, 95 mph up, home first is 5 or more over MLB's (7 in 10). *Within 3: the hard balls that are fielded are mostly from men standing back.*
3. Home then another comes down from 38 to 25 to 32 (3 in 5). *Still 36 or more: the relay from the plate is too quick, not the choice.*
4. Two elsewhere: 28 to 33 with none out, 33 to 37 with one (3 in 5). *Over that: today's rule turns too many once home is out of the way.*
5. Level from the 7th: 50 to 62, and 30 to 40 (7 in 10). *Under: the plan isn't being read.*
6. Outs at home 95 to 115 (3 in 5). *Under 90: too few loaded plays reach an infielder.*
7. Hits on low balls with a runner on third up by 2 to 5 of 100 (7 in 10). *More than 7: men placed wrongly.*
8. At least one of the 15 rows past two errors (7 in 10).

The information used here was obtained free of charge from and is copyrighted by Retrosheet, www.retrosheet.org.
