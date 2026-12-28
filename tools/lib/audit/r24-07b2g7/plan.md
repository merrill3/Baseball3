# Step 7b2g7: the hung bat. Told and got (report: `state.md` 627)
Context at the start: a second compaction hasn't come; parts 1 to 4 should fit, part 5 is a guess.

### Told for part 1 (the hang in MLB), before it is read
- Middle 32, 10 to 90 of 100 from 23 to 41 (seen in 625); 6 to 7 degrees flatter for each foot higher. Side of the plate moves it under 2 degrees a foot (6 in 10); pitch speed and kind under 1.5 once place is in (7 in 10); two strikes under 1 (7 in 10).
- Between hitters a true spread of 4 to 5 degrees; inside one hitter, place out, 3.5 to 5 (6 in 10). Half-season against half-season of one hitter .95 or more (8 in 10).
- Tied to the climb inside a hitter and place: a steeper hang goes with a lower climb (5 in 10), under .3 a degree.
- Swings with none: under 1 of 100, not picked by result (6 in 10).
- A rule of the hitter's own hang plus height and side leaves 4 to 5 degrees as chance (6 in 10).

### Told for part 2 (the mechanism on MLB alone), before it is read
- MLB's launch, climb, direction and hang in, the ball's direction out, with only a middle of ours: the fair ball's direction is given with an r of .6 to .7, against .45 to .55 from where the bat points alone (6 in 10).
- Hangs scrambled between swings met at the same height and direction cost under a tenth of what the mechanism gives (6 in 10): most of the gain is the **average** hang, each swing's own adds little.
- The size asked of the collision's own turn sideways, read against a made-up world with the camera's error where the truth is 1: .85 to 1.15 (5 in 10).
- What's left over is wider for weak contact, and by hand the same within 2 degrees (6 in 10).
**Got (part 1):** in `out/hang.txt`. **Part 2's first run (`mech.py` whole) is not used:** balls near straight up or down, where a little camera error sends the solved place to the bat's edge and the given direction past 100 degrees, set the fit (size .23). `mech2.py`: launch -30 to 50 and a given turn sideways under 60 degrees, in MLB and in the made-up world alike. Told for it: size .75 to .95 as read, 0.9 to 1.15 once set against the world (6 in 10).
**A control of mine was tilted, and is mended:** `mech2.py` kept balls by the swing's own hang only, which left wild answers in the other forms (r .85 against .69 scrambled was mostly that). `mech3.py` keeps a ball only if every form gives a sane answer. `mech2.py`'s hang sizes stand (one set for all sizes).
**Got (part 2):** direction r .855 to .860 hung, .72 from where the bat points, .73 with a level bat (told .6 to .7 and .45 to .55: both too low). Scrambled hangs .845 to .850: each swing's own hang adds 34 to 42 of 640 to 680 per 1,000 balls (told under a tenth: held; a made-up world where hang is all true adds 25, where it says nothing 0). **Hang asked, times Savant's: .95 .95 .95 by year** (world of 1: .96 to .98; world of .7: .71). The collision's turn sideways .84 to .85 as read, .90 set against the world's .94 (told .9 to 1.15: at the edge). Scatter 9.9, 7 on hard balls, 18 on weak.

### Told for part 3 (link 1 with each swing's own hang), before it is read
- MLB's fifths ask that a degree steeper than the place expects goes with .01 to .03 in further under the ball (7 in 10).
- That alone doesn't bring the average upper tail back, because it is zero in the middle: over 50 stays under 8 of 100 (6 in 10), and the turn's hang still asks under .85 of Savant's (6 in 10).
- The turn has a ceiling under a hung bat (about 90 less the hang, plus what grip and the pitch along the bat add). MLB's steepest fifth puts more than twice as many balls over that ceiling as the collision with the camera's error on allows (5 in 10). If so, the break is in the collision for thin undercut contact, not in how far under the bat goes.

### Told for part 4, before it is read
- Foul table under 350 with the topped glance off (5 in 10); fouls furthest out still 80 or more against 72 (7 in 10).
- Direction with the hang at 1.00 within 5 of 100 of 625's 777 (6 in 10); hard low 10th -15 or better against -20 (4 in 10).
**Got (part 3):** the ceiling, held and far past what was told: MLB 3.1 to 8.5 of 100 over it, ours .3 to 1.2 (shared; edge worse). Hang asked by the turn .66 (edge .56): under .85, held. Under by hang .024 in a degree (.019 edge): held, and it mends little (fifths 177 to 162).
### Told before two follow-ups are read
- With the thin undercut balls set aside (turn over 35 left out of both), the turn asks .85 to 1.1 of Savant's hang (5 in 10).
- The balls over the ceiling are mostly fouls (over 80 of 100) and weak (6 in 10).
**Got (follow-ups and part 4):** thin balls out, the turn asks .83 (told .85 to 1.1: missed); over-ceiling balls 78 of 100 fouls (told over 80: missed). Foul table 400 (told under 350: missed); fouls furthest out 87 (held); direction 790 (held); hard low 10th -18 (better than told). **Links don't agree; no seasons; 615 to 618 unopened.** `state.md` 627.
