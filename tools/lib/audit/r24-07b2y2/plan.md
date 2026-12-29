# 7b2y2: the infield's errors on a grounder, one candidate. What I expect, written before each read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2y2-errors-candidate.md`. MLB's rows are 645's, rebuilt (`mlb645.txt` came out the same to the letter). `hbfw2` gives `39096a04`, levers off `7aa3cff8`.

## Seen before writing
645's report and its printed tables; `groundBall`, `errorPlay`, `hit`. No fit of this step, no season on any seed from 659.

## The form, settled before the fit
1. **Fumble:** one logistic on MLB's plays, all at once: who has it, exit speed (a line up to 95 mph, flat after, and flat under 60), a man on first. So nothing is counted twice. Whether third needs its own slope is asked by the fit (over three errors: in).
2. **Wild throw to first by second, third, short:** one logistic on the joined plays (outs and errors): who, log of the length, feet he went, the batter's time to first. By pitcher, first baseman and catcher: a flat rate each. To second: a flat rate by who. To third and home: one rate a base.
3. **The race is run first.** MLB's rates are of throws that got an out or lost one, so a throw the runner beats isn't in them.
4. **An infield hit's throw** (43.1 of 1,000) is a key of its own: the hit stands, everyone a base more. *The brief lists this size in the candidate and leaves "errors on hits" to 7b2y3; I build it apart, so it can be taken out without touching the rest.*
5. **The missed catch:** by who covers, after a throw that would have got the out.
6. **What follows:** one draw for how far the ball got away; the batter and every runner take their bases from MLB's shares for the kind (and thrower) at that same draw. So a ball that lets the man on first score also lets the batter to second.
7. **Hands** multiplies each chance, as today; a dive no longer does.

## Told: the fit
- Third over second +.4 to +.6, short +.2 to +.5, first about 0 to +.2, pitcher -.2 to -.4 (log odds); speed +.12 to +.18 a 10 mph up to 95; a man on first +.3 to +.4. Every margin of G1, G2, G3 given back within 1 of 1,000 (4 in 5); third's own slope under three errors (3 in 5).
- Length's power with who, run and hurry held: 2.2 to 3.4 (2 in 3). G5's bands given back within 2 (3 in 4).
- Fumbles with a man on first under two out written as a choice: 65 to 85 of 100 (3 in 5); throws to second, all.

## A trap found on old seeds (631 to 634), before the patch (written after the fit, before the next read)
Our infielders come in 8 to 12 ft farther than Savant's before they have the ball (second 16.6 for 4.1, third 15.6 for 7.4, short 16.6 for 6.7), and go as far sideways (12.0 for 11.5, 9.1 for 7.8, 11.2 for 11.2). So their runs read 6 to 7 ft longer and their throws 5 to 6 ft shorter. Put raw into the form the two nearly cancel by who (G4) and don't by length (G5: about a fifth too many in each band). **Asked of MLB's plays next:** which run a wild throw follows, the one sideways or the one in. *Told: sideways, over .4 a 10 ft; coming in under .2 (3 in 5). If so the form takes the sideways run, which both sides measure alike, and nothing is centered or fitted on ours.*

