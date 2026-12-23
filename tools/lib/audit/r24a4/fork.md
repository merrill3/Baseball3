# R2.4a, the one reach check before a third build (written before any number of points P and Q)

`phase2-r24.md` 3.4i; `state.md` 436, 437. **Nothing ships, no try is used, no `js/` change on the branch.** **(D)** marks a detail settled here (Claude's default).
Known before: everything in 436 (among it: the changeup-only arm A4 75.2 %, the build 59.9 %, and which lines held them down) and 437's share slopes. No type but the changeup has been played with a blind mix.

## 1. The points
- **P:** `r24a2/build2.patch`, and `moveExpect` (what the CPU's mix reads of a pitch) without the seam draw `m`, for every type. Everything else of the pitch is still seen. As code, not as a hook, so the point played is the point saved.
- **Q, only if P's chance is under 85 %:** the same for the changeup alone; every other type's mix, `playC` and `mMid` stay `build2.patch`'s. `mMid.CH` and `playC.CH` by section 2's rule, from Q's own seasons.
- No third point, no other lever, no more seasons, no moved bar or band.

## 2. The two refits, each done once, in this order
1. **`mMid`,** every type: `r24a2/mmid.js`'s number (the mean Mastery of the pitches the **head** throws), read on all 45 seasons instead of 104-124. *Second reading:* the same mean over the point's own pitches; printed beside it, not used, because 3a weighs by the head's pitches.
2. **`playC`,** every type, by the replay **(D)**: every pitcher of a league throws the type in proportion to what they threw in the season, at logged counts and spots from the head's seasons, fresh, to an average hitter whose swing the CPU decides,
   with the engine's own scatter; about 60,000 throws a type a league, 45 leagues; the same random numbers on both sides.
   - Who throws it: the head with the head's pitchers and counts; the point with its own, from 45 seasons at the new `mMid` and `build2.patch`'s `playC` ("the first pass"). `playC` hardly moves who throws.
   - `playC` = where the point's whiffs a swing equal the **head's**, by a line between two values (`build2.patch`'s and that plus or minus .02), to three decimals, as the engine writes it. Then read once at that value, for the report. No second fit, whatever the seasons then say.
   - *Second readings, printed, not used:* `playC` with the head's pitchers on both sides; and to equal `build2.patch`'s level instead of the head's.

## 3. What is played
104-148, salted, 45 seasons and 45 with the own draws zeroed. A season the engine can't finish (436's staffing error) is left out for the head too, and that is said **(D)**. The head's seasons are 436's.

## 4. The chance
`r24a3/reach.py` as it is: 10,000 trials, each resampling the 45 and drawing 24; all 104 lines with 3b; `r24a2/bands.json`. **At least 85.0 % is over the bar.** *Two readings:* with the 45 resampled first (stricter: it decides) and with sets of 24 drawn directly (printed).
**A limit, said now:** `mMid` and `playC` are fitted on the seasons the chance is read on, so 3a, 3b and the whiff lines are somewhat flattered.

## 5. What is reported
- P's chance (and Q's), what holds it down line by line, every line outside its band on the 45.
- Each type's share slope on seam inches beside MLB's (437's method on all 45 seasons), for the head, the build and the points.
- The changeup's hanger, build less point and point less head, and whiffs a swing by type against the head's.
- **At 85.0 % or more:** the point saved as `build3.patch` on the head, with its tests, all passing. No judge seed is played.
- **Both under: that is said plainly.** Movement then closes by 3.4i. No diagnosis is offered as a second chance.
