# Outside question 9: what does Savant's infield intercept point mark, and how much time does an MLB infielder keep in hand on a soft ground ball? (Dec 28, 2026; `state.md` 567, 567a, 567b)

The facts are the infield session's own sheet, word for word (`tools/lib/audit/r24-07b2f6/q9-facts.md`, remade by `q9.py`); the architect wrote only the opening and the questions, which hold no number of their own except the one line's 9 to 13 ft and half a second, taken from the sheet's part 5 and table B. The answer in short and the tests go at the end when it comes back.

```
I'm building a baseball simulation that is checked against MLB Statcast data (2024 to 2026). I have a measurement that depends on what one field in Baseball Savant's data means, and I can't find it defined. Please search for published definitions and measurements, keep what a source says apart from your own reasoning, and push back if my framing is wrong. Every number below was produced by a script from the data; nothing is from memory.

THE PROBLEM IN ONE LINE
On soft ground balls, MLB's infielders seem to meet the ball 9 to 13 ft deeper than my simulation's infielders and with about half a second more to spare, but that reading rests on Savant's "intercept point", and I don't know whether that point is the first touch, the pick-up (ball secured), the release, or a computed point.

Words. "Low ball": launch angle under 10 degrees, no bunts. "Flat": -30 to 10. "Chop": under -30. "Soft flat": 50 to 80 mph and flat. Distances are feet from home plate. Five numbers in a row are the 10th, 25th, 50th, 75th and 90th percentiles. "Ours" is our game's own infielders, fielding the same MLB balls.

1. WHAT WAS READ
A. The tracked point. Baseball Savant, the data behind its Outs Above Average pages: /visuals/oaa-data?type=Fielder&playerId=TEAM&startYear=Y&endYear=Y (one file a team and season). One row is one play charged to one fielder.
   Fields used: target_id (position), intercept_fielder_starting_position_x and _y, intercept_point_x and _y, intercept_point_distance_for_fielder, intercept_direction_group (In, Back, Lateral-1B, Lateral-3B), h_launch_speed (whole mph), is_hit_into_play_basehit, _field_out, _field_error, resp_bat_side.
   - The file has no time field, no launch angle, and no words saying what the intercept point is.
   - The points are binned: x and y come only in steps of 15 ft (x ... -22, -7, 8 ...; y ... 142, 157 ...). We take a cell's middle as x+7, y-6.5 (our own finding, not Savant's word) and spread plays evenly over the 15 ft cell. So one play's place is uncertain by up to 7.5 ft each way.
   - Rows: 129,360 infield plays; "Back" plays left out, 106,041.
B. Launch angle and the written place come from Savant's search file (statcast_search csv), a different file. We join the two on season, month, fielder, batter's side, result, whole-mph exit speed and home or away, and keep only plays that answer one to one: 68,902 (65 of 100). 62,603 of those are low balls outside Denver. Joined plays are weighted back to all plays by position, speed and result.
C. The scorer's written place: hc_x, hc_y in the search file. Feet = 2.375 x (hc_x - 126) and 2.375 x (205 - hc_y). The scale is ours, set in an earlier audit.

2. HOW THE SECONDS ARE WORKED OUT. No MLB clock was read: both sums use OUR game's ball flight at the MLB play's exit speed, launch angle and place.
There are two different sums. Please keep them apart.
A. "To spare before the ball" = ball's clock at the point, less the time his legs need to get there.
   - Ball's clock, seconds to 60, 105, 125 and 140 ft: 70 mph at -20 degrees .92 1.73 2.14 2.48; at -10 .88 1.70 2.12 2.47; at 0 .71 1.50 1.90 2.22. 70 mph chop at -45: 1.09 2.00 2.43 2.79. 95 mph at -10: .62 1.16 1.43 1.64.
   - Legs: first step .28 s first base, .29 second, .24 third, .27 short; then 20 ft/s per second up to 27.5 ft/s; he needs to come within 4.4 ft. (In our game he runs 25.2 ft/s on the way. The ruler uses 27.5 for MLB and ours alike.)
B. "Left for hands" = batter's time to first, less the ball's clock at the point, less the throw's flight. It is all he has for glove, feet and release.
   - Batter: 4.49 s right-handed at 27.5 ft/s; .128 s less for each ft/s faster; .12 s less left-handed.
   - Throw: .05 s + distance / (arm x share). Arm 78 mph second, 84 third, 83.5 short (74.7 first). Share .90 up to 100 ft, sliding to .68 at 300 ft.
   - What our game's infielders take from glove to release: .60 s second, .75 third, .67 short, plus .0165 s for each foot run past 8.
   Worked example: 70 mph at -10 degrees, had by the shortstop 137 ft out, 22 ft from where he stood. Ball 2.40 s; throw of 116 ft 1.12 s; right-handed average batter 4.49. Left for hands .97 s. Our shortstop would take .67 + .23 = .90 s.

3. THE TABLES
A. Tracked point less the scorer's written place, the same play, ft (plus: the tracked point is deeper). Third, short, second.
   Outs on the ground              plays    tracked                written                tracked less written
   Soft flat                       11,383   105 117 130 141 149    95 108 121 134 143     -11  -3  +7 +17 +28
     60-70 mph, -30 to -15          1,412   100 111 123 134 141    96 107 119 129 137     -12  -6  +3 +12 +23
     60-70 mph, -15 to -5             974   105 115 128 138 143    90 104 118 130 138     -10  -1  +8 +17 +31
     60-70 mph, -5 to 10            1,223   110 122 134 143 151    91 108 124 136 143      -9  -1  +9 +20 +37
   80-90 mph, flat                  8,605   111 121 135 146 153   101 113 128 139 148     -13  -3  +7 +16 +26
   90 mph up, flat                 19,382   115 127 141 150 156   105 118 133 143 153     -14  -3  +7 +16 +25
   Chops, 50-90 mph                 5,149    84  95 107 120 130    76  90 105 119 131     -15  -7  +2 +11 +21
   Infield hits
   Soft flat                          654   108 120 138 151 157   102 114 131 148 163     -24  -8  +4 +16 +27
   Chops, 50-90 mph                 1,219    74  83  94 109 120    55  67  86 102 115      -8  +1  +9 +20 +30
   So on flat outs the tracked point is about 7 ft deeper in the middle AT EVERY SPEED, not only on soft balls. On chops it is 2 ft deeper on outs, 9 on hits.
   Control, balls caught in the air: written distance less Savant's hit_distance_sc.
   Outfielders, 170-250 ft         7,401   0 0 +1 +1 +2
   Outfielders, 250-400 ft        53,206   -1 -1 0 +1 +1
   Infielders, 130-170 ft          3,015   -1 +1 +1 +2 +3
   Infielders, 110-130 ft            678   0 +1 +2 +31 +43
   Infielders, 90-110 ft             329   0 +1 +18 +34 +44
   Infielders, 60-90 ft              152   +1 +20 +32 +44 +54
   The control holds past 130 ft. Nearer home it does NOT, and most soft grounders are had there, so the written place isn't proven good where we need it most. (We don't know which of the two is off on those short balls.)

B. Soft balls by fielder: all flat balls under 80 mph he had. "To spare" is sum A.
                      plays   met at                  to spare before the ball, s        came in, ft        hits of 100
   Third, MLB         3,450    93 104 115 122 129     -.08  .20  .54  .92 1.35           -9 -2  6 14 23     8.7
   Third, ours        4,481    89  96 104 111 119     -.52 -.28  .02  .34  .65            0  8 16 23 31     9.9
   Short, MLB         3,494   121 129 137 145 152      .05  .33  .66 1.05 1.44           -7  0  9 17 26     7.9
   Short, ours        5,068   112 119 128 139 160     -.40 -.15  .18  .59 1.29          -13  6 18 28 35     9.4
   Second, MLB        3,510   123 133 141 148 155      .16  .43  .78 1.19 1.60           -9 -3  5 14 23     6.0
   Second, ours       5,324   113 119 128 140 161     -.43 -.17  .15  .56 1.30          -14  5 18 28 35     7.0
   First, MLB         2,465    85  96 112 121 128     -.18  .14  .55  .98 1.40          -10 -4  3 11 20     4.1
   First, ours        3,132    81  92 101 110 119     -.54 -.28  .01  .32  .66           -1  6 14 22 29     4.3
   Ours, by the game's rule, takes the ball at the first point his legs allow. Read by the same ruler and the same 15 ft cells he should show about 0, and shows .02 to .18: that is the ruler's own error.

C. Left for hands (sum B), soft flat, nobody on, third, short and second. Hits of 100, by seconds left:
                                   under 0  0-.3  .3-.5  .5-.7  .7-.9  .9-1.1  1.1-1.3  1.3-1.6  1.6-2  2 up
   MLB, tracked point = pick-up      34      21     18     12     10      8        5        5       3      8
     plays                           31      79    146    389    671    990    1,146    1,411     718    110
   MLB, written place = pick-up      48      20     23     17     11     11        7        6       3      3
     plays                           57      41    102    192    344    568      752    1,354   1,451    830
   Ours (truth known)                99      93     75     51     35     24       12        6       3      3
   Outs on the ground only (caught liners left out), seconds left at the 1st, 5th, 10th, 25th, 50th percentile:
     tracked place .20 .55 .70 .95 1.22 (200 of 5,152 outs under .5 s); written place .28 .68 .86 1.18 1.50 (134 under .5); ours .74 .99 1.14 1.37 1.62 (30 of 18,948).
   At .3 to .5 s left MLB still gets the out 82 times of 100, on 146 plays. That is too quick for a glove-to-release of .6 to .75 s (that range is our game's, not an MLB measurement). But these are few plays: 4 outs of 100 have under .5 s. Misjoined plays, the 15 ft cell, a batter who didn't run hard and our ball's clock can each make some of them, and the written place, which is nearer home, still leaves 134.

D. The ball's own clock on a flat 65 to 75 mph ball (-10 to 10 degrees), read from how many get past third, short and second at the seconds and feet our clock gives.
     Through the infield: MLB 4.1 of 100 (117 plays), ours 1.9. 
     Time the reading adds to our clock: MLB -.04 s; our own field, where the right answer is 0, +.20 s. The .24 s is the difference between them (resampling error about .02 s, which leaves out the method's own error).
     WEAK: nearly all of it is the control missing by .20 s, not MLB's balls missing. The curve is set on balls at 85 mph up and carried down. At 75-85 mph the same reading gives -.04 s (502 plays). Misread exit speeds could also do it.

E. Chops, 50 to 90 mph, third, short and second, all base states:
                 plays    met at               to spare before the ball      left for hands              hits of 100
   MLB           4,855     82  93 107 121 131   -.74 -.35 .06 .50 .93         .93 1.22 1.49 1.75 1.98     22.4
   Ours         21,720     87  96 106 117 126   -.56 -.29 .02 .33 .60        1.00 1.24 1.49 1.73 1.93     15.0
   Hits of 100 by seconds left, nobody on (.3-.5, .5-.7, .7-.9, .9-1.1, 1.1-1.3, 1.3-1.6, 1.6-2, 2 up): MLB 18 21 18 21 18 25 26 30; ours 76 60 46 33 22 14 7 3. MLB's hits on chops don't fall with the time we think he has, so our time is a poor guide to a real chop, whatever the point marks.

F. 2026 kept apart: the outs in table A read the same (see out/q9-2026.txt).

4. WHAT WE RULED OUT, AND HOW (all measured)
   - Where he starts: MLB's and ours agree within 1 to 3 ft (middles, by batter's side).
   - The batter's speed: from the slowest fifth of batters to the fastest, the place moves 1.7 ft (60-80 mph balls).
   - A bounce over his reach: letting him field balls 3.5 or 7 ft high instead of 5 moves the infielder's place by nothing.
   - Caught liners in the "too quick" outs: left out in table C, and the quick outs stay.
   Not ruled out: that the join favors some kinds of play (35 of 100 are lost); the scale of the written place near home; our ball's clock on soft balls and chops.

5. WHAT EACH ANSWER WOULD CHANGE FOR ME (all guesses until answered)
   - First touch: much the same as pick-up on a clean play. The "to spare" numbers stand, and our infielder should learn to wait. Bobbles would make the time left for hands shorter still.
   - Pick-up: table B stands. MLB's infielder keeps about half a second more in hand than ours and meets soft balls about 9 to 13 ft deeper.
   - Release: he fields the ball somewhere else and carries it to the point. Sum B then holds the glove-to-release twice, so the quick outs stop being strange. A fielder moving in would have picked it up DEEPER than the point, one moving sideways or back elsewhere, so this alone doesn't make the point too deep; table B would have to be worked again from the pick-up.
   - Something else (say, the point where the ball's path and the fielder's best route cross, worked out and not seen): table B would tell us about Savant's model, not about what the fielder did.

WHAT I NEED FROM YOU
1. What moment or place does Savant's infield "intercept point" (the field intercept_point_x / _y behind its Outs Above Average pages, and "intercept_point_distance_for_fielder") mark on a ground ball? By MLB's or Savant's own words (glossary, Tom Tango's or Mike Petriello's write-ups of infield Outs Above Average) or anyone who has worked with the data. Is it observed from tracking or computed from the ball's path and the fielder's route? Is it defined differently for outs and for hits he didn't turn into an out?
2. What do the search file's hc_x and hc_y mark on a ground ball (where it was fielded, as entered by a scorer?), and are there known errors or a known scale and origin for turning them into feet, above all inside 130 ft of home?
3. Any tracked or filmed times for a ground ball along the ground: a 65 to 75 mph flat grounder to 125 ft; a chop at -45 to -30 degrees to 105 ft. Any published measurement of how fast a grounder slows on infield grass and dirt.
4. MLB infielders' time from glove to release, by position if possible: set and coming in, to the glove side, and from the hole. Any measured source (Statcast, scouting stopwatch norms, coaching studies).
5. Do MLB infielders deliberately NOT take a soft grounder at the earliest point they could reach it (choosing the hop, staying under control for the throw)? Any coaching doctrine or measurement of how far infielders come in on balls of different speeds. My simulation's infielder always takes the earliest point.
6. Table E: MLB's hits on chops stay near 20 to 30 of 100 however much time my clock says the fielder has left. What would make that so (the chop's real bounce and time, who fields it, the throw on the run)?
7. Which number above is most likely to be misleading me, and is there a public source I could use to measure the pick-up point and its time directly?
```

