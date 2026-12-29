# Outside question 17: how Savant's two records of a ground ball's place are made (Dec 28, 2026)

Written Dec 28, 2026 by the architect from the infield sessions' reports (`state.md` 540, 540a, 615, 624c, 631, 633 and rulings 624d, 631a, 633a; tables from `tools/lib/audit/r24-07b2f/` `r24-07b2f8/` and `r24-07b2f9/`). It adds no number of its own. **Not yet given to the owner:** questions 15 and 16 are both out, and the owner's routine is one at a time. It goes when one of them is back, or sooner at the owner's word. The answer is saved whole in `answers/` and tested before anything is built on it.

```
I'm building a baseball simulation whose infield defense is checked against MLB's public Statcast data (Baseball Savant, 2024 to 2026). To size how far an infielder can range, we throw MLB's own ground balls at our fielders, standing where MLB's stood. That needs each ball's true direction. Savant gives two different places for the same batted ball, they disagree by several degrees in a systematic way, and which one we believe moves our answer by as much as the fault we are trying to fix. We have tested which is right as far as public data lets us; what we can't learn from the data is HOW each number is produced. Please use web search (Baseball Savant's CSV documentation and glossary for hc_x, hc_y, hit_location and the bat-tracking and fielding fields; MLB Technology Blog and MLB.com on Hawk-Eye and Statcast tracking of batted balls and fielders; Tom Tango's blog and his posts on Outs Above Average for infielders, intercept points and fielder responsibility; Mike Petriello's explainers; Baseball Savant's infield OAA and fielder positioning pages; the pybaseball and baseballr documentation and their GitHub issues about spray angle and hit coordinates; FanGraphs, Baseball Prospectus, The Hardball Times, SABR, and academic work on spray-angle estimation from hc_x/hc_y; anything on MLBAM/Gameday stringers and how hit coordinates were and are recorded), and keep three things apart in your answer: (a) what is published, with the source; (b) your own reasoning; (c) guesses. Push back wherever our tables contradict our framing.

Everything between the two lines is our fact sheet. Every number was taken from a run unless marked as a guess.

----------------------------------------------------------------------
THE TWO RECORDS
- "Written": hc_x, hc_y in Savant's pitch-level search CSV (one row per ball in play), turned into a direction from home plate the usual way.
- "Tracked": Savant's infield Outs Above Average play-level data (the JSON behind the infield OAA visual, type=Fielder, one row per play an infielder is charged with). It has intercept_point_x / intercept_point_y and intercept_fielder_starting_position_x / _y, in feet, all on a 15 ft grid (the positioning pages' per-plate-appearance starts are on a 10 ft grid). It includes hits that got through, charged to some infielder, with an intercept point for those too.
- There is no play id shared by the two. We join on season, month, fielder, batter's side, home or away, result and exit speed, keeping plays that are alone on their key (about 103,000 of 159,000).

WHAT WE MEASURED
1. The same OUT in both records (70,732 outs). Written less tracked, in degrees toward first base: right-handed batters: third baseman +3.5, shortstop +.6, second baseman +5.9, first baseman +1.8; left-handed batters: third baseman -.1, shortstop -1.6, second baseman +3.6, first baseman -.4. The same in 2024-25 and in 2026 (within .8 degree). Between the two records the scatter is about 5.9 degrees (sd).
2. Which is right, by the bat. Using bat-tracking (attack direction, contact point) and the pitch to predict a ball's direction, the spread left over is smaller against the tracked place than the written one in eight rows of eight for outs (for example 5.49 against 5.67 degrees for second basemen's outs against right-handers), although the tracked place is rounded to 15 ft.
3. The same for HITS that got through the right side: tracked better by .30 degree (error .05) for right-handed batters and .21 (.03) for left-handed, in each of three years. (An earlier reading of ours said the opposite; it came from 1.2 of 100 wrongly joined pairs, and turns round in all eight rows without them.)
4. A hit is written toward right field of its tracked place by 1.4 degrees on average (sd 6.0; percentiles 10 25 50 75 90: -4.8 -1.8 1.3 4.7 8.3); right-handers' hits 1.9, left-handers' .9.
5. A landmark: hard hits (90 mph up) must be scarcest straight at a fielder. Measured from the second baseman's tracked starting place, the scarcest direction is +.6 to +.9 degrees off using tracked directions and +3.1 to +3.4 using written ones. In our own simulation, where the truth is known, it is +.6 to +.9. For the shortstop: -.1 to -.4 tracked, -.3 to -1.3 written.
6. Another landmark: the infield shift rule keeps each middle infielder on his side of second base. In the tracked frame the second baseman against right-handers stands at x = 10 ft on 45 of 100 plate appearances and the shortstop against left-handers at x = -10 ft on 71 of 100: both just on their own side, as the rule wants. The written frame would need the whole picture moved about 12 ft there.
7. Written directions put 18.5 of 1,000 hits through the infield outside a foul line; tracked under 1 (a fair ball can be picked up in foul ground, so this may mean little).
8. For outfielders' caught fly balls the two frames agree (after a constant offset of about x +7 ft, y -6.5 ft).

WHAT HANGS ON IT
MLB's own low balls (launch under 10 degrees) thrown at our present infielders: balls through the infield per 1,000, ours less MLB's real number, on the same balls (2024 / 2025 / 2026 together):
  everything tracked:                         -9.3     (by year -10.5 / -8.4 / -8.9)
  everything written:                         -1.0
  outs tracked, hits written:                -16.1
We then priced each reading on a made-up world (our own simulated plays, where the truth is known, rewritten the way MLB's records are: outs' written marks shifted and scattered as in item 1, tracked points rounded to 15 ft): "everything tracked" reads 3.2 (error .7) too many through, made of two errors that cancel (rounding the outs +9.7, rounding the hits -7.6); "everything written" reads 10.6 too many; "outs tracked, hits written" .9. With those prices taken out the three readings say our infielders reach 12.5, 11.6 and 17.0 of 1,000 too many balls. But the made-up world cannot choose the side: if the written frame were the true one, the same sums would say our infielders are about level. So "about 12 too many" rests on the bat test and the landmark above (we put tracked at 95 of 100 for outs, 90 for hits).

A THIRD THING: BALLS NOBODY'S LIST HOLDS
Three sets of infielder settings of ours each match MLB's third basemen, shortstops and second basemen play for play when Savant's own listed plays are run again (within 1 of 100), and yet let 10 to 14 of 1,000 too many low balls through in all (7 to 10 after the price above). So the difference is not in those three men's listed plays: it is at first base, the pitcher, or in ground balls the infield list leaves out. We don't know which balls those are.

A SECOND THING: WHO IS CHARGED WITH A HIT
In the tracked data every ground-ball hit is charged to one infielder. On balls 15 to 20 ft toward first base from the second baseman's usual place, MLB charges 42 of 100 of the hits to the second baseman; a rule of ours that uses only the ball's direction charges 58. That one choice moves our comparison there by 5 to 20 outs per 100 chances. We don't know Savant's rule.
----------------------------------------------------------------------

WHAT I NEED

1. hc_x and hc_y today. Who or what produces them in 2024 to 2026: a human stringer marking a spot on a diagram, or the tracking system? Do they mark where the ball was FIELDED (or first touched), where it landed, or where it came to rest? For a ground-ball out, is the mark where the infielder fielded it, where he stood, or a spot on the ball's line? Is there a known systematic offset or scatter for infield plays, by fielder or by side of the field (our +3.5 to +5.9 degrees toward first base for second and third basemen)? Did the method change in any year? Quote sources.

2. The infield OAA data. How does Savant define and compute intercept_point for an infielder: the point where the fielder met the ball, or the nearest point on the ball's path to him that he could have reached? For a HIT that got through, what is the intercept point: a point on the tracked ball's path, or something worked out from exit speed and direction? Why is it on a 15 ft grid in the public data, and is there any public source with finer positions for starts and intercept points (per play)?

3. The starting position. When is an infielder's "starting position" taken (at release, at contact)? How accurate is it? Is it the same measurement as the positioning pages' per-plate-appearance starts?

4. Responsibility. For a ground ball that gets through for a hit, how does Savant choose which infielder is charged (nearest by distance at contact, by time to intercept, by the estimated catch probability, split among several)? Tom Tango has written about this: please find the rule and quote it. Are some balls charged to nobody, and which ground balls are left out of the infield OAA play list altogether (pitcher's and catcher's plays, bunts, balls with a shift before 2023, balls with missing tracking, errors, fielder's choices)?

5. Spray angle. Is there any public Statcast field or documented method that gives a batted ball's initial horizontal direction off the bat (not where it ended up)? How far does a ground ball's fielded place differ in direction from its direction off the bat (sidespin, bounces), and how far does a hit's outfield pick-up place?

6. The rounding. If positions are on a 15 ft grid, what is the right way to compare a simulation's exact positions with them: round ours the same way, or spread the grid's points over their cells? Is the public grid a rounding to the nearest 15 ft, a floor, or a binning with some other origin (we see an offset of about x +7, y -6.5 ft against the written frame in the outfield, which looks like half a cell)?

7. A test we can run ourselves with what we hold (both records, bat tracking for every swing, fielders' starts per plate appearance, sprint speeds, the result of every play) that would tell us which frame is true more surely than the bat test and the two landmarks, or would price the grid's rounding.

8. Anything we are not asking that we should.
```

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-0600-1.md`)
**What it says**
1. **The written place (hc_x, hc_y) is a person's click on a diagram** (published: Petti 2017, baseballr, the Gameday documents), never announced as replaced by tracking. **Our own table has the fingerprint:** written less tracked, right-handed batters less left-handed, is +3.6, +2.2, +2.3, +2.2 degrees at third, short, second and first: every infielder at once, as a marker who clicks nearer the usual spot than where the fielder shaded would make. No camera or ball does that.
2. **The tracked place may be noisier than rounding alone.** From our three spreads (bat against tracked 5.49, bat against written 5.67, written against tracked 5.9), with errors independent, tracked's own error is about 4.0 degrees and written's 4.3, where a 15 ft cell alone gives 1.8. If so our made-up world priced tracked too well. It asks for the three spreads inside single cells.
3. **The outfield offset (x +7 ft, y -6.5) is near half a cell:** either the 15 ft grid is floored, not centred, or the usual origin for hc is off by 2.5 to 2.8 pixels.
4. **Who is charged with a hit:** published only as "the fielder assigned responsibility"; its guess is the infielder with the highest chance of the out, not the nearest by angle, which would explain our 58 of 100 against MLB's 42 toward first from the second baseman (the first baseman is shallower and has a shorter play).
5. **Balls nobody's list holds:** pitcher's and catcher's balls, bunts, low liners charged to an outfielder (5 to 10 degrees), balls with no chance for anyone, untracked balls with filled-in speed and angle. All countable from the pitch file.
6. **Starts are taken at the pitch's release** (Tango): a few feet deeper than at contact, hardly any change sideways.
7. **Sidespin and bounces can't make the hits' offset:** they would move left-handers' more than right-handers'; ours is the other way (1.9 against .9).
8. **The right comparison:** play our seasons, put our own starts and meeting points on Savant's grid by its rule, and compare cell by cell; never feed rounded MLB balls to exact fielders (that is where our +9.7 on outs and -7.6 on hits came from).
9. **Its pushbacks:** the join keeps 65 of 100 and drops the densest cell (routine outs); and our sheet says both "reach 12.5 of 1,000 too many" and "let 10 to 14 too many through", which it reads as the leak being at first, pitcher, catcher or the unlisted balls.
10. **Tests:** park by park (a marker is local, the cameras aren't); the three spreads inside cells and by depth; the unlisted balls counted by kind; an outfield-fitted map of hc applied to the infield.

**Tested by the architect before anything is built (647b)**
- **3, the grid: answered here.** The grid's values on this machine's files are 15 ft cells given at their centres (-22, -7, 8, 23, 38 ...: 15k + 8), every position. So the grid isn't floored-and-biased, 573's "right to half a foot" stands, and the outfield offset lives in the hc map's origin.
- Its arithmetic in 1 and 2 is right on the sheet's numbers. 2 leans on a pooled 5.9 against two within-cell spreads: unsettled until the three are taken in one cell.
- 1 agrees with 631a ("everything tracked"). 7 agrees with 631.
- **Nothing is built. Step 7b2f9 (paper) runs its tests and the cell-by-cell comparison.** The infield's reach stays closed (574a) until that is read; any new try in `js/` is the owner's to allow.

**Corrected by 651 and 651a (Dec 29, 2026): the architect's test of point 3 above was wrong, and the outside answer was right.** A square's number is its lower corner, not its middle: Savant's own positioning pages sit +6.9 and -6.3 ft off the numbers over 983 man-seasons, and the fielders' mean numbers are only left-right alike after about +7.5 ft (third -74.4 against first 59.0; short -43.1 against second 28.0; left -143.3 against right 128.5; center -6.7: the architect's own count of 647b, misread). The shift always in use (+7, -6.5) is that half square, so no number moves. Tested by 651 and standing: tracked is the true record (the bat fits it better in 16 of 16 rows; a park's lean is the written record's); tracked's own error is 2.1 degrees on outs and 1.8 on hits, hardly over the square's, so the answer's 4.0 doesn't hold; hits through that are on nobody's list are liners that clear the infield, none on an outfielder's list; no charging rule fits, and "the best chance of the out" fits worst.
