# Where balls land, packet A: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b13-landing.md`. Known to me when I wrote this: `state.md` 211 to 216, 398, 496 to 496b with their stored outputs (`ball/out/bands-k4.txt`, `classes.txt`, `choppers.txt`, `choptrace.txt`), `js/core/ball.js` and `BALL` in `tune.js`. No MLB pitch counted, no game played by me.*

## 1. Two questions kept apart
For each launch band: hits less MLB's = **the balls** (how many, how hard, which way: ours priced at MLB's own rate for a ball of that speed, launch and direction) + **the field** (what our air, ground and fielders make of a ball MLB hit).
- **The field** is read by sending MLB's own balls through our flight and fielding (`tools/replay.js`'s way: every ball of 2024 to 2026 with its speed, launch, direction and side; Denver out, bases empty, average fielders, the same random numbers for each setting). Limits: bases empty, no carry draw unless I give it one, and direction from the hit's own spot on the field.
- **The balls** are read from `k4`'s and today's replayed seasons (seeds already played: today 116 to 119, `k4` 116 to 119; not counted as new).
- Bunts out. Hits, singles, doubles, triples, homers, errors by 12 launch bands and by exit speed.

## 2. Causes I will test, each a thing on the field, not a class
| | Cause (*hypotheses, from reading the code*) | Lever |
|---|---|---|
| a | **A hop can be fielded only at 3.5 ft or lower.** An infielder gloves one at the chest or over the head, though the same fielder catches a liner at 8.3 ft. So a chopper must come down before anyone may touch it: it is fielded late, or goes over | `BALL.fieldHeight` |
| b | The ball comes up too high off the ground, and just as much from a hard blow as from a soft one | `BALL.bounceUp`; a share that falls with the blow's speed |
| c | The throw on the run costs too much under 60 mph | `onRun`, `onRunCap` |
| d | **The ball's path is read ten times a second.** A liner goes 14 ft between two looks, so one hit past a glove's reach can slip between them | `BALL.sample` |
| e | Every fielder gets the same perfect jump on every ball, so flies near the edge are all caught or all lost; MLB's jumps differ from ball to ball | a spread of the jump, ball by ball |
| f | High flies leave too hard and hang too long | the ball's `offUnder`; the flight |
| g | Pop-ups: two fielders under one ball always agree, and wind never takes it | read where MLB's fall first, then say if a cause exists |
| h | Liners: caught too seldom low and short (d), and too often fall in front of or behind outfielders | outfielders' spots, `POS` read, `ofDeep` |
| i | **The missing liners** went to both ends: our launch spreads too wide around its middle (choppers +1.3 points, 35 to 55 degrees +2.8) | launch per inch off centre (`SWING`), the mean kept |

## 3. The point
Each lever alone on the replay, then the few that are causes, fitted together by arithmetic on all bands, doubles, triples and errors; then the swing's launch spread by arithmetic on `k4`'s recorded balls; then paired games (600 to 1,500) for runs, double plays, ratings' worth. The game's own balls are checked in games before any season. Seasons only on 104 to 127, 12 at most, two settings, after the gates are ruled.

**Noise for the gates:** seasons apart from one another (`k4` 12, today 24 stored) for BABIP, homers, runs, doubles, triples, errors; for hits by class between seasons, with MLB's own year-to-year spread beside it.

## 4. Shares or BABIP? My answer before counting
MLB's hits a ball are .321 with homers in, and MLB's own shares and rates must give MLB's own BABIP (near .290). So if the liners come back, BABIP ends about .289 to .291, inside. If they don't, it ends near .282, outside. **Hence lever i is needed, not optional.**

