# R2.4: the map (the one place for its order, status and loose ends)

*Dec 23, 2026; the architect, session 3. The owner asked for it: "So that no one packet is overloaded and nothing is lost to drift, I think we should organize and structure R2.4 better to be logical, coherent, and split into reasonable packet sizes." The structure is Claude's default. `phase2-r24.md` keeps the plans and history up to the sweeper; where the two differ on order or scope, this file wins.*

**What R2.4 is:** pitches, and the players who throw and hit them. R2.1 to R2.3 rebuilt how a pitch flies and how a hitter meets it. R2.4 makes the league's pitches and players look like MLB's, and lets them be adjusted. R2.5 then sets the levels and prices the ratings.


## The rest of R on one page (Dec 25, 2026; the rows below have the details)
| Part | Steps, in order | In plain words |
|---|---|---|
| **1. Contact** (now) | 4b22, 4b21 (done) · 4b15 measured (506) · 4b18 measured (507) · 4b18b fielders measured (508) · 4b15c balls met off the centre measured (509) · 4b15d direction from MLB's own bats measured (510) · 4b15e the miss over and under the ball measured (511) · the joint build's point found (`q3`, 512, 512a) · into the game (513, 513a: done) · double plays, the ball's time in the air and MLB's outfielders measured (514, 515, 515a) · 4b23, out in front, with contact refitted on the new flight, measured (516, 516a) · the second port (517, 517a: done) · the first season review (518, 518a: done) · 4e, two manager faults (519: done) · 4b24, contact's leftovers (520, 520a: done on a copy) · **now: 4b25 (521): 4b24 into the game, then hard flies that stay in and doubles by kind** | steep swings, pitch types, which way the ball goes and how it flies; then all of it into the game at once (510c) |
| **2. Places and home** | 4b10 · 4c · 4d | inside pitches, left against right, the home edge |
| **3. Pitches** | 5 and 6 · 7 · 7b · **7b2** · 7c | hanging pitches, movement's last try, spin efficiency, where grounders go, a whole-league check |
| **4. Adjusting and mind games** | 8 · 9 · 10 · **10b · 10c · 10d** · **4b20 · 4b20b** (moved here, 510c) | players change; hitters guess; pitchers throw to weak spots; then Velocity's worth and swings by height |
| **5. Players and clubs** | 11 · 12 · 12b · 12c · 13 | ties between ratings, stars, aging, park shapes, the review |
| **6. Finish** | R2.5 · the final review · the owner's OK · `main` | what each rating is worth, once |
| *After R* | setting pitches up, the tunnel, Game Calling; umpires and challenges; injuries and bullpens | |

**Hitters' behavior waits (the owner's yes, Dec 25; 510c).** Strikeouts and misses by type are read, not gated, until R2.5, unless clearly worse than today's game. **Whole curves, every time:** each ruling opens with `r24arch/whole.py --where` beside today's game; the joint build's gates are in 510c.

**Nothing new starts early.** A new idea gets its place here and waits for its turn.

