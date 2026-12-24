# The graphics session's log

## Piece 1: the ball (done Dec 23, 2026: the owner keeps it; full-size pictures in `gold/`)
**Files** (`ball/`; `v` is a scratch folder outside the repository, install lines in `ball.py`; the hand also needs `scikit-image`):
| File | Makes | Command | Time on 4 processes |
|---|---|---|---|
| `seam.py` | the seam curve and its measurements | `v/bin/python seam.py` | seconds |
| `ball.py` | the ball, any axis, direction and turn | `v/bin/python ball.py close.png --view=close --size=640 --samples=12` | 20 s a picture |
| `ball.py` | one full turn, 72 pictures | `v/bin/python ball.py f/four.png --view=four --frames=72 --size=320 --samples=10 --detail=260 --threads=1` (also two, slider, curve, side by side) | about 11 min for all four |
| `sheet.py` | pictures side by side, spin axis as a gold pin | `v/bin/python sheet.py sheet.jpg four:Four-seam:four.png ...` | seconds |
| `spin.py` | the spin clip: true speed above, 46 times slower below | `v/bin/python spin.py spin.mp4 72 2300 four:Four-seam:f/four ...` | under a minute |
| `hand.py` | a plain right hand in four grips | `v/bin/python hand.py four.png --grip=four --cam=top --size=560 --samples=14` | 40 s a picture |

**Measured:** 2.905 in across; narrowest seam gap 1.187 in; 108 double stitches (216 legs), one every 0.148 in; two equal cover pieces; 4 seams a turn for the four-seam axis, 2 for the two-seam. Fingers sit within 0.05 in of the seams each grip asks for.

