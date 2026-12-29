# Step 7b2q8: the man on second on a ground ball: a reach check, then the third and last candidate (paper first; a scratch copy; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2q8` from the work branch. **Report:** `state.md` section 643 (two hashes). **Based on:** docs version 595; 641, 641a, 642, 642a.

## Why
642's candidate (`second2`) met every gate of this play but one: the infielder's throw to third that fails, 14.7 a league-season by the scorer's count against MLB's 7.2. Its outs run a little over too (66 against 56). 642 also found that at short MLB's runner still goes by the clock (-1.15 on the log-odds for each second the ball beats him by, error .16), which the rule didn't have. A third candidate is the last by rule (charter 5.11 R2, Door A), and Door A wants a reach check on logged plays first.

## Read first
`CLAUDE.md`; `state.md` 642 and 642a (and 641a for the gates' history); **`tools/lib/audit/r24-07b2q7/HANDOFF.md`, whole** (the rebuild, the lever on the scratch copy, the arms `second2`, `second2s`, `second2a`, `second2n`, the gates' scripts, the traps); `out/habit.txt`, `out/look.txt`, `clock642.py`. The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`). Arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`; prove each arm differs before reading it.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The reach check, on paper** (replay `second2` and `second2s` on 643 to 650 for their logged plays: those seeds are spent, so they are counted, never judged). **Put the clock at short into his going at MLB's own value (-1.15 a second on the log-odds, the habit's level re-centred so his share at short stays MLB's by direction), and move nothing else.** By re-weighting the logged plays (say how, and prove the method first: re-weight `second2` to `second2s` or to `second2n` and get that arm's played rows back within their errors). **Read: the infielder's own outs a league-season (MLB 56, error 4) and the failed throw (MLB 7.2, error 1.8), each with its error; and every other row of 642's gates.** *Reaches* = both inside two errors and no other row lost. **Say it plainly either way. If it doesn't reach: stop here; no candidate is played.**
2. **Beside it, read only, changing nothing:** (a) what the same check gives with the clock over all balls (-.59) in place of short alone; (b) how the two rows move across the ask's spread from 0 to .55 s, and across each "looks" share within its own year-to-year range; **(c) what MLB's 7.2 is made of and what it can hide:** the 21 plays by fielder and direction; and among MLB's infield hits with second alone, how many have any sign of a first play at third (a code, a word). A floor and, if it can be counted, a ceiling. **None of (a) to (c) changes the candidate or the gate.**
3. **Only if part 1 reaches: the third candidate, two arms: `second3` (with the runner's own habit) and `second3s` (without), each `second2`'s with the clock at short and nothing else.** `hbfw` beside them. **Build seeds 651 to 654; hashes pushed; read once on 655 to 658.** Gates, as 642 read them, all at once, for each arm alone:
   - second alone, none out and one out: held and up within 8 of 100 of MLB's (31, 65; 27, 69), out within 1.5 (3.6; 3.5); second and third, none out: held and up within 8 (59, 38); *one out read, not gated;*
   - goes by direction: eight of ten slices within 10; by who has it: four of five within 10; **at short, his going by the clock: the slope within two errors of MLB's -1.15;**
   - the infielder's own outs within two errors of 56 (642's count and error: his first play, rundowns and the throw across out); **the failed throw within two errors of 7.2 (the scorer's count as 642 applied it to ours: a fielder's choice with nobody out where the batter would have been out at first; the errors' own included)**;
   - fast less slow in front within 6 of MLB's 6.9;
   - **the spread between runners beyond chance within a third of MLB's 8.7: gated on `second3` only; read on `second3s`** (whether a runner may have a daring of his own is with the owner);
   - every gate of 628a, every A and B gate, each with the candidate less `hbfw` and its error; double plays by state; wild pitches and passed balls a team-game beside .343; runs as a check only.
   **A sheet for each arm that reaches all of its gates; the owner's answer picks between them.** If one misses: which, by how much, and whether the arms differ there by more than their error. **There is no fourth candidate without the owner.**

## What could cancel
More looking against more going (642's bare-ask arm: goes right, outs 90); short's two halves holding up the total; the clock at short against the habit's level (why it's re-centred, and why direction is still gated); a failed throw scored a hit against one scored a choice.

## Rules
Paper first; a scratch copy for parts 1 and 3; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. Seeds: 643 to 650 counted only; 651 to 654 built on; 655 to 658 read once; never 585 to 590 or 627 to 630. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens before the judged seeds are read, stop after the part you are in, write `tools/lib/audit/r24-07b2q8/HANDOFF.md`, and say so; **never open the judged seeds twice.**

## Report (section 643)
The answer first: does it reach, and if played, does it pass. Then told and got; the check; the tables; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
