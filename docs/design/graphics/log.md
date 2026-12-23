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
**Files** (`player/`): `measured_swing.json` (the study's average curves, read off its graphs), `fit.py` (fits the skeleton to them, writes `swing_fit.json`), `motion.py` (both motions; `check` compares them with the measurements; stick figures), `body.py` (body, uniform and gear from shapes), `players.py` (invented players as recipes of dials), `player.py` (Blender: `v/bin/python player.py out.png swing --t=0 --who=kicker --cam=three`; `--clip` for every frame a clip needs).
**Where the swing comes from:** D. Fortenbaugh, "The Biomechanics of the Baseball Swing" (University of Miami, 2011): AA professional hitters, 1 s before contact to 0.2 s after. Hip and chest turn, hip slope, knees, travel, stride and bat follow it; the hand path is solved from its shoulder and elbow angles (they agree to about an inch). Its hitters faced 56 mph pitching, so the same motion is played faster to reach a player's bat speed: 71.8 mph for the plain player (MLB average in 2025, Statcast; most hitters 67 to 76).
**Where the pitch comes from:** Fleisig 2010 (elite adult pitchers) at landing, layback and release; PMC9720809 and PMC10324285 for turning speeds. Between those moments it is keyed by eye.
**By eye (Claude's defaults):** the swing after 0.2 s, back-heel height, the body's lean (after the study's drawings), the pitch before the front foot lands, how far each style dial goes.
**Still off:** back elbow at contact 90 degrees (measured 81 +-8); the pitcher's chest peaks about 50 ms after the hips (about 13 in one study of young pitchers).
**Tried for more:** the owner's film is still welcome. Wikimedia turned away most searches (too many requests); the Welch 1995 page refused; Driveline's open recordings could not be attached. Reference files stay out of the repository.
**Next:** look at every fourth frame of the clips, fix, show the owner, stop.