## 5. Predictions
| | Odds |
|---|---|
| MLB's own choppers (under -20) sent through our field are hits 24 % or more: the field, not the balls | 85 % |
| Lever a (hops fielded higher) takes them halfway to MLB or more by itself | 65 % |
| Lever a leaves hits from -5 to 25 degrees within .005 | 70 % |
| Lever d (a finer path) moves short liners' hits by .03 or more | 55 % |
| Flies' missing hits are more the field's than the balls' (outside homers) | 70 % |
| Lever e gives flies half their missing hits | 50 % |
| Pop-ups: most of MLB's 1.5 % are soft and shallow (under 200 ft), and a spread of jumps gives less than half | 65 % |
| Narrowing launch brings a point or more of liners with every launch line of the rule still in | 50 % |
| Sinkers' run value inside 0.35 once choppers are at 17 % or less | 70 % |
| Doubles end no farther from MLB than today | 45 % |
| One joint point meets every gate by arithmetic | 40 % |
| It holds in play | 25 % |

## Point 1, frozen before any season (arms/p1.json)

The order: 4 seasons first (104 to 107); if nothing is badly off, 8 more (108 to 115). If something is, those 8 go to a second setting. Expected, from the arithmetic and 3,200 loose games beside `k4`'s own (loose games to seasons: `k4`'s shift):

| line | expected | gate | I think |
|---|---|---|---|
| grounders, hits in 1,000 | 284 | 259 to 279 | **fails**: about 14 of the 15 is direction (pull, step 4b15) |
| liners | 637 | 633 to 653 | holds, near the low edge |
| flies | 234 | 244 to 264 | **fails**: our flies still sit too high (35 to 50 degrees) |
| pop-ups | 2 | 4 or more | **fails**: ours go up the middle, MLB's to the sides |
| choppers under -20 | 163 | 170 or less | holds |
| BABIP | .289 | .287 to .295 | holds, low half |
| doubles | 1.58 | 1.538 to 1.618 | holds |
| triples | .146 | .117 to .157 | holds |
| homers | 1.12 | 1.10 to 1.18 | holds |
| runs | 4.40 | 4.35 to 4.55 | holds |
| Range, Hands, Arm, Speed's worth | -11, -9, -7, -5 % of today's | a third | holds (measured on 26,000 balls) |
| time of a game | about today's | 5 % | ~~holds~~ 15 to 25 % slower when timed again; not met (498) |

## Point 2 (`arms/p2.json`), the last setting, frozen before any season

