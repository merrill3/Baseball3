# Step 7b2y: the errors' shape (paper only; no candidate; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2y` from the work branch. **Report:** `state.md` section 645 (two hashes). **Based on:** docs version 597; 637 ("Errors' cost: as many, near the same price, not the same plays") and 637a; 300 and 337 (how `ERR` was fitted); 639a (the fielder's choice with an error).

## Why
The census (637): our errors put as many batters on as MLB's (1,006 a league-season against 1,051) and cost about as much, but they aren't the same plays. **Who:** the second baseman too many (fielded 160 against 102; thrown 58 against 31), the third baseman's and the pitcher's throws too few (89 against 144; 18 against 40). **How far:** our batter ends on second or better on 17 of 100 whatever the error; MLB's on 6 of 100 fumbles, 24 of 100 throws, 51 of 100 drops. **The runners:** ours always move one base; MLB's man on first takes two or more on 23, 55 and 51 of 100. **On hits:** MLB's 537 are half infielders' throws; ours are 654, every one an outfielder's. **Missing kinds:** the catch of a throw missed (52), an error on an out (133 against 75), an error on a try for another runner (155 of the 294 with a man on first alone; 639a). Our whole rule is four numbers in `tune.js` (`ERR`: a chance a grounder is fumbled, a chance a 100 ft of throw is wild, a chance a ball in the air is dropped, twice that on a hard play), fitted to totals.

## Read first
`CLAUDE.md`; `state.md` 637 (the table of kinds and "Errors' cost") and 637a; `tools/lib/audit/r24-07b2o/HANDOFF.md` (MLB's words and Retrosheet's codes: fetching, run order, traps; how 637 split errors); `js/core/tune.js` `ERR` and **every place in `js/core/ball.js` and `game.js` that reads it, whole functions** (who can make which error, on what play, what happens to the batter and to each runner after it, how Hands enters); `tools/lib/audit/r24-07b2f7/HANDOFF.md` for Savant's infield files (where each infielder started, 15 ft cells). The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`); arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js` (without `B3_TWEAK` the levers are silently ignored).

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The code as it is, in fifteen lines, with the lines quoted:** each kind of error the game can make; the chance and what it reads (the fielder's Hands, the throw's length, a "hard" play: what makes one hard); what the batter and each runner get; which errors it can't make (name them against 637's kinds).
2. **MLB by counts, each year alone. Say what each count is made of and who scored it** (an error is a scorer's judgment: which code, which words; how fumble, throw, drop and missed catch were told apart; what is left out). Of 1,000 chances of its kind, with the chance named (grounders fielded; throws made, by the base thrown to; balls in the air reached):
   - **fumbles** by position, by how hard the ball was hit, by how far and which way the fielder went (Savant's start to where it was fielded), by the time he had (the batter's speed), by the side (backhand or glove side), by hop if anything says it;
   - **thrown errors** by position, by the throw's length and target, **by how close the play was on our clock** (the batter's or runner's time against the ball's: is a wild throw a hurried throw?), by whether he was moving away from his target, on double-play turns apart;
   - **drops** in the air by position and by how far he ran; **the catch of a throw missed** by who covered;
   - **errors on hits** (the extra base): by who, on what throw; **errors on an out; on a try for another runner.**
   - **What the batter and each runner got,** by kind and by where the ball went after it (a throw past first into the dugout side against one the first baseman knocks down).
   - **The spread between fielders** at each position (those with enough chances), fumbles and throws apart, **beside what chance alone gives** (draw it); does it last from one season to the next; **survivorship: say who isn't in it** (a fielder who errs too much stops playing there).
   - **Scorers:** 637 read a small lean by park. Say whether any row above could be made by it.
3. **Ours beside, the same counts** on `hbfw` (seeds 631 to 634: spent, so counted; play no other seed).
4. **The rule in plain words:** what MLB's shape says an error's chance rises with, kind by kind, and what follows it. **Each number it would need: measured here (with its error and its years), already in the game and measured, in the game as a stand-in, or missing.** How Hands would enter and what share of MLB's spread between fielders it would give. **For anything missing: can it be read from MLB's plays, with what control, or does it need an outside question (write it; don't send it).**
5. **On paper only: what mending each part alone would do to the totals** (batters on by an error, runs they cost), and what all together would do. **Name every pair that cancels today.** No candidate is built or played.

## What could cancel
Too many errors by one position against too few by another (the total is level today by exactly this); too many fumbles against too few throws; errors that cost too little each against too many of them; an error against a hit (the scorer's line: a hard chance scored a hit in one park and an error in another); the batter's bases against the runners'; errors on hits by outfielders against none by infielders.

## Rules
Paper only; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file (counts and stripped phrases only); downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. Bunts apart. An error over a few seasons is set beside the error over the plays, and the larger is used. Never play 585 to 590, 627 to 630 or 651 to 658. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2y/HANDOFF.md`, and say so.

## Report (section 645)
The answer first: what an error's chance follows in MLB, kind by kind, and what ours lacks, in plays a league-season. Then told and got; the tables (each year); ours beside; the rule; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
