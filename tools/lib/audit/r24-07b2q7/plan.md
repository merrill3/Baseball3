# 7b2q7: the man on second on a ground ball, by where the ball goes. What I expect, before each part is read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2q7-second-by-direction.md`. Nothing in `js/` or `tools/tests`. **Seen before (641), so not blind:** goes by direction and by who has the ball, by outs (none 65, one 69 up), who throws, 56 outs by the infielder's own play a season, 9 throws in three seasons the words name that got nobody. **Counted before this was written:** 5,490 plays with second alone under two out; runners with 15 chances or more: 113 over three seasons, 3 in any one season. No share by runner or by speed has been seen.
**The rebuild is proved:** off `7aa3cff8`, `hbfw` `8044a012`, `second` `c5545a15`, all rule checks passed. The branch `claude/r24-07b2q6` has the same hand-off as the work branch.

## Part 1. MLB's runners, one by one (`runners642.py`)
**The plays:** 641's (second alone, under two out, a low ball an infielder, the pitcher or the catcher had; bunts, errors and Denver out). Goes: he's at third or beyond, or put out there; "put out another way" is left out.
**Speed:** Savant's sprint speed, his own season (no figure: left out of this row and counted). Thirds and tenths are cut over the plays, not over the runners. Each speed row twice: as counted, and **put on one mix of balls** (his goes less what the slice, and the pitcher's ball apart, would give), because fast men may bat ahead of other hitters.
**The spread:** runners with 15 chances or more over the three seasons: the 10th, 50th and 90th share; beside it, 2,000 leagues drawn from **one shared habit** (each play at the chance its slice and the pitcher's ball give), same runners, same chances. Then the same with his speed in the habit. The true spread is read beyond chance by pairs (two plays of one runner, neither with itself), all runners, error by drawing runners again.
🚩 **Our side of that gate can't be counted as MLB's is:** a season of ours is one league, and three runners a season have 15 chances. So the gate is read on what both sides have: **the spread between runners beyond chance, by pairs,** in points of 100; "within a third of MLB's" is asked of that. The 10th-to-90th spread it stands for is printed beside it. *Said before anything is played.*
**Told (chance):**
- Fast third less slow third, balls in front: 5 to 12 (3 in 5). Behind: 0 to 3 (4 in 5: 95 already go).
- The spread between runners is wider than chance alone gives (3 in 5), but most of what is seen is chance: over two thirds of the variance (4 in 5).
- After his speed something is left for the runner himself, but under 6 points of 100 one sd (3 in 5).
- One out against none: 2 to 6 more go (seen in part). Late and close: fewer go, by 0 to 5 (1 in 2). Behind by three or more: fewer go, by 3 to 10 (3 in 5). Ahead by three: a little more (1 in 2).
- Each year's slices within 10 of the three years' own where 60 plays or more (4 in 5).

## Part 2. MLB's fielder by direction (`fielder642.py`)
Out by the infielder's own first play (641's `how`), of 100 who go; by who has it and the slice. And the play the scorer calls a fielder's choice on which nobody is put out, second alone, under two out, the man at third.
**Told:** short in the hole puts him out more than up the middle, by 5 of 100 or more (4 in 5). Third on the line and off it: not told apart (3 in 5). **The failed throws: 2 to 6 a season** (seen: 9 in three seasons), and Retrosheet's codes agree within 2 a season (3 in 4).
**What else that scoring hides, as I expect it:** a throw to third too late with a batter who would have been safe is a hit; a wild one is an error; a choice where he went back to second isn't in it.
🚩 *From 641's own figures: the candidate there threw at 5.6 of 100 who went and got 4.5, so about 1 in 5 of its throws failed, some 12 to 15 a season against MLB's 3. I expect that gate to be the hard one, and the ask (.12, more sure) to help it and lower the outs.*

