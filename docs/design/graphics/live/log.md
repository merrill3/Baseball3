# Card 2b, players drawn live: the log
**Take a newer version of the motion (one command):** `git fetch origin claude/graphics && python export.py origin/claude/graphics` (numpy, scipy). It rewrites `motion-data.js`; nothing else changes.

## Look 1, the still (Dec 23, 2026): `look1.jpg`, made by `node still.js OUT.png`
**Files:** `export.py` (motion to data), `figure.js` (joints to a solid body), `view.js` (drawing, clock, camera, buttons), `index.html`.
**Claude's defaults:**
- Drawn as real 3D with the phone's graphics chip (WebGL 2, on a canvas), not flat canvas shapes: arms hide behind bodies and shadows fall correctly from every side. No library.
- Limbs and torso are smooth tubes re-shaped every picture, melted together at hips and shoulders, so there are no ball joints or seams. About 5,700 points a player.
- Orange and cream for the batter, blue and grey for the pitcher. Head with nose, brow and ears but no eyes or mouth. Plain grass, dirt, plate, rubber, dark sky.
**Still wrong:** the glove is lumpy; the shadow of the arms on the batter's hip has a ragged edge; no folds in the cloth; the face is a mannequin's; fingers are simple.
**The owner said:** "So uh I think this style is a bit too...cartoonish? Idk. Realistic uniforms(like creases and dirt) and proportions would be nice. Im a bit worried tho bc how much data will be needed. Tell the graphics session im considering making this an app" (the last part sent to the architect the same day)

## Look 1 again, more real (Dec 23, 2026): `look1b.jpg`, same command
**Changed (Claude's defaults):** creases that run out from the crotch, knees and armpits and follow how far each knee bends and the trunk twists; clay stains on knees, hip and shirt, a different pattern for each player; home white and road grey with a buttoned front and thin trim; slimmer neck, arms and wrists, a looser shirt and trousers, lower shoulders, a smaller hat; eyes, brows and mouth painted on, since a blank face read as a doll; grain in grass and dirt.
**Data:** creases, dirt and face are worked out while drawing. The code went from 34.1 KB to 40.7 KB (17.6 KB zipped), once for all players; no pictures; the motion data did not change.
**Measured:** shaping one figure takes about 3.6 ms on this computer (not a phone). Four would take most of a 60-a-second picture's 16.7 ms, so this needs speeding up before look 2.
**Still wrong:** the glove is lumpy and too orange; the shirt's creases are a little too even; the hat is a plain dome; the face is only good from a distance; no name or number.
**The owner said:** "The uniform is still a bit awkward, and the characters still kinda have that figurine  feel, which i want to avoid. Sorry for being abstract, ask for clarification if needed."

## Look 1, third version (Dec 23, 2026): `look1c.jpg`, same command
**Why it read as a figurine (by eye):** seen from above like a toy on a table; an empty dark room behind; soft glossy light; nothing darker where body parts meet; clothes fitted like a shell.
**Changed (Claude's defaults):** the camera at chest height with a normal lens; a blurred wall and crowd behind, late-afternoon sun; body parts now shade each other and the ground; the shirt hangs over a real belt, sleeves are wide and loose, trousers gather on the shoe; creases uneven, some places taut and some gathered; muscle in the forearm and calf; skin that lets a little light through; a cap with an upright front and seams, a duller helmet with an ear hole; dirtier, thinner soles.
**Still wrong:** the glove; the ears stand out; the crowd is only soft blotches; hands are simple; a few thin dark specks where cloth parts meet; no number or lettering.
**The owner said:** (waiting)