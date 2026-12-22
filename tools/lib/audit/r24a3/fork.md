# R2.4a, the measuring pass: why does a hanging changeup cost more in the build? (written before any number of this pass)

`phase2-r24.md` 3.4h; `state.md` 435. **Measuring only:** no `js/` change, no try at stake, no band moves (the changeup's 2.51 included). **(D)** marks a detail settled here (Claude's default).
Known before: 434's reads (build less head +0.146 +- 0.066 on 45 seasons; the build 2.476, the head 2.330) and the code.

## 1. Seeds and copies
104-148 only (all spent), salted by seed, the same for every arm. "Build" = `r24a2/build2.patch`; "head" = the unchanged engine. Copies outside git, arms through environment levers.

## 2. The arms (each the build with this put back; the changeup's own draw refills the held spread)
| Arm | What | Levers |
|---|---|---|
| A1 | no seam part on the changeup | `seam.CH` 0 |
| A2 | no seam part, Mastery's inches at the head's size | `seam.CH` 0, `mIn.CH` unset |
| A3 | no unseen quality | `play.CH` 0 |
| A4 | the CPU's mix blind to the changeup's seam inches | `moveExpect` without the draw `m`, CH only |
| A5 | **the control:** everything of the changeup's put back | `seam.CH` 0, `mIn.CH` unset, `play.CH` 0, `playC.CH` 0 |
| A6 | the level alone | `playC.CH` -.002 |
`playC.CH` in A1 to A4 is refitted once, **(D)** by the replay of section 4 (normal scatter): the value at which the changeup's whiffs a swing equal the build's, whose level in the 45 seasons is the
head's. A5 has the head's own mechanism, so 0; A6 is not refitted.

## 3. The seasons
Head, build and each arm on all 45. Per season the changeup's hanger (the gate's own read) and, for its least- and most-breaking tenth apart: runs per 100 pitches; share of balls, called strikes, whiffs, fouls,
in play; swings off the plate; hard contact (95+ mph); and each result's part of the runs. Also who throws them: Mastery and usual break by pitches; units; whiff spread, the breaks' SDs, the pitch share.
- **Every comparison is paired by season;** mean and standard error over the 45. **(D)** An arm "undoes" the rise if build less arm is at least 2 standard errors above 0; it "is at the head's level" if arm less head is
  within 2 standard errors of 0.
- **The control is read first.** If A5 less head is over 2 standard errors, the cause is not in the changeup's own parts, and that is said first.
- **(D)** Expected standard error about 0.066, so an arm that undoes less than about 0.13 can't be told by seasons alone. The replay then decides.

## 4. The replay (D)
The league's own changeup pitchers (200+ changeups in the season, the gate's rule; all 45 leagues). Each throw: a logged changeup's count, spot and batter's side from the head's seasons, thrown by that pitcher with no further miss of
the spot, fresh, to an average hitter whose swing the CPU decides. It is thrown twice: **hung** and **sharp**, the scatter drawn from the lowest and the highest tenth of the engine's own scatter along the quality line. Spot, count and all
random numbers are the same for hung and sharp, on the head and on every arm. Runs: the gate's count-and-result values; a ball in play counts the mean value of balls at its exit speed and launch angle (from the head's seasons), so luck in
the field drops out.
- **The replay's hanger** = hung less sharp, runs per 100 pitches. Standard error: over the 45 leagues.
- **Two channels:** the *mechanism* (every arm with the head's pitchers and their pitch counts as weights) and *who throws it* (the same mechanism, each side's own pitchers and counts).
- **It must first show what it is to explain:** build less head in the replay has the seasons' sign and is within 2 standard errors of +0.146, or the replay isn't used as proof and that is said.

## 5. A cause, a lever, the reach
- **Cause measured:** an arm that undoes at least half of the rise by at least 2 standard errors, in the seasons or in a replay that passed section 4. Anything else is a hypothesis.
- **A lever counts** if it moves the changeup's hanger by at least 2 standard errors, paired (seasons or replay). Levers beyond the arms may be tried in the replay; each one tried is listed, the ones that fail too.
- **The reach,** only for a lever that counts: played on all 45 seasons with its zeroed runs; the chance to pass a judge of 24, 10,000 trials, each first resampling the 45, every season-read line at once against `r24a2/bands.json` as it is.
  **The bar is 85 %.** The build's own chance on the 45 is printed beside it.
- **If every arm is smaller than its noise in both reads: stop,** and say how many seasons would settle it.
- No door is argued for.
