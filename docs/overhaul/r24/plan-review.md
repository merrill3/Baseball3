# R2.4's plan, reviewed from outside

*Dec 25, 2026; an independent reviewer. Read at `5ca9910`, with 4b13's branch at `9633f2de`. **Measured** = I ran it: paired games of average teams on the `p2c` copy (2,600 a setting for Swing Path, 6,400 for Velocity; errors from four to six batches, so rough), or MLB's swings of 2024 to 2026. Scratch scripts, not kept.*

## 1. The same kind of mistake, still ahead (worst first)

**1. 4b14's lever hides a missing piece, and its stop rule would blame the wrong thing.** `SWING.pathSd` widens the whole miss, so it also spoils the contact a steep swing makes. MLB's steep swingers hit the ball slightly *harder* (+0.26 mph an SD, bat speed held).

| One SD of Swing Path (measured; errors in brackets) | Misses | Homers | Runs | Exit speed |
|---|---|---|---|---|
| `p2c` today | +0.1 | +.26 | +.19 (.01) | 0.0 |
| `pathSd` .11, the brief's lever | +2.5 (.05) | **+.16** (gate .19 to .27) | **-.15** (.02) | -0.2 |
| The same, contact quality kept out of it | +2.5 (.04) | +.23 | -.02 (.02) | 0.0 |
| MLB (496s) | +2.2 to 2.5 | +.22 | +.05 (.04) | +0.3 |

As written, the packet gets its misses, fails homers, and stops to report short flies (`04b14-uppercut.md`, "If the cost makes..."). The third row is one line in `pitch.js`: divide `path` out of `sd50`, the mapping Contact already uses so that it moves misses and not contact quality.

**2. The big test can't be passed as written, and still holds the "today's worth" error.**
- Packet 3 asks for no line missed and 75 % by the tool (`04b9j-swing-ball.md`, "Packet 3"). `p2c` misses 5 of 490 and the tool gives 0 % at every length. With those five mended, the other lines' own chances multiply to about 27 % (*arithmetic*, lines taken as independent). Five more steps move the same lines first.
- `rulej.json`, line `j worth`, still wants Velocity at three quarters of *today's* and Raw Power, Barrel and Contact within a third of it; `g worth` does the same for Velocity. 495g and 496t both overruled that. `p2c` fails it now (`worth-p2c.txt`: "OUTSIDE" twice).
- **Rewrite the rule before 4b14 goes out, not after the seasons are seen:** a few gates against MLB, the rest guards with an allowed number out.

**3. Velocity isn't mis-sized, it's missing a part, and "calibrate it at R2.5c" would hide that.** Between pitchers, one mph gives (496, part 3):

| | Strikeouts | Homers a game |
|---|---|---|
| MLB | +0.95 | -.056 |
| `k4` | +1.29 | -.008 |

Two faults cancel into a runs number that looks nearly right. Raising `veloSd` would add to the part that is already too big. `latePerMph` 8 moves homers the right way but adds strikeouts too (*measured* for ten points, 1.5 mph: homers -.03 to -.06, strikeouts +2.5 to +3.1). So it needs both numbers, fitted to both parts. `map.md` files this under levels (R2.5b) or step 7; it should be a mechanism step.

**4. 4b18 and 4b15 can undo each other.** The slice takes homers off opposite flies (15.7 % to 7.4 % at 95 to 100 mph); pulling hard flies gives them back. Each is told to hold homers alone, so each would lean on the level (`collision`) and the next would take it back. Section 498's estimate for 4b15 (homers -.03) used the air that 4b18 changes. Fit them once, with the outfielders' sideways spots.

**5. R2.5b and R2.5c have two opposite orders.** `phase2-r25.md` puts levels first, "the worth comes after them"; 495h and `map.md`'s row on moving jobs put the worth map before the final levels. 496t now adds tuning to R2.5c, which only measured and priced, and that tuning moves b's levels. Make them one step: map, joint fit, levels, then price.

