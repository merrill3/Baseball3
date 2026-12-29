# 7b2q4: the runner who isn't forced, on a ground ball. What I expect, and the rules, before anything is read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2q4-runner-not-forced.md`. Nothing in `js/` or `tools/tests` changes. Written and pushed before MLB's plays or our seasons are opened.

## Seen before writing this (so none of it is blind)
- 637: out at the next base, not forced, 319 against 15; fielder's choice with an error 294 against 27; batter to second on the throw 297 against 158. 623 and 628: men on first and third, under two out, the first out at home 12.2 of 100 (ours .6). 621: short and second start about 16 ft apart in depth, in or back, with a man on third.
- The code (part 1, below): read before the told lines, so what I tell for ours leans on it.

## Part 1, read from the code (not a run; `ball.js` `groundBall`, lines 893 to 1060)
1. One pass, no second look: each runner's end is fixed (`plan`) before the fielder chooses.
2. Forced, two out, or already going with the pitch: he goes.
3. Not forced, under two out: he works out the seconds a throw straight to HIS next base would take (the fielder's own hands and the arm as seen, .12 for the tag), takes off his own run, adds an error (`judge`, .14 s), and goes only if that leaves more than `BALL.dare`, .08 s.
4. So he goes only when he believes he beats the throw to him. He never asks whether the throw will go to first instead, on which side of him the ball is, or how the infield stands.
5. A man on second goes only if third is open or being left.
6. Under two out the fielder takes the farthest base he has by more than .12 s (`askAt`; `pick` acts on forced runners only). A runner not forced counts as an option only if `plan` sends him.
7. So a try at him needs two errors at once: the runner misjudging by .2 s or more. That is why there are 15 a season.
8. With two out a runner not forced is never thrown at: the choice is forced runners and first.
9. If the fielder throws elsewhere, the runner's end doesn't change: nobody goes on the throw to first.
10. The batter's end is first or out; second only when a relay goes wild. The 158 a season are on hits, none here.
11. An error (a fumble, a wild throw) moves everyone one base (`errorPlay`), the batter to second 1 time in 4.
12. A tag that misses (`safeBy`) with a throw at a runner: all safe, logged a single.
13. There is no rundown, no fake, no "look him back".
14. The infield stands by the batter's side and one of three states: nobody on, first only, any other (`BALL.spots`). Not by outs, score, inning, or whether third is taken. "Other" is MLB's average of in and back.
15. `BALL.spot.inf` scatters each man by some feet at random; it means nothing to the runner or the defense.

## The rules for the counts, set now
- **A play:** in play, no bunt, launch angle 9 or less (ours under 9.5), first handled by an infielder, the pitcher or the catcher; a runner who isn't forced (second alone; third alone; second and third; first and third: the man on third). Denver out, ours Montreal and Denver out. Liners caught in the air are out (MLB by the words, ours by the code).
- **The runner's end** comes from the play's words; Retrosheet's codes are the second witness (the same counts from the codes, no words). If the two differ by more than 3 of 100 on held, up or out in any state, I stop and find out why.
- **Held**: ends where he was. **Up**: safe further on. **Out at the next base**; **out another way**: out at his own base, or a rundown (four hands or more).
- **A try at him** = he was put out at the next base, or he was safe and the words or codes name a choice or an error on a throw to that base. A runner who went and drew no throw can't be told from one who beat a throw: said, not guessed.
- **Side of the ball, man on second:** behind him = the ball crossed right of second base (direction over 0), in front = left. **Man on third:** by who had it, and by feet from home.
- Errors: over three years' values beside the binomial one; the larger is used.
- **"In" (part 3):** depth = feet from home of the start's square (middle: sx + 7, sy - 6.5). For each position and batter's side, the line is the depth that 2 of 100 starts lie under with nobody on. "In" can be told from "back" if with a man on third and under two out (a) at least 20 of 100 starts lie under that line at short and second, each year, and (b) the depths there show two humps, with a dip between them of at least 15 ft on the grid. If not, no "in" is counted, only the depth.
- **Ours (part 4):** `hbfw`, seeds 631 to 634, by the recorder (`plan` isn't in the log, his end is).

## Told (chance)
**Part 2, MLB, under two out**
1. Man on second alone: ball behind him, he moves up on 75 to 88 of 100 (3 in 4); ball in front, 20 to 38 (3 in 5). Out at third 2 to 5 of 100 over both (3 in 5), nearly all on balls in front.
2. Man on third alone: scores 45 to 60 of 100 (3 in 5), held 30 to 45, out at home 6 to 12 (3 in 5).
3. Man on third with a man on first: scores 60 to 75, out at home 8 to 13 (3 in 4).
4. Second and third: out at home 8 to 14; the man on second moves up less than when he's alone (1 in 2).
5. One out against none: the man on third goes more with one out (4 in 5), by 5 to 15 of 100.
6. Two out: an out on him under 2 of 100 (3 in 4).
7. The largest part of the 319 is at home, 55 to 75 of 100 (2 in 3).
8. Softer balls: he scores more often (4 in 5).
9. Of the 294 choices with an error, half or more have a runner who isn't forced on second or third (2 in 3).
10. Batter to second on a throw: of the 297, under a fifth on infield grounders (3 in 5); so that gap mostly isn't this play.

**Part 3**
11. In can be told from back on the grid at short and second (3 in 5); at first and third base it can't cleanly (1 in 2).
12. With a man on third and under two out the infield is in on 35 to 55 of 100 (1 in 2); more with none out? no, more with one out (3 in 5); more when close and late, and least when the defense leads by three or more (4 in 5).
13. In: he scores 15 to 35 of 100 fewer than back; out at home 3 times as often (3 in 5).

**Part 4, ours**
14. Man on third alone scores on 20 to 40 of 100 (2 in 3): under MLB. Man on second moves up on balls behind him 60 to 85 (1 in 2), on balls in front 5 to 20.
15. Out on him under 1 of 100 everywhere (9 in 10). The batter out at first more often than MLB's by about what the runner's outs and choices are short (3 in 4).

**The answer**
16. Both are missing: the runner on third holds far too often, and the defense has nothing that plays him. More than half of the 304 are the runner's going (2 in 3), since our defense already takes any runner it can get by .12 s.
17. A candidate with no missing number: 1 in 5. The missing one, I guess, is when he starts and how far he leads off third.

## Told for part 5 (written after parts 2, 3 and 4 were read, before any candidate is played; Dec 29, 2026)
**Seen by now:** `out/tables.txt`, `starts.txt`, `bydepth.txt`, `rule.txt`. MLB's man on third goes 99 of 100 with short or second back, and 21 to 80 when in (by outs and men on); nearly always with a man on first. MLB's man on second goes by who has the ball and its side. Ours asks only whether he beats a throw.
**A slip mended before this was written:** with one out and a man on first, a double play ends the inning and the words don't name the man on third. I had him "held". Those plays are now a row of their own ("over") on both sides.

**The candidate, `BALL.near`, on a scratch copy.** Every number is in `out/rule.txt` (MLB 2024 to 2026); none is fitted to our seasons.
- **Place:** man on third, under two out, bases not full: in, half way or back, drawn once a plate appearance. With nobody on first by score and inning (15 cells), times .83 with none out and 1.07 with one; with a man on first 14.3 and 23.0 (none out), 3.5 and 25.0 (one out). Where they stand: the measured mean, by batter's side. The draw is a hash of the game's state, so the game's stream isn't moved by it.
- **The man on third:** goes at MLB's rate by men on, outs, who has the ball, and back or not.
- **The man on second alone:** by who has the ball and its direction (short, third, pitcher); second base 98, first base 99. Behind a man on third: 2 if he held, else by who has it.
- **The defense: nothing new.** The game's own rule (the farthest base by more than .12 s).
- **Already in the game and not measured here:** the lead off third (17 ft and 5 ft a second), the tag (.12 s), the .12 s.
- **Assumed, can't be seen:** that the four infielders come in together (Savant shows one man a play).

**Four arms on 631 to 634, so runner and defense can be told apart:** `hbfw` (nothing), `nearD` (only the men move), `nearR` (only the runner's rule: he reads the drawn place, the men stay back), `near` (both).

Told:
1. `near`: outs on the man on third 150 to 260 a league-season (MLB 217; 3 in 5); on the man on second 50 to 160 (MLB 82; 1 in 2), too many more likely than too few, since a rate drawn without looking at the race sends him into sure outs.
2. `nearD` alone: under 30 outs on him (4 in 5). The runner sees them in and holds.
3. `nearR` alone: a third to two thirds of `near`'s outs at home (3 in 5).
4. First and third, the first out at home: 7 to 14 (MLB 12.2; 1 in 2).
5. Held, up, out within 8 of 100 of MLB in at least 8 of the 10 cells of state, outs and man (3 in 5).
6. Balls to short and second that become hits, man on third under two out: up by 4 to 10 of 100 (2 in 3).
7. Double plays, first and third: down 1 to 4 of 100 (3 in 5). First alone, first and second, full: not moved (within two errors; 9 in 10).
8. Every A and B gate passes or fails as `hbfw` does (4 in 5). Runs a team-game -.06 to +.04 (3 in 5).
9. Choices with an error rise by 20 to 80 a season (1 in 2), still far under MLB's 294.
**Read as passed** only if: 5 holds, first and third at home within 6 of 12.2, every gate of 628a that `hbfw` passes still passes, and the outs on the man on second are within 6 of 100 goes of MLB's (11 of 100 who go at short, 18 at the pitcher, 9 at third). One reading, no refit. A miss is reported as a miss.
