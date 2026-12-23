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

## Piece 2: the player (draft, Dec 23, 2026; stopped for references)
**Owner's choices:** swings, stances and looks vary a lot from player to player, and the art must make that possible; **no motion from general memory: it needs real photos, video or measured data**.
**Files** (`player/`): `motion.py` (both motions as numbers, with `check` and stick figures), `body.py` (the body, uniform and gear from shapes), `players.py` (invented players as recipes of dials), `player.py` (Blender: `v/bin/python player.py out.png swing --t=0 --who=kicker --cam=three`; `--clip` for every frame a clip needs).
**Where the motion comes from now:** no photo or video. Swing: hip, chest and front-knee targets as the batting-practice toy quotes them from Escamilla 2009; the rest from general knowledge. Windup: all from general knowledge. The style dials: made up. **So both motions are placeholders until they are fitted to references.**
**Already known to be off:** the pitcher's front knee bends 30 degrees at landing; search excerpts of studies of professionals give about 47 to 49 (not read at the source).
**Tried for references:** the study pages and the Carnegie Mellon motion library are not reachable from this session's network; Driveline's open recordings could not be attached, and their license is non-commercial, share-alike.
**Next:** fit both motions to the owner's photos or video, pose by pose, then render the clips. Reference pictures stay out of the repository.
