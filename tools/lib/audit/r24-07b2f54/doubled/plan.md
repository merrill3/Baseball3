# Plan: step 7b2f54 (report 742): the doubled-off runner, outside answer 32's checks on MLB's rows. Written and pushed before any rate was read.
The folder `r24-07b2f54/` already holds step 723's files (the same number was used for "how he meets it"), so this step lives in `r24-07b2f54/doubled/` and touches nothing of 723's.

## What each outcome means (said beforehand; write these into `plan.md` unchanged)
- **Going runners are shown** if the full count is past two errors above the other counts (man on first only). Their worth is the difference times the full count's share; say it in runners of 100.
- **A share of fooled runners is shown** only if, among balls over 1.2 s and not a full count, the rate is past two errors higher on soft balls than on hard ones, or on deep catches than on near ones, or with a word than without; and the floor is 8 of 100 or more. If none of the three is past two errors, say plainly "not shown".
- **Holding is shown** if, on the first baseman's own catches, the out by his own foot falls by half or more from first only to first and second AND the fall is not made up by outs at second.
- Nothing here is fitted, and no model is proposed: what forms a build could take is the architect's call after this.

## How it is counted (Claude's defaults)
- **The catches:** 721's rows through 721's own readers (no bunts, no games in Colorado, fewer than two outs, pitcher or infielder by the play's hit location, under 25 degrees). "Doubled off" at a base: an event that made two and "out at" that base, held at the pitch. Seconds in the air: worked out by our engine's flight, as in 713. Nothing else is filtered.
- **Errors:** the larger of the count's and the three years'. A gap's error is the two together. Under 30 catches: THIN.
- **The count** is the one before the pitch put in play. Full: 3 and 2.
- **Steals tried** = stolen bases and caught stealing that regular season, from Savant's custom leaderboard. The balls-in-play files don't hold steals, so this is Savant's own season count and not one I make; a runner not on the page has 0. Two other sources were tried before any rate was read: Savant's base-stealing page holds only about three quarters of the tries, and MLB's stats host is closed to this environment (one request, refused, left alone).
- **Holding, "made up":** the fall in the first baseman's own-foot outs at first, less the rise in outs at second, both of 100 of his catches. Not made up = that remainder is past two errors above 0.
- **Fooled:** first only and second only are read apart (six looks: three contrasts, two bases; one in about seven would pass one by luck), the floor on first only, exactly as the brief has it.

## Check 2's cut points (from the catches' feet from home only; no rate read with them)
Thirds of Savant's hit distance, by base and by seconds band: first only over 1.2 s at 150 and 166 ft, .8 to 1.2 s at 121 and 147; second only over 1.2 s at 154 and 168, .8 to 1.2 s at 128 and 143.
Beside them, for reading only: the same near and far thirds among the second baseman's and the shortstop's catches, since a near catch is often the pitcher's or a corner man's.

## Check 3's word list
With a word: diving, dives, dove, leaping, leaps, jumping, jumps, running, runs down, sliding, slides, on the run, over-the-shoulder, over the shoulder, backhand, barehand, stretching, lunging, tumbling, falling, shoestring, reaching, spectacular, robs, foul territory.
Read as whole words, small letters. Beside it and not part of the test: "softly" and "sharply" (the words for how it was hit). If fewer than 30 catches carry a listed word, the check can't be read and I say "can't be read", which counts as not shown.

## Told beforehand, mine
1. Going runners are worth 1 to 4 of the 31.0 of 100 at first only: 7 in 10.
2. 10 to 16 of 100 first-only catches came on a full count: 7 in 10.
3. Fewer than 30 catches in the whole table carry a listed word: 8 in 10.
4. Man on second only, over 1.2 s: none of the contrasts is past two errors: 7 in 10.
5. Man on first only, over 1.2 s: the near third doubles off more than the far third (the first baseman and the pitcher are near): 6 in 10.
6. Not a full count, runners with 15 tries or more are past two errors above those with 2 or fewer: 1 in 4.

## Order
721's rows back; then 1, 4, 2, 3, then 5. Readers: `back.py cuts`, `back.py rows`, `checks.py`.
