# Step 7b2r7: the runner behind the lead tags up (paper, then a scratch copy; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r6`; keep the branch). **Report:** `state.md` section 635 (two hashes). **Based on:** docs version 585; 632, 632a, 634, 634a.

## Why
On a caught fly our game lets only the lead runner tag up (`game.js`, the `tagup` decision; `B3.ball.tagup`). MLB's runner behind goes on 42 and 37 of 100 such flies (second and third; full), on 54 and 47 of 100 where the lead made it (634a's correction): about 375 plays a season. Ours: 0 of 2,760.

## Tell first (pushed before each part is read; every script told before it is read, or said plainly if not).

## Parts
1. **The code as it is.** Read the whole path (`game.js` from the catch to the `tagup` decision and its answer; `ball.js` `tagup`, `tagupAsk`, the throw): what the runners behind do now, who is asked, what the defense may throw to. Write it in ten lines.
2. **MLB, from the plays' words and Savant's files, each year alone, whole shapes.** For each state with two or more on (first and second; first and third; second and third; full) and outs before the catch (none, one): how often each runner behind goes, **by what the lead runner did (stayed; went and made it; went and was out) and by where the throw went (home; third; second; cut; held)**; by field and depth; by score and inning; by his speed. **His outs:** thrown out at the base ahead, of 100 tries, and where the defense chose him over the lead. Runners doubled off are another thing: keep them out and count them.
3. **What our clock would have him do, before any new number.** The built rule for a tag-up (`tagupAsk`, his seconds to the next base, the throw's seconds there) applied to the runner behind on MLB's own flies and on ours: tries and outs it would give, beside MLB's. **A control first: the same reading on the lead runner gives back what the game does (zero), and a planted difference comes back.** What is missing after that, by name: that the throw is going elsewhere; that he reads the lead runner; that the defense picks its base.
4. **The defense's choice:** with two runners going, where MLB throws (the lead's base, the base behind, a cutoff who may turn), by state, outs, score and depth. Ours today.
5. **The rule, written in plain words,** with each number it needs and what each was measured on. **No number from a reader whose control failed. A guess is not an input (R3): say what is left out instead.**
6. **A scratch copy, three arms on the same seeds, 623 to 626 to build and 627 to 630 read once (hashes first):** `hbf`; `hbf` with the two sized mends (second to third with one out +.17 s; a tag-up for home +.05 s for each ft/s over 27.5); that with the runner behind. Each read against the arm before it: the runner behind by state (goes; outs), every A gate (A1 to A7), every B gate, the choice's gates (628a), runs a team-game as a check only (never tuned). Lever off `7aa3cff8`; `hbf` `d6d13505`.
7. **A sheet only if every gate is reached at once,** with its own gates named for a later verdict (suggested, not decided), every old and new line, the order of draws, a count of where the rule acts, and tests to write.

## What the player sees (not yours to decide; write what the code does today and what the rule would change)
Today the manager is asked about the lead runner's tag-up. **Claude's default, flagged for the owner: the runner behind decides by the clock himself and the manager is asked about the lead runner only, as now.** Don't design a new question to the manager.

## What could cancel
The runner behind going against the defense throwing behind the lead; more bases taken against more outs made; the lead's tries against the runner behind's (if the defense's choice changes, the lead's outs move: A gates); none out against one out; the two sized mends against the new rule (hence three arms).

## Rules
As 7b2r6's brief. Never play 585 to 590. One named mend to a failed reader, then stop. If your context won't carry parts 6 and 7, stop after part 5 with a hand-off note and say so.

## Report (section 635)
The answer first; told and got; tables; decisions (Claude's defaults); what isn't verified; what a sheet holds or why there is none. Message the architect in eight lines or fewer.
