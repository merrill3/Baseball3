# Step 7b2o: the census of plays that aren't routine (paper; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2o` from the work branch. **Report:** `state.md` section 637 (two hashes). **Based on:** docs version 589; 551b (the owner's point and where it was placed), 635c (a family of misses this may bear on), 636a.

## Why
The owner (Dec 28): most plays are routine, but there are always odd ones, a bad throw past first, a rundown; "don't be biased toward my examples". 551b placed a census: every kind of play in MLB's play-by-play, 2024 to 2026, that isn't a routine out or a clean hit, counted, priced in bases and outs, beside ours; **drawn from the plays' own words, not from a list of ours.** Nothing is added to the engine before the count. Nothing is built or sized here.

## Read first
`CLAUDE.md`; `state.md` 551b; the hand-offs `tools/lib/audit/r24-07b2q/HANDOFF.md`, `r24-07b2r7/HANDOFF.md` and `r24-07b2r7b/HANDOFF.md` (how MLB's plays and their words are fetched and how a scratch copy with the working arm `hbf` is played; `hbf` is `d6d13505` on `gametest 1000 7`). `node tools/docs-index.js --grep=word` finds a section.

## Tell first (pushed before each part is read; a script written after its result was seen is named as such).

## Parts
1. **The kinds, from the data.** Every plate appearance and every event between pitches, 2024 to 2026: Savant's `events`, and the play's own words (`des`). **Let the words make the list:** strip names and numbers, count the phrases, and group them; then read 30 plays of each group by eye to see the group is one thing. Keep a group "everything else" and say how big it is. *Kinds I expect, as a check on the list and not as the list:* errors by kind (fielded, thrown, dropped, missed catch) and by who and on what play; bases taken on a throw or on an error; runners put out on the bases other than in a throw's race (doubled off on a liner or a fly, picked off, passing, hit by the ball, off the bag, over the bag); rundowns; deflections; cut throws and relays; interference and obstruction; the infield fly; appeals; dropped third strikes; balks; a catcher's interference; wild pitches and passed balls by base; balls out of play and ground-rule doubles; fans; odd double and triple plays; bunts of each kind; intentional walks; reviews that turned a call.
2. **Each kind counted, each year alone:** a league-season, per 10,000 plate appearances, and where a rate plainly hangs on something (the base, the outs, the throw's length, the fielder), its whole shape, not one number. **What it cost:** bases gained, outs made, runs by a plain run table (state it).
3. **Ours beside:** read `js/core/` for what the engine has for each kind (whole functions, not comments), and count the same kinds in `hbf` on seasons already played as build seeds (623 to 626; play no other seeds; never 585 to 590 or 627 to 630). Our log's own words or the recorder, whichever is surer; say which.
4. **Sorted, with sizes:** (a) in the engine and level with MLB; (b) in the engine and off, by how much; (c) not in the engine: plays a league-season and runs; (d) what the player would see (a new animation, a new question to the manager): named for the owner, not designed.
5. **Three questions this may answer; say plainly if it doesn't:**
   - **635c's family:** where our runners try as often as MLB's, ours are out less often (left field on hits in the air 2.3 of 100 tries against 9.2; third on tag-ups 1.2 against 1.9). Do MLB's words say how those outs happen (a slide past the bag, a stumble, a throw that beat a runner who slowed, a relay)? Read the outs themselves.
   - **Runners doubled off:** 40 of 83 outs at second on outfield flies in 635b were runners caught off the bag. How often by kind of ball, and does our engine do it at all?
   - **Errors' cost:** are our errors the same plays as MLB's (who, on what, how many bases), not only as many?

## What could cancel
A kind counted under two names; scorers (an error against a hit, by park and year); words that changed between years (read each year alone before pooling); a rare kind that costs much against a common one that costs little; ours level in the count and wrong in who or where.

## Rules
Paper only; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; downloaded data stays outside the repository; fetch only what is openly published, one file at a time where a host limits you, and don't work round a refusal. Nothing to `main`, no pull request, `docs/plan.md` untouched. A guess is not a count: mark it. If your context is two thirds used before part 4, stop after the part you are in, write a hand-off note in `tools/lib/audit/r24-07b2o/HANDOFF.md`, and say so.

## Report (section 637)
The answer first: the five largest kinds we lack and the five largest we have wrong, in plays a league-season. Then told and got; the table of kinds (each year); ours beside; the sorting; the three questions; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
