# Outside question 16: the ceiling of a hung bat (Dec 28, 2026)

Written Dec 28, 2026 by the architect from the bat session's reports (`state.md` 625, 627, 630 and their rulings 625a, 627a, 630a; tables from `tools/lib/audit/r24-07b2g6/`, `r24-07b2g7/`, `r24-07b2g8/`). It adds no number of its own. Given to the owner Dec 28, 2026 while question 15 was still out: the two are about unrelated things (a ground ball's first bounce; a bat's attitude at contact), so neither answer changes the other's question. The answer is saved whole in `answers/` and tested before anything is built on it.

```
I'm building a baseball simulation whose bat-ball contact is checked against MLB's public Statcast data (Baseball Savant pitch-level files with bat tracking, 2024 to 2026, about 930,000 tracked swings). We found that treating the bat as tilted ("hung") at Savant's swing path tilt, instead of level, explains where fair balls go far better than anything we had. But the same tilted bat has a hard geometric ceiling on launch angle that MLB's hitters pass several times in every 100 balls they touch, and we cannot find the cause. Two readings of the same data now ask for two different bat angles, 13 degrees apart. Please use web search (Baseball Savant's glossary and its bat-tracking explainers on swing path tilt, attack angle, attack direction and intercept point; MLB Technology Blog on Hawk-Eye bat tracking; Alan Nathan's site and papers, especially on oblique bat-ball collisions and on the swing plane; Rod Cross; Dan Russell; Kensrud, Nathan and Smith on oblique collisions; David Kagan; Driveline Baseball, Blast Motion, K-Vest and Diamond Kinetics on vertical bat angle and on-plane measures; biomechanics papers on the bat's attitude at contact, e.g. Welch 1995, Fleisig, Crisco; FanGraphs, Baseball Prospectus, The Hardball Times), and keep three things apart in your answer: (a) what is published, with the source, what was measured, on whom and how; (b) your own reasoning; (c) guesses. Push back wherever our tables contradict our framing, and say so if a definition of ours looks wrong.

Everything between the two lines is our fact sheet. Every number was taken from a run unless marked as a guess.

----------------------------------------------------------------------
WORDS AND SIGNS
- "Hang" = Savant's swing_path_tilt for that swing, in degrees below level (MLB middle 32).
- "Climb" = Savant's attack_angle (the bat's vertical direction of travel at contact). "Where the bat points" = Savant's attack_direction, pull side positive.
- "Turn" = the ball's launch angle less the bat's climb: how far the ball leaves above (+, undercut) or below (-, topped) the bat's own path.
- "Ceiling" of a swing = 90 degrees less its hang. "Over" = a touched ball whose turn is past its own swing's ceiling.
- "Touched" = every ball the bat met: fair or foul.

OUR COLLISION (three dimensions)
- The bat is a cylinder; the ball meets it some distance above or below the bat's center line (bat and ball radii sum to 2.7 in).
- Three axes: the bat's direction of travel; the line along the bat; the third at right angles to both. The bat's axis is tilted below level by the hang and turned by where the bat points.
- In the plane at right angles to the bat's axis it is an ordinary oblique collision: a bounce along the line of centers and, across it, grip with partial slide (which gives the ball its spin). Along the bat's axis the ball simply keeps about .71 of the speed the pitch brought in that direction.
- Consequence (pure geometry): every push on the ball except the small one along the bat lies in a plane tilted by the hang. So no ball can leave more than (90 less the hang) above its path. With a hang of 33 that is 57 degrees.

WHAT THE HANG LOOKS LIKE IN MLB (929,000 swings of 50 mph bat speed or more; each year within .4 degree of the others)
- Percentiles 5 10 25 50 75 90 95: 21 23 28 32 37 41 43 (sd 6.8).
- By pitch height: under 1.5 ft 37.7; 2 to 2.5 ft 33.3; over 3.5 ft 23.0. By side: far from the batter 29.2, middle 32.2, far inside 35.4.
- Between hitters a true spread of 3.9 degrees; inside one hitter, with place and pitch kind taken out, 3.3.

FINDING 1: THE HUNG BAT EXPLAINS DIRECTION, ON MLB'S OWN SWINGS, WITH NO NUMBER OF OURS
We put MLB's own bat (climb, where it points, hang) and MLB's own launch angle into the collision and read the fair ball's direction it gives, ball by ball (about 27,000 fair balls a year, launch -30 to 50), against where the ball really went.
  Direction given by                         r, 2024 / 2025 / 2026
  where the bat points only                  .717 / .724 / .727
  a level bat's collision                    .727 / .733 / .735
  every bat hung at 32                       .848 / .851 / .853
  hangs scrambled between like swings        .845 / .848 / .850
  each swing's own hang                      .855 / .857 / .860
- Freed, the fit asks .95 of Savant's hang in each of the three years (a made-up world where the truth is 1.00 reads .96 to .98, so that is "about all of it").
- It needs one constant of ours: about +13 degrees to the pull side added to every ball. We don't know what that stands for.
- MLB's middle direction runs 58 degrees across the turn (with the bat pointing 0 to 6 degrees to the pull side: topped balls +31 to the pull side, undercut balls -27). The hung bat gives that; a level bat cannot.

FINDING 2: THE SAME BAT HAS A CEILING, AND MLB PASSES IT
Of 100 touched balls, those turned past their own swing's ceiling, by the swing's hang from flattest fifth to steepest fifth:
  MLB:            3.1  4.7  5.8  6.8  8.5
  our collision:   .3   .6   .7   .9  1.2
How far past, of 100 touched (MLB): more than 0 / 5 / 10 / 15 / 20 / 30 degrees past: 5.7 / 2.6 / 1.0 / .29 / .07 / .01. Smooth, one hump.
Fitting the turn's whole table instead of direction, the collision asks for only .66 of Savant's hang (about 21 degrees, not 33). With the over-ceiling balls left out it asks .83.

WHAT THE OVER-CEILING BALLS ARE (those more than 5 past; about 5,800 a year; compared with other undercut balls of like height, hang and direction)
- They are struck, not grazed: an extra mph of bat speed is worth +.59 / +.69 / +.67 mph of exit speed (other undercut balls +.75 to +.81; fair fly balls +.90); an extra mph of pitch speed only +.14 (others +.2).
- Exit speed percentiles 5 to 95: 56 61 67 74 80 84 87 mph (other undercut balls 62 66 72 80 90 96 98). The farther past, the slower: 74, 74, 72, 69 mph at 5, 10, 15, 20 degrees past.
- 78 of 100 are fouls. Of 100 touched: fouls 4.2 are over, fair balls 1.2.
- They are read, not filled in: no repeated exact pairs of speed and launch; 2.61 / 2.61 / 2.69 of 100 by year; 2.3 to 2.9 by month; by park 2.2 (St. Louis) to 3.1 (Toronto), a small real spread.
- Where they come, of 100 touched: inside pitches 5, far outside .5; middle heights most (3.0 to 3.3 at 2.2 to 3.2 ft); four-seam fastballs 3.7, curveballs 1.2; met 30 to 38 inches in front 3.8, met deep .3; bat pointing 6 to 14 degrees to the pull side 4.7, pointing far the other way .1; steep hang 4.5, flat hang .9.
- Their bat climb reads lower than the others' (7.1 against 10.6 degrees).
- The turn's upper tail (90th to 99th of 100) falls .60 to .63 degrees for each degree more of hang. So there IS a ceiling in MLB, and it moves with Savant's hang, only it sits higher than 90 less the hang.

WHAT-IFS IN OUR COLLISION (readings of geometry; nothing fitted)
                                             past 0 / 5 / 10, of 100     tail's fall per degree of hang
  MLB                                        5.7 / 2.6 / 1.0             .63
  the hung bat as it is                       .8 /  .2 /  .0             .72
  thin contact slides with no grip            .4 to .8 / .1 to .2 / 0    (lower, not higher)
  friction as strong as it can be            1.0 /  .2 /  .0
  the ball stops dead along the bat          2.4 / 1.0 /  .4             (and on the wrong side: the opposite field)
  barrel hangs .66 of the path's hang        5.0 / 2.2 /  .8             .41 (too little)
  barrel hangs 11 degrees less than the path 4.6 / 1.9 /  .6             .66
  barrel hangs 14 degrees less than the path 6.2 / 2.9 / 1.1             .62
- So what fits the over-ceiling balls is a barrel whose own axis hangs about 13 degrees LESS than the swing path tilt Savant reports, by the same amount for flat and steep swings (a fixed amount fits; a fixed share does not).

THE CONTRADICTION
Direction (finding 1) read again with the bat's axis hung some degrees less than Savant's tilt, gain per 1,000 fair balls against using Savant's own number:
  degrees less:    -5     0     3     5     8     11     14
  2024            -23     0    -2   -11   -33    -65   -102
  2025            -23     0    -3   -12   -34    -65   -102
  2026            -25     0    -2   -10   -32    -64   -102
Best: about 1 degree less, every year. So where fair balls go says the bat hangs as Savant's tilt says; how high thin undercut balls go says it hangs about 13 degrees less.

RULED OUT, OR WEAKENED
- A graze that slides off the top of the bat and keeps the pitch's speed: their speed follows the bat, and by geometry a slide in the bat's plane is tilted by the same hang, so it cannot pass the ceiling.
- Values filled in by the tracking system: nothing repeats.
- The bat's direction of pointing lowering the axis's tilt (a bat turned 22 degrees off square in a plane tilted 33 has its axis at about 30): far too small.

NOT TOLD APART BY ANYTHING WE HOLD
(a) The barrel's own axis at contact hangs less than the plane its sweet spot travels in. (b) Something only thin undercut contact does: the ball flattening and wrapping over the barrel, the bat's taper, the bat flexing or twisting in the hands, contact nearer the handle on inside pitches. (c) Launch angle or attack angle read wrong, smoothly, on weak pop-ups and fouls back. (d) The bat's axis not at right angles to its own direction of travel (our +13 degrees to the pull side might be the same thing seen sideways).
----------------------------------------------------------------------

WHAT I NEED

1. Definitions, exactly. How does Baseball Savant define and compute swing_path_tilt, attack_angle, attack_direction and the intercept point: what part of the bat (sweet spot? the barrel's tip?), over what time window before contact, and in what plane? Is swing path tilt the tilt of the plane that the sweet spot's PATH sweeps, or the tilt of the BAT ITSELF at contact? Has MLB or Savant published the bat's own vertical angle at contact, or said how it differs from swing path tilt?

2. The bat's own angle. From any measured source (Hawk-Eye, Blast Motion, Driveline, K-Vest, academic motion capture): what is the barrel's own axis angle below level at contact for MLB or high-level hitters ("vertical bat angle"), by pitch height and side? Compared with the swing plane's tilt on the same swings, is the bat flatter than its plane, by how much, and is that gap roughly constant (we need about 13 degrees, the same for flat and steep swings) or does it grow with the tilt? Why would a bat hang less than the plane its barrel travels in (the hands rising through contact, the barrel "turning over", wrist roll)?

3. The puzzle itself. If the barrel does hang about 13 degrees less than the path, what makes a fair ball turn as far sideways as a bat hung the full 33 degrees would? Candidates we can think of: the bat's axis not being square to its direction of travel (how far is the barrel behind or ahead of square at contact, in degrees, for pulled and opposite-field contact?); sidespin and the ball's bend in flight (we already take our own estimate of the bend off the landing direction); friction along the bat's length. Is there published work on the direction of a batted ball as a function of the bat's vertical angle and the vertical offset of contact (for example the idea that undercut balls go to the opposite field and topped balls are pulled because the bat points down)? What size does it give?

4. Thin undercut contact. In measured oblique bat-ball collisions (Nathan; Kensrud, Nathan and Smith; Cross), how far can the ball's departure direction go from the line through the centers of bat and ball, on contact 2 inches or more off center? Can a real ball leave at more than 90 degrees to the bat's direction of travel in the plane across the bat (that is, backward and up), with exit speeds of 55 to 85 mph that still rise .6 mph for each mph of bat speed? Does the ball's flattening, the bat's taper, the bat's twist in the hands or its vibration change the answer by 10 degrees or more?

5. The tracking. How accurate are Statcast's launch angle and exit speed on pop-ups and on fouls straight back or sideways at 55 to 85 mph with launch angles over 60 degrees (Hawk-Eye era, 2020 on)? Is there any second measurement to compare? How accurate are attack angle and swing path tilt on a single swing (their stated error), and are they less reliable on inside pitches met far in front?

6. A test we can run ourselves. We hold, for every tracked swing: bat speed, swing length, attack angle, attack direction, swing path tilt, the intercept point relative to the batter, the pitch's full path, and (for touched balls) exit speed and launch angle; for fair balls the landing direction. What split or regression on those would tell causes (a), (b), (c) and (d) apart? Please be specific about which numbers would come out different under each.

7. Anything we are not asking that we should. In particular: is a rigid cylinder on a plane the wrong picture of a swing near contact in some way that is well known to people who measure swings?
```

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-0523-1.md`)
**What it says**
1. **Our ceiling is written wrong.** For a bat whose axis hangs, a ball that keeps nothing along the bat can't launch above 90 less the axis's hang, counted from level. We counted from the bat's climb (launch less attack angle against 90 less tilt). It says this makes the "over" balls' low attack angle (7.1 against 10.6) by selection, and that MLB's breach is larger than we wrote, not smaller.
2. **The bat's axis points farther to the pull side than its travel.** Square to its travel in a tilted plane already gives sin(lead) = tan(climb) x tan(hang), about 6 degrees; real bats lead by more on inside pitches met in front (Driveline measured bat angle and attack direction apart; no MLB figure). With the axis turned 30 degrees, the pitch's speed kept along the bat (toward the handle: up and to the pull side) lifts a 65 mph undercut to 71 degrees, 20 past the ceiling, with no flatter barrel. It says this one piece could be both findings: the 13 degrees of pull fair balls ask for, and the balls over the ceiling.
3. **Definitions (published):** bat speed, attack angle and attack direction are the sweet spot's, 6 in from the tip; swing path tilt is the plane of the path over the last 40 ms (over four feet of travel), **not the bat's own angle**. Savant doesn't publish the bat's own angle. Blast: pros 25 to 35 degrees; motion capture 26 to 28 (sd 8.5). So plane less bat is 2 to 5 degrees on average, not 13 (its guess: 6 to 10 on early inside swings).
4. **Thin contact:** a ball can leave backward in the plane across the bat, but that plane's ceiling is the same; flattening, twisting and flex move it 1 or 2 degrees. **The taper** (4 to 5 degrees, inside pitches met near the handle) is the one shape that lifts it.
5. **Tracking:** nothing published on error for high, slow fouls; our own year-to-year and park checks argue against noise. Savant's launch angle folds a ball going backward onto the same scale.
6. **Not asked:** the sweet spot's speed and direction aren't the contact point's on a jammed ball; the bat has speed along its own axis (the hands travel).
7. **Tests:** (0) fix the ceiling and redo; (1) at one swing shape, do faster, flatter pitches go over more; (2) fair balls' direction error against tan(climb) x tan(hang), how far in front, inside; (3) inside against outside at matched front and direction, and the hang fit on early inside fair balls alone; (4) fair against foul apart.

**Tested by the architect before anything is built (644b)**
- **1 is right.** `r24-07b2g8/over.py` has `ex = (launch_angle - aa) - (90 - tilt)`. In `hit3`'s own geometry, with nothing kept along the bat, the highest launch is asin(sqrt(sin2(climb) + cos2(tilt))): **60.0 degrees at climb 10 and tilt 32, where our line says 68**; 66.1 against 78 at climb 20; and the other way under a level swing (58.5 against 53 at climb -5). **630's class "over the ceiling", its 5.7 of 100 and its "13 degrees" are to be done again.**
- **2 is half right.** Its claim that we turn the axis by the attack direction alone is **wrong**: `hit3` holds the axis square to its travel in the tilted plane, so the lead is in (5.9 degrees at 10 and 32). **A lead beyond square isn't in, and nothing we hold measures it.**
- Its arithmetic (the 71.4 degrees; the 6.3 degrees) is right.
- **Nothing is built. Step 7b2g9 (paper) does 630 again with the true ceiling and runs its tests.** 630a's trial of "a barrel hanging 13 degrees less" isn't run: its premise is in doubt.