**What changed from point 1.**
- Balls: more launch per inch with a stronger bend (launchK 19.66, launchCurve .272, launchPow 3.44), less loss for a small miss (offLoss .394, offPow 3.11), more discount under the ball (.666), the barrel's spread (bar.sd 3.95) and timing loss (.151) free. It gives more soft flies and fewer soft grounders.
- Field: infielders going back lose .015 s a foot (`BALL.inBack`); outfielders stand 4 ft shallower than today's (BALL.ofDeep 11, was 15 today and in point 1); their random spot is 17 ft, not 21; their reads are .035 s later than point 1's (.035 s sooner than today's).

**How the numbers below were made.** 3,500 loose games of each point on the same teams and seeds, plus point 1's own step from loose games to seasons.

| | MLB | gate | p1 played | p2 loose | p2 expected in play |
|---|---|---|---|---|---|
| grounders' hits | .269 | up to .285 | .281 | .278 | .282 |
| liners | .643 | .633-.653 | .637 | .643 | .640 |
| flies | .254 | .244-.264 | .235 | .241 | .242 (thin) |
| pop-ups | .015 | .004 on | .001 | .006 | .005 |
| choppers | .136 | up to .170 | .155 | .151 | .149 |
| BABIP | .2907 | .287-.295 | .2887 | .2917 | .2915 |
| doubles a team-game | 1.578 | 1.538-1.618 | 1.607 | 1.628 | 1.595 |
| triples | .137 | .117-.157 | .133 | .106 | .128 |
| homers | 1.14 | 1.10-1.18 | 1.159 | 1.150 | 1.165 (.02 either way) |
| runs | 4.45 | 4.35-4.55 | 4.45 | 4.44 | 4.53 (thin) |
| place: balls at 50+ deg, % | 10.4 | | 10.8 | 10.1 | 10.4 |
| place: balls at 35-50, % | 11.2 | | 11.1 | 12.0 | 12.2 |
| place: launch, 90th | 50.0 | | 51.5 | 50.2 | 50.8 |
| place: grounders under 75 mph, % of balls | 9.6 | | 10.9 | 9.8 | 9.6 |
| place: liners under 75, hits % | 51.5 | | 42.2 | 47.1 | 47.5 |
| place: flies 75-90, hits % | 6.2 | | 9.9 | 8.7 | 8.6 |
| flies under 75, hits % | 46.0 | | 25.4 | 36.7 | 37 |
| flies under 75, % of balls | 2.9 | | 2.2 | 2.8 | 2.8 |

Pitch lines I expect to be thin: ground balls by type (four-seamers, sinkers), order, splitters' homers. No plate-side lever but the lifts moved, so chases, misses and fouls should stay as in point 1.
Seasons: seeds 108 to 115, once each.

## Point 2, trimmed (`arms/p2b.json`): written before it is played

The architect played p2 beside p1 on 104 to 106 (used seeds): homers +.031, runs +.12, flies +.010. My loose games had shown homers +.006, too few games to see it. So p2 would land over both upper limits, and it is trimmed before any fresh season (ruling 496m). It is still the second setting.
- The bat a hair less lively (collision .2249 to .2242); curves, sliders and changeups .6 to .8 degrees lower, cutters and sweepers .2 (their ground balls were short of MLB's). Four-seamers, sinkers and splitters stay: their ground-ball or homer lines are at an edge.
- Outfielders' reads .015 s sooner, to take back a few runs.
- Expected beside p2: homers -.035, runs -.08, flies -.004, BABIP -.001. **In play: homers 1.155, runs 4.49, flies .241, pop-ups .005, grounders .282, liners .638, BABIP .2905, doubles 1.58, triples .13.**
- Ruled at the same time: flies pass here at .239 or more if MLB's directions, put in by arithmetic, bring them to .244 or more.
- First on 104 to 106, paired with point 1. Those seeds are used, so nothing fresh is spent.

**The trim, tried on 104 to 106** (three used seasons, beside point 1 on the same seeds): homers 1.159, runs 4.43, pop-ups .0058, grounders .281, liners .638, flies .239, BABIP .2894. **Out: doubles 1.523 and triples .114,** and by type curves' value (-.42) and homers (3.67), splitters' launch (7.83), sliders' ground balls (41.27). Quicker reads cost more doubles than I had priced, and the curves went down too far.

**`arms/p2c.json`, the trim put right, not played.** Outfielders 9 ft on the lever (15 today), reads back to p2's, third-base dare .18, curves -7.33, splitters -13.6 (the ruling allows -13.7). Priced by toss on p2b's own balls. Expected: doubles 1.58, triples .13, homers 1.16, runs 4.48, flies .2405, liners .639, pop-ups .0055, grounders .281, BABIP .290.

**p2c on 104 to 106:** every gate in: homers 1.171, runs 4.49, doubles 1.587, triples .140, flies .241, pop-ups .0049, grounders .281, liners .639, BABIP .2903. Of the go-ahead's own terms three are missed by little: homers over 1.17 by .001, curves' value -.41 (limit .35), and flies with MLB's directions .2435 (.244).
**The directions measured better** (`dirs2.py`: each of our balls gets the direction of one of MLB's of like speed, launch and side, then all 378,000 are tossed): flies +2.3, not the +6 of the price list; doubles +.16, homers -.03, grounders -11, liners +10, pop-ups +8, BABIP and runs level.

**Contact, before the fresh seasons** (24 paired runs of 600 games, the same for all): ten points are worth +.293 runs in p2c (.027), +.325 in k4 (.034), +.327 today (.022). Under the +.35 that would have stopped it. Now 108 to 115 with p2c as frozen; expected as p2c's row above.
