# Step 7b2f45: the relay to first and the flip near second base, read again together (measuring and paper only; no arm)
**Base: arm `t14` (`6b9d2de7`; `state.md` 709a), on the copy made by `tools/lib/audit/r24-07b2f40/copy40.sh` after the chain its HANDOFF names. Your branch: `claude/r24-07b2f45`.** *(A build on caught balls, step 7b2f44, runs beside you; it touches no ground ball.)*
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 706b and 706c, 705 (the flip), 709 (its "What cancels" and "Levers" parts) and 709a, 703a (the relay after the pitcher's feed), 695a (third's pin); `tools/lib/audit/r24-07b2f37/` (`HANDOFF.md`, `dp37.py`, `gone37.py`) and `tools/lib/audit/r24-07b2f40/` (its paper replay); in the copy's `js/core/ball.js`, whole: in `groundBall`, from the choice of base to the relay's race at first (`pivot`, `back`, `wide`, `near.flip`, `own`, `own1`, `lateP`, `carries`, `cover`). Report as `state.md` section **714**. Nothing in `js/` or `tools/tests`. Spent seasons 631 to 634; no unplayed seed.

## What is known (first only, under two outs, ground balls; MLB 2024 to 2026 beside ours)
- Double plays of 100 chances inside 30 ft of second, under 75 mph: second 42.8 for ours 24.3; short 39.0 for 30.4. At 75 up: 60.1 for 54.5; 60.8 for 60.1. Both men also go to second a little too seldom on those soft balls (68.3 for 73.4; 65.6 for 70.6).
- Second's total is right by 6.6 too few inside 30 ft against 6.9 too many at 30 to 45 ft on harder balls.
- Relays, seconds ours is late (706b): carried himself, second +.37, short +.14; after a feed, second -.07, short -.15 (early).
- `near.flip` (1.07 s) is one number for both men; the turn after a carry is one for each (`own`: second .66, short .46); `pivot` .5942 and `back` .0047 serve every fed relay.
- First base (709): two of 100 second-first balls 47.6 for 46.1 in all, but 55.6 for 46.6 at 75 to 90 mph. Third's pin of 695 was set on `t6`, before the choice, the flip and the carrier changed which balls are relayed.
- The pitcher's feed: the relay after it is `lateP` (+.295 s), 65.7 for 65.9 on `t10`.

## Part 0. The relay's table today (`t14` beside MLB with its years; bands written in `plan.md` first)
Two of 100 balls gone to second, and of 100 chances: by who had the ball (five men and the pitcher); by who turned it (second, short, the man himself); by the feed's feet (under 15; 15 to 30; 30 to 45; 45 up); by exit speed (under 75; 75 to 90; 90 up); by the batter's side. **The spread, not only the level: on our side, the relay's margin at first in seconds (10th, 50th, 90th of 100) in each band, so it is seen whether a miss is the middle or the tails.**

## Part 1. Where the seconds are (ours, from the game's own numbers; nothing fitted)
For each band: when the man at second has the ball, his turn, the throw's flight, the batter's time. **Which of these has to move, and by how much, for each band to read MLB's?** Say it for the three open rows: soft balls near the bag (both men); second at 30 to 45 ft on harder balls; first base's relay at 75 to 90 mph.

## Part 2. On paper (the same balls replayed; show first that the replay gives back `t14`'s played rows)
Candidate forms, to be compared by misfit plus 2 a number on rows named in `plan.md` BEFORE any is fitted; **at most three numbers in all beyond today's:** (a) a flip for each man (two numbers in place of one); (b) the turn after a feed growing or shrinking with the feed's feet near the bag (today's `back` is by the turn's angle); (c) the turn depending on the ball's speed through when the pivot man reaches the bag (a soft ball gives him time to be set: the turn is quicker when he waits there); (d) none of these: say what the rows ask for. **(c) must be read from the code first: does the pivot man's arrival at the bag enter the turn today?**
Unfitted rows to test the winner: the part 0 table by speed and by feet; who takes it himself of 100 gone (second 31.3, short 48.1: must hold); gone to second by speed; the four's double plays (44.8); third's and the pitcher's relays.

## Part 3. What a build would be
The levers with the one measure that pins each and where each acts; what it can't mend; which pins it disturbs.

## Told beforehand (the architect; each with what would overturn it)
1. **The soft-ball miss near the bag is the turn, not the feed:** in ours the ball reaches second as early as MLB's needs, and the seconds lost are after it: 3 in 5. 2. **One form with three numbers or fewer brings all three open rows within two errors on paper without moving "himself of 100 gone" past two errors:** 2 in 5. 3. **A flip for each man alone (form a) doesn't do it:** 7 in 10. 4. **The margin's spread in ours is narrower than MLB's rows by speed imply (our relay is too alike from ball to ball):** 1 in 2; overturned if the levels miss while the slope by speed matches.

## Rules
Own branch only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved, to a file or to your own screen. `plan.md` first (bands, the rows each form is fitted on and tested on, your own told lines), pushed before any row is read. Show the checksums (`7aa3cff8`, `07d2c0cf`, `6b9d2de7`), also with your hook loaded and idle. Every reader prints its balls in play a game beside MLB's before any row is read. Double plays: ground balls only here; say so on each table. **No row sorted by what a man did is fitted (who turned it is a read, not a pin).** A paper fit isn't corrected cell by cell. If the brief's forms conflict with the code, message the architect (eight lines) and go on with parts 0 and 1. Long jobs in the background. Commit and push after each part. **Stop at 70,000 tokens by your own estimate; start the report at 55,000. Order if the room runs short: parts 0, 1, 2, 3; a part not reached is named in a `HANDOFF.md`.** Report: the measure first; MLB's years beside every number; the spread; what cancels; told and got; what was chosen after rows were seen.
