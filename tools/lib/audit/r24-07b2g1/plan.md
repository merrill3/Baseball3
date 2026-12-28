# 7b2g1: the bat at contact. Paper, sizes and told numbers, written before the build

**The fault, in one line:** our bat's place in front of the plate spreads as our *when* error does. That error grows with the cube of the speed (`TIMING.sdPow` 3, from the strikeouts' fit), so on slow pitches our bats meet the ball in too narrow a stretch, and too far back. Direction and climb both hang on that place, so both go wrong by kind. Then the direction hangs on nothing else at all, where in MLB a hitter's lean and a scatter of its own also count.

**It can move alone.** Misses are decided before the ball is met, from the *when* error in ms. What that error means in inches, and what the inches mean for the bat's two angles, comes after. So the mend sits there and leaves the *when* error, the misses, the place along the bat and what the speed is taken from as they are.

## What is built (`SWING.bat`, null: off)
| Part | Size | From |
|---|---|---|
| inches a ms, by speed: `G` x (86 / speed)^`pow` in place of (86 / speed)^.886 | 1.177, 4.15 | MLB's spread in front within a hitter: 5.8 on fastballs, 6.7 to 7.3 on slow pitches |
| `by`: inches farther out by pitch type, for a pitcher of his own hand and of the other; `left`: a left-hander's more | 2 x 8, 8 | the kinds' middles; MLB's same-hand cutters are met 1.4 to 3.6 inches farther out, sinkers .7 to 1.7 nearer |
| direction: `per` x (speed / 88)^`ppow` an inch, `foot` a foot inside, `up` a foot up | 1.6, .85, 2.62, -.79 | inside MLB's hitters: 1.6 on fastballs, 1.45 on slow pitches |
| his own lean `own`, on his timing lean (hidden, already his) | 2.0 | hitters' spread in direction 3.0, ours 1.5 |
| the direction's own scatter `sd` | 5.45 | MLB's rest once front and hitter are out: 5.0 to 5.5 *as read* |
| climb: `cper` an inch, `cup` a foot up, `cfoot` a foot inside, `cat`, the Launch rating's noise x `cw` | .915, 2.45, -2.0, .013, .68 | inside MLB's hitters |
| the bat passes over the ball (`SWING.along.climb`) by the new place in front | on | the same place, counted once |

**Noise.** MLB's readings carry about 4 degrees of error in each angle (the ball follows only .35 of the climb's own part and .48 of the direction's; on our error-free bats the same test reads .95 to .98). So the climb's missing spread is noise, and no spread is added to it. The direction's scatter is a choice: about 3.8 is real, 5.45 is what is read. The direction rule was fitted on MLB's readings, error and all, so it needs bats that spread as the readings do: with 3.8 low balls land worse (5.8, 5.1 against 5.4, 4.4 on paper). Taken: 5.45.

**Tried on paper and left out:** a topped ball met farther from his usual place (real in MLB: the spread in front goes from 9 inches on topped balls to 5.5 on balls hit under). Low balls landed no better with it (5.9, 4.9 against 5.4, 4.4) and launch worse (3.6 against 3.0).

## Told, against the gate (base r2 as judged, moved by what the paper moved)
| Row | Base | Told | Passes at | Expected |
|---|---|---|---|---|
| Direction by kind and side, middle | up to 2.9 off | worst .7 | 1.0 | pass |
| ... 10th; 90th | up to 3.5 | worst 1.5; 1.1 | 2.0 | pass |
| Climb's span by launch band (10 to 40) less MLB | -3.3 to -.5 | -2.8 -2.1 -1.5 -1.2 -.3 .1 .2 | 1.5 less noise (about 3 at 10 to 14) | pass, noise counted; as read the first two fail |
| Climb's middle by launch band less MLB | -1.1 to -1.8 | -.3 -.1 -.1 -.3 -.4 -.5 -1.0 | .7 | **35 to 40 degrees fails** |
| Climb, opposite line to pull line | 12 | 13 | 13.5 up (MLB 15) | **fail** |
| Tie: slope, right; left (MLB .38; .44) | .37; .37 | .46; .45 | within a fifth | right on the edge |
| Tie: scatter (MLB 7.1; 6.8 as read, 5.9; 5.5 less noise) | 5.6 | 5.5 | within a fifth | **fails as read**, passes less noise |
| Hitters' spread in pulled low balls | 4.5 | 6.2 | up to 6.9 | pass |
| Low balls in the wrong place, right; left | 4.0; 3.4 | 4.6; 3.9 | no worse | **fail** |
| Balls above 10 by direction; hard flies past 30 opposite | 2.4; 8.7 | 2.2; 8.8 | no worse | even |
| Fouls; strikeouts; walks; misses by kind | 51.4; 22.4; 8.3 | 51.4; 22.4; 8.3; the same | 50 to 51.5 ... | pass, fouls on the edge |
| Exit speed; launch in the wrong place | 1.0; 2.6 | 1.4; 2.4 | 1.8; 3.0 | pass |
| Carry's shape; spread by launch | 4.9; 67 57 47 35 32 34 36 | 4.9; 69 59 48 35 32 35 37 | read | |
| `whole.py`; `hitspread.py` | 1.4 | 1.4; no worse | 1.5 | pass |
| *Read:* homers; hits on low balls; doubles; runs | 1.18; 28.8; 1.53; 4.61 | 1.25; 28.8; 1.53; 4.67 | read | |

