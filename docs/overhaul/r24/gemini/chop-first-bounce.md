# Outside question 15: the first bounce of a steep, fast-spinning chop (Dec 28, 2026)

The facts are the ball session's sheet (`tools/lib/audit/r24-07b2h5a/q15-facts.md`), word for word; the architect's opening and asks add no number. Written Dec 28, 2026 (`state.md` 584, 584a, 590, 590a). Given to the owner Dec 28, 2026, after question 14's answer was in and its first test done (591a). The answer is tested before anything is built on it.

```
I'm building a baseball simulation whose ground-ball physics is checked against MLB's public Statcast data (Baseball Savant, 2024 to 2026). One thing in it has no size we can find: what the ground does to a ball that is chopped steeply down with heavy topspin, on its first bounce a few feet in front of home plate. Rigid-body physics says a gripping ball whose surface outruns it is pushed forward, and our model does that; but MLB's chops are fielded (by the pitcher and the catcher, and beaten out by batters) as if most of that push isn't there. We could not open the physics papers from where we work, so every published line in our sheet is second-hand: please read the sources themselves and correct us. Please use web search (Alan Nathan's site and papers, Rod Cross's papers, the American Journal of Physics, Sports Engineering, Penn State's sports-surface research center and its PENNBOUNCE work, ASTM tests for ball rebound on sports fields, sports-turf and groundskeeping research on infield skin and home-plate clay, Baseball Savant and MLB.com on how Statcast and Hawk-Eye track batted balls, FanGraphs, Baseball Prospectus, The Hardball Times), and keep three things apart in your answer: (a) what is published, with the source, what was measured, on what surface and ball, and at what speed and angle; (b) your own reasoning; (c) guesses. Push back wherever our own tables contradict our framing, and say so if a number looks wrong or mislabelled.

Everything between the two lines is our fact sheet, word for word from the session that ran the numbers. Every number in it was taken from a run or is marked reckoned or second-hand. Words: "the push" is the forward speed the ground gives a topspinning ball when it grips; "the bench" is MLB's own batted balls thrown through our field and fielders; "who has it" is the fielder who first fields the ball.

----------------------------------------------------------------------
# Question 15's fact sheet: the first bounce of a steep, fast-spinning ball (step 7b2h5a; `state.md` 584, 584a, 590)
From this session's own runs. **Measured** = counted in MLB's files or in our tosses; **reckoned** = worked out by physics from measured balls; **second-hand** = seen in a search summary, not read. A "chop" is a ball launched more than 30 degrees downward.

## 1. How our ground bounces a ball (`hop()` in `js/core/ball.js`)
In plain words, at each bounce:
1. **Up:** the ball keeps .33 of its downward speed, whatever the speed or angle (`bounceUp`).
2. **Grip:** the ball's skin at the ground may move faster than the ball travels (topspin) or slower. The gap is the slip. A solid ball that ends up rolling closes 2/7 of the gap as travel speed. **With topspin, that pushes it forward.** Friction can cap it: at most 1.07 x 1.33 x the downward speed (`bounceFric`), a cap these balls don't reach.
3. **Loss:** forward speed also drops by (.1125 x (forward speed / 95 ft/s) squared, `loss` and `by`; plus .1 within 13 ft of home, `circle`) x 1.33 x the downward speed, at most half of it.
4. **Skin:** afterwards it never turns faster than the ball goes (`rim`).

`loss`, `by` and `circle` were fitted on ordinary grounders (563), not on chops. `bounceUp` and `bounceFric` are older fits. All of this is off in the game today; it is the trial setting.

**One ball by hand** (60 mph at -60 degrees, 9,000 rpm, met 2.4 ft up; air left out): 88 ft/s off the bat, so 44 forward and 77 down as it lands. Skin at 114 ft/s, 70 faster than the ball. Grip: +20. Loss: .124 x 1.33 x 77 = -12.7. **It leaves at 51 ft/s forward, faster than it landed,** 25 ft/s up, about 10 ft high. With no push it would leave at 31.

## 2. The spin a bat puts on it (reckoned; rpm of topspin, 10th 25th 50th 75th 90th)
| Balls | Launch | Number | Our line | **The bat, rolls** | The bat, the lab's extra grip |
|---|---|---|---|---|---|
| 2024-25 | -90 to -60 | 2368 | 6963 8266 9000 9000 9000 | **6468 7813 9035 9993 10680** | 9795 11376 12993 14284 15152 |
| 2024-25 | -60 to -45 | 3976 | 5270 6285 7379 8378 9000 | **5590 6606 7610 8439 9106** | 8619 10303 11858 13070 13985 |
| 2024-25 | -45 to -30 | 7611 | 3384 4473 5468 6372 7161 | **4006 5066 6059 6896 7608** | 5844 7685 9358 10855 12046 |
| 2024-25 | -30 to -15 | 18270 | 1658 2629 3575 4432 5185 | **2325 3229 4162 5053 5771** | 2933 4479 6176 7780 9129 |
| 2024-25 | -15 to -5 | 21474 | 253 1282 2167 2936 3558 | **960 1791 2673 3467 4131** | 703 2146 3731 5180 6470 |
| 2026 | -90 to -60 | 1155 | 7255 8268 9000 9000 9000 | **6818 7854 9055 10135 10956** | 10132 11588 13095 14331 15271 |
| 2026 | -60 to -45 | 1902 | 5087 6215 7318 8319 9000 | **5452 6567 7569 8444 9086** | 8288 10287 11904 13127 13996 |
| 2026 | -45 to -30 | 3744 | 3393 4457 5518 6383 7132 | **4034 5098 6122 6951 7667** | 5869 7752 9481 10938 12254 |
| 2026 | -30 to -15 | 9012 | 1635 2611 3560 4394 5170 | **2307 3210 4158 5048 5772** | 2943 4513 6159 7744 9120 |
| 2026 | -15 to -5 | 10926 | 187 1173 2131 2896 3514 | **881 1727 2637 3457 4129** | 593 2069 3674 5182 6425 |

**How:** the push the bat gave is the ball's velocity after less its velocity before. After: Savant's exit speed and launch. Before: the pitch's speed, fall and spin from its flight. The part of the push across the line of centers turns a solid ball 2.5 times over; how much is across follows from Savant's bat speed and attack angle, if the skins stop slipping (2/7 of the slip). No fielding is in it.

**Cautions:**
- No spin was measured on a ball hit down. On flies of 25 to 40 degrees the same reckoning sits 210 to 300 rpm over Nathan's line for tracked balls (as this repository holds it); 490 to 630 over above 40.
- The lab's extra grip sits 2,500 to 5,300 over that line, so we don't use it. Why isn't known.
- A bat 5 mph slower takes off about 350 rpm; a launch 5 degrees flatter about 570. Savant reads bat speed 6 inches from the tip.
- Sideways parts and the pitch's bullet spin are left out.

## 3. MLB's chops beside ours (measured)
MLB's balls (Denver and bunts left out) thrown through our field and fielders, one draw a ball. MLB's counts at the six speeds: under -30, 290 947 2,430 3,312 3,227 3,216 (2026: 154 518 1,216 1,582 1,591 1,510); under -45, 189 713 1,755 1,868 1,248 616 (2026: 94 400 877 854 619 286). *The two slowest bands are thin.*

*2024-25, launch under -30 degrees*
| | Hits of 100, exit speed 30 40 50 60 70 80-95 mph | Pitcher has it | Catcher has it |
|---|---|---|---|
| **MLB** | 20 19 19 19 13 9 | 49 51 49 33 16 4 | 19 19 9 2 1 0 |
| Today | 17 16 15 11 9 6 | 57 46 32 17 6 1 | 1 0 0 0 0 0 |
| The bat's spin | 15 16 15 10 7 6 | 55 42 28 14 4 1 | 3 0 0 0 0 0 |
| Stop at -30 (off the list) | 12 11 14 14 11 9 | 57 62 53 35 19 6 | 25 15 6 2 1 0 |
| The bat's spin, no push forward | 9 10 13 13 9 7 | 60 49 45 28 13 3 | 31 29 16 5 1 0 |
| ... push 11 mm ahead | 15 18 18 14 10 7 | 64 54 37 21 9 2 | 4 1 0 0 0 0 |
| ... 17 mm | 14 18 20 17 14 11 | 71 61 44 31 18 7 | 5 1 0 0 0 0 |
| ... bounce up .45, push as today | 14 18 18 15 14 15 | 55 41 22 7 2 0 | 3 0 0 0 0 0 |
| ... .598, push as today | 14 21 34 39 50 64 | 54 40 18 6 2 0 | 2 0 0 0 0 0 |
| ... .45, no push | 8 10 13 15 14 15 | 59 47 45 27 12 3 | 31 31 16 3 0 0 |
| ... .598, no push | 8 12 29 41 49 63 | 59 53 58 30 14 4 | 31 25 3 0 0 0 |

*2024-25, launch under -45 degrees*
| | Hits of 100, exit speed 30 40 50 60 70 80-95 mph | Pitcher has it | Catcher has it |
|---|---|---|---|
| **MLB** | 19 19 21 24 23 22 | 51 58 60 48 32 14 | 29 25 12 4 1 0 |
| Today | 17 17 16 14 14 9 | 62 51 37 21 10 3 | 1 0 0 0 0 0 |
| The bat's spin | 13 17 16 13 12 8 | 61 47 32 17 7 2 | 5 0 0 0 0 0 |
| Stop at -30 (off the list) | 9 9 14 16 17 19 | 53 68 65 49 39 25 | 37 20 9 4 2 0 |
| The bat's spin, no push forward | 5 7 12 16 16 13 | 49 53 56 41 28 14 | 47 39 22 9 3 0 |
| ... push 11 mm ahead | 13 18 20 17 18 13 | 69 59 44 28 17 8 | 5 1 0 0 0 0 |
| ... 17 mm | 13 19 21 20 22 24 | 73 64 50 38 30 21 | 7 1 0 0 0 0 |
| ... bounce up .45, push as today | 13 18 21 20 28 46 | 61 46 26 11 6 1 | 4 0 0 0 0 0 |
| ... .598, push as today | 12 23 42 59 82 95 | 61 44 23 10 6 2 | 4 0 0 0 0 0 |
| ... .45, no push | 4 7 12 19 28 45 | 49 51 56 45 32 15 | 47 41 22 5 0 0 |
| ... .598, no push | 5 9 33 61 81 92 | 49 60 76 53 36 20 | 48 33 5 0 0 0 |

*2026, launch under -30 degrees*
| | Hits of 100, exit speed 30 40 50 60 70 80-95 mph | Pitcher has it | Catcher has it |
|---|---|---|---|
| **MLB** | 21 18 19 18 14 9 | 52 48 45 32 15 4 | 14 17 10 3 0 0 |
| Today | 16 18 16 11 8 6 | 57 44 28 17 7 1 | 3 0 0 0 0 0 |
| The bat's spin | 13 16 15 11 8 6 | 54 42 25 14 5 1 | 3 0 0 0 0 0 |
| Stop at -30 (off the list) | 14 11 15 14 10 8 | 59 59 50 34 20 8 | 23 16 6 3 1 0 |
| The bat's spin, no push forward | 12 9 14 12 9 7 | 60 53 43 28 13 3 | 29 26 16 5 1 0 |
| ... push 11 mm ahead | 17 19 18 13 8 8 | 64 52 33 22 10 2 | 5 0 0 0 0 0 |
| ... 17 mm | 17 19 22 18 13 11 | 71 61 41 30 20 8 | 7 1 0 0 0 0 |
| ... bounce up .45, push as today | 13 17 18 15 14 16 | 52 42 20 7 2 0 | 2 0 0 0 0 0 |
| ... .598, push as today | 15 19 32 38 48 63 | 52 40 15 6 2 0 | 2 0 0 0 0 0 |
| ... .45, no push | 13 9 14 14 13 16 | 59 51 41 26 12 3 | 28 27 16 3 0 0 |
| ... .598, no push | 13 10 30 40 47 62 | 57 54 54 30 14 5 | 30 24 4 0 0 0 |

*2026, launch under -45 degrees*
| | Hits of 100, exit speed 30 40 50 60 70 80-95 mph | Pitcher has it | Catcher has it |
|---|---|---|---|
| **MLB** | 17 18 21 23 25 23 | 55 53 55 49 27 14 | 22 22 13 5 1 0 |
| Today | 17 18 18 16 12 10 | 58 48 33 21 10 3 | 2 0 0 0 0 0 |
| The bat's spin | 12 16 17 15 13 8 | 58 47 29 16 7 2 | 3 0 0 0 0 0 |
| Stop at -30 (off the list) | 9 9 16 17 13 16 | 53 63 61 50 41 31 | 35 21 8 5 2 0 |
| The bat's spin, no push forward | 8 7 14 17 13 16 | 51 56 52 42 28 16 | 46 34 22 9 2 0 |
| ... push 11 mm ahead | 16 20 20 18 13 16 | 66 57 40 29 18 9 | 5 0 0 0 0 0 |
| ... 17 mm | 13 18 22 21 17 21 | 72 63 46 38 31 22 | 8 1 0 0 0 0 |
| ... bounce up .45, push as today | 12 17 20 22 26 47 | 57 46 24 12 5 2 | 2 0 0 0 0 0 |
| ... .598, push as today | 14 20 40 60 80 98 | 58 45 20 11 6 2 | 2 0 0 0 0 0 |
| ... .45, no push | 7 7 13 19 24 48 | 52 55 52 46 31 18 | 45 35 22 6 0 0 |
| ... .598, no push | 7 8 35 63 79 95 | 49 59 72 55 36 24 | 48 32 5 0 0 0 |

**Feet from home where he has it, 2024-25, under -30** (10th 25th 50th 75th 90th; MLB as written, ours as had)
| Exit speed, mph | 30 | 40 | 50 | 60 | 70 | 80-95 |
|---|---|---|---|---|---|---|
| **MLB**, pitcher | 25 35 45 53 61 | 26 34 44 55 63 | 29 37 47 57 65 | 36 45 53 61 68 | 42 48 54 61 70 | 41 49 57 66 76 |
| **MLB**, catcher | 5 6 10 16 19 | 6 8 12 19 24 | 6 9 14 20 26 | 7 12 18 24 39 | too few | too few |
| Today, pitcher | 41 44 49 53 61 | 43 47 52 59 67 | 46 49 53 58 64 | 50 55 59 64 68 | 57 63 67 72 77 | 70 74 78 82 86 |
| Today, catcher | too few at every speed |||||| 
| The bat's spin, pitcher | 38 41 47 53 62 | 43 46 52 58 66 | 47 50 55 59 63 | 51 56 61 66 70 | 57 63 69 73 78 | too few |
| The bat's spin, catcher | too few at every speed |||||| 
| Stop at -30 (off the list), pitcher | 34 39 46 52 61 | 34 38 45 53 63 | 34 40 47 54 62 | 37 44 51 57 63 | 41 50 57 63 67 | 54 61 68 71 76 |
| Stop at -30 (off the list), catcher | 1 4 11 20 24 | 4 9 17 24 29 | 8 11 19 25 29 | 9 13 19 27 31 | too few | too few |
| The bat's spin, no push forward, pitcher | 36 41 46 52 59 | 33 38 46 54 62 | 34 39 47 54 62 | 38 45 52 59 64 | 41 49 58 66 70 | 48 60 68 76 79 |
| The bat's spin, no push forward, catcher | 3 6 11 19 27 | 5 7 12 19 27 | 7 10 15 20 27 | 7 12 17 22 26 | 15 18 22 25 27 | too few |
| ... push 11 mm ahead, pitcher | 36 41 46 54 63 | 41 45 51 58 65 | 44 48 54 59 64 | 49 53 58 62 67 | 56 61 66 71 75 | 69 73 77 80 83 |
| ... push 11 mm ahead, catcher | too few at every speed |||||| 
| ... 17 mm, pitcher | 34 40 45 53 63 | 40 45 51 59 66 | 43 48 53 59 65 | 46 50 56 61 67 | 51 55 61 66 72 | 60 64 69 74 79 |
| ... 17 mm, catcher | too few at every speed |||||| 
| ... bounce up .45, push as today, pitcher | 38 42 47 53 62 | 45 50 57 63 67 | 53 59 67 74 79 | 65 71 77 84 89 | 79 85 90 95 98 | too few |
| ... bounce up .45, push as today, catcher | too few at every speed |||||| 
| ... .598, push as today, pitcher | 39 42 50 57 63 | 51 58 66 75 82 | 65 73 82 91 99 | 79 87 93 103 108 | 100 103 109 115 119 | too few |
| ... .598, push as today, catcher | too few at every speed |||||| 
| ... .45, no push, pitcher | 36 40 46 53 62 | 34 38 46 54 62 | 34 41 50 58 64 | 33 46 60 69 74 | 38 52 67 79 86 | 58 71 83 92 96 |
| ... .45, no push, catcher | 4 7 11 19 27 | 7 10 14 18 25 | 10 15 19 23 27 | 8 13 21 27 30 | too few | too few |
| ... .598, no push, pitcher | 36 40 45 52 62 | 25 36 46 55 62 | 25 35 52 66 75 | 32 48 69 82 90 | 48 64 82 95 103 | 70 87 100 110 115 |
| ... .598, no push, catcher | 6 9 14 18 25 | 9 13 17 23 27 | 6 9 17 24 30 | too few | too few | too few |

**What the rows are:** *no push* = step 2's grip gives nothing when the skin is faster than the ball. *11 and 17 mm ahead* = within 13 ft of home, `loss` is at least what the ground's push would take if it acted that far ahead of the ball's middle. *Bounce up* = the first bounce of a chop only; friction and loss grow with it. **All are questions put to the bench, not candidates.**

**Cautions:** who has a chop also depends on how well our pitcher and catcher start. A chop foul before the bag isn't in MLB's file, and one that dies by the plate is seen only by who took it. The bench's aim is off by about 7 ft at the infielder; laid on twice it moves these numbers by 1 of 100 at most.

## 4. MLB's hits on chops by the batter's legs (measured; under -30 degrees, under 80 mph)
| Savant's sprint speed, ft/s | Home to first, s | Hits of 100, 2024-25 (chops) | 2026: speed; s; hits (chops) |
|---|---|---|---|
| up to 26.5 | 4.68 | 12.2 (2,613) | up to 26.4; 4.66; 11.2 (1,292) |
| 26.5 to 27.5 | 4.48 | 15.0 (2,683) | 26.4 to 27.5; 4.48; 16.2 (1,313) |
| 27.5 to 28.4 | 4.37 | 18.8 (2,633) | 27.5 to 28.3; 4.36; 17.6 (1,229) |
| 28.4 up | 4.25 | 22.9 (2,341) | 28.3 up; 4.25; 23.9 (1,270) |

The seconds are the group's middle for its batters' usual runs, not timed on these plays.

## 5. What is published
**Every line here is second-hand.** The papers' sites are blocked from this container; I read search summaries and the lines they quote.
| Source | What the summary says | Read? |
|---|---|---|
| Kensrud, Nathan, Smith, *Oblique collisions of baseballs and softballs with a bat* (Am. J. Phys. 2017; arXiv 1610.03464) | Swung bat on a still ball, 63 to 88 mph, launch 0 to 30 degrees. Tangential bounce .405 (.010) for baseballs: about 40% more spin than rolling. Friction at least .15. Nothing on balls hit down | Second-hand; couldn't open |
| Cross and Nathan, *Scattering of a baseball by a bat* (Am. J. Phys. 2006; arXiv physics/0605040) | A ball dropped on a held bat: tangential bounce .17 (.03) | Second-hand; couldn't open |
| Cross, *Measurement of the speed and bounce of tennis courts* | Tennis balls on clay: friction about .7, up to .9 elsewhere. The ground's push acts ahead of the ball's middle, about 4 mm in slow bounces, up to 11 mm in fast slanted ones. *The summary didn't tie each number to its page* | Second-hand; not tried |
| Cross, *Grip-slip behavior of a bouncing ball* | Balls including a baseball: the push can act behind the middle and add spin. Surface not stated in the summary; I took it to be hard | Second-hand; not tried |
| Brosnan, McNitt, Schlossberg, PENNBOUNCE (Penn State) | Skinned infield soil gives back .598, the most of the surfaces tried. *Whether that is upward speed only or the ball's whole speed, and at what angle, I couldn't see* | Second-hand; couldn't open |
| *Dissecting infield playability* (2021 trade article) | Infields give back .4 to .6 | Second-hand; not tried |
| Hardball Times articles on the bad hop and the bounce throw | .55 up and friction .4 on dirt, **assumed** in a model. Nathan quoted: a ball landing with heavy topspin may speed up | Second-hand; couldn't open |
| FanGraphs, *More fun with batted ball spin data* (2022) | College Trackman; no spin for balls hit down | **Read** in part by a helper |

**Not found at all:** a spin measured on a ball hit down; a baseball with topspin bouncing on infield dirt; how the bounce up changes with speed or steepness on dirt.

## 6. The question
*"A baseball lands on infield dirt at 40 to 70 degrees with 6,000 to 9,000 rpm of topspin. What are its forward speed and spin after the bounce? Any high-speed video or test?"*

**Added since, from the toss in part 3:** *"And how much of its downward speed does it keep, at 50 to 120 ft/s straight down? Is that share the same for a soft and a hard landing?"*

----------------------------------------------------------------------

WHAT WE ASK
   1. The bounce itself. Is there any measurement (lab cannon, high-speed video, Hawk-Eye or Trackman tracking of a ball after it lands, a groundskeeping test) of a baseball landing steeply on infield dirt, home-plate clay or grass WITH topspin: its forward speed, upward speed and spin before and after? If not for baseballs, what is the nearest thing (cricket balls on pitches, tennis balls on clay, golf balls landing on greens, impacts on granular beds) and how far does it carry over to a hard, heavy ball on packed and watered clay?
   2. The push. On a surface that gives under the ball (it leaves a dent), does a steeply landing ball with heavy topspin still grip and get pushed forward, as on a hard floor? What do Cross's papers actually say about where the ground's force acts (ahead of or behind the ball's middle), on which surfaces and balls, and at what angles and speeds; and is there any basis for a size on dirt? Our bench wants more than the largest size our summary gave for clay (part 3 and part 5). Does the ball's spin die in the dent without becoming forward speed?
   3. The bounce up. What exactly is Penn State's number for skinned infield soil (a ratio of speeds or of heights; dropped or fired; at what speed and angle), and how does the share of downward speed a ball keeps change with impact speed, steepness, moisture and hardness on infield dirt and on the clay around home plate? Our model uses one share for every landing; part 3 shows what two other shares do.
   4. The spin off the bat. Hawk-Eye measures the spin of batted balls. Is any spin on ground balls or balls hit steeply down published or summarized (Nathan, Savant, team analysts, college Trackman)? Does our reckoning in part 2 look right, and is the uniform solid ball (2.5 turns for a push across) a fair picture of a baseball here?
   5. The measurement. How does Statcast get the launch angle and exit speed of a ball that hits the ground within a few feet of the bat? Are steep chops known to be mis-read, imputed or dropped? What about balls that strike home plate itself or the batter's-box dirt first?
   6. The fielders. Our reading comes from who fields chops. Is anything published on how quickly pitchers and catchers get to choppers and swinging bunts (first step, time to the ball, how far out they field them) that would let us tell a slow ball from a quick fielder?
   7. Which reading here is most likely to mislead us, and what one check would you run first with data like ours?
```

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-0524-1.md`)
**What it says**
1. **Our own table says the fielders, not only the bounce.** With no push the ball is fielded where MLB's is (pitcher 46, 46, 47, 52 ft against 45, 44, 47, 53; catcher 11, 12, 15, 17 against 10, 12, 14, 18), yet our catcher has 47 and 39 of 100 where MLB's has 29 and 25, and hits are a third of MLB's. **So our catcher and pitcher are too quick and too clean on a dead ball.** Three faults by speed, not one: under 45 mph the fielders (and filled-in records); 60 to 95 mph under -45 degrees the height of the bounce.
2. **The push on ground that dents.** Cross's offset D (the ground's push ahead of the ball's middle) takes (5/7)(D/R)(1 + up) x the downward speed off the forward speed: 21.9 ft/s at 11 mm and 33.8 at 17 mm on our hand example, the same as "no push". Our rows at 11 and 17 mm didn't show that, so our bench didn't test it (the loss is capped at half the forward speed; the push isn't capped). A dent's front wall tilted 10 to 15 degrees is 6 to 10 mm by itself. Loose top dressing shears: grip against topspin .15 to .35, not 1.07 (its guess). Nothing published for a baseball on infield dirt.
3. **Spin off the bat is likely too high on steep chops.** A ball leaving 70 degrees under the swing's path slides on the bat (it needs friction .35 to .55 or more), so spin falls under the rolling figure; its guess 4,500 to 7,500 rpm, less on weak chops. No published spin for balls hit steeply down.
4. **.598 is all of the speed out over all of the speed in** (Penn State: no spin, 25 and 35 degrees, 70 and 90 mph), not the share kept upward. Pro fields at 25 degrees: skinned .562, grass .479; lower when steeper (.539 to .474) and faster (.523 to .489).
5. **The share kept upward falls as the ball comes down harder** (its guess .42 to .48 soft, .30 to .36 hard), and **a steep chop can land on the plate itself** (rubber), which bounces higher: the high chops that are hits at 60 to 95 mph.
6. **Filled-in records:** balls Savant didn't track get a stock speed and angle, most of them steep weak chops and pop-ups; exact repeats of (speed, angle) show them.
7. **The fielders:** nothing published on a catcher's or pitcher's times on a chop. Its guesses: the catcher loses .5 to .8 s (out of the crouch, round the batter) and runs 18 to 22 ft/s; the pitcher .35 to .55 s recovering from the pitch.
8. **The one check first:** hits of 100 by who fielded it (catcher, pitcher, third or first, short or second), by speed, ours beside MLB's; with the repeats screen and a split by where the ball first lands.

**Tested by the architect before anything is built (644b)**
- **Its reading of our rule is right:** `hop()` in `js/core/ball.js` caps the loss at half the forward speed (`Math.min(loss * up * vh, Math.abs(vr) / 2)`) and doesn't cap the grip's push. Its arithmetic on Cross's offset is right (21.9 and 33.8 ft/s).
- **Not tested here, for the session:** whether the bench's 11 and 17 mm rows were the coupled rule; hits by who fielded; repeats; the plate.
- **Against 584:** "a bat does put 6,000 to 9,000 rpm on a chop" was a rolling ball's reckoning; a ball that slides on the bat gets less. Unmeasured either way; 584a's ruling (don't hide the miss in a "stop at -30" form) stands.
- **Nothing is built. Step 7b2h8 (paper) runs the one check first.** Seeds 561 to 566 stay unspent.
