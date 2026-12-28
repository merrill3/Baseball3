# Step 7b2f6k: what MLB's infielders' starts do about their rule (a small paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 621 (two hashes). **Based on:** docs version 569; 498, 583, 594, 605, 615, 615a. Base `g8`.

## Why
615: our men's starts cost 5.7 to 7.8 of 1,000 low balls through, 6.4 of it the scatter (`BALL.spot.inf`, 7.5 ft each way at random). But "MLB's starts" there were men placed by MLB's *rule*. If MLB's men also stand off their rule by chance, the truth is smaller. `spot.inf` was sized on MLB's whole spread (498), which holds the rule's part too.

## Tell first (pushed before any reading).

## Parts
1. **The reader and its controls:** a man's start less the rule's place for that play, across and deep, feet. Our own men read our own scatter (7.5); a known scatter put in reads as itself; say what Savant's record of a start is (when it is written, to what grid) as far as the files show.
2. **MLB's spread about the rule:** by position, 2024, 2025, 2026 each alone: SD, and the 5 10 25 50 75 90 95; across and deep; the tie between two men on the same play (do they move together?).
3. **Is what's left chance?** Against what our game knows: count, outs, men on, score, the pitch's kind and side (594 found no lean by pitch: is the *spread* the same?), the hitter's speed and bunting, the pitcher. And against where the ball then went: **a man who stands off his rule toward the ball isn't scatter.** How much of the spread each explains.
4. **The path again:** 198 → 182 (615's table) with MLB's own spread about the rule put back on MLB's starts, as chance and as found in 3. What the starts' part is then, with its error.
5. **The answer:** one number for `spot.inf` (and whether across and deep differ, or positions do), with its error; or "it can't be told from these files", with what would tell it.

## What could cancel
The rule's part against chance; across against deep; third against the middle; the grid Savant writes starts on against real scatter.

## Rules
Paper only; no sheet; seasons you hold (545 to 548); no new seeds unless said first. Montreal out. Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request. Say how your context stands.

## Report (section 621)
Told and got; the tables; decisions; what isn't verified. Message the architect in eight lines or fewer.