**6. Smaller.**
- 4b14 adds 2.5 points of misses between hitters who are already too far apart (6.63, MLB 5.38, on `k4`): about 7.1 (*arithmetic*). MLB's 5.38 already includes the uppercut. Print the spread, and tell step 11.
- `BALL.bounceUp` .33 sits below the published range 498 quotes (.38 to .60). *Guess:* it covers for infielders who don't charge. Log it as a debt.

**Fine as it is:** 4b13's causes, 4b17's target, adjusting after physics, parks before levels.

## 2. Is 496t right?
**The case against.** The owner asked about timing for Velocity and Raw Power; the ruling dropped the worth gates for Contact and Swing Path too, just after two had failed. The charter warns against that (5.8, 5.12a). A worth is also a symptom: dropping it can hide a broken mechanism, as in point 3. And R2.5c had no plan for a joint fit.

**It should stand,** because the readings are too noisy to steer by. Velocity on `p2c` reads -.188 (.035) in 498; my 6,400 games on it give about -.27 (.03), inside MLB's -.21 to -.35. Contact read +.40, then +.29. Tuning each step would chase noise.

**The alarm is too loose.** On MLB's brackets it rings for Contact only under about +.10 or over +.56, and for Velocity under -.12. It would have stayed silent for every setting from `k1` to `p2c`. Replace it with:
- **Ring** when a worth is outside MLB's bracket by more than two errors, with the error at .03 or less. Ringing means "name the cause in `map.md`", never "tune".
- **Always print the parts** beside MLB's: homers, strikeouts, the rest. This is what shows point 3.

## 3. Is 4b14's brief sound?
- **One SD for one SD: fair for misses, not for launch.** I get MLB's cost again: +0.70 a degree (.05), +0.73 (.07) a year apart. But our Swing Path carries 4.0 degrees of launch an SD, MLB's angle about 2.5. Read as launch, MLB's cost is only +0.6 an SD. So afterwards a degree of launch costs our hitters about 0.6 points of misses, MLB's 0.12. Too much launch is standing in for steep swingers' harder contact. Acceptable now; settle it before step 10 sells this trade to a player.
- **The gates can't all be met with the named lever.** Homers: above. Places: with misses at +2.5, middle and low fastballs cost +2.0 and +3.2 an SD (MLB about 1.1 and 1.4, half allowed), and low fastballs cost more than high ones, against MLB's order (*measured*; my height bands use a fixed zone, so roughly). With contact kept out, homers and runs fit; places still need the second lever, by height.
- **116 to 123 aren't fresh.** `k4` was played on 116 to 127 (496) and `rulej.json` lists 104 to 127 as fit seeds. Charter 5.13 asks for unfitted ones.
- The charter's reach check (5.9) would have shown all this in a few minutes.

## 4. Drop or join
- **Join 4b14 and 4b17.** 4b14 needs a number by height, and 4b17 is a number by height for each hitter. Fit once, judge apart.
- **Join 4b18 and 4b15** (point 4). **Join R2.5b and R2.5c** (point 5).
- **Fold 4b11 into 4c's measuring.** `map.md` gives it about 0 strikeouts, and 4c reads the umpire's lean first anyway.
- **Keep 4b19 apart,** and measure it first: it explains only 27 % of the missing soft flies.

The order: 4b14 with 4b17, 4b19, 4b15 with 4b18, the big test.

## 5. Two cheap habits
**A. Three columns beside every gate:** MLB's number (never "today's"); the parts it is made of, or what MLB trades for it; the later step that moves it (if there is one, record, don't gate).
**B. A debt list.** Any lever set away from MLB's measured value to save a total gets a line in `map.md`, read before each brief.

| Error | A | B |
|---|---|---|
| Worth held to equal or today's (495g) | **yes,** the first column is empty | no |
| Only averages (496d) | **partly:** cancelling parts yes, unknown ties no; that takes `spotfake.py` | no |
| The uppercut's cost (496b, 496c) | **yes,** if the trade is asked for | **yes:** R2.2e wrote MLB's cost beside `pathSd` in `tune.js` and flagged it to the architect; it then had no home |
| Calibrating every step (496t) | **yes,** the third column | no |

A alone catches three and part of the fourth. B is worth it because the uppercut was *known* and lost, and points 3 and 6 are the same kind.
