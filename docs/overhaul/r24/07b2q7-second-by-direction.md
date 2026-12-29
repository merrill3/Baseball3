# Step 7b2q7: the man on second on a ground ball, by where the ball goes (paper and a second candidate on a scratch copy; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2q7` from the work branch. **Report:** `state.md` section 642 (two hashes). **Based on:** docs version 594; 641, 641a.

## Why
641: MLB's man on second goes by where the ball is hit, not by a race (of 100, from the third-base line round to first: 21, 33, 50, 73, 88, 80, 85, 94, 97, 99). The first candidate went by who had the ball and put second alone right, but at short it missed by direction (up the middle 63 to 67 against 91 to 98; in the hole 50 against 38). And nobody has read whether a fast or clever runner goes more.

## Read first
`CLAUDE.md`; `state.md` 641 and 641a; **`tools/lib/audit/r24-07b2q6/HANDOFF.md`, whole** (the rebuild, the traps, `lib641.py`: use its `load` and `noisy`, not `lib640`'s fit); `tools/lib/audit/r24-07b2q6/arms/second.json` and `build641.py`, `build641b.py` (the hook the first candidate used); `out/bydir.txt`. The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`). Arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`; prove each arm differs before reading it.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **MLB's runners, one by one** (second alone, under two out; bunts out; each year alone). Goes of 100 **by the runner's sprint speed** (thirds, and the slowest and fastest tenth), on balls in front and behind apart, and by the ten slices of direction. **The spread between runners** (those with 15 chances or more): the 10th, 50th and 90th runner's share, **beside what chance alone would give from one shared habit** (draw it). By outs, by score and inning (late and close; ahead or behind by three). *Is anything left for his legs or his head, and how much?*
2. **MLB's fielder by direction:** of 100 who go, put out by the infielder's own play, by who has it and by slice (short in the hole against up the middle; third on the line against off it). **And the play scored a fielder's choice with nobody out, second alone, a league-season, each year:** the throw to third that failed. Say what else that scoring can hide (a late throw to first is a hit, not this).
3. **The rule, in plain words, before it is coded:** he goes by the ball's direction (MLB's ten shares, joined smoothly, not ten steps), the pitcher's ball apart (MLB's own shares), and by whatever part 1 shows of his speed or of the runner himself, in MLB's size. **How our Baserunning rating enters, and what share of MLB's spread between runners it would give:** say it. The fielder looks at him by MLB's shares (641; by direction too if part 2 shows it), and asks the game's .12 (the arm with .04 beside it on the build seeds only). **Nothing fitted to an out.**
4. **The candidate on the scratch copy, `hbfw` beside it. Build seeds 643 to 646; then hashes pushed; then read once on 647 to 650.** Gates, all at once on the judged seeds:
   - second alone, none out and one out: held and up each within 8 of 100 of MLB's (31, 65; 27, 69), **out within 1.5** (3.6; 3.5);
   - second and third, none out: held and up within 8 (59, 38); *one out is read, not gated* (641a);
   - goes by direction: eight of the ten slices within 10 (slices with 100 plays or more); goes by who has it: four of five within 10;
   - outs by the infielder's own play: within two errors of 56 a league-season (the error the larger of over the plays and over the seasons);
   - the fielder's choice with nobody out, second alone: within two errors of MLB's, as part 2 counts it;
   - part 1's row: fast less slow within 6 of 100 of MLB's, and the 10th-to-90th spread between runners within a third of MLB's;
   - every gate of 628a, every A and B gate (**and for each, the candidate less `hbfw` on the same seeds, with its error**); double plays by state; wild pitches and passed balls a team-game beside .343; runs as a check only.
   **A sheet only if all are reached.** If one misses: say which, by how much, and whether the two arms differ there by more than their error.
5. **What it leaves:** the rundown (none in our game), third base standing empty when the third baseman has the ball, the man on third (question 19). Counted, not mended.

## What could cancel
A habit that is right on the whole and wrong for the fast and the slow (why part 1 comes first); direction against who has the ball (the same balls counted two ways); more going against more looking (outs level, bases not); none out against one out; a failed throw scored as a hit against one scored a fielder's choice.

## Rules
Paper, and a scratch copy for part 4; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. Seeds: 631 to 642 are spent (count on them if you need ours as it is; don't judge on them); never play 585 to 590 or 627 to 630. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 260,000 tokens before the judged seeds are read, stop after the part you are in, write `tools/lib/audit/r24-07b2q7/HANDOFF.md`, and say so; **never open the judged seeds twice.**

## Report (section 642)
The answer first: whether MLB's runners differ, and whether the candidate passes. Then told and got; the tables (each year); the rule; the gates; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
