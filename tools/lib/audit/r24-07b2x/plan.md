# 7b2x: runners doubled off after a catch. What I expect (Dec 29, 2026)
Written and pushed before any count of this step is made. Brief: `docs/overhaul/r24/07b2x-doubled-off.md`. Paper only; nothing in `js/` or `tools/tests`.

## Seen before writing (so none of it is blind)
- 637's table: a season, MLB's liners at infielders 126, 63, 17 off first, second, third (232 of 1,000 with a man on first), ours 40, 11, 4 (69); in the air ours 71 and 23 on flies, 45 and 11 on pops to infielders, 21 and 4 on pops to outfielders; MLB 18, 6; 10, 4; 0, 0. 85 of 100 of ours had left with the pitch.
- 514: on MLB's own balls the freeze gave 19 of 100 on infielders' catches (MLB 17.2), off second too many (20, MLB 9), off first too few (13, MLB 19).
- The code of `caughtBall`, `offense`, `goers`, `backTime`, `inPlay`, `steal` (part 1 is a reading of it). Read there, not counted:
  - `fullGo` sends runners with two out only, so a catch ends the inning: **every going runner of ours who is doubled off was stealing.**
  - The freeze asks `bb === 'line'`, 10 to 25 degrees by launch. **A liner caught under 10 degrees is `ground` in the code, and there the runner who isn't going can never be doubled off.**
  - The going runner runs until the catch, to 88 ft; he never looks up.

## Told
**Part 1 (how often each rule fires, ours).** All of ours doubled off while going were stealing (certain). A steal is on for 4 to 7 of 100 caught balls with a man on first and under two out (2 in 3).

**Part 2 (MLB).**
1. The words' and Retrosheet's counts of "doubled off" agree within 5 of 100 each year (3 in 4).
2. Of MLB's doubled off on liners to infielders, 35 to 55 of 100 were under 10 degrees (2 in 3).
3. 15 to 35 of 100 are by the fielder's own foot or tag, off first mostly the first baseman (2 in 3).
4. Off first: the first baseman's catch doubles most often (over 40 of 100), then second and short alike, third least (2 in 3). Off second: second base and short over third (2 in 3).
5. The rate falls as the ball's time in the air grows (3 in 4), and hardly moves with exit speed once time is held (1 in 2).
6. Full count, one out: off first on liners at infielders at least 1.5 times the other counts (3 in 4); on flies and pops the difference is under 5 of 1,000 (2 in 3).
7. Sprint speed: no slope I can tell from 0 (2 in 3). Spread between runners: no more than chance (3 in 4).
8. Tries: nothing records them. Throws away while trying: 5 to 25 a season (1 in 2).

**Part 3 (ours).**
9. Caught under 10 degrees by an infielder: 30 to 50 of 100 of our liners at infielders with a man on, and none doubled off unless going (2 in 3).
10. On liners the freeze does see, ours off first is under MLB's still (2 in 3), by .1 to .3 s of the runner's place and turn against the throw (1 in 2).
11. Our going runners are doubled off on 60 or more of 100 flies and pops (2 in 3).

**Parts 4 and 5** are told in `plan-b.md`, before they are worked out.

## What each count is made of, set now
- **Caught ball:** the batter is out on a ball in the air by the words ("lines out", "flies out", "pops out", "into a double play" by one of those, sacrifice fly), under two out, no bunt (by Retrosheet's `/B`). **Doubled off:** the words "doubled off"; Retrosheet's: the runner put out on the same play at the base he stood on. A runner out trying for the next base is not one.
- **Kind:** the words' verb (liner, fly, pop) by who caught it (infielder: P, C, 1B, 2B, 3B, SS). Beside it Savant's `bb_type`, its launch angle and speed, and Retrosheet's own letter.
- **Time in the air:** not published. Worked out: the engine's flight for the ball's speed and launch, to the distance where Savant marks it caught. Named as worked out.
- **Errors:** binomial over the plays, or the three years' own spread / root 3, the larger.
- **Ours:** `hbfw`, 631 to 634, through a scratch copy with a recorder that draws nothing (its `gametest 1000 7` must be `8044a012`).

## What could fool me
- The scorer calls a caught ball a liner because a runner was doubled off (the name follows the play): so every table is given by launch angle too.
- Second taken or not: a man on first with second taken is held differently; both given.
- Flies: a doubled-off runner on a fly is nearly always one who misjudged it, or was going; the count can't tell which, except by full counts.