**From the wide look (504b), for every step from 4b21 on** (Claude's defaults): the ruling opens with `r24arch/wide.py`'s table and a rehearsal of the big test; trial settings play 489 to 496 in pairs with `w2` (104 to 106 read low on doubles and BABIP); a step that adds numbers tests them on MLB years it wasn't fitted to. (Its stop rule is replaced: the joint build ships, 510c.)

**Every pitch type, whole spread** (505b; the owner asked, Dec 25): from here each ruling also reads `r24arch/bypitch.py`: eight types, 13 measures, at the mean, 5th, 20th, 40th, 50th, 60th, 80th and 95th. Play its season with `r24arch/move.js`, or the break is blank.

**A brief's gate is never looser than the big test's** (`rule2-1.json`), or it names the step that closes the rest (504e).

**The season review** (504c; the owner: reviews come from simmed seasons, not games by hand): at the contact build, at 7c and at R's end, 32 fresh seasons in the real game are read as a fan reads them, beside MLB's: leaders and last places, spreads, no-hitters, blowouts, streaks, best and worst games. **With seven checks of its own (504d, the owner's yes):** silly clubs and tactics, skill or luck, situations, matchups, luck in the standings, real or fake; the 20-year run only at R's end.

## 1. The steps, in order
| # | Step | The one question | Kind | Old name | Status |
|---|---|---|---|---|---|
| | **A. The missing pitch** | | | | |
| 1 | The sweeper | Does it fly, miss bats and split by side like MLB's? | ship | R2.4b, 3.7 | **done, shipped on try 1** (445, 456) |
| 1b | One shared judge | Can one tool test any step's rule before the step is sent? (tools only) | tooling | the routine's T1 | **done** (458, 462): `tools/lib/audit/rule/` |
| | **B. What gets thrown** | | | | |
| 2 | The mix, measured | How do MLB's pitchers choose, by side, count, role, rank and their own pitch shapes? Where do they aim by batter's side? What would it do to the platoon edge? | measure | R2.4f, 3.8 | **done** (454, 459, 460) |
| 3 | Arsenals | Do pitchers own as many pitches as MLB's, and the ones that suit their shapes, by role? | ship | R2.4f | **done, shipped on try 1** (470, 471) |
| 4 | Pitch choice | Does the computer choose by batter's side and count like MLB's? | ship | R2.4f | **done, shipped on try 1** (474, 474a) |
| 4b | Pitches in the zone by count | With the new mix, does each count see as many pitches in the zone as MLB's? | ship; `04b-strikes.md` | 473 | **done, shipped on try 1** (477, 477a) |
| 4b2 | Aim by pitch type | Can pitches end up where MLB's do by type and side **without losing the zone % behind in the count**, which stopped four builds in R2.3 (475)? | `04b2-aim.md`; **measure only:** a reach check, targets done and read (478 to 478c); **the engine half is in: no** (479, walks miss by 0.03; read in 479b, ruled in 479c). **Not built.** Goes on in 4b5 | 351, 361, 329; in by 459 (2.5 in and 2.8 in off, limit 1) | after 4b; **R2.3 used 4 tries** |
| 4b4 | The zone's round corners | Do hitters and the umpire treat a pitch just off a corner as MLB's do? | ship; `04b4-corners.md` | 479b, 479c | **the trial says no** (480: corners fit, walks go over); its reader agrees (480b); **folded into 4b5** (480a, 480c); 0 of 2 |
| 4b5 | Aim, corners, swings and umpires by count, together | In each of the 12 counts, do pitches land, and do hitters and the umpire treat them, as MLB's do, **with the league's totals still right?** | trial in layers, then **one build, only if one point meets every target at once** (owner's OK, Dec 24); **if it misses, aim stays in R and moves later** (owner's rule, Dec 24; 481d) | 479c, 480a, 481c; it takes in 4b6 and 4b7 | **done and merged** (483, 483a): trial 482, read 482b, ruled 482c, built on try 1 |
| 4b3 | The counts, measured | In **each of the 12 counts**, how far is the game from MLB, and what is worth fixing, in what order? | measure and plan | 476b, 476c, 479f | **done** (481, 481a, 481b, ruled in 481c): faults cancel, so 4b5, 4b6 and 4b7 go together |
| 4b6 | Umpires by count | (the owner's OK, Dec 24: "Yup, match mlb on umpires and swings by count"; it replaces two Session 18 choices, with 4b7) | ship | 4b3 | **folded into 4b5** (481c) |
| 4b7 | Hitters' swings by count | (the same OK) | ship | 4b3 | **folded into 4b5** (481c) |
| 4b8 | Swings by pitch type | Do hitters chase fastballs, breaking balls and off-speed as often as MLB's? (ours +4.4, -3.6, -5.9 points off the zone) | ship; a number for each type or small family (sinkers need their own: +6.4), `reach` by type with them | 481b, 482b, 483a | trial 1: **no** (484, read in 484b: swings match MLB's, slider whiffs miss by 0.01); trial 2: **stopped** (485: the brief held one number still); trial 3: **stopped** at its second look (486: no line missed, too little room for cutters' zone %); trial 4, by the owner's OK (486b): passed (487, 488); **done, built and merged** (489, 489a) Trial 3 went by Door A (485a, report 486); 0 of 2 |
| 4b9 | Whiffs by place | Do hitters miss a pitch as often as MLB's **by where it is**? (just off the inside edge MLB 18 %, ours 35: the engine doesn't know the side) | ship; fouls with it (before two strikes ours foul 52 % of contact, MLB 50 to 51); puts back sliders' `reach`, which 4b8 lowers to cover a fault of place (484b) | 480b, 481, 481b | trial 1: **no** (490: every line of the step holds, all strikeouts 21.79 against a floor of 21.80); read in 491; trial 2 stopped at its check, read not spent (492). **Joined with 4b9b and 4b12: `04b9j-swing-ball.md`, packet 1, the swing, is done (495, 495c); packet 2, the ball, is done (496, 496a); step 4b13 comes before packet 3 (497)**; 1 of 2; after 4b8, before 4c and 5 |
| 4b9b | Misses by height and pitch type | Do hitters miss fastballs up and slow pitches down, as MLB's do? (four-seamers just inside the low edge: MLB 9 %, ours 26) | measure first, then ship if the numbers say so | 491, 491a | measured (493, ruled in 493a): the bat has no path in height; six numbers mend most of it, homers need 4b12; 0 of 2; after 4b9, before 4b12 |
| 4b12 | How hard each pitch type is hit | Do fastballs leave the bat harder than slow pitches, as in MLB? (four-seamers about 86 mph, MLB 90.6; changeups about 88, MLB 86; ours fall 0.17 mph for each mph of pitch speed, MLB's rise 0.21) | **measure first (a reach check), then build only if it can work.** Only the order by type and the slope: not goal A's old targets at 95-105. Watch 110+ and home runs; a cap beside it. The owner reopened this part ("A", Dec 25 Korean time) | 403, 405, 407, 488b | 0 of 2; **after 4b9, before 4b10** (it moves the platoon edge, what a hanger costs and what adjusting is worth); measured (494, ruled in 494a): **partly**, 60 % of the gap closes, only together with 4b9b |
| 4b13 | **Where balls land** | Do choppers, grounders, liners, flies and pop-ups fall for hits as often as MLB's, with BABIP and doubles right? (R2.5a moved up, the owner's yes: 495l) | measure (report 498), then one joint point with the swing and the ball | 495l, 496a; `04b13-landing.md` | **done:** `p2c` frozen (498, 498a); flies .241, a named gap |
| 4b14 | **The uppercut's cost** | Does a steeper swing miss more, by as much and in the same places as MLB's (+0.7 points a degree), and is it still worth what MLB's is? (the owner, 496c) | ship, with 4b13's point | 496b, 496c; `04b14-uppercut.md` | **done:** `u1` frozen (500, 500a) |
| 4b17 | **High-ball and low-ball hitters** | Does one hidden number a hitter give MLB's gap between misses up and down (9 to 10 points a SD), with the league's numbers held? | ship, on the joint point | 499, 499a | **done** with 4b14 (500) |
| rule | **The big test's rule, rewritten** | What rule would a real MLB season pass, and an engine with a real fault fail? | measure; plays nothing | 496v; `rule2.md` (report 501) | **done:** `rule2-1.json` (501 to 501d) |
| 4b19 | **A hitter's own slow swings** | Do hitters take slow, off-balance swings as often as MLB's (1 in 100 is 16 mph under the usual; ours 9), on the same pitches and counts, with the same soft contact? | measure first, then ship on the joint point | 496f, 496g, 496r | **done as a starting point:** `v2` (502, 502a); doubles 1.621 against 1.618, an open miss for 4b15 |
| 4b22 | **What a steep swing does to the ball** | Does a steep swing tilt well-met balls by MLB's 3.5 degrees and mishits hardly at all, with harder contact in the air, and is Lift slightly better again? (ours 4 degrees, no harder, and too many pop-ups) | ship, on the joint point | 500 part 5, 500a | **done as a starting point:** `w2` (504, 504a); pitch lines 10 of 490 against 8, an open miss for 4b21 |
| 4b21 | **Each pitch type at the bat** | Is each type hit as hard and as high, missed and fouled where MLB's is, all from causes? (exit speed: four-seamers +1.2 over the average, MLB +2.3; changeups -0.4, MLB -2.7) | measure first (one step or two?), then ship on the joint point | 501, 501a | **done as a starting point:** `n11` (505, 505a); pitch lines 3, doubles in; open miss: four-seamers missed at the bottom 12.27 % (12.0), 4b20's |
| 4b23 | **Out in front** | Does a hitter who is early on a slow pitch hit it as softly as MLB's (farthest tenth 77 to 82 mph, ours 92 to 93), with each type's average held? | measured on the copy with contact's refit, shipped in the second port | 513a, 515a; `r24arch/laevdepth.py` | **measured** (`a3`, 516a); ships with 517 |
| 4b20 | **Velocity's two parts** | Does a faster pitcher get MLB's extra strikeouts (+0.95 points a mph, ours +1.29) and give up fewer homers (-.056 a game, ours -.008)? | reach check, then ship on the joint point; two numbers fitted to both parts | 496 part 3, 496v; `plan-review.md` 1.3 | 0 of 2; **after 10c** (the owner's yes, 510c); **also owns the strikeout level** (floor 21.90) with the umpire's two-strike calls just inside the edge (68 of 100, MLB 73 to 77), and what is left of misses by height (1.15) and four-seamers at the bottom (11.04): 504e |
| 4b15 | **Which way the ball goes: pulled grounders, and hard flies pulled more than soft ones** (at 105+ mph 59 % pulled in MLB, ours 40; pop-ups' sides read beside it) | Are grounders pulled as often as MLB's (past 20 degrees 51 %, ours 31), more so when hit hard, and do pop-ups land to the sides as MLB's do, with fouls and hits still right? The last gates for hits on grounders (496i) and flies are here. **Trap: MLB's directions add .16 doubles a team-game (496o)**; pop-ups' went back to 4b13 (496k) (goal B, reopened by the owner: 496f) | measure first, then ship | 409, 496e, 496f | 0 of 2; **first half done** (506, 506a): the rule stands, `r11`; the build comes with 4b18's; before 4b20; **4b18 joined to it** (496v), with the outfielders' sideways spots. **Its bill (502a): doubles (1.621, ceiling 1.618; MLB's directions add .16 more), BABIP +.004 (503a), hits on grounders, flies .241, soft grounders, side fouled, double plays, 95+ mph in the air for steep swings (+1.9 to +3.5 points an SD, 502b), their exit speed at 20 to 40 degrees (+.95) and the launch of their worst-met balls, with the foul line (502c). Split it before briefing** |
| 4b18 | **The slice** | Do balls hit to the opposite field lose as much carry as MLB's, high flies and liners both, with homers held? (the owner asked: 496q) | measure and fit on MLB's own balls, then ship on the joint point | 496q; `r24arch/airtest.js`, `slicetest.js` | **first half done** (507, 507a); **now 4b18b, the fielders** (`04b18b-fielders.md`, report 508); joined to 4b15 (496v); **sideways curve and the real fair and foul rules join it (the owner, 496w)**, with their test: does curve give the missing doubles down the lines? |
| 4b16 | **Holes of one's own** | How much of a hitter's weakness, and a pitcher's strength, belongs to a place or a pitch in MLB? | measured | 499, 499a | **done:** 5.0 points of misses in MLB, ours 1.8; most of it is high against low |
| 4b10 | Inside pitches: side and height together (**4b10a, the slant, is measured: 523, 523a; and against catchers' targets 523c; 4b10b built it: 524, arm A accepted in 524a; 4b10c, how high a pitch looks and the umpire's edges: 526, accepted in 526a; 4b10d, waiting with two strikes (the count's part of 10b, taken forward): 527, accepted in 527a; 4b10f, what a mistimed swing costs each hitter: 528, H2 accepted in 528a; 4b10g, fastballs: how timing and a swing's own speed decide a miss: 529, P2 accepted in 529a; 4b10h, what a mph of bat speed pays in exit speed and squared-up balls: 530, S2 accepted in 530a; now **4b10e** runs: 531; 4b10e, pitchers' own aim and scatter sized as MLB's at each level of use, then looser ties between counts (the walk spread, 526e; survivors, 527b); then the port of all**) | Do pitches far inside go high to the same side as MLB's, and does the right batter get hit? (MLB hits the same side 1.4 times as often, ours the other side 1.75 times) **Also: do slow pitches go low enough? (sliders under 1 ft 9 %, MLB 15; 510c)** **And the slant (520j): MLB's misses fall on a diagonal, high toward the arm side and low toward the glove side (r .27 four-seamers, .46 to .54 slow types; ours 0); aim lower already at 1-1; two-strike misses go down, not wide.** **And walks with the bases full** (10.4 %, MLB 7.2; 518a) | ship; mended in the aim, never in the hit chance | 482b | 0 of 2; after 4b9, before 4c (it hides part of the platoon edge) |
| 4b11 | The umpire and the side of the plate | Does the umpire call a pitch off the outside edge, the inside edge and up high as MLB's do? (with two strikes, just off the edge: outside 21 a 100, MLB 2025 33; high 21, MLB 11) | ship; by place, not by how many: against 2025 it is worth about 0 of strikeouts (491) | 481a, 484b | **measured inside 4c** (496v); built only if 4c says so |
| 4c | The platoon edge | Is facing the opposite hand worth to a hitter what it is in MLB? (**the gap is left-handed hitters': 27 wOBA points in MLB, ours 12; right-handed ones are right, 501b**) | measure first, then ship | new, 460 | 0 of 2 |
| 4d | **The home edge** | Do home hitters strike out a point less, walk .4 more and miss .7 less than visitors, as MLB's do, with nothing in how hard they hit it? (ours: no edge, 50.4 % won) **And its shape: strikeouts -3.4 in the 1st inning, -.4 from the 4th (525); the cause is two halves, visitors' misses and a visiting starter not sharp yet (525a, with sizes)** | ship | 501d; `r24arch/home.py` | 0 of 2 |
| 4e | **Two manager faults** | Can a club always finish a game without a pitcher left in to walk 20, and does the best spare bat get the DH spot? | ship; `04e-managers.md` | 518, 518a | **done and merged on try 1** (519, 519a) |
| 4b24 | **Contact's leftovers** | Do the swings a better contact hitter saves go where MLB's go, and is swinging harder worth what MLB's is? | measure on a copy, then the port; `04b24-leftovers.md` | 516a, 517d to 517f | **done on a copy** (`m1`, 520, 520a); **in the game** (520b) |
| 4b25 | **Hard flies that stay in** | Why do flies hit 95 mph and up that stay in the park fall for hits half as often as MLB's (.060, MLB .112): the wall's height, catches at the wall that are too sure, or carry that varies too little? **And why do low liners become doubles too often (+.088), which hides it in the total?** | port 4b24, then measure; `04b25-deep-flies.md`; the parks' own part to 12c | 518a, 520a | **done and in the game: arm E2 (521a, 522a)** |
| | **C. How a pitch plays** | | | | |
| 5 | Hanging pitches, measured | How much of "flat means over the middle" is only the ball dropping less? What does each type's row read once pitches are chosen right? **And sliders and sweepers thrown low too seldom (under 1.5 ft 25 and 18 %, MLB 32 and 26): half of why they're missed at the wrong height (520e)** | measure | R2.4h, 3.10 | to write |
| 6 | Hanging pitches | Does a flat pitch end up where MLB's does, and cost what MLB's does, for all eight types? | ship | R2.4h | 0 of 2 |
| 7 | Movement, the last try | Which lands on MLB's movement, the saved build or spin first with seams on top (457a)? The better one is built | reach, then ship | R2.4a, 3.9 | 2 of 3 used |
| 7b | Spin efficiency, a shown rating | Is each pitch's efficiency saved, shown (with the spin split bar) and worth what MLB's is? | ship | roadmap row R2.4a | 0 of 2 |
| 7b2 | **The bend in direction** | Does the ball stop following the bat past 25 to 30 degrees pulled, as MLB's does, and do left-handed batters pull grounders 3 to 4 degrees more? (grounders' direction is the widest curve left: 9.8 % in the wrong place, MLB .9; one bend tried on MLB's swings: 11.1 to 8.5) All launches; then hits on grounders and double plays (.61, MLB .74) again **And which mishits stay fair** (chops below -60 degrees: MLB up to .60 fair, ours .05; 520k; a cut for each side, undercut balls later than 1.43 in; a wider miss on slow types and early swings, 520l; exit speed peaks too low: the collision mended in the order of 521c), in two builds if the first is full | ship | 520e, 520h, 520k, 520l | 0 of 2 |
| 7c | Whole-league check | After A to C, does the league still read like MLB's on fresh seeds? Nothing is built (grounders' direction moved to 7b2, 520h) **Also low balls: at 0 to 8 degrees ours fall .409, MLB .436 on like balls (520m), located in 530a (88 to 95 mph, first and third base; half solved in 530b: topspin missing below 0 degrees and contact height, both to the port; the rest starts at the first bounce, outside question `gemini/low-liners.md`); grounders 30 to 35 degrees to right go to the first baseman 82 %, MLB 46 (520i); outfielders 6 to 10 ft farther from balls to center and the gaps (521a)** | measure | new | |
| | *The gap scan (`gap-scan.md`, the owner's rule) runs in full on 4b13's point, here at 7c and in R's final review, and short in every shipping step* | | | | |
| | **D. Adjusting** (🚩 **a talk with the owner comes first, before step 8 is sent**) | | | | |
| 8 | Saved adjustments | Can a player carry a change that is saved, and nothing moves when there is none? (Also: new leagues get their own hidden draws) | ship | R2.4e | 0 of 2 |
| 9 | Pitch adjustments | Does a changed spin, axis, grip or pitch mix do what MLB's does, at a cost? | ship | R2.4e | 0 of 2 |
| 10 | Swing adjustments | The same for stance, swing path and aggressiveness, as far as MLB has data | ship | R2.4e | 0 of 2 |
| 10b | **What hitters expect** | *(the count's part, a fastball early and waiting with two, is 4b10d: 526a)* Do hitters guess from the pitcher's mix, the count and what they've just seen, by MLB's small sizes, and catch on once one pitch is called more than any MLB club would? (the owner, Dec 25) **Also (518a): the third time through (strikeouts 20.9 %, MLB 19.6), 3-0, 2-0 and 3-1 swings, and pitchers throwing more strikes to hitters who take (.73 points for 10)** **And past MLB's range (the owner, 518b): one pitch or one spot all day, down the middle (costs nothing now), never swinging early** **And two-strike swings: MLB's hitters who miss least swing at 62.6 %, ours 59.5 (520)** | measure first (sizes; where MLB's range ends), then ship | 503b; `r24arch/expect.py` | 0 of 2 |
| 10c | **Pitchers throw to a hitter's weak spot** | Do computer pitchers find a hitter's hole as much as MLB's do (one SD more hole brings 3.0 % more pitches there, error .3; ours +0.2)? (the owner, Dec 25: "Ok, I like it") | measure first (do they know it from day one or learn it?), then ship. *Computer clubs won't read true ratings (owner's choice, Dec 26; 517c): the hole they throw to is the one the hitter's results have shown* | 499; `state.md` 503c | 0 of 2; after 10b, before 11, since it moves strikeouts and what holes cost |
| 10d | **Runners who always go** | How does success fall as a club runs more, and what do MLB's pitchers do about it (made-up runners are safe 99 % now)? Past MLB's range the other side reacts (owner's choice, 518b) | measure first, then ship | 518, 518b | 0 of 2; after 10c |
| | **E. The players** | | | | |
| 11 | Hitters' ties | Are Contact, power, Vision and Discipline tied as weakly as MLB's? **MLB's slow bats pull their hard flies (37 %, fast bats 29), ours don't (530a)** **(527e: MLB's tie of power with misses is as strong in Triple-A and Single-A, so it belongs in creation; is `speedCost` on top of the link the same price twice? growth pays for a steeper swing, not for strength: the owner's call)** | ship | R2.4c | 0 of 2 |
| 12 | Stars and clubs | Are there enough stars, hitters and pitchers, and are clubs as far apart as MLB's? **Also (518a): 30-steal and .300 hitters, 200-strikeout hitters, extra innings and blowouts, and how much hits on balls in play repeat** **And the hitters who miss least still miss too much: they strike out 16.2 %, MLB 14.0; 1.2 points of it are their own misses (4b24)** **And hitters hardly differ in fouls, two-strike swings and called third strikes (528a)** | ship | R2.4c | 0 of 2 |
| 12b | The aging table | How does each rating change with age in MLB? (a table for M6; nothing in the game changes) | measure | roadmap row R2.4 | |
| 12c | The parks' shapes | Are the 30 parks as uneven as MLB's, with park effects like MLB's? (targets by direction: 511c; the average gap moves earlier, in the joint build) (the shapes drawn beforehand, with the owner; **Montreal's giant wall stays out of the engine's tests, the owner, Dec 25**: they play it with today's plain fence, and the wall's own effect is measured apart) **Hits on hard flies differ by park with a true spread of .047 in MLB, ours .005 (518a)** **Odd and tall walls should bring about .04 doubles a team-game that 4b25 leaves out (520d)** | ship | the owner, Dec 23 | 0 of 2 |
| 13 | **The R2.4 review** | Independent, high effort | review | | |

**Why this order:** what is thrown changes how pitches are read (B before C); every hanger is right before movement is judged on them (6 before 7); the ball's physics is settled before anyone adjusts it (7 before D); players are generated last, on a finished engine (E). A measure step may run beside a ship step **only while it reads MLB alone** or an engine that won't change under it; one such step at a time, so each gets a full check; two ship steps never run at once.

## 2. How big a step may be
1. **One question, one mechanism.** At most about eight gates of its own; everything else is a guard ("not worse than before").
2. **Measured and shipped apart** when the numbers or the noise aren't known yet.
3. **Its brief is one file here,** `docs/overhaul/r24/NN-name.md`, about a page: the question, what comes in, what is built, levers (one per moved number), gates, guards, what is handed on.
4. **A brief that is out isn't added to.** Anything new goes to section 3 and gets a step there.
5. **A step's tries aren't reset by splitting it.** B's and C's splits were made before any try was used; movement keeps its count.
6. **Before any "no lever" claim:** the engine's per-type tables are searched and listed (446).
7. **Which seasons** (the owner leaves it to Claude, Dec 23, by how much a number moves over the years). Test each number: 2021-23 against 2024-26, and the trend by season. **Steady** (the two halves agree within 2 standard errors, or differ by too little to matter in play): all six seasons. **Moving:** 2024-26. **Changed by a rule** (2023's bigger bases, pitch clock and shift limits: steals, grounders, positioning): only seasons under today's rules. Never one season alone (447). The brief says which and why.

7b. **When a question comes up, the answer is to match MLB** (owner's rule, Dec 23: "my response for most of these questions will just be to match mlb"). Claude decides it so and reports it. 🚩 **Big decisions MLB's data can't answer go to the owner, to be discussed together** (owner's rule, Dec 23): how something should look, feel or play, or which of two good things to give up. Claude brings the options and a pick, and doesn't build on it until they've talked. Small ones stay Claude's (labelled). **Also still asked:** merging to `main`; a try beyond the rules; dropping or changing an owner's choice.
8. **Step numbers never change.** A new step takes a letter (7b), so older notes stay right.
9. **Every ship step also guards** the season's time (90 s), the save's size (3.96 MB with the sweeper) and old saves. It matters most in 1, 3, 7b and 8, which add saved data.
9b. **The by-pitch card** (the owner's question, Dec 23: "why are we using whiffs as our only realism measure"): every ship step prints, for all eight types beside MLB's seasons: whiffs, chase, ground balls / liners / fly balls / popups, exit speed, hard-hit %, batting average against, wOBA against and run value. Read and reported; what a step gates is its own business. 7c and R2.5m judge the whole card.
10. **After 7, steps 4's and 6's rows are read again** (movement changes both); after 12, 3's and 4's. **After 4b8, 4b9 and 6, 4b5's gates are read again** (the first two turn `reach` too; 6 moves where hung pitches land). A pitch's landing spot is drawn from its target and Command, not from its break (`pitch.js`, `throwPitch`), so 7 leaves the aim alone.

## 2b. Ready to send? (every ship step, from step 3 on; the owner's worry, Dec 23: "needlessly wasting packets because of bad planning")
A step isn't sent until each line has a yes with its evidence in the brief. **One no: it isn't sent.**
1. **A trial was played:** a scratch build on six old seasons, with every gate and guard read. All of them pass together at one point.
2. **The rule was tested both ways** on those seasons: a good build passes at least 85 % of the time, and today's engine fails it (or the gap it is meant to close is shown to be caught). A rule that fails good builds or passes bad ones is rewritten first.
3. **Every gated number has a lever,** or a measured reason why it stays put. The per-type tables searched are listed.
4. **Every guard names its script,** and the script has been run on today's engine. **Every file, stored season, patch and data set the brief names is checked to exist on the branch it starts from** (added Dec 23: 1b's brief named three that didn't).
5. **Targets come from all the seasons that hold still,** with their intervals.
6. **A second reader has replayed 1 and 2,** not only read the text.

6b. **Accuracy over speed** (owner's, Dec 24: "accuracy over speed here, so routine reviews by independent reviewers an making sure we model mlb would be fine. Ofc the workflow is yours"). Claude's defaults on it: every trial gets a second reader in **its own session**, small steps too (the architect doesn't stand in), and the reader also **re-derives the step's main MLB targets from the raw data** without the step's own scripts. A measure step whose answer opens or closes a build gets one as well. The architect still replays each ship's seasons before a merge.

7. **If the step redraws players or the league,** head and build of one seed are two different leagues: guards are sized on unpaired noise (465; steps 11 and 12 too).

**When a run stops because of the plan** (not because of the engine): the whole plan is rehearsed to the end on old seasons, judge included, before it goes out again. Movement's stops were found one at a time, a run each. **A second such stop on the same step: the owner is told, with what it cost, before anything more is sent on it.**

**Against drift and cancelling faults** (Claude's defaults, Dec 24, on the owner's question what can be done ahead; 479h):
- **The drift list:** every merge adds a line to `docs/overhaul/r24/drift.md`: runs, walks, strikeouts, home runs, BABIP and starters' innings beside MLB, and the sum of the changes since R2.4 began. Two merges in a row the same way, away from MLB, are looked at before the next build.
- **The swap test:** before a brief that touches pitches, swings, calls or whiffs, the count chain (479f) puts MLB's version of each part into the game, alone and together, and reads walks, strikeouts and wOBA. Parts whose effects cancel are planned and judged together. It is arithmetic: seasons still decide (it was right in 480's first round and wrong for swings in 479b).

**Counted at every hand-off:** packets sent, and how many ended without shipping because of the plan (`outcomes.md`, "spec error").

**Checkpoints across the curve** (the owner, Dec 25; `gap-scan.md`, 496j): every brief from 4b14 on names the places it owns, fits to them, writes what it expects, and prints all 114 before and after. A new break stops the freeze until it is fixed or ruled.

**A step that adds or changes a player trait** (7b, 8 to 11) follows `docs/overhaul/player-model.md`, the page shared with the art.

**Step 7 and arsenals (469):** the arsenal draw reads four-seam speed and ride, so a lever on either redraws pitchers: size its guards on unpaired noise and read step 3's gates 1 to 5 again.

**Save size (corrected Dec 23):** step 3's guard of 5 MB took the browser's small store for the limit; saves go to IndexedDB (`js/ui/store.js`), which holds far more. Step 3 passes it anyway (3.1 MB) and its rule stays frozen; **later steps print the size and don't gate on 5 MB.**

## 3. Loose ends, each with a home (nothing is dropped by silence; the review checks this table)
| Loose end | From | Home |
|---|---|---|
| **Whiffs around the zone's edges:** off two edges MLB 56 % of swings, ours 40; just inside a corner 31 against 22 | 480b | **4b9** (481c) |
| League lines use different years for MLB (walks 2021-25, first-pitch strikes 2024-25, umpires 2025-26) | 480b | **ruled in 481c**; every line in 4b5's rule carries its years |
| Use by type fitted once by the sweeper, again after arsenals and after choice | 443 | 1, 3, 4 |
| Fastballs down 4.3 points with runners in scoring position (`spec.md` 52, signed off, never built) | X3 | 2, 4 |
| The sinker's platoon factor (X3's other pass) | 442 | 2, 4 |
| Changeup with splitter, slider with sweeper, cutter with slider: rarely owned together (454); arsenals drawn with these pairs | 454 | 3 |
| Fastballs fall 6 to 7 points the 2nd and 3rd time through the order; the same pitch again is a little likelier | 454 | 4 |
| MLB's 2026 zone is recorded lower at the top (3.21 ft against 3.43): every height or zone row fitted across it | 454 | 5, R2.5m |
| Arsenals still grow each year (starters 4.31 in 2021, 5.14 in 2026): the target is 2024-26's mean, 4.91 and 3.83 | 454 | 3; the trend itself is backlog 23 |
| **Movement from spin first, seams on top** (the owner's question, Dec 23): tried in a scratch copy beside the saved build before step 7 is sent; whichever lands on MLB's movement and leaves whiffs and runs in place is the one built. Same means and spreads by type, spin's inches from 412's per-type slopes, the seam draw, and the repeating leftover (0.95 to 1.84 in) kept | 457a | 7 |
| No lever aims a type to its own side: `manager.js` picks the side from the batter alone; four-seamers and sinkers are aimed 3.4 to 4.8 in low | 459 | 4b2 (reach first) |
| Choosing by side adds only .001 to .002 to the platoon edge; .019 in MLB against .010 | 459, 460 | 4c, not 4 |
| Fewer opposite-hand matchups (48.7 % of pitches; MLB 53 to 59 %, rising) | 459, 460 | 12 (who bats left, who switches, who sits) |
| Splitters 2.6 mph slow; four-seamers, sinkers, cutters and curves about 1 | 459 | 3 (watched), 7 |
| MLB's side x count table takes 0.09 off runs | 459 | 4 (its level guard), R2.5b |
| Curves' popups 17.6 % of balls in play against 6 to 7 (one season, seed 104) | 458 | 7c |
| Does owning more pitches make the others harder to hit? (the owner's idea, Dec 23) **Measured: no such effect seen in MLB** (461a), so none is built; the engine's having none is right | the owner | closed |
| A pitcher moved between the rotation and the bullpen keeps the same speed (relievers' extra is given at birth); MLB: +0.83 mph and +2.4 whiff points in relief for the same pitcher (468) | the owner, Dec 23 | measured; built with Player Development and the bullpen pass (effort buys speed, costs stamina and injury risk) |
| Batters' familiarity when pitchers own more pitches; Mastery over more pitches; the Arsenal number | 443 | 3 |
| The sweeper is about 1 mph slow (81.6 against 82.5) | 445 | 3 |
| Relievers' roles go by the Overall, which likes a sweeper (+1.8) | 445 | 3 (watched), R2.5c |
| The pitch ladder makes no sweeper, so its hanger can't be read | 445 | 5 |
| `e2e/save-check.js` expects save version 2 | 445 | done (458) |
| The base kit is pinned to the old engine | 445 | done (458: `base-r24b.json`; compare with `--skip-time`) |
| Mastery worth more on a sweeper than a slider | 441 | 6 |
| The sweeper's whiffs rise about 1 point once it goes mostly to same-side batters: refit `TYPE.ST.reach` | 444 | 4 |
| Pitchers given a sweeper gain Overall (relievers +1.8) | 444 | R2.5c |
| Weights of the hang: splitter, cutter, curve, changeup, sweeper | 446, 447 | 6 |
| Movement's gates: MLB's hanger numbers on six seasons, none made easier | 447 | 7 |
| Spin efficiency worth too much, ride worth too much | 434, 439 | 7; if it fails, named limits in R2.5m |
| Hidden draws repeat in every league (a saved salt) | 423 | 8 |
| Lift's ties to walks and strikeouts | 298 | 11 |
| The fast-swing contact slope | 407 | 11 (read), R2.5 |
| Outlier pitches (backlog 22) | the owner | 12 (read; built only if the owner asks) |
| The sweeper's exit speed (goal A's closed limit) | 441 | R2.5m, named |
| The morning trim may send down a day-to-day player | 440 | 12 (small fix beside it) |
| **Mixes that follow a pitcher's natural shape** (owner's choice, Dec 12; unbuilt: arsenals are drawn by role only; MLB shows it for owning sinkers, sliders, sweepers and splitters, not for the cutter: 454) | `phase1-plan.md` 71 | 2, 3 |
| **Spin efficiency as a shown rating, with the spin split** (owner's choice, Dec 12; unbuilt: today a hidden draw) | `phase1-plan.md` 71 | 7b |
| The Movement number on the player page ("waits for R2.4") | `ARCHITECTURE.md` | 7b |
| **The aging table for M6** (owner's OK, Dec 11) | state 635 | 12b |
| Ratings below 20 and the slots' ceilings | `phase1-plan.md` 71 | 12 |
| **The pitch-location pass** (never scheduled): where each type is aimed, the tunnel, and **Game Calling, which does nothing until then** (owner's choice, Dec 19) | 351, 361 | 4b2: the reach check first; one build if it passes (owner's OK, 475a). Game Calling waits for it. **Where pitches go is built (4b5). Setting pitches up, the tunnel and Game Calling: after R** (owner's choice, Dec 25, 503c) |
| Each pitch priced by its real shape in the Overall, efficiency included | `phase1-plan.md` 71 | R2.5c |
| Knuckle curve, slurve and forkball as variants; the two-seamer's name (owner's choices, Dec 12 and 13) | `phase1-plan.md` 71 | after R's merge |
| **A pitch adjusted into another type** (a slider turned into a sweeper): each type has its own hitter-response numbers in `TYPE`, so the result could jump when the label changes. Decide how the label is set from speed and movement, and that the response moves smoothly between types | 453 | 9 |
| **Contact by pitch type:** four-seamers leave the bat at 85.9 mph (MLB 90.1 to 91.2; hard-hit 29 % against 44 to 47), curves and changeups about 1 to 2 mph too fast; curves' ground balls 40 % (MLB 46 to 49) | 453, goal A's closed limit | **4b12** (the talk with the owner is done, Dec 25); curves' ground balls stay with 7c |
| **Strikes by count are counted twice since step 4:** `CPU.pitch.zone` was fitted with the old mix; 3-0 is 3.0 points over MLB's zone %, 0-2 and 1-2 are 2.1 and 2.9 under. Refit it with the new mix before the aim; walks probably go back to about 8.8, so walks and strikeouts are guarded against MLB (a start: `r24-04/reader/zone-levers.json`) | 473, 473a | done (477) |
| Starters, relievers and left-handers each sit 3.8 to 5.7 % off the pooled table (two seasons): do MLB's choose differently by role and hand? | 473 | 7c reads it |
| Curves' results are now under all of MLB's six seasons (wOBA .263; MLB's lowest .278) since step 4 | 474 | 7c reads it, after 6 and 7 |
| Four ladder checks go pass to miss with step 4 (popups on sinkers, spin efficiency on curves and splitters, changeups' hangers) and Vision's whiff gap leaves its band; one seed, causes not looked into | 474 | 6 and 7 (hangers, efficiency); 11 (Vision); 7c (popups) |
| Starters who gave up 5+ runs leave about 7 pitches sooner than those who gave up none; MLB's about 4 | 476a | the bullpen pass after R |
| The spread of walks between pitchers is 2.5 points; MLB's 1.9 to 2.2 | 476 | 12 (stars), R2.5b |
| Sliders' spin link reads 0.065 to 0.071 on three seeds after step 4b; MLB 0.051 | 476b | 7b |
| MLB's walk level and zone targets use different seasons (2026's called zone was smaller) | 476b | R2.5b: one set of seasons for both |
| **Sweepers' whiffs sit 0.05 points over their floor** (30.51; floor 30.46; MLB's lowest season 31.2); four-seamers' and sinkers' a little under MLB's lowest too | 477 | 4b2 (`reach` may move), 7c |
| 🚩 **The talk on adjusting, before step 8** (rule 7b: MLB's data can't settle it): the risk when a change goes wrong, how much a player can change at once, whether a player may change how they move. Until the compact check of Dec 23 only `player-model.md`'s second open question named it, not this map | the owner, Dec 23; 419, `player-model.md` | 8 isn't sent before it |
| The Overall, `PIT.soft`, liners and doubles | 407, 409 | R2.5 |
| Rows fitted on 2025 alone | 447 | R2.5m |
| One shared judge script (T1) | routine | 1b |
| **28 of the 30 parks are the same on both sides within 6 ft** (measured, 457c); fences move home runs and doubles, so they are settled before R2.5b sets the levels | the owner, Dec 23 | 12c |
| **The 30 park shapes are drawn and approved by the owner** (Dec 23: "Yup, redraw those two and keep the rest", "Yup, yes to both"; "Run increase are fine, part of the game. Big walls too"): `docs/design/graphics/parks/shapes.json` on `claude/graphics-architect` (c3ffe4d0), by team id. To watch in 12c: a 45 ft wall in Montreal, Pennsylvania's center-field slope (drawn, not in the data), and rough first effects of one seed: New Mexico +14 to +18 % runs (the owner's earlier target +10), the LA4 park -24 % home runs, Toronto +22 % | the graphics architect, Dec 23; not re-run here | 12c |
| **Heavy reliever use must cost something** (owner's direction, Dec 19; not built) | `plan.md` backlog, 343 | after R, with the bullpen; R's hand-off names it |
| The judge's seasons are committed by every ship step (try 2 of movement's weren't) | 457b | every ship step from 3 |
| **Starters throw too long:** 5.34 innings against MLB's 5.1; 87 pitches a start against 85 and 83. It rose at every merge (`drift.md`). One number, `CPU.pull.hook.at` (1.0 for 1.04 gives 5.20) | 481, 481b | R2.5, beside the bullpen's lines; 4b5 only guards it, against MLB |
| **Approach angles:** pitches now land at MLB's height, and four-seamers read 0.4 degrees too flat (-4.28, MLB -4.72), sliders 0.5 and curves 1.0 too steep, cutters 0.5 too far across. The old aim hid part of it | 482c | 7, movement: read these first |
| Command's worth up (7.5 to 9.3), Discipline's down (7.9 to 6.2), Mastery's x 1.15, Velocity's x 0.89 with 4b5 | 482b, 482c | R2.5c (the Overall's prices) |
| 🚩 **Ratings made fairer by moving jobs between them, MLB's worth of each skill kept** (the owner, Dec 25; each move goes to the owner first) | 495h | R2.5c's influence map, before R2.5b's final levels |
| **Contact's worth and the uppercut's cost:** ten points of Contact are +0.26 to +0.29 runs, MLB about +0.19 to +0.28 (corrected in 496b); Barrel +0.13, MLB +0.17 to +0.25. A steeper swing costs MLB's hitters 2.5 points of misses an SD, ours almost none. 🚩 **Never by tying Contact harder against power** (the owner's warning, 495j); links loosened first, worth second, Contact against wOBA guarded in both | 495i, 495j, 496b | 4b14 (the uppercut), 11 (the links; MLB's table is 495k, its floor at 35 % misses 495n), then R2.5c (the worth) |
| **A hitter's own swings are too alike** (spread 3.8 mph, MLB 4.9; no slow hacks); explains 27 % of the missing soft flies; **the place farthest from MLB of all 114** | 496f, 496g, 496j | **4b19** (496r) |
| **Misses by place, on `k4`'s swing:** offspeed left high 36 % (MLB 19), breaking balls in the middle 22 (16), fastballs low 25 (20) | 496j | 4b16's report first; high offspeed with 5 and 6 (hanging), the rest 7c |
| **Chases** a little low when the pitcher is even or behind (23 and 22 %, MLB 26 and 24; by a fixed zone, so check with the rules' own) | 496j | 7c |
| **`k4`'s hitters too far apart in general misses** (6.63 points, MLB 5.38, today 5.86) | 499 | 11, with Contact's links |
| Chases up or down go with a hitter's hole (r -0.68), and pitchers throw 3 % more there | 499 | after 4b17: 12, or left with a reason |
| **Balls at 35 to 50 degrees** 12.2 % (MLB 11.2) on 4b13's trimmed point | 496n | 4b14 and 4b15 (they move launch and direction) |
| 🚩 **Contact's worth may climb with 4b13's point** (+.40 at `p2`, error .05; MLB +.19 to +.28) | 496n | 4b13 measures it bigger before the point is final |
| 🚩 **Fly balls fall too seldom** (.241, MLB .254 to .261): too few soft flies, hard high flies leave too seldom; a gate loosened in 4b13, not met. By 496p the balls hit are the cause (-19 in 1,000), not the field or the flight (+3.5) | 496o, 496p | sized in 498; 4b14 and 4b15 read it, R2.5b closes it or names it |
| A game takes 15 to 25 % longer on `p2c` (at most 10 % when built) | 498, 498a | the build after packet 3 |
| Liners at 90-100 mph too many (8.1 %, MLB 6.8), flies at 100-105 mph and 25-35 degrees too few | 498a | 4b19 |
| The bounce (.33) is under published figures (.38 to .48 on grass); it may stand in for infielders charging | 498, 498a | R2.5 |
| **Corner outfielders stand too near the lines** (31 degrees plus 2 of shade): grounders into the gaps are doubles 44 % of the time (MLB 3), doubles down the lines 28 % of all (MLB 55). At 27.5 degrees: 26 % and 50 %; doubles +.06, triples -.02, BABIP -.004 | 505d, 506b | 4b15 with 4b18: all seven fielders take MLB's own spots by batter's side (`r24arch/data/mlb-spots.csv`); nothing to fit |
| Grounders through the middle are picked up 35 ft deeper than MLB's; no grass, dirt or turf difference, no bad hops | 505d | 4b18 reads the first; the rest is backlog, after R |
| **BABIP: "go easy on babip for now"** (owner's choice, Dec 25): a low BABIP doesn't stop a step while its known causes wait their turn; the joint build still shows it by kind, the big test keeps its gate | 505d | 4b15 on |
| **Weak contact:** fair balls under 60 mph 7.1 % on `r11` (MLB 4.3), curves' and changeups' above 10; fouls by under or over the ball 8.0 off (1.55), mostly low pitches (25 to 30 % of them under the ball, MLB 17 to 19); too many pop-ups, 10.7 % of balls (9.1), most of BABIP's gap | 506, 506d | **4b15c**, its own step, after 507 |
| Hitters pull too much alike: 2.8 degrees apart, MLB 4.7 | 506 | 11, 12 |
| **Like balls land too alike:** a liner's own carry varies 17 to 27 ft in MLB, 7 to 14 in ours; no batted ball ever gets topspin from its draw; pulled high liners 18 ft too far | 506c | 4b18 (the spin's cause: how far under or over the ball) |
| **Fielders shade by the hitter:** 1 to 2 degrees, about .2 a degree of how much the hitter pulls; ours only by side | 506c | 4b18's build, one number; by pitcher unread |
| **Hitters take every unread pitch for a fastball:** first-pitch curves hit for .362 on contact (MLB .415), missed 29.8 % (34.1) | 506c, the owner | 10b, as a target |
| Rare curves are too good (.271, MLB .324): in MLB a poor pitch is thrown rarely | 506c | 6 |
| Wind | 506c, the owner | after R; the day's air density is in |
| **Soft topped balls scatter widely and go foul more than half the time** in MLB (table by depth and speed; not a drift to the middle); fit fouls and spread together. Grounders 9 to 15 degrees off the middle fall .11 to .13 (MLB .21 to .31) | 506k (506i corrected) | 4b15c; the joint build (infield) |
| **The pitcher never covers first** unless two others are busy; the second baseman gets there late 89 % of the time: whoever arrives first should cover | 506g | the joint build |
| **Exit speed, launch and spin from one collision** in place of a percentage; curves' patch hides offsets that are too wide | 506g | 4b15c opens with it |
| **Outfielders pick grounders up 20 to 75 ft too deep** (doubles 1.78, triples .101 on `f3`); infielders too sure on hard grounders, and pay too much for throwing on the run on slow ones | 507, 507a, 508 | mended on `g7` (doubles 1.61, triples .142); pick-ups still 0 to 24 ft deep; 17 ft spots and `dareBat3` part patches: **the joint build** |
| **How far balls carry:** ours too much alike (9 to 13 ft apart, MLB 12 to 17), 5.2 to 5.5 ft a mph (4.7), 8 ft too far down the other line; `g7`'s homers right in number, wrong in side | 510a, 510b | the joint build, before drag: drag power .3 to .4 with lift power .5, part of the spread from the ball's own drag, carry by five sides (corrected, 510b); gate: homers at 20 to 35 degrees by side within 15 % |
| **Bounce and roll by surface,** air drag on a rolling ball | 510a point 8 | after R, with dirt, grass and turf |
| **Balls met out front are topped more:** one arc for all eight types, .026 degrees x (inches past 13) squared; ours is flat to 34 in, then too steep | 509e; tried in 510 the wrong way first, out | 4b15e if depth needs it |
| **Cutters weaker, curves harder than their place tells** (-1.2 and +1.3 to +1.6 mph); break toward the hands explains sinkers and four-seamers only | 509e | 4b20 |
| **Swings by height:** slow pitches swung at too often up, too rarely down (6.4 points off; high curves 46 %, MLB 20) | 509 part 6, 509a, 509b, **509e** | **4b20b**, a step of its own beside 4b20: one curve of the pitch's own late drop (two numbers, no type names: 1.06 x (1 - exp(-f / .60)) ft), curves let go early, **and first `lookCloser`, which never lets a high slow pitch look too high (520g)**; the misread up as well as down, by the drop itself (at one height, flat to steep: 42 to 25 % of sliders swung at); a lean to fastballs when ahead that lifts swings at fastballs only (3-1, high curves: MLB 8 %, ours 69; 520j) |
| **High fastballs don't tell hitters apart:** misses more than 4 in above the zone go from 37 to 61 % from MLB's slowest bats to its fastest, ours 47 to 52; low in the zone ours are too far apart (8 to 20, MLB 11 to 16). The averages match at every height | 517e, 517f | 4b20b |
| **The bat's tilt** decides how far a ball turns off it (1.15 x tan(tilt)); it falls 7 degrees a foot of height. Ours has no tilt; hitters' own differ | 509c | 4b15d or the joint build; hitters' own tilt with Swing Path, steps 10 to 12 |
| **Exit speed by type** needs eight patches (`near.loss`). MLB's loss comes at the edge a pitch breaks *toward* (same side's sinkers in -8.0 mph); ours goes by place only | 509a, 509b | **4b20:** the miss along the bat drawn from place and break; then read the platoon edge again |
| **Launch by height,** cutters 15.9 a foot (MLB 10.4), four-seamers 13.7 (9.8) | 509 | read again at the big test |
| **Hits on flies** .238 (floor .2483), in no step | 508, 508a | the joint build, read after 4b15c |
| **Game time** +51 % on `g7`, most of it the ball's flight; the build aims at 25 %, never over 50 | 508a | the build's speed task |
| **Hands should move how often a hard grounder is held** (`BALL.hot`) | 508 | step 11 |
| **MLB's directions were read from the wrong home plate** (grounders 23 degrees of spread, not 29); every MLB number by direction in 497 to 507 needs rereading, `checkpoints.py` too | 507b, 507c | **the joint build, before it sets a target; again at the big test** |
| **Hard flies too alike in carry:** at 95 to 98 mph 5 % leave the park (MLB 8.7), at 107+ 91 (81.6) | 507 | the joint build's random carry; wind after R |
| **Raw Power's three hidden parts** (owner's choice A): strength, snap, mechanics decide how it grows and fades, never a game's result | 506j, `adjusting.md` | 10 (swing length), 11 and 12 (who starts with what, aging) |
| **Rundowns, backing up throws** | 506g | after R |
| **Launch angle follows the ball's height 1.5 to 5 times too steeply** (curves 33 degrees a foot, MLB 7): cause that fits: balls met far off the centre must go foul, and ours stay fair; curves' own drift is also .7 in a foot too steep. MLB's drift by type is in `r24arch/data/timing` | 507e, 507f | **4b15c opens here** |
| **No cause yet:** slow pitches hit at 85 to 95 mph do too much damage (changeups .300, MLB .236); weak grounders pulled too much | 506e | 4b15c opens with them, as one question: how are slow pitches mishit? |
| **Sinkers' homers** 2.68 (gate 2.74, MLB 3.06): too few hard ones in the air, 7.4 of 100 balls at 95+ mph and 20 to 40 degrees (8.9); not direction | 506d | 4b20 |
| **Slow pitches in the dirt are missing:** the lowest twentieth of sliders, sweepers, curves, changeups and splitters sits .24 to .32 ft too high; the wildest twentieth of changeup pitchers throws 35 % in the zone (MLB 26) | 505b | 5 (measured with where flat pitches land), 6 |
| **Hitters chase sinkers, changeups and splitters 2 to 3 points too little,** 4 on the pitchers who get the most chases. *Changeups: not their places* (at MLB's places the gap grows, 30.1 against 33.7), so it is the hitter's swing choice | 505b, 505c | 4b20 (read with the strikeout level; mended there only if it can hold it) |
| Curves drop 1.3 in too little and move 1.4 in too much to the side; every type's speed 0.3 to 2.3 mph slow, the fast ends most (splitters' fastest twentieth 87.6, MLB 92.7). **Curves already give up too little** (wOBA .269, MLB .289), so more drop needs its price: read curves' wOBA as a guard: not lower than before; the rest is 10b's (506c) | 505b, 505c, 506c | 7 |
| The softest twentieth off sweepers, curves, changeups and splitters is 5 to 7 mph too soft; under 60 mph off changeups 8.3 % (MLB 5.4), curves 6.8 (4.8). *Not their places either.* One mend for all four types, never one each | 505b, 505c | read again after 4b15, with the next line |
| Off-speed missed low off the plate 45.8 % (MLB 42.8); changeups' softest tenth 62.3 mph (66.4); launch spread within a type 1.5 to 2.5 degrees too wide; four-seamers' and sinkers' pop-ups | 505 | read again after 4b15 |
| Contact and a pitch's grade move misses 15 to 20 % less than in `w2` | 505 | recorded against MLB at 4b20's end; a step of its own if outside |
| Double plays 14 % short (.626 a team-game, MLB .725) | 501d | read after 4b15 |
| Hitters who foul more have a wider launch in ours (+0.25, MLB -0.15); hard throwers' grounders are hit softer (-0.21, MLB +0.18) | 496r | 11; 7c |
| **Four-seamers a mph too slow** (93.4, MLB 94.3 to 94.8) | 496f | 7 (movement), with the speeds of every type |
| **Pitchers' walks too far apart** (2.60 points, MLB 1.89), **homer hitters too alike** (1.13, 1.40) | 496f | 12 |
| 🚩 **Players' weaknesses are too general:** misses down the middle go with misses on low slow pitches at +0.74, MLB +0.43 (pitchers +0.59, +0.24). Holes of one's own by pitch and place are what make fits | 496d | 4b17 builds hitters' (499a); pitchers' are read again after 7 |
| **Contact's worth with a runner on third and under two outs** (MLB: a run scores 3.2 points more often an SD, power 1.8), read on ours, never added as a bonus | 495m | 11 |
| **A faster pitcher gives up fewer homers in MLB** (-0.056 a game for each mph); ours don't (about 0). `TIMING.latePerMph` 8 for 6 gives it, but strikeouts for ten points rise to +3.1 | 495d, 496 | R2.5b, or 7 with movement |
| **Misses climb too steeply with a pitcher's speed,** today too (98+ mph pitchers 34 to 35 %, MLB 30.4; under 90.5 mph 20, MLB 21.6) | 496 | R2.5b, with the row above |
| **Batters face their own side too often:** 50 % of the time, MLB 46 (42 in 2026). Too few left-handed and switch hitters, or managers who don't platoon? | 484b | 4c, measured first |
| **Swings by type are blind to speed inside a type:** MLB swings 15 points less at the slowest quarter of sliders down the middle than at the hardest | 484b | read again after 7 |
| **MLB's 2026 strike zone is another zone** (more strikes just inside every edge, fewer off the sides); our umpire is 2025's | 484b | umpires and challenges, after R |
| Bigger swings when ahead in the count (contact by count: about +0.15 runs) | 481, 481b | R2.5b, with its average held |
| **The umpire leans to one side** in MLB (just off the plate away from right-handers 42 % called, inside 25; ours about 29 everywhere) | 481b | 4c reads it first |
| **Plays the game doesn't have** (owner, Dec 24: "Dont add em now, but consider them when setting your parameters"): no intentional walks, bunts or pinch hitters. Every MLB target leaves out what the game lacks: walks without intentional ones; say so in the rule. When intentional walks come, total walks rise by MLB's share and no walk number is re-fitted for it | owner, 481a | every rule from 4b5 on; R2.5; the review |
| **Wild pitches, passed balls and balks are in the game (R2.3r3) but no R2.4 rule reads them.** Wild pitches hang on where pitches land, which the aim and corners move: a guard on wild pitches and passed balls a team-game (MLB 0.34), and on hit batters | owner's question, Dec 24 | 4b5's rule, and every step that moves places |

## 4. Done
The exporter fix (393) · the contact pass, goals A and B closed (407, 409) · the seam effect measured (412) · movement, two tries (428, 434) and its cause (436, 438, 446) · a season never stops for want of a hitter (440) · the sweeper measured (441)

## The debt list
*Levers set off MLB's or the physical number to save another one (report 501; read before each brief). Add a row when a step does it; take one out when it is paid.*

| Lever | MLB's or physical | Ours (`tune.js` / `p2c`) | What it saves | Who pays |
|---|---|---|---|---|
| `BALL.bounceUp` | .38 to .60 published (498, from search summaries) | .42 / **.33** | hits on choppers and grounders; may stand in for infielders who charge (*guess*) | 4b15 reads it again; else R2.5 (498a) |
| `SWING.pathPull` | 3.88 degrees a SD, the older fit to MLB's pull | **1.94**, halved (the owner's choice, 298) | the balls-in-play gate of 298; more pull had also cost Lift its worth | 4b15; **changing it needs the owner** |
| `PIT.soft` | 1 (no such league-wide effect; the spec removes it) | **.89** | runs | R2.5 |
| Curves' off-centre loss (`SWING.near`) | the same loss for every type | x .39, `r11` x .16 | curves' exit speed, no cause known (505) | 4b15c |
| `SWING.veloSd` | strikeouts +.95 a mph | 2.7 / **3.6**, gives +1.29 | Velocity's worth once the path was in | **4b20** |
| `SWING.speedCost` | strikeouts +1.12 a mph of bat speed | .035 / **.046**, gives +1.52 (`k4`) | Raw Power's worth, and the strikeout level | R2.5c |
| `SWING.contactAll` | not measured | 1 / **1.9** | how far apart hitters are in strikeouts; it ties a hitter's holes together | 4b17, then step 11 |
| `SWING.collision` | about .23 (Statcast's formula; from memory) | .2277 / **.2242** | runs; small | R2.5 |
| `BALL.air.k` | 1 (*arithmetic*, the air's own density) | **.08** | about +10 % runs in the thin-air park | 12c |
| The bat by pitch type (4b21's `v1`, about 64 numbers) | one cause for all types, not found (503) | a table by type | exit speed and misses by type | 9 (adjusted pitches lie between types); R2.5 |
| `TYPE.*.lift`, slow pitches (`v2`) | launch by type, as `u1` had it | +.5 to +1.5 degrees | homers off slow pitches (*guess:* they are pulled too seldom) | 4b21 refits it; 4b15 |
| `SWING.evSd` (`v2`) | not measured | .5 (was 2.5) | the top exit speeds | 4b21 |
| *Paid by `p2c`, still in today's game:* `grassOn`, `dareBat3`, `ofDeep` | | 1.0, -.395, 15 / .68, .18, 9 | doubles, triples, bloops | the build |