## Part 1, read (`out/runners.txt`), and one question more (written after that reading, before this one is read)
Read: fast less slow +6.7 (2.1) in front, +1.3 (.9) behind; the spread between runners is real (sd 8.6 of 100 beyond chance, 8.3 with his speed out; 15 in front). **So what is it that's his?** (`whose642.py`) Three tests, with the slice, the pitcher's ball and his speed taken out:
1. **His club's or his own:** the same pairs with two different runners of one club and season, beside one runner's own. *Told: the club's is under a third of his own variance (3 in 5).*
2. **Does it last:** pairs of one runner in different seasons against the same season. *Told: over half as large (3 in 5).*
3. **Is it good baserunning:** Savant's runs from extra bases a chance (his season, less what his speed gives), which is the nearest thing MLB publishes to our Baserunning rating; and his lead off second. *Told: good baserunners go more, under 3 of 100 for one sd (1 in 2); it explains under a quarter of what's his (3 in 4).*
**What it decides:** what Baserunning may carry is what test 3 shows, and no more. DESIGN.md section 10 has the owner's choice of no running tendency (how much safety he wants is the same for every runner), so what is his and not Baserunning's has no home in our game: I'd name it, not build it.

## What the runner is, read (`out/whose.txt`, `out/habit.txt`), and part 2 (`out/fielder.txt`)
- His own and not his club's (two men of one club: none), and it lasts (one runner, different seasons: sd 8.1 of 100; same season 8.5). Of the spread between runners (log-odds) his speed is 4 of 100, good baserunning 3, **his own habit 93**: sd .87 (.07).
- *A script's fault, mended:* three plays have no written direction and were counted in the last slice; now left out.
- The infielder's own outs on him depend on the side of the ball at short only: in the hole 18.2 of 100 who go, nearer the middle 4.2, every year. Third on the line and off it, pitcher by side: not told apart.
- **The gate's row for the failed throw:** a choice, nobody out, he at third or beyond, rundowns out: 21 in three seasons, **7.2 a league-season (error 1.8)**; 11 of them wild throws, 10 not (3.4, error 1.2). *641's "9" is the ones with no error.* Ours is counted as a scorer would: the infielder threw to third first, nobody was put out, **and the batter would have been out at first** (else it's a hit); wild throws in.

## Part 3. The rule, in plain words, before it is coded
**The man on second, alone or behind a man on third who goes, on an infielder's ball under two out:**
1. **He goes by where the ball is hit.** The chance is a line between knots on the log-odds (`habit642.json`): infielders' balls, a middle runner, of 100: 22 at the third-base line, 21 at -32, 36 at -26, 47 at -19, 75 at -11, 97 at -3 and on to first 97 to 99. The pitcher's or catcher's ball: 77, 80, 60, 54, 76, 96 from third to first.
2. **His speed:** +.132 (.046) log-odds a ft/s.
3. **Our Baserunning rating:** +.154 (.086) log-odds for one sd of it, which is what Savant's extra-base runs carry. *Small, and its error reaches nearly to nothing; 2026 alone shows none.* **It would give 3 of 100 of MLB's variance between runners;** with his speed 7.
4. 🚩 **The runner himself:** one sd .83 log-odds left for him alone. The brief asks for it in MLB's size and gates the spread, so on the scratch copy he has a habit of his own (one fixed draw a player, from his id; no rating, nothing shown). **The game has no home for it: the owner's choice (DESIGN.md section 10, "No baserunning tendency") is that daring is the same for every runner. So this part can't go into `js/` unless the owner changes that; I build it only to see what it does,** and the arm without it (`second2s`: 1 to 3 only) plays beside it on the build seeds. Without it the spread gate can't be met.
5. **The fielder looks at him by MLB's shares, by who has it, short's in two parts** (past -15 degrees toward third, and nearer the middle), and asks the game's .12. The shares are read again by 641's reader with the ask held at .12 (`look642.py`), since 641 had one share for short and an ask of .04.
6. *Left out, named:* one out against none (MLB's go 5.4 (.9) more), the score and the inning (1 to 2, about an error and a half).
**Nothing is fitted to our outs or totals.** *The looks are read from MLB's throws at him, most of them outs, as 641's were.*

**The reader's control (told before it runs):** our plays (`nearR`), MLB's size, the runner's sizes as read, ask .12 held, spread .4, shares planted .12 .02 .02 .25, short .50 in the hole and .15 nearer; ten draws. **Gate:** each of short's two within .07 on the mean of ten and told apart in the right order in nine of ten. *Told: passes, 3 in 4.* **MLB's:** in the hole .4 to .6, nearer .1 to .25 (3 in 5).
