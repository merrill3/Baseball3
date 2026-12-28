# Step 7b2g8: over the ceiling (a short paper; nothing in `js/`; no fitting; no seasons)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 630 (two hashes). **Based on:** docs version 578; 627, 627a.

## Why
627: a bat hung 33 degrees can't turn a ball more than about 57 degrees off its path; MLB does with 3 to 8 of 100 touched balls, ours with about 1. Three causes look alike. Before the outside question is written, read what tells them apart on data you hold.

## First: the hand-off note
`tools/lib/audit/r24-07b2g7/HANDOFF.md`, one page: how to rebuild your data from nothing; `hit3` and how to call it; each table and the script that makes it; the controls; the traps you fell in; what a fresh session would need to write the scratch engine. Commit and push it before part 1.

## Tell first (pushed before reading).

## Parts (MLB alone; each year alone; the over-ceiling balls beside the other undercut balls of the same turn fifth, hang and height)
1. **Whose speed do they keep?** Exit speed on the pitch's speed at the plate and on the bat's speed, both together, for over-ceiling balls and for the others. A ball that only grazes the top of the bat and slides keeps the pitch's speed and little of the bat's; a ball struck keeps the bat's. Also their speed's whole shape (5 10 25 50 75 90 95), not its middle. A control: the same reading on balls you know are struck (fair flies).
2. **Are they read or filled in?** Repeated exact pairs of speed and launch among them against among the others; their share by park and by year and by month; launch angles at round values; whether they come with the bat's own numbers at odd values (bat speed, climb, depth).
3. **Where they come:** by pitch height and side, kind, depth met, where the bat points, the swing's hang, the count, the hand; fair against foul. And how far past the ceiling: the whole shape of the excess.
4. **What a slide would predict, with no fitting:** in `hit3`, let the part of the ball's speed along the bat's face be kept in full (no grip) when contact is thinner than some depth, as a what-if at two or three depths; how many of 100 then pass the ceiling, and at what speeds. This is a reading of the collision's own geometry, not a candidate.

## Not in this step
No word sized; no table refit; no seasons; seeds 615 to 618 stay unopened.

## Report (section 630)
Told and got; the tables; which causes each reading speaks for or against, and what is still not told apart; the questions as you would now put them outside. Message the architect in eight lines or fewer. If your context won't carry part 4, stop after part 3 and say so.
