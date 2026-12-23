# Card 2b, players drawn live: the log
**Take a newer version of the motion (one command):** `git fetch origin claude/graphics && python export.py origin/claude/graphics` (numpy, scipy). It rewrites `motion-data.js`; nothing else changes.

## Look 1, the still (Dec 23, 2026): `look1.jpg`, made by `node still.js OUT.png`
**Files:** `export.py` (motion to data), `figure.js` (joints to a solid body), `view.js` (drawing, clock, camera, buttons), `index.html`.
**Claude's defaults:**
- Drawn as real 3D with the phone's graphics chip (WebGL 2, on a canvas), not flat canvas shapes: arms hide behind bodies and shadows fall correctly from every side. No library.
- Limbs and torso are smooth tubes re-shaped every picture, melted together at hips and shoulders, so there are no ball joints or seams. About 5,700 points a player.
- Orange and cream for the batter, blue and grey for the pitcher. Head with nose, brow and ears but no eyes or mouth. Plain grass, dirt, plate, rubber, dark sky.
**Still wrong:** the glove is lumpy; the shadow of the arms on the batter's hip has a ragged edge; no folds in the cloth; the face is a mannequin's; fingers are simple.
**The owner said:** (waiting)
