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
**Checked:** 15 different batters: no elbow past 130 degrees, legs reach the ground (worst .8 inch short, the high kicker), all through the same ball; in 40 more, bat speed landed within 2.5 mph and attack angle within 2.4 degrees of what was asked. The plain swing at the study's own pace is within one standard deviation of it on every number but one (the bat's peak, 4 ms late).
**Still off:** every swing meets the ball in one spot (pitch location is not a dial yet); the pitcher's chest peaks about 50 ms after the hips (about 13 in one study of young pitchers).
**Tried for more:** Wikimedia turned away most searches (too many requests); the Welch 1995 page refused; Driveline's open recordings could not be attached. Reference files stay out of the repository.
**Next:** the owner's verdict on the swing clip. Then this session ends; the order of work is now `map.md` and `cards/` on the architect's branch.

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
**Still wrong, all together:** one contact point for every pitch; no fingers or face to speak of; shoes and chest letters are plain; the back wrist sits at about 75 degrees in some stances; the neck turns to 89 degrees at landing (a real one stops near 80 to 90). The pitcher: back foot slides 1.5 in, the leg lift hangs, the chest peaks 52 ms after the hips, everything before the front foot lands is by eye, and it needs reference photos first; `audit.py` does not cover the pitch yet. Most style dials fade out before contact, so players share one swing and one delivery underneath (the architect measured 1.7 in between players at contact, 0.0 before the pitcher's front foot lands).
**For new base motions:** `finish.py` is the pattern to copy: soft limits on every joint, weak pulls toward the reference, and smoothness, solved for a whole stretch of time at once.