**Claude's defaults:** the ball at the middle of the rule's size; the neck of 1 3/16 in (published cover dimension, from a search result's quote; the page itself was not reachable here); the rest of the curve is the smoothest seam with that neck, not a scan of a real ball; stitch thickness, seam height and slant by judgement; slightly used leather; no stamp; night-blue studio light; the spin axes are typical ones for a right-handed pitcher seen by the batter; 2,300 rpm for all four; one plain hand and one skin tone.

**Still wrong:** the hand has no knuckle creases, veins or tendons, and its joints are a little round; the slider and curve grips look alike from this side; at true speed the clip shows rings around the axis (each stitch draws its circle: expected, not checked against high-speed film).

**The owner said:** "keep this ball, start piece 2. Looking beyond my expectations so far!" (Dec 23, 2026)

## Piece 2: the player (draft, Dec 23, 2026; motion now fitted to measured players, clips rendering)
**Owner's choices:** swings, stances and looks vary a lot from player to player, and the art must make that possible; **no motion from general memory: it needs real photos, video or measured data**.
**Files** (`player/`): `measured_swing.json` (the study's average curves, read off its graphs), `fit.py` (fits the skeleton to them, writes `swing_fit.json`), `finish.py` (the follow-through), `motion.py` (both motions; `check` compares them with the measurements; stick figures), `body.py` (body, uniform and gear from shapes), `players.py` (invented players as recipes of dials), `player.py` (Blender: `v/bin/python player.py out.png swing --t=0 --who=kicker --cam=three`; `--clip` for every frame a clip needs).
**Where the swing comes from:** D. Fortenbaugh, "The Biomechanics of the Baseball Swing" (University of Miami, 2011): AA professional hitters, 1 s before contact to 0.2 s after. Hip and chest turn, hip slope, knees, travel, stride and bat follow it; the hand path is solved from its shoulder and elbow angles (they agree to about an inch). Its hitters faced 56 mph pitching, so the same motion is played faster to reach a player's bat speed: 71.8 mph for the plain player (MLB average in 2025, Statcast; most hitters 67 to 76).
**Where the pitch comes from:** Fleisig 2010 (elite adult pitchers) at landing, layback and release; PMC9720809 and PMC10324285 for turning speeds. Between those moments it is keyed by eye.
**The owner on the first swing clip (Dec 23, 2026):** no load, a dead wait after the front foot lands, no stretch between hips and chest, then "the joints are a bit weird in the swings finish". Causes: the study's average hides the load, the whole foot was planted at the toe's first touch (full weight comes about 170 ms later), and the finish was keyed by eye with an arm passing through the chest.
**Now:** the load, leg lift, stride, lean and finishes follow stills of big-league swings the owner sent (side, behind and catcher's view; used only to measure movement, never kept here). `finish.py` solves the follow-through inside joint limits (elbows bend at most about 130 degrees, no arm through the ribs), with both hands on or the top hand let go; it writes `swing_finish.json`.
**Works with the engine (owner's request, Dec 23, 2026: "compatible with the engine, like toggling stance and lift angle"):** `players.py` `from_engine(p)` turns a player's id, bats/throws, `batSpeed`, `swingPath` and `armAngle` into a recipe. Attack angle is a dial in real degrees (MLB 2025: 10.2 on average, 90% of 209 regulars 4.7 to 15.7, Baseball Savant; Swing Path moves it 3.3 per SD). The engine holds no stance, build or looks, so those come from the id and stay the same for life (Claude's default). Not wired into the game: this is the art side only.
**By eye (Claude's defaults):** the pitch before the front foot lands, how far each style dial goes, the spread of stances `from_engine` draws from, no bat waggle in the stance.
**Checked:** 15 different batters: no elbow past 130 degrees, legs reach the ground (worst .8 inch short, the high kicker), all through the same ball; in 40 more, bat speed landed within 2.5 mph and attack angle within 2.4 degrees of what was asked. The study's curves as fitted, at its own pace, are within one standard deviation on every number but one (the bat's peak, 4 ms late); that check did not cover the swing shown with its dials (see the three faults below).
**Still off:** every swing meets the ball in one spot (pitch location is not a dial yet); the pitcher's chest peaks about 50 ms after the hips (about 13 in one study of young pitchers).
**Tried for more:** Wikimedia turned away most searches (too many requests); the Welch 1995 page refused; Driveline's open recordings could not be attached. Reference files stay out of the repository.
**Next:** the owner's verdict on the swing clip. Then this session ends; the order of work is now `map.md` and `cards/` on the architect's branch.

## Where the swing stands (Dec 23, 2026; read this first)
**The owner's words, newest last:** "keep this ball, start piece 2. Looking beyond my expectations so far!" · "swings and stance vary wildly player to player, as well as how the player himself looks" · "We need to facilitate that" · "Im opposed to just going off your general memory" · "there's no 'load' step ... There's an unnatural wait after the foot touches the ground ... The lower body is separated from the upper, until that is translated to torso torque" · "The joints are a bit weird in the swings finish btw" · "Ideally these models would be compatible with the engine, like toggling stance and lift angle" · "fix the front toe and the leg hang. Most importantly, the arms are overlapped at an inhuman angle at the finish" · "The finish. Its unnatural, the arms criss-cross and the wrists would break in a real person. Push back if necessary" · "Looking good! Might add a bit of weight shift during the swing? But it looks pretty good rn." · (on the weight shift, as a stick clip and stills) "Looking good"
**Approved by the owner:** the ball; the hips ahead of the chest as the front foot lands; the weight shift, both seen as stick clips and stills. **Not yet judged:** the rendered clip with everything in it, the three-player clip, the pitch clip (sent, no verdict). Nothing of the player is in `gold/`.
**Still off:** the front hand is 11 to 20 degrees past the grip limit for about 40 ms after contact; the chest turns faster than any source (1,309 degrees a second against 1,165); every swing meets the ball at one height and one distance from the body; a few extreme `from_engine` hitters bend the back wrist too far in the load (worst of 60: 91 degrees); plain hands, face and shoes. The pitch: back foot slides 1.5 in, the leg lift hangs, all by eye before the front foot lands.
**The back arm in the ribs (Dec 23, 2026).** The owner, through the graphics architect, on the live body: "For batters, back arm glitches into body a bit, otherwise fine".
- **Cause, tested by moving each part alone on the live body:** at contact, the elbow's direction (turning it 20 to 30 degrees out cleared 1.5 to 2 in; the shoulder an inch forward only .1 to .5). In the two-handed finish, the shoulder's place, and on the crouched hitter hands too far across, because the finish was solved for an upright chest.
- **Fix, all in `motion.py`:** `tuck()` swings the back elbow round the shoulder-to-wrist line, so hand, bat and ball stay put, as far as each hitter's trunk needs, smoothed over the swing. The back shoulder slides up to 1.2 in forward, half of it by contact (collarbone turns about 10 degrees: 14 cadaver shoulders, JSES International 2023, from a search summary). After contact, hands and bat follow each hitter's own chest. `trunk.json` is the live body's trunk at rest; `girth` is extra trunk from the build.
- **Overlap on the live body, skin to skin, inches, before and after** (the body session's cloth measure less .4, which matches its exact skin numbers at contact within .3):

| | contact | .08 to .2 s | .2 to .5 s | .5 to .8 s |
|---|---|---|---|---|
| plain | 2.7, 1.1 | 1.8, .3 | 2.3, .8 | 1.5, .7 |
| slugger | 4.8, 1.3 | 2.2, 1.2 | 1.0, 1.2 | 0, 0 |
| sparkplug | 3.4, .8 | 1.2, .5 | 3.2, .9 | 3.2, 1.0 |
| kicker | 2.4, 1.0 | .3, 0 | 0, 0 | 0, 0 |
| worst of 24 generated, plain body | 3.2, 1.4 | 1.9, .3 | 2.7, .8 | 2.7, .7 |

- **Unchanged:** contact point (to .01 in), bat speed and path, front arm and shoulder to contact (shoulder 25 against 29 at 120 ms), hips then chest.
- **What gave:** back arm from the ribs at contact 42 (was 40, study 37), slugger 55; back elbow bend at contact 93 (was 88, study 81 with a spread of 8); the back hand needs 31 degrees more forearm twist than an arm has for about 40 ms on the plain hitter (was 8), 48 on the slugger.
- **`audit.py` and `crowd.py` now check it** (the motion's own estimate reads within about half an inch of the live body near contact).

**Latest (Dec 23, 2026), waiting for the owner's eye.** The owner on the shoulder and elbow fix: "Go with the studies over my previous choices. Or we could keep stuff like front elbow degree as toggleable that varies in player generation. Id still check the parameters. Otherwise looks pretty good, although the neck and head need some fixing."
- **Studies first (owner's choice).** The plain hitter now follows the Miami study's averages wherever it measured something. Hands and elbows in the load sit where the study has them, seen from the chest: front elbow 77 degrees at landing (study 72; it was 27), back 127 (127), both knees within 7 from landing to 80 ms. The cause of the straight front arm was a rule of ours that kept the hands 15 inches from the back shoulder, not the load. The extra weight shift, back lean, long stride and hand drop are 0 on the plain hitter and live on as settings.
- **Hips ahead of the chest:** 34 degrees at most (was 54), 19 at -150 ms (was 41). The studies disagree: Miami 18, Welch's professionals 33 (as Miami quotes it), one college hitter 54. The plain hitter takes the professionals' (Claude's default). The owner had approved 41 at landing, so ask.
- **Settings:** `player/params.py` is the one list (what, unit, plain, average, spread, limits, basis); `from_engine` draws every hitter from it; `params.md` is the readable table; `settings.py OUT.png` draws each at its least, plain and most. Averages are from the studies where they exist; most spreads are Claude's defaults. The owner wants to check them.
- **Head and neck:** from the owner's stills of five hitters: head 0.6 inch closer to the shoulders and further forward, 7% bigger, a thicker neck, muscle sloping to the shoulders, a real collar. The pitcher keeps the earlier, higher and more upright neck (`nape()` is the batter's only; the graphics architect's request, card 5 redoes it), with the bigger head and new collar. The architect's estimate for an upright man is 9.5 to 10 inches from the shoulder joints to the head's middle; the batter's is about 7.8, from stills of hitters bent over the plate.
- **Bat round the helmet:** it is steered up and behind, never down into the back. `crowd.py` checks generated hitters: in 40, no bat in a helmet or back, worst wrist 76 degrees (91 before), 5 with the front grip more than 30 past the limit for a moment after contact, 5 with a limb 0.8 to 1.4 inches short.
- **One-handed finish:** 70% of generated hitters (the owner's choice, relayed by the graphics architect: "Yup, raise the one-handed finish to 70%").
- **No full clip render:** players are now drawn live on the phone, so `export.py` on the architect's side puts this swing on the live body (relayed by the graphics architect). The head and neck look is card 3's; the batter's head position carries over.
- **Still off:** back arm about 19 degrees too high at landing; hips 22 ahead of the study at landing (the separation above); `fold` and `wrap` barely show; the three named hitters' settings were rewritten by eye; the kicker's back wrist is 78 in the stance.

**The three faults: fixed, waiting for the owner's eye (Dec 23, 2026; the owner said "Yup!" to starting).** The finding itself is below, as it was logged.
- **Check:** `motion.py check` now has THE SWING SHOWN: joints as drawn, dials on, against the study from landing to +120 ms, at the study's pace. `*` marks what a dial moves on purpose, `!` what nothing explains.
- **Shoulder:** the lean was counted twice, as suspected. `body(..., true=1)` makes `roll` the shoulder line's angle to the ground (swing only). `trunkLat` is measured against the pelvis, toward the back hip (methods chapter of the dissertation), so the target is hip slope plus all of it, 31 degrees at contact; taking half was a mistake with no reason behind it. Shown now: 31 at contact, within 1 degree of the study from landing to +120 ms.
- **Front elbow:** `finish.py` holds both upper arms to the study's curves until 0.15 s. At the study's pace, front arm from the ribs 55 at 50 ms (58), 48 at 80 (51), 37 at 120 (44).
- **Found on the way:** the wrist flipped 3 inches in 10 ms where the bat lines up with the front arm (a near division by zero in `armik`); the elbow directions were stored in two different lengths before and after contact, a kink exactly at contact. Both fixed. Hands can no longer run out of the arms' reach (`swing`), and a crouched hitter meets the ball lower, by nearly the whole crouch (Claude's default): at the plain height the hands rode up beside the shoulders.
- **Settings in `finish.py`** (`ARM`, `GRIP`, `APART`, `REACH`, `SMOOTH`, `WBAT`, `BHOLD`) can be given on the command line; tighter is not better: bat held harder gives a jerk at 108 ms.
- **Still off:** front grip past the limit 16 degrees (plain), 27 (the crouched hitter, was 20), for 20 to 80 ms; front arm much straighter than the study in the load (27 degrees of bend against 72 at landing: the big load reaches the hands back, partly the `load` dial); back elbow opens about 15 degrees too far at 50 ms; back elbow jolts to 63 g on the plain hitter (was 48), 102 on the slugger (was 58) when the top hand lets go; back knee straighter than the study by up to 19 (the weight shift).
- **The pitch has the same shoulder fault** (reported only, for card 5): the shoulder line is drawn 16 degrees glove side down at release where its key says 6, and 24 against 4 at -50 ms; the throwing arm is 101 from the ribs against its key of 95.

**Three faults to fix first (Dec 23, 2026).** The owner told the ratings architect: "I want you to check claude/graphics. Smth feels off". That session found these, the graphics architect measured them again at commit 6026620, and this session measured 1 and 2 a third time with the same result. The full render was stopped (178 of 178 frames of the main clip, 51 of 156 of the trio): it shows the wrong swing, so don't send it.
1. **Front shoulder too high (a bug).** The shoulder line tilts 51 degrees at contact, 40 at -50 ms, 53 at -30; `fit.py` asks for 29.2 (hip slope 27.3 plus half of `trunkLat` 3.9). Likely cause, not proved here: `body()` adds `roll` on top of the tilt the backward lean already gives the line, so the lean counts twice. The ratings architect's trial: `r = roll*D - asin(l[2])` for the swing's `body()` calls only (`motion.py` twice, `fit.py`, `finish.py`), not the pitch's, then rerun `fit.py` and `finish.py`. It gave tilt 29, front upper arm 69 (study 70), back 40 (study 37), but the barrel then peaked at +36 ms and the front elbow jolted more (69 g, from 49), so the follow-through needs refitting. Nobody has repeated that trial yet. To look up in the dissertation: is `trunkLat` measured against the pelvis or the ground, and why does `fit.py` take half of it? If it can't be found, say so here.
2. **Front elbow drops too fast after contact.** Front upper arm from the ribs: 40 degrees at 50 ms and 23 at 80; the study has 58 and 51. Playing the swing faster explains only part (about 30 at 80 ms by the ratings architect's count). Fix 1 does not cure it.
3. **`check` tests the bare study curves, not the swing shown.** So "within one SD" in this log was said of the curves, not of the clip. Compare the shown swing (dials on) with the study, at the study's pace where speed matters, and print where the dials leave it on purpose. Add shoulder tilt and both upper arms, from landing to +120 ms. Do the same for the pitch: report only, change nothing (card 5).

**Keep:** hips before chest, and the weight shift (the owner: "Looking good", on the stick clip). Those were approved with the shoulder fault in the picture, so show them again after the fix.
**Next:** 1. Done: the fixes. 2. Shown, waiting for the verdict: a side and a three-quarter still at contact, old beside new, plus the stick clip. 3. No full render before their yes. 4. Tell the graphics architect the commit and the owner's words, then render, small fixes, log, stop. Different whole swings and deliveries are cards 4 and 5, in fresh sessions; deliveries need side-view photos of a few very different pitchers.

## Card 2c, look 1 and 2: the batter's stance after MLB's data (Dec 24, 2026; the owner: yes)
**The owner on the page (Dec 24, 2026, typed to the ratings architect, who passed it on):** "Looks fine tbh. Add the additional changes you want, though". The changes that follow are the architect's, in the part after this one.
On branch `claude/graphics-02c-stance`. Nothing is in `gold/`. The pitch was not touched. New code: `player/limits.py` (joint limits), `player/guard.py` (the body wins over the dials), `player/stance.py` (feet, hips and what the bat does at the ball), `tools/feet.py` (MLB's feet), `live/swing.html` (the page, old beside new). Changed: `motion.py`, `params.py`, `players.py`, `audit.py`, `tools/extremes.py`.

**Run it** (from `player/`): `python limits.py` · `python guard.py feet=43 crouch=6 kick=8` (asked and given) · `python motion.py check` · `python audit.py plain` · `python ../tools/extremes.py` (one word after it: `raw` = guard off, `every` = all pairs; several minutes on one processor) · `python compare.py OUT.mp4 motion_before motion plain` (the clip; `motion_before.py` is `motion.py` at bfbe7a0). From `live/`: `python export.py HEAD`, `python export_swing.py bfbe7a0`, `python pack.py OUT.html swing.html`.

**The card's question, answered: Savant places the hips in the stance, one second before the pitch leaves the hand.** Its page also holds the toes and heels of each of the 231 batter-sides at three moments (a second before release, release, contact). Its "contact ahead of the batter" equals the hips' depth in the box plus the contact point ahead of the plate, exactly, for every batter.
**What those feet say** (`tools/feet.py`, only sums printed): the middles of the feet are 42 in apart at contact, give or take 3, **almost whatever the stance** (one inch wider at the start is .14 in at contact). So the card's "the width shapes the landing" is hardly true in MLB: the width goes into how far the front foot steps. The front foot comes 5 in toward the plate and 16 in forward; the back foot is dragged 4 in forward and stands up on its toe. Met further out front means pulled more (.7 degrees an inch).

**Against the card** (plain batter):
| | Was | Now | MLB's middle |
|---|---|---|---|
| Feet apart, in | 24 | **30** | 30.1 |
| Open, degrees | 1 | **10** | 9.6 |
| Met ahead of the hips, in | 18 (stance) | **30.8** | 30.8 |
| Direction, to the pull side | 6 to 8 | **2.1** | 2 |
| Bat speed, mph; attack; tilt | 73; 10; 35 | 71.8; 10.2; 33.1 | 72; 10; 32.6 |

The bat meets the ball exactly. Random hitters, 1% / middle / 99% (guard on): bat speed 65 / 72 / 77, attack 2 / 10 / 16, direction -6 / 3 / 12, tilt 25 / 32 / 38, length 6.8 / 7.5 / 8.3 ft, feet 17 / 30 / 41, open 39 / 10 / 5 closed, met 22 / 32 / 39.

**The limits** (sources and numbers in `limits.py`, read from abstracts and search summaries, not whole papers): wrist 81, forearm 80, elbow 140, knee 140 (was 125), neck 81 (was 85), chest against hips 56. **No source found** for the ankle (50), the foot against the hips and the knee against its toe: kept from the first session. One clinical table's page (the CDC's) is blocked by this machine's network and was left alone.

**The guard** gives way in this order: bat wrap and bat angle; hands and elbows; kick; load; tilt; crouch; openness and stride; feet last. Then, if a body still can't do it, all looks together. Bat speed, attack angle, contact depth and direction never give way.
| `extremes.py`, broken | Card's day | Now, guard off | Now, guard on |
|---|---|---|---|
| One dial at an end | 2 of 30 | 1 of 40 | **0** of 42 |
| Two dials (120 by lot) | 51 of 420 | 5 of 120 | **0** of 120 |
| Every dial at an end | 155 of 250 | 46 of 60 | **0** of 60 |
| Random hitters | 13 of 250 | 14 of 60 | **0** of 60 |

The price: the guard changed something in 1, 14, 53 and 31 of them. Half the random hitters give up a little of a look, most often openness, crouch, tilt or stride (at most 27 degrees, 5.6, 6.9 degrees and 3.9 in); the ranges above are what is left and still fill nearly all of MLB's. The test looks every 40 ms, so something wrong for less than that can slip by, and "broken" means 10 degrees or an inch past a limit, as on the card's day.

**What meeting the ball further out front did to the study's angles at contact** (degrees, ours / study): front elbow 34 / 57, back elbow 62 / 82 (36 straighter at 20 ms after), back arm from the ribs 57 / 37, back knee 37 / 59 (34 straighter at 80 ms before), front knee 22 / 19, chest 77 / 73, hips 77 / 76. The hips' and chest's top speeds and the hips' lead are as the owner approved. The barrel is at 40, 70 and 72 mph 40, 20 and 0 ms before contact (was 48, 63, 73). Feet at contact: 60% of height by the toes, the study 42%, MLB's own feet between.
**Still wrong:** the plain batter's grip is a little past what an arm can do for 10 to 20 ms after contact (12 degrees, 8 let be); some made-to-type batters more (the leadoff type 16, its ankles 54 and 56 against 50); the kicker's front knee jolts once 170 ms before contact. The plain finish stays in a deep lunge; its front toe points up late, as before. Only `extremes.py`'s sample was tried, not every pair.
**Do hitters differ more?** Three made-to-type batters, mean distance between the same joints: 7.6 in in the stance (was 6.5), 6.8 in the load (6.6), 4.6 before contact (4.8), 3.7 at contact (3.1), 7.6 in the finish (7.5). So the stance and contact, yes; the load and finish hardly. That is card 4's job.

**Card 4, its first two parts:** tilt is a real dial (24 to 40 degrees) and turns the bat's path round the ball, speed and attack kept. A width that lasts past landing: MLB's feet say it doesn't, so what lasts is a `stride` dial (3 in for a usual hitter). The clock: only `early` (the stride 0.12 s early or late), **worked out from where MLB's front feet are at release, not timed**. When the load starts has no source, so it is left out. The set types (toe tap, no stride and the rest) are not started: each needs its own measured video first.

**Claude's defaults:** the hips stand 53% of the way to the front foot at contact; the body is a little more upright (lean 9 degrees less, chest turned 2 more, both set by eye against the measured numbers) to reach the ball further out; a limit is the group's mean plus one spread; the guard's order and what it lets be (`SLACK`); scatter of direction 3.8 degrees, stride 3.1 in, `early` .06 s; knee and reach also save themselves inside each pose; on the page, the plate moved to where the new feet put it, and six of 30 generated hitters picked to differ; `live/view.js` and `live/pack.py` taken from the pitching branch so the two merge.
**To merge with `claude/graphics-05-pitching`:** that branch moved the pitch out of `motion.py`; keep its pitch, and this branch's swing. Both add to this log in different places.

## After the owner's yes: grip, finish, the guard's price, ways of striding (Dec 24, 2026; shown on the same page, waiting for the owner)
The list and its order are the ratings architect's, not the owner's. Same branch. New code: `player/hold.py`, `tools/strides.py`. The pitch was not touched. `gold/` was not touched.

**1. The grip.** `hold.py` swings both elbows and turns the bat a little after the ball is gone, so both forearms can hold it. Nothing moves the bat before 8 ms after contact: bat speed 71.8, attack 10.2, direction 2.1, tilt 33.1, as before.
| Most degrees past what an arm can do (8 let be) | Before, back / front | Now |
|---|---|---|
| Plain | 7.2 / 14.8 | 5.8 / 6.4 |
| Slugger | 30.2 / 12.8 | 7.9 / 6.7 |
| Leadoff type | 8.9 / 15.3 | 8.4 / 5.5 |
| Kicker | 31.4 / 13.2 | 6.4 / 6.6 |

("Before" is this version without `hold.py`, looked at every 2.5 ms; the 30s are at the end, as a slugger's top hand is about to let go.) **Price:** the barrel stands up to 21 degrees higher than the study's 60 ms after contact, for about 60 ms.
**Ankles:** the heel comes up a little before the shin leans past the limit; the leadoff type is clean (was 54 and 56 of 50). **Knee jolt:** the kicker's front leg no longer straightens fully as it lands; 24 g (was 58).
`audit.py`: plain, leadoff type and kicker clean. Slugger: back arm 1.5 in into the ribs (1.4 let be), forearms 2.5 in apart (2.6), 20 ms each.

**2. The finish.** The hips come 9 in forward and up, the back toe drags after them, the front toe is down by 0.5 s (was 0.76). **By eye:** MLB's feet stop at contact and the study at 0.2 s. Three new dials: `settle` (how far the body rises), `hold` (how much later), `high` (hands). The hands' range follows the owner's stills; the other two have no source.
Mean distance between the same joints of three made-to-type batters, inches (approved version, then now): stance 7.6, 7.6; load 6.8, 6.5; 0.1 s before contact 4.6, 5.1; contact 3.7, 3.7; finish 7.6, **9.1**. **The load still hardly differs.**

**3. The guard's price:** 5 of 130 random hitters are trimmed (51 of 130 just before this step, counted the same way). What did it: the body goes to a ball met near or far (MLB's back feet slide .2 in further for each inch, r .39; how far the hips go is by judgement); hands keep off the face; dials linked as MLB's are (`LINK` in `params.py`: width with depth -.23, openness with depth .15, stride with depth .19, tilt with attack .32, each loose); and the guard leaves the grip to `hold.py`.

**4. Ways of striding** (`tools/strides.py`; card 4's set types as far as measured data goes). Each is the average of a tenth of MLB's 231 batter-sides, 23 of them:
| | Feet apart | Open | Front foot forward as the pitch leaves, MLB / ours | At contact, MLB / ours |
|---|---|---|---|---|
| Short step | 38 in | 7 | -2.1 / -2.1 | 4.6 / 4.6 |
| Long step | 22 in | 23 | 5.3 / 5.3 | 28.0 / 28.0 |
| Drawn back | 32 in | 9 | -9.1 / -9.1 | 13.3 / 13.4 |
| Out early | 25 in | 27 | 10.1 / 10.1 | 23.4 / 23.4 |

A new dial, `out`, sets where the front foot is as the pitch leaves. 250 random hitters against MLB, 1/50/99%: by release -11/0/12 (MLB -13/0/13), stride 0/17/35 (2/16/32). Hitters keep free dials; the types are only names for corners. **How high the foot goes is not in the data**, so all types lift it alike.
**Leg kick, toe tap, no stride: left out, no source.** CMU's motion library was down all session (error 503, several tries), so its terms could not be read and nothing was taken. Another library that lists CMU's swing is outside this session's network. No study was found that times a kick against a tap.
**Clips that would open them:** one hitter each with (a) a high leg kick, (b) a toe tap, (c) no stride; filmed from the side, level with the belt, camera still; from a second before the pitch leaves until the finish has stopped; 120 frames a second or more, or slow motion with its rate known; whole body and both feet in view. A second one from behind the plate helps.

**`extremes.py`, every new dial in, guard on:** 0 of 50 with one dial at an end, 0 of 120 pairs (by lot), 0 of 60 with every dial at an end, 0 of 60 random hitters. The guard changed 0, 2, 35 and **2** of them (1, 14, 53 and 31 before). Random hitters, 1/50/99%: bat speed 65/71/78, attack 3/11/18, direction -7/2/11, tilt 24/32/40, length 6.7/7.4/8.5 ft, feet 18/29/43, open 44/10/-4, met 24/32/39. It looks every 40 ms, as before.

**Claude's defaults:** everything above marked by eye or by judgement; the spread of the finish dials; `early` cut to .03 s because `out` now carries the measured part; the page's "before" is the version the owner said yes to (9d62914).
**Still wrong:** the load differs little; no leg kick, toe tap or no stride with a source; the raised barrel after contact; two-handed finishes with the hands highest pass the grip limit by 2 degrees for 80 ms.

## Hand-over from the first player session (Dec 23, 2026), for cards 3, 4 and 5
**The owner's words, in order:** "swings and stance vary wildly player to player, as well as how the player himself looks"; "We need to facilitate that"; "Im opposed to just going off your general memory"; "there's no 'load' step ... There's an unnatural wait after the foot touches the ground, when the motions should be fluid. The lower body is separated from the upper, until that is translated to torso torque"; "The joints are a bit weird in the swings finish btw"; "Ideally these models would be compatible with the engine, like toggling stance and lift angle".
**Blender:** no program to install: `python3.13 -m venv v; v/bin/pip install bpy==5.3.1 numpy scipy pillow scikit-image` in a scratch folder. It runs on the processor; set `OMP_NUM_THREADS=1` and run four at once (`--part=0/4` to `3/4` with `--threads=1`): about 16 draft frames a minute.
**Commands** (from `player/`, with that python):
| Script | Does |
|---|---|
| `fit.py`, then `finish.py` | rebuild `swing_fit.json` (seconds) and `swing_finish.json` (about 2 minutes). Keep the old files: `motion.py` cannot load without `swing_fit.json`. Never pipe them into `head`: it kills the write |
| `motion.py check` | reach, foot slide, speeds, ours against the published numbers, and a table that finds dead moments |
| `motion.py sticks OUT.png swing side .035 crouch=6 kick=15` | stick figures from side, front, back or top, with any dial |
| `audit.py [who]` | what a body cannot do, every 10 ms of a swing. **Run it before every render** |
| `joints.py`, `lineup.py`, `dials.py` | the follow-through's joints; three players side by side; do the dials do what they say |
| `player.py OUT.png swing --t=0 --who=kicker --cam=three` | a still. `--cam=side,front,back,three,glove`; `--size`, `--samples`, `--fine` for quality |
| `player.py DIR/f.png swing --clip --part=0/4 --cam=three --size=480x540 --samples=8 --threads=1` | one quarter of a clip's frames; then `clip.py DIR OUT.mp4 480:540 900 1050` |

**What the owner's photos showed** (stills from five hitters; read off the pictures by eye, so good to about 5%; H is helmet top to ground in the stance or at the leg lift; no scale or clock in them, so they give shapes and order, not speeds):
| | A: right-handed, side | B: right-handed, very tall, side and behind | C: right-handed, upright, side | D: left-handed, side | E: right-handed, catcher's view |
|---|---|---|---|---|---|
| Feet apart, stance | about 32 in on our player | .49 H | .27 H | not shown | open, then closes |
| Front foot in the leg lift | up 5 in, drawn back 8 to 10 in | up .08 H, drawn back .10 H | up .05, then .10 H, little drawing back | on its toe, then up a little; feet .33 H apart | small lift, toe turned in |
| Feet apart, landing | about 43 in | .55 H | .57 H | .65 H | - |
| Hands in the load | 26 in above the belt, down to 14, up to 21 | back by .18 H, staying shoulder high | from the chest back to the shoulder | high, by the ear, drifting back | high by the helmet, down, then up again |
| Bat in the load | - | from near upright to about 40 degrees, tip over the helmet | from upright to about 55 degrees | about 40 degrees, tip over the helmet | upright, then tipped toward the pitcher |
| Lean back | 15 at landing, 18 at contact, 31 after | about 30 just after contact | about 8 near contact, 16 after | about 22 in the finish | - |
| Belt | down 4 in, then forward 12 | stays level | stays level | drops .15 H; the back knee almost touches the ground | - |
| Finish | two hands, bat level behind | two hands high, bat up behind the helmet | the top hand lets go late, above the helmet; front arm nearly straight behind, bat just below level | two hands by the front shoulder, bat over the helmet | chest to the pitcher, two hands high |
In all of them the back heel ends straight up and the hips open while the shoulders are still closed; in A, C and D the front toe lifts off the ground after contact (ours does too, since the second clip).
**Tried and dropped:** differentiating the study's angle graphs (noisy; its speed graphs are integrated instead); one solver for the whole hand path (slow; moment by moment works); planting the whole front foot at the toe's touch (the dead wait); fading elbow directions by eye in the finish (an arm through the chest); weighting the jersey's cloth over the sleeve's to hide coloured patches (it was the bare arm poking through).
**Doors that are shut:** Driveline's open recordings (attaching them was refused), the medical library (a human check), Wikimedia's files (too many requests). Do not go round them. Baseball Savant's CSV downloads work.
**The owner on the second clip (Dec 23, 2026):** "fix the front toe and the leg hang. Most importantly, the arms are overlapped at an inhuman angle at the finish. Also, for the middle one in the trio, is he tilted or does he actually somehow get taller after the swing?" Then: "check for additional realism fixes in the meantime". It did get taller: the crouch faded out during the swing.
**Fixed after it:** the two-hand finish keeps the arms side by side (the chest stops 18 degrees sooner and the bat goes back over the front shoulder); the front toe lifts 20 degrees with the heel planted; the leg lift does not pause; the crouch stays. And from `audit.py`, a new check of every 10 ms (parts passing through each other, joint limits, jolts, balance): the bat went through the helmet in the stance and load of every batter (now it slides round, `clear()`); the hands load farther back; the high kick folded the knee to 150 degrees (the kick dial now stops at 8); the front wrist bent to 99 degrees after contact (now under 77: the wrist may cock along the bat); the front elbow jolted; the body straightened too early (it now stays bent over the plate through contact, after the behind and catcher's-view stills); a small waggle before the pitch and a settling after the finish (both by eye).
**The owner on the third clip (Dec 23, 2026):** "The finish. Its unnatural, the arms criss-cross and the wrists would break in a real person. Push back if necessary". They were right: the wrist check measured only how far the hand bent, not what the forearm had to twist to hold the bat (about 150 degrees just after contact; a real one stops near 80 to 90).
**Fixed after it:** `motion.py` `anatomy()` now splits every grip into forearm twist, tilt along the bat and palm bend, and `finish.py` keeps them within about 70, 52 (22 the other way) and 40 degrees. Both elbows fold **down** after contact and end up out front, the hands go back by the front shoulder, the bat lies down the back, and the forearms run side by side. The bat still follows the study's measured path to about 0.2 s. Elbow directions are carried over from the plain player's arms to each player's own (`pole()`), which removed the croucher's elbow jolt (321 to 63 g in `audit.py`).
**Tried and dropped:** side-by-side arms by limits on the upper arms alone (the front hand folded back 60 degrees under the bat); letting the limits act from contact itself (it cost 2 mph of bat speed).
**Known:** for about 0.03 to 0.06 s after contact, while the arms are nearly straight, the twist number is still past its limit (up to 167 front, 129 back); a straight arm also rolls at the shoulder, which the number does not count, and the elbow is then under 2 in from the straight line.
**More load, and the hips ahead of the chest (Dec 23, 2026, sketch shown, waiting for the owner's yes):** the owner, through the architect: "The swing still needs some more work though. I told it the finish is weird, and afterwards I think we need to add a bit of load before the swing and leg- upper body separation."
Two new dials: `gather` (how far hips, chest and hands wind up) and `sep` (how far the hips run ahead of the chest). Plain player, hips ahead of chest: 33 degrees 150 ms before contact (was 16), 48 at most, at -90 ms (was 28). **Sources:** Morishita, Yanai and Hirano, "A New Approach for Assessing Kinematics of Torso Twist in Baseball Batting" (ISBS, ojs.ub.uni-konstanz.de/cpa/article/view/4508; two college hitters off a tee, one plotted): the hips start about 0.1 s before the front foot lands, the shoulders are about 40 degrees behind at landing and 53 at most, 0.12 s before contact. Welch 1995, as quoted by a 2015 ISBS paper: 33 at most. The Miami study's averages, which the rest of the swing follows: about 17. **So this is outside that study's average, on purpose (the owner's eye), and between the other two.** The chest then peaks near 1,470 degrees a second (1,007 to 1,165 measured in the college hitters, 937 in Welch): faster than any source, because the lab motion is also sped up to big-league bat speed.
The hands travel about 18 in back from the hips' middle in the load (was 13; about 14 in hitter B's stills). `check` still compares the plain motion without these dials.
**After the architect's review (Dec 23, 2026):** the hips now run early on their own measured track instead of getting a bump that was taken back, and the chest lets go sooner. Plain player: hips peak 850 degrees a second at -90 ms, chest 1,314 at -30 (was 1,468); gap 23 at -150 ms, 53 at most at -70. The order is right (hips, then chest); the chest is still faster than the measured 1,165.
`strain()` is the honest grip number: degrees from the nearest way an arm could hold the bat (forearm 80 either way, up to 60 more at the shoulder when the arm is nearly straight, bat tilted -25 to 55 against the forearm). It was 38 past the limit after contact; now 21 at most for the plain player (18, 17, 18 for the others), for about 50 ms, 0 after 0.1 s. The front elbow is still bent 40 degrees there; a straighter arm would close most of it.
The finish settles: toe down, body up. The bat stays off the croucher's spine (bat dial 34 to 14). The ranges in `from_engine` are narrower: 60 random hitters checked for the back wrist in the load.
**Separation at landing (Dec 23, 2026; the owner, through the architect: "Apply these fixes. Lets work on separation around foot landing."; the owner on the stick clip: "Looking good! Might add a bit of weight shift during the swing? But it looks pretty good rn."):** the hips run up to 0.1 s early on their measured track and hand that back slowly from -260 ms, so they do not brake before contact. Plain player: 41 degrees at -150 ms as the front foot lands (33 before), 54 at most at -100 ms: Morishita's plotted hitter has about 40 and 53. Hips fastest near -165 ms (577 degrees a second, about 300 still at contact), chest 1,309 at -30 in the body's own twist (their fastest is 1,165). `sep` is .95 for the slugger, .9 for the kicker, .55 to 1 for engine players. `audit.py`: the chest-twist limit is now 56 (was 50, a guess), after the same source; the front arm may come within 5.3 in of the head's middle (was 6), because the chin meets the shoulder in a load.
`compare.py` makes the before-and-after stick clip and stops for a moment as the foot lands.
**Weight shift (the owner's wish above):** a `shift` dial: the body, hands and contact point drive 3.5 in further forward between landing and contact, over a stride 2.2 in longer, and the light back foot follows 2 in. The hips are now 58% of the way from the back foot to the front one at contact (was 52), and the head no longer drifts back before contact. Source for the direction: the Miami study and Welch 1995 as it quotes them (front foot about 64 to 84% of body weight at contact, back foot 15 to 16; 130% at the front foot's peak). **The amount is by eye:** a force plate does not say how many inches. The front leg is braced as measured (17 degrees of knee bend at contact, 18 +-4).
**The forearms just after contact, second look:** a straighter front arm was the wrong cure: the study's front elbow stays at 43 degrees or more there. The bat runs nearly in line with the front forearm at that moment (about 71 and 75 degrees off square in the owner's stills of two hitters, read by eye off flat pictures), so the tilt limit is 72 now (55 was a guess). The elbows follow the study's own bends to about 0.13 s (within 5 degrees), so the arms stay long before they fold. What is left over the limit: 11 to 20 degrees on the front hand for about 40 ms, 14.5 on the kicker's back hand. Part of the drop from 21 comes from the new limit, not from a new pose.
**The finish:** it starts folding a little later, the toe comes down and the body rises.
`balance.py` prints the hips' place between the feet.
**Still wrong, all together:** one contact point for every pitch; no fingers or face to speak of; shoes and chest letters are plain; the back wrist sits at about 75 degrees in some stances; the neck turns to 89 degrees at landing (a real one stops near 80 to 90). The pitcher: back foot slides 1.5 in, the leg lift hangs, the chest peaks 52 ms after the hips, everything before the front foot lands is by eye, and it needs reference photos first; `audit.py` does not cover the pitch yet. Most style dials fade out before contact, so players share one swing and one delivery underneath (the architect measured 1.7 in between players at contact, 0.0 before the pitcher's front foot lands).
**For new base motions:** `finish.py` is the pattern to copy: soft limits on every joint, weak pulls toward the reference, and smoothness, solved for a whole stretch of time at once.

## Card 5, look 0: how pitchers move (paused Dec 23, 2026, on the architect's word, to save usage)
**Where it stands:** the clips are measured and the plan is below. **No motion is changed yet**, nothing has been shown, and there is no verdict from the owner. The owner attached all six clips in this session, which is the one to go on.

**How the clips were measured:** a body finder (MediaPipe Pose, heavy) on Sale, Yamamoto and Verlander, 15 frames a second of the recording; the side view only, the planted foot held still, sized so that nose to ankle is 64 in. Good to about 2 to 3 in and 5 to 10 degrees; within about 50 ms of release and in the finish single values jump, because left and right get swapped. Glasnow, Rogers and Gore were run through the finder too, but their numbers are not worked out. The frames and joint tracks stay out of the repository.

**The slow-down:** front foot landing and release picked by eye, to about 0.1 s of the recording; divided by 0.145 s (the time from front foot contact to release given in a review article, seen only in a search result's quote, which does not say who was measured).
| | lands, s in the clip | release | slowed |
|---|---|---|---|
| Sale | 11.15 | 12.72 | 10.8 times |
| Yamamoto | 11.50 | 12.78 | 8.8 times |
| Verlander | 11.55 | 13.40 | 12.8 times |

So every time below rests on that 0.145 s and on those three being ordinary in it.

**What the three share, lowest to highest, beside ours** (inches from the back ankle, forward or up; ms from release; `?` means the finder was not to be trusted there):
| | -800 | -600 | -500 | -400 | -300 | -200 | -145 | 0 | +100 | +200 | +400 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hips forward | 0 to 6 | 6 to 8 | 9 to 10 | 10 to 15 | 17 to 21 | 24 to 28 | 29 to 35 | 34 to 42 | 43 to 49 | 48 to 55 | 54 to 62 |
| ours | 1 | 8 | 15 | 21 | 27 | 34 | 37 | 43 | 47 | 49 | 50 |
| hips up | 34 to 35 | 34 to 37 | 32 to 35 | 26 to 31 | 24 to 26 | 19 to 23 | 18 to 22 | 23 to 27 ? | 25 to 31 | 24 to 32 | 30 to 34 |
| ours | 32 | 30 | 28 | 25 | 23 | 21 | 20 | 23 | 25 | 27 | 27 |
| front ankle forward | -2 to 3 | -8 to 7 | -7 to 7 | 3 to 18 | 24 to 41 | 44 to 57 | 51 to 62 | planted | | | |
| ours | 8 | 21 | 30 | 40 | 51 | 58 | 59 | | | | |
| front ankle up | 8 to 23 | 7 to 34 | 4 to 24 | 0 to 8 | 1 to 3 | -2 to 3 | down | | | | |
| ours | 26 | 13 | 7 | 2 | -2 | -5 | -6 | | | | |
| back ankle forward | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 4 | 11 to 22 | 16 to 22 | 20 to 47 | 51 to 88 |
| ours | 0 | 0 | 0 | -1 | -1 | 2 | 6 | 20 | 28 | 39 | 49 |
| back ankle up | 0 | 0 | 0 | 0 | 0 | 0 | -1 to 2 | 8 to 9 ? | 14 to 20 | 9 to 35 | 6 to 22 |
| ours | 0 | 0 | 0 | 1 | 2 | 3 | 3 | 4 | 8 | 14 | 8 |
| body leans to the plate, degrees | -5 to -1 | -7 to 3 | -10 to -1 | -16 to -5 | -23 to -11 | -17 to -7 | -13 to -1 | 25 to 36 ? | 31 to 49 | 23 to 44 | 15 to 48 |
| ours | -5 | -5 | -6 | -6 | -6 | -3 | -1 | 34 | 52 | 56 | 55 |
| nose above the shoulders' middle | 7 | 6 to 7 | 6 to 8 | 6 to 9 | 5 to 8 | 2 to 7 | 3 to 7 | 3 ? | 0 to 4 | 2 to 3 | 2 to 5 |
| ours | 9 | 9 | 9 | 9 | 9 | 9 | 9 | 8 | 7 | 7 | 7 |

**What that says is wrong with ours:**
- **The leg:** theirs is at the top about 600 to 720 ms before release, about half a second before landing, and is already climbing or falling either side. Ours tops out at -1,050 and hangs, 0.9 s before landing.
- **The stride:** their front foot stays back under the body until about -450, then swings late and fast, low over the ground from -300. Ours reaches out steadily from -900 and is 10 to 30 in ahead of theirs at -500 to -300.
- **The hips:** theirs start later, speed up into the landing and keep going after release (54 to 62 in at +400). Ours lead by about 5 in too early, then stop at 50.
- **The body:** theirs tips back 11 to 23 degrees at -300 as the hips go, and comes up again to about 15 by +500. Ours hardly tips back (6) and stays bent (52).
- **The back leg:** theirs drags, flies up 20 to 35 in, then passes the front foot and lands about 72 to 85 in out. Ours lifts 14 and stops at 51.
- **The neck:** their head comes down and forward as the arm comes through; ours stays propped 7 to 8 in above the shoulders. That is a second neck fault, beside the 120-degree turn.
- **The hands:** for two of the three they rise with the knee (from 16 in below the shoulders to about 5) and part near -550. Ours part at about -740.

**Sources found for the check:** hips turn fastest at 28 to 35% of the time from landing to release and the chest at 47 to 53% (Fortenbaugh, Fleisig and Andrews 2009, from a search result's quote, page not opened): about -100 and -72 ms, so near 28 ms apart, not the 13 of the young pitchers. Neck turn on young players, measured off the mound: about 75 to 78 degrees to one side (search result's quote). Neck bending back, professional pitchers: 69 +-11 (same). No study of the neck during a pitch was found. Published pelvis turn at landing in 157 professionals: 53 +-7 or 72 +-7 for the open and closed groups, stride 81 or 77% of height, front knee 49 or 47 degrees (PMC9720809, read in part); its zero is not ours, so don't mix them.

**The shoulder line at release** (16 drawn, key 6): the key looks like the wrong one, not the drawing. Our body leans 22 degrees to the glove side there (Fleisig 23 +-10); with the chest facing the plate, shoulders square to the spine tilt about as much. Squaring them should also bring the throwing arm from 101 back to its 95. Not tried yet.

**Next, in order (Claude's plan, nothing here is the owner's):**
1. Move the shared skeleton (bone lengths, `tr`, `ik`, `foot`, `body`, `legs`, `step`) to `skeleton.py`; the pitch goes to `pitching.py`; `motion.py` imports it back, so `motion.pitch(t, ...)`, `PI`, `ground`, `MOVES` and `live/export.py` keep working, and `python motion.py check` prints the same swing.
2. `audit_pitch.py`: the pitch as drawn against the studies, the table above and the joint limits (neck, knees, elbow, twist, sliding feet, jolts, moments when everything stops).
3. New keys from the middle of the table. Start from a sideways set, feet about 13 in apart, since Sale and Verlander both start side-on in their clips and none of the three shows a plain rocker step square to the plate. Leg up from -1,050, top -660, landing -145, back foot down at about +500.
4. The neck: head turn from the chest held to about 75 degrees with the eyes doing the rest; chin down and forward through release.
5. The elbow: spread the straightening over more time after release (30 degrees at 0, about 22 at +15 ms) and keep the lay-back under 180.
6. A moving stick figure, old beside new, true speed and slowed; look hard; then the owner.

## Card 5, look 0: the plain delivery put right (Dec 23, 2026; shown, waiting for the owner)
**Given:** the pitcher on the live body, old beside new, true speed and slowed, on a private page of its own (link in the owner's chat), made by `python live/pack.py OUT.html pitch.html`.
**Files:** `player/skeleton.py` (what swing and pitch share), `player/pitching.py` (the pitch), `player/audit_pitch.py` (its check, as drawn: `python audit_pitch.py [older folder] [slot=22 kick=6]`). `motion.pitch(t, ...)` works as before, but starts at -1.75 s, not -2.9. `live/export.py [commit] [older commit]` writes `motion-data.js` and `pitch-before.js`. The swing's lines of `motion.py check` and its tables on the page are the same to the last digit.
**The 0.145 s from landing to release now has a source:** Dillman 1993, 29 elite college and professional pitchers, .145 +-.015 s (the mean from the abstract, the spread from a summary; both as quoted in a search).

| As drawn | before | now | aim |
|---|---|---|---|
| neck turned from the chest, most | 120 | under 80 | 80 at most (Claude's default; about 75 to 78 to a side measured on young players) |
| front foot within 1 in of its top | 320 ms | 70 ms | keep moving |
| top of the leg lift | -1,050 ms | -640 | -600 to -720, clips |
| back foot slides while planted | 2.5 in | 0 | 0 |
| hips fastest, chest fastest, ms | -128, about -76 round its own axis | -106, -60 | about -99, -72 (Fortenbaugh 2009) |
| shoulder line at release, glove side down | 16 | 23 | 23 +-10, square to a body leaning as in Fleisig |
| elbow opens fastest, deg/s | 2,560 | 2,220 | 2,450 +-250 (Fleisig) |
| most lay-back | 182 | 177 | 181 +-8, and under 180 for the shirt |
| front knee in the lift, back knee after release | 152, 132 | both under 125 | 125 |
| arm angle; release up, out | 37; 5.7 ft, 5.5 ft | 39; 5.8, 5.3 | MLB median 39; 5.7, 6.5 |
**Against the three clips:** the hips, feet, lean, nose and glove rows are inside the spans or within 3 in and 6 degrees of them, but for the glove at +100 ms (7 in too far forward).
**Claude's defaults:** the sideways start; hips and chest turn 20 to 28 degrees away in the leg lift, the foot's path to the side and the steps after +.5 s are by eye (a side view cannot show them); the head turns 74 degrees at most and the eyes do the rest; after release the head reaches forward less than the clips' numbers ask, because on the body it looked like a turtle.
**Still off:** stride 79% of height (83 +-4, about one spread short); release 5.3 ft out, a foot short of the MLB median; the chest's fastest turn about 12 ms late; the old pitch on the page starts in mid leg lift, because its clock was longer; the slugger's sock jerks about 1 in for a moment as the leg lifts (not looked at); the kicker's front knee touches 125.6. Not tried on a phone.
**The owner said:** "Feels like the timing is a bit off for load, and upper body- lower body separation is a bit weak. Lets check the source material again, and review for general errors and issues. Is this is all toggleable?"

## Card 5, look 0, second go: load and separation (Dec 24, 2026; shown, waiting for the owner)
**What the clips showed next to ours, same moments:** the hands parted and the hips sank about 80 ms too soon; all three real ones fold over at the waist by some 25 to 35 degrees through the load (read from how much shorter the trunk looks from the side, so rough), ours 5; the chest began to open too early in the stride, so the twist did not show, though its peak was near the studies'.
| As drawn | first go | now | aim |
|---|---|---|---|
| hands part | from -620 ms, done -420 | -540, -350 | clips: about -650 to -350 |
| fold at the waist in the load | 5 deg | 28 | clips 25 to 35 |
| hips against chest at landing | 48 deg | 54 | professionals 50 +-12 at foot contact (from a search result's quote, paper not read) |
| most twist | 50 | 55 | limit 60 |
| hips, chest fastest, ms | -106, -60 | -102, -56 | -99 +-8, -72 +-8 |
| chest fastest, deg/s, round the spine | not noted | 1,020 | 911 +-97 |
**New dials** in `PITCH_STYLE`: `load` (seconds later or sooner), `fold` (degrees), `sep` (degrees), beside `slot` and `kick`. The page has a switch for each of the three; off puts that one back to about the first go. `live/export.py` writes the mixes to `live/pitch-switches.js`. "Before" on the page is now the first go (7c4dc64).
**Checked:** nothing a body cannot do on the new plain pitch; back foot still; the swing's lines of `motion.py check` unchanged. With load and fold both switched off the shins pass 3.7 in apart for 40 ms (limit 4.2): only in that comparison.
**Still off:** stride 79% of height (83 +-4), release 5.3 ft out (MLB median 6.5), chest's fastest turn 16 ms late, glove at +100 ms 6 in too far forward. The twist's shape before landing is by eye: a side view cannot measure it.
**The owner said:** "Yes, better. Lets fix the other issues, using our source material. Leg glitches into glove arm rn btw"

## Card 5, look 0, third go: the leftovers (Dec 24, 2026; shown, waiting for the owner)
**The leg in the glove arm:** the fold had carried the hands down, so thigh and glove ran through each other from -720 to -550 ms, and the glove met the knee at -430. In the clips the hands ride 4 to 6 in under the shoulders at the top of the lift; ours rode 9 to 10. They now ride there, the glove goes forward over the knee, and `over` in `pitching.py` lifts the hands off a higher knee by itself. `audit_pitch.py` has two new lines for it (front leg against forearms, against the glove). Also found: the glove's pocket faced away from the chest with the ball poking through; it now faces the chest with the hand in it (`live/export.py`, `palms`).
| As drawn | second go | now | aim |
|---|---|---|---|
| stride, % of height | 79 | 83 | 83 +-4 (Fleisig) |
| release out, up; arm angle | 5.3, 5.8 ft; 39 | 5.8, 5.6; 37 | MLB median 6.5, 5.7; 39. The over-the-top reference reads 6.0 |
| front knee bend at landing | 37 | 48 | 45 +-9 |
| chest fastest | 1,020 deg/s at -56 ms | 985 at -68 | 911 +-97 at -72 +-8 |
| glove wrist against the shoulders at +100 ms | 8 in behind | 12 | clips 14 to 15 |
**Checked:** every study row inside its spread, nothing a body cannot do, no foot slides, the swing unchanged. **Still off:** hips at release 4 in past the clips' furthest, back foot 4 in at +100 ms (both came with the stride). Release is 0.7 ft short of the MLB median: a taller or longer delivery is what gets there, so that belongs to the types. With `load` switched off the leg and glove come within a quarter inch of the limit and the elbow 1 degree past it (comparison only); `kick=6` and more still brings the leg within 3.3 in of a forearm (limit 4.4): to solve in the high kick type.
**The owner said:** "Yup! Thx bud" (to starting the six on this base), then "Oh wait I missed smth, the hand is at a weird angle at and after release." and "Do this later lol unless.you deem otherwise". Done first, because all six share it.
**The hand:** the palm's direction had stuck at the moment of release, so it rolled up; the throwing hand was modelled as a left one (thumb on the wrong side); the fingers stayed round a ball that was gone. Now the forearm turns over after release (palm out, thumb down), then the hand hangs loose; two shapes, holding and empty (`live/figure.js`, `live/export.py`). That it turns over is from the clips; how far (100 degrees) is by eye: two papers disagree on the moment of release itself, and no number for after it was found.

## Card 5, looks 1 and 2: six kinds of delivery (Dec 24, 2026; shown, waiting for the owner)
**Given:** a private page (link in the owner's chat; `python live/pack.py OUT.html kinds.html`): all six as moving stick figures, and each on the live body.
**Files:** `player/deliveries.py` (the six), `pitch(t, kind='quick', ...)`, a new dial `reach` (inches longer stride and further release), `player/distinct_pitch.py` (how far apart they are), `live/kinds.html`, `live/pitch-kinds.js`.
**Clips timed since:** Glasnow lands 10.0 s, releases 12.25 (slowed 15.5x); Rogers 7.75, 9.45 (11.7x); Gore about 16.8, 17.95 (about 8x), read off frames for rhythm and shape only. All three by eye, so rougher than the first three.
| Kind | What it has of its own | arm angle | out, up (ft) | learned mostly from |
|---|---|---|---|---|
| High kick | leg swings up long and folds in, hands go over the head with it | 47 | 6.1, 5.9 | Gore |
| Quick | foot hardly up, hands part early, both arms wide | 35 | 5.65, 5.6 | Yamamoto |
| Low arm | early knee, foot skims out, body tips back, arm low | 10 | 5.8, 4.6 | Sale |
| Over the top | big late knee, hands wait at the chin, glove high, folds right over | 58 | 6.0, 6.1 | Verlander |
| Long and low | from the stretch, body already going, long stride, low hips | 46 | 6.7, 5.5 | Glasnow |
| Submarine | folds over before landing, arm up behind, sweeps under | -50 | 5.2, 1.9 | Rogers |
**Checked:** `audit_pitch.py kind=...`: nothing a body cannot do on any, but for legs .5 in out of reach for a moment on the quick one. Apart, mean over joints: 6.7 in at -400 ms, 7.7 at landing; closest pair 3.5 and 2.5 in. The plain pitch and the swing are unchanged.
**Claude's defaults:** no "turned away from the plate" kind (the card suggested it): none of the six clips shows it from an angle that measures it. The stretch is inside Long and low. The arm angles and distances asked for are rounded and moved off the real pitchers'. Everything toward the camera is by eye.
**Past the studies on purpose:** Long and low strides 91% of height (83 +-4); the submarine's trunk and shoulder line, for which no study was found. **Still off:** release distances run under MLB's middle (6.5) but for Long and low.
**Found after showing it (Dec 24):** the arm angles and release distances above were picked here, but the shared page gives them to the engine (`docs/overhaul/player-model.md`, rules 1 and 3). `player/engine_check.py` puts each kind beside `B3.tune.releaseOf` at the same angle and Extension. Height is off by up to 7 in (long and low 5.50 ft against 6.07; over the top 6.10 against 6.42; high kick 5.88 against 6.10), and three or four kinds let go about half a foot nearer the middle of the rubber (over the top .5 against 1.2). The card's bar is one inch. Five of six reach less far than MLB's middle; quick (5.65) is under the engine's 5th percentile (5.77). The submarine's -50 can't be made by the engine (its lowest is -18), which the card already says. An outside review by the ratings architect is asked for, at the owner's request.
**The owner said:** to the graphics architect, asked whether the six should get different finishes: "Ok."; to the ratings architect, shown its review in plain words: "Yea, tell both that chat and the graphics architect". Both are a yes to the fixes below, not to the six as finished.

## Card 5, looks 1 and 2, second go: after the outside review (Dec 24, 2026; waiting for the owner)
**The review** (ratings architect, on fb84db9, with 1,700 MLB pitcher-seasons 2024-26): five believable with changes, the submarine for show only; one shared ending; releases short and too near the middle of the rubber; stretch versions missing. Its split is now the rule here: **a kind holds leg lift, tempo with nobody on, arm path, posture and finish; the engine holds arm angle, Extension, height and side.**
1. **Why the release was short:** not the stride. Rubber to front ankle is 85% of height here and 87 +-5 in Fleisig's thesis (its 75 +-4 is ankle to ankle at landing; both seen in a search result, not opened). The hand was too far back over the front foot: 6 in past the ankle at release, against roughly 10 to 15 in the Sale, Yamamoto and Verlander clips (by eye, blurred). The chest still had 5 degrees to turn and the forearm lagged (its lay-back at release, 137 degrees, never had a source; now 122, by eye). Plain pitch: 5.8 to 6.3 ft out (engine's middle 6.48), every study row but the chest's timing (-64 ms, -72 +-8) inside its spread. **This changes the plain pitch the owner said yes to**, from 60 ms before release to 100 after.
2. **Side and the engine's release:** `player/engine_fit.py` turns the engine's four numbers into four dials: slot, reach, `high`, `rub` (where on the rubber; up to 7 in, the rest by stepping across, by eye). Angle within 0.1 degree, out and side within 0.1 in. **Height is not met for high arms:** low by 0 (low arm), 1 (quick), 3 (high kick), 5 (over the top) and 5 in (long and low). The engine has one shoulder height for all and this body is 6 ft 2; forcing it stood the pitcher on a straight front leg. Closing it needs taller pitchers: the owner's open question 3 in player-model.md.
3. **Six endings, each from its own clip:** high kick stays bent, back leg floating up behind, down late; quick pops up straight, arm toward the plate; low arm walks through, glove flung up behind, hands meet at the chest; over the top folds flat, the leg sweeps round at hip height; long and low falls to the glove side, knee whipping round, arms wide; submarine stays crouched, feet level. Mean difference at +400 ms 15 in (was about 5), closest pair 7 (was about 2). By eye: everything toward the camera, all of Gore's.
4. **Runner on** (`clock=`): first move to release in the engine's 1.05 s (`B3.tune.STEAL.delivery`; drawn within 40 ms). The last .4 s are the same; before that it plays faster and the leg and hands go up less in the same measure (Claude's default, no source: tempo and leg lift are not in public data). High kick 47 in to 23. A slide step needs only a smaller number.
**The page's pitchers** (Claude's default, spread over MLB): 46 degrees and 6.6 ft; 38, 6.2; 12, 6.4; 56, 6.3; 42, 7.0.
**Still off:** legs .3 to .5 in out of reach for moments on three kinds; with a runner on, low arm's calves graze for 50 ms; over the top and long and low still end most alike; chest leans 34 to 41 degrees to the glove side on high arms (study 23 +-10). Nothing more is to be done on the submarine.
**The owner said:** (waiting)

## 2c and 5 merged (Dec 24, 2026)
5's pitch (`pitching.py`, `skeleton.py`), 2c's swing (`motion.py` and its new files), both logs. `motion-data.js` made again from the merged code: every player's swing equals 2c's and every pitch equals 5's, to the last digit. `motion.py check` (its swing part), `audit.py`, `distinct_pitch.py` and `engine_check.py` print the same as on their own branches. `audit_pitch.py`: plain, low arm and submarine clean; a leg .3 to .5 in out of reach for moments on the other four, as already noted under "Still off". `extremes.py` on the merged code: 0 broken of 290, the guard changed 0, 2, 35 and 2, as in 2c's own run (518 s on one processor).
**One page:** `live/all.html` (`python live/pack.py OUT.html all.html`): batters and pitchers on the body, the six as stick figures, bases empty or a runner on, and what still waits for the owner's verdict.
