# 7b2y: the errors' shape. What I expect (Dec 29, 2026)
Written and pushed before any count of this step is made. Brief: `docs/overhaul/r24/07b2y-errors-shape.md`. Paper only; nothing in `js/` or `tools/tests`.

## Seen before writing (so none of it is blind)
- 637's table of kinds and "Errors' cost" (who, how far, runners on fumbles, throws and drops; 281 by outfielders and 256 by the rest on hits; the spread by park), 637a, 637b, 639a (46 of 294 fielder's choices with an error belong to the runner not forced; 155 have a man on first alone).
- The code that reads `ERR` (part 1 is a reading of it, not a count): `caughtBall`, `droppedBall`, `groundBall`, `errorPlay`, `hit`, `knocked`, `runSteal`'s `stealError`. Seen there: a fumble's chance knows only Hands and "a dive"; a wild throw knows the throw's length, Hands and the same dive; no race; a drop only on an easy ball (`!hard`: over .35 s to spare), so **the note "twice that on a hard play" holds for grounders and throws and not for the air.**
- The field names of Savant's infield files, and one row count. No error counted.

## Told
**Part 2, MLB.**
1. **Fumbles** (batter on by a fielding error, a grounder), of 1,000 grounders first handled: third most (20 to 32), then short (14 to 22), second (12 to 18), first (12 to 24), pitcher (10 to 25) (2 in 3 for the order third first, second last of the four infielders).
2. By exit speed: rising, from 95 up at least 2 times the rate under 80 (3 in 4).
3. By how far he went: rises to 15 ft and beyond, 1.5 times or more against under 5 ft (2 in 3). Backhand above glove side at short and third (3 in 5).
4. By the batter's speed: fast batters (28.5 ft/s and up) no more than a fifth above slow ones (3 in 5).
5. **Thrown errors**, of 1,000 throws to first by third, short and second: third 14 to 24, short 9 to 15, second 4 to 8 (2 in 3). By length: more than the length says; per 100 ft third still above second (3 in 5).
6. **A wild throw is a hurried throw:** on our clock, the rate on plays where the batter would be within .3 s of the ball is 2 times or more that on plays with .8 s to spare (2 in 3).
7. The first baseman's throws to second and the pitcher's to any base: over 25 of 1,000 (3 in 5).
8. On double-play turns: the pivot's relay goes astray 10 to 25 of 1,000 (1 in 2).
9. **Drops:** outfielders 2 to 5 of 1,000 balls reached; rises with the run (3 in 4). Infielders' pops and liners 3 to 8 (1 in 2).
10. **Missed catches:** the pitcher covering has the highest rate a throw, 5 times the first baseman's or more (3 in 4).
11. **On hits:** infielders' are mostly throws on infield singles, at over 3 times the rate of throws that got an out (3 in 5); outfielders' split about half misplays, half throws (1 in 2).
12. **Where the ball goes after:** batter to second on 20 to 30 of 100 throws from the left side to first, and more on long throws (1 in 2). The words don't say where the ball went (4 in 5).
13. **Between fielders:** fumbles and throws both spread more than chance at short and third (3 in 4); true spread (sd over mean) .25 to .45. A season to the next: r of .15 to .4 (2 in 3).
14. **Scorers:** no row can be made by them: a park's lean moves an error rate by under 15 of 100 (2 in 3).

**Part 3, ours.** 15. Ours by exit speed is flat but for dives; ours by race flat (nearly certain from the code); our second baseman's excess is mostly his chances and the dive, not Hands (3 in 5).

**Part 5.** 16. Mending the batter's and runners' bases costs more than mending who errs: +20 to +60 runs a league-season (1 in 2); all together under .03 runs a team-game (3 in 4).

## What each count is made of, set now
- **Who scored it:** the club's home scorer; the word is his. **Two witnesses for the same judgment, not two judgments:** Savant's play text (all three years) and Retrosheet's codes (`E6` fielding, `E6/TH` throwing, `6E3` a throw dropped by the base's man, `FLE` a foul fly). Bunts out by both.
- **Fumble:** "reaches on a fielding error" on a ball under 10 degrees (or called a grounder when no angle). **Drop:** the same words on a ball in the air by Savant's word. **Throw:** "throwing error". **Missed catch:** "missed catch error" or the code `aEb`.
- **The chance.** Fumbles: grounders an infielder handled first: outs whose chain begins with him, his errors, the infield hits Savant gives him, fielder's choices. Throws: chains with a throw made to that base, plus wild ones to it. Balls in the air reached: caught by him plus dropped.
- **Our clock on MLB's plays:** the ball's time to where it was fielded from its speed (one law for outs and errors alike), the position's exchange and arm from `POS`, the length of the throw; the batter's time from Savant's own home-to-first time. Used for order, not for seconds: the same clock on both sides, outs and errors.
- **Error on a rate:** the plays' own binomial error, and the years' spread over the square root of three; the larger is used.
- **Spread between fielders:** by a beta-binomial fit on fielder-seasons with 100 chances or more at a position; beside it a drawing of 1,000 leagues where all are alike. Season to season: the same men in two years following.
- **Left out:** bunts; strikeouts and walks with an error; steals and pickoffs (named, counted in 637); games with no Savant row.
