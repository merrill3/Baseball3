# The graphics session's log

## Piece 1: the ball (drafts shown Dec 23, 2026; waiting for the owner)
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

**The owner said:** (waiting)