## Why the failing rows fail
- **Climb from line to line.** The direction rule fed MLB's *own* bats gives 11 to 16 degrees of rise where MLB's balls show 13 to 19: about 2.5 degrees of the gap is the rule's map, not the bat.
- **Low balls' places.** MLB's own bats through our rule land 2.5 and 3.0 wrong, so the map is sound. What is left is *which* bats top the ball: MLB's in front and low have a middle direction of +2.1 and ours -1.2, because MLB's early bats top it and pull it foul, and ours glance it back instead (our glanced balls 38 of 100 touched; MLB's in front 67, ours 62). That is `hit.keep` and the place on the round side, 7b2g2's and arm i's.
- **Climb at 35 to 40.** The climb and what the ball adds to it are too loosely tied high up; the same cause.

## Faults that cancel, that this bares
1. Base bats spread too *wide* on fastballs (12.4 against 11.6) and that hid the low balls' missing early bats; with the right spread the low balls look worse.
2. Sinkers leave the bat about 5 degrees too high and four-seamers about right only because sinkers' climb was 1 too high and four-seamers' 1.3 too flat; the climbs now right, sinkers remain about 2 high on paper.
3. The flight counts the climb too much (545) while our climbs were alike by kind: the climbs now differ as MLB's do, so carry's spread grows a little.

## Try 1 (`arms/a.json`, 104 to 107): got what was told, and what it missed
Every bat row landed within .3 of its told number (`out/judge-t1.txt`). One table it doesn't meet, which the gates don't ask for but the goal does: **the pitch's own speed and place.** Inside one kind, MLB's bats meet the ball farther out the slower (.3 to .6 inch a mph), the lower (1 to 4.6 inches a foot) and the more inside (2 to 4 inches a foot) it is. Ours do so a third as much. So the slowest curves are 4.7 degrees too late, and high slow pitches 2.4 too early.

## Try 2 (`arms/b.json`): three slopes more, `slower`, `higher`, `inside`, by type
- **One cause for both angles:** with the place in front's slopes put right, the direction's and the climb's come right with no number of their own (`fit2.py`: a mph slower, direction .52 .38 .74 .60 .78 .73 in MLB, .69 .54 .78 .61 .77 .83 told; the climb .38 .21 .44 .33 .54 .42, .39 .27 .50 .42 .57 .54).
- **The rest is fitted again:** `ms` 1.12, `pow` 3.2 (the slopes now carry part of the spread), the scatter 4.6 (MLB's rest holds the pitch's place too, about 1.6).
- 🚩 **Fouls pay.** Told **+.9 of 100**: 52.2, past the gate's 51.5. Slow pitches met farther out go past the pull line more (15.4 to 16.0 of 100 touched). MLB's do as well: a third of MLB's balls hit forward go foul past a line, a quarter of ours, and we make it up with balls glanced back (38 of 100 touched). *So the extra fouls are right ones, and the surplus sits in the glanced balls: `hit.keep`, not this step's.*

| Row | Try 1, told | Try 2, told | Passes at |
|---|---|---|---|
| Direction by kind, middle; 10th; 90th, worst | .7; 1.5; 1.1 | .8; 1.2; 1.0 | 1.0; 2.0; 2.0 |
| Climb: span by band less MLB; middle | -2.8 to .2; 35 to 40 at -1.0 | -2.7 -2.4 -1.6 -1.2 -.5 0 .1; 35 to 40 at -.8 | 1.5 and noise; .7 |
| Climb, line to line (MLB 15.9 on `judge46.py`) | 13 | 13 | 1.5: **fail** |
| Tie: slope; scatter | .46, .45; 5.5 | .47, .45; 5.3 | right slope **fails** just; scatter **fails as read** |
| Hitters' spread in pulled low balls | 6.2 | 5.6 | up to 6.9 |
| Low balls in the wrong place, right; left | 4.6; 3.9 | 4.3; 3.2 | 4.0; 3.4: right on the edge |
| Fouls | 51.4 | **52.2** | 51.5: **fail** |
| Balls above 10; hard flies past 30 opposite | 2.2; 8.8 | 2.6; 8.7 | 2.4; 8.7: even or just over |
| Exit speed; launch | 1.4; 2.4 | 1.4; 2.4 | 1.8; 3.0 |
| Homers; hits on low balls; doubles; runs | 1.25; 28.8; 1.53; 4.67 | 1.25; 28.9; 1.53; 4.68 | read |