**Got:** no. Coming in counts nearly as much as sideways (+.23, .05; +.30, .10 a 10 ft). **I still take the sideways run alone (Claude's default):** it is the part both sides measure alike; fitted that way MLB's plays give power 3.4 (.7), 28 of 100 a 10 ft, .1 s 8 of 100, near 645's 3.1, 35 and 9, and give every length band back within 2; it fits MLB's plays a little worse (deviance +18). Our throws stay 5 ft shorter, so G4 should read about a seventh low at third and short. Third's and the pitcher's own fumble slopes are in (+.21, .06: over three errors by the fit's own count; the pitcher's -.81, .13, written after the first fit was seen: he fumbles the soft ones).
**Got, what follows:** one draw for everybody is what MLB's plays show: the man on first two bases and the batter at second together 5.7, 28.2, 21.2 of 100 (fumble, throw to first, to second), where one draw gives 5.7, 28.2, 21.2 and no link 1.2, 14.6, 10.7.
**A choice with an error:** throws and catches at second or beyond always; to first never; a fumble by who under two out (pitcher 35 of 100, first 44, second 81, third 73, short 88), 24 with two out.
**Told, the patch:** levers off `7aa3cff8`, `hbfw2` `39096a04` unchanged; with the lever another number, all checks passed.

## Told: the build seeds 659 to 662 (written before their files are opened)
- 🚩 **`wild.hit` is 0 in the arm.** The key works (its size .0431), but the game's own check (`gametest`) refuses an infielder's error on a hit, and the brief leaves errors on hits to 7b2y3. *(Claude's default; it touches no gate.)*
- **G1** all five pass (9 in 10), a little low (balls knocked down are had and can't be fumbled): pitcher 8 to 10, first 12 to 14, second 11 to 13, third 19 to 22, short 16 to 19. **G2** all pass (4 in 5). **G3** +4 to +7 (3 in 4).
- **G4** to first: third 17.5 to 20.5, short 12 to 15, second 2 to 3.5: pass (3 in 5; third the nearest). **G5** pass (3 in 5), the last band nearest. **G6, G7** pass, two errors of the pair (4 in 5). **G8** pass (9 in 10). **G9** 2.0 to 2.8 (4 in 5).
- 🚩 **G10, fumbles: 590 to 640, and 607 is the line** (1 in 2 to miss): our infield has about a tenth fewer grounders than MLB's (39,900 for 43,300), so level rates can't add up to MLB's count. Wild throws 390 to 440 (402 is the line), the missed catch 80 to 105 (96).
- 🚩 **G11:** about 35 rows, each inside two errors of the pair with four pairs of seasons: by luck alone one to three will be past it. All inside: 1 in 6 even if the lever moves nothing.
- Errors by the old name (`field_error`, choices in it) +.03 to +.05 a team-game; runs +.02 to +.10.

## Got: the build seeds (`out/build.txt`, `build-614.txt`, `build-g11.txt`). Nothing was changed after them.
34 of 36 of G1 to G10. Missed: third's fumbles 18.0 (line 18.2) and third's throws to first 17.0 (line 18.1). With luck out (`expect650.py`) the chances played were worth 18.6 and 18.2: inside, by a hair. G11: 1 of 37 past two errors (second to third on a fly to right, -4.0), where luck gives about two. The errors' row moves by design (+.035 a team-game).
Told and got: fumbles 614 (told 590 to 640), wild throws 417 (390 to 440), missed catches 91 (80 to 105), a choice with an error 2.1 (2.0 to 2.8), runs +.08 (+.02 to +.10), errors by name +.035 (+.03 to +.05): right. **Wrong: all five of G1 pass (third missed); third's throws 17.5 to 20.5 (17.0).**

## Told: the judged seeds 663 to 666 (nothing of them is played; written by the session that built the arm, from what its chances were worth)
| Gate | Worth | Four seasons land in | Passes |
|---|---|---|---|
| G1 P 1B 2B 3B SS | 8.5 13.4 12.8 **18.6** 18.1 | 7 to 10, 12 to 15, 12 to 14, **17.4 to 19.8**, 17 to 19 | third 72 in 100, the rest 97 up |
| G2 seven bands | 11.4 14.1 16.4 18.1 18.4 18.0 17.2 | each within 2, the last within 3 | last 86, the rest 96 up |
| G3 | 4.7 to 5.1 | 3.3 to 6.7 | 90 |
| G4 P 1B 2B 3B SS | 13.1 9.9 3.2 **18.2** 13.0 | 11 to 15, 8 to 11.5, 2.7 to 3.7, **16.8 to 19.6**, 12 to 14 | **third 54,** short 96, the rest 99 |
| G5 five bands | 3.0 7.8 12.3 17.5 26.8 | last 24 to 30 | last 96, the rest 99 |
| G6, G7, G8 | MLB's | inside two errors | 95 each group |
| G9 | 2.1 | 1.9 to 2.4 | 98 |
| G10 fumbles, throws, catches | 611 410 88 | 588 to 634, 390 to 430, 79 to 97 | **fumbles 60, throws 65,** catches 85 |
| G11, 37 rows | 0 | about two past two errors by luck | **1 in 6** |
**Every gate of G1 to G10 at once: 1 in 7. With G11: under 1 in 25.** If one misses it is third's throws, third's fumbles, or G11 by luck.