## The answer in short (Dec 28, 2026; whole in `answers/2026-12-28-1307-1.md`), and what is being tested (`state.md` 567c)

- **The point isn't the release** (as it reports Tango's write-up of infield Outs Above Average, MLB Technology Blog, Jan 2020: "the point at which the fielder and the ball crossed paths", with about 3/4 s to release and the throw after it). *Not opened by the architect: that host isn't reachable here.* On hits nobody touched it must be a worked-out crossing, not a seen one.
- **Its pushback, from our own table A:** the tracked point is +7 ft deeper than the written place at every speed, so suspect a constant shift before behavior: our reading of the 15 ft cells (x + 7, y - 6.5) may be half a cell off. **A check it names:** the file's own `intercept_point_distance_for_fielder` against the distance worked from our cell middles, and the starting spot against Savant's positioning pages.
- **The written place** (`hc_x`, `hc_y`) is a scorer's click with no official scale; the published origins and scales differ and agree in the outfield while parting by about 10 ft at infield depth. Not a 5 to 10 ft ruler inside 130 ft.
- **Glove to release:** no leaderboard for infielders; Tango uses about .75 s, an MLB.com breakdown .7 for a shortstop. **Our .0165 s for each foot run is signed wrong on a charge** (its reasoning): coming in he throws on the run, quicker than set, not slower.
- **Waiting is doctrine** (short hop or long hop, never the in-between one; the "internal clock"); no public measure of feet given up by speed. Its test: slow rollers at 50 to 63 mph, coming in, by the batter's sprint fifth.
- **Chops:** published bounce numbers (Brosnan and McNitt: skinned dirt .562, turf .520, grass .479 of the speed kept) are well over ours (.33 everywhere), and a chop off the hard dirt by the plate hangs. MLB's hits on chops rising with our "time left" (18 to 30 of 100) says our chop's clock is too quick. *Its reading of table E; the numbers are published as it reports them, not opened by the architect.*
- **Ways to measure:** counting frames on MLB's video for 50 to 80 plays; Gameday's 3D replays; SMT's tracking (*not ours to fetch*).
