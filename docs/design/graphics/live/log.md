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

## Look 1, third version (Dec 23, 2026), not shown on its own: the owner's next note came first
**Why it read as a figurine (by eye):** seen from above like a toy on a table; an empty dark room behind; soft glossy light; nothing darker where body parts meet; clothes fitted like a shell.
**Changed (Claude's defaults):** the camera at chest height with a normal lens; a blurred wall and crowd behind, late-afternoon sun; body parts now shade each other and the ground; the shirt hangs over a real belt, sleeves are wide and loose, trousers gather on the shoe; creases uneven, some places taut and some gathered; muscle in the forearm and calf; skin that lets a little light through; a cap with an upright front and seams, a duller helmet with an ear hole; dirtier, thinner soles.
**Still wrong:** the glove; the ears stand out; the crowd is only soft blotches; hands are simple; a few thin dark specks where cloth parts meet; no number or lettering.
## Look 1, fourth version (Dec 23, 2026): `look1d.jpg`, same command; a close-up of the face, `look1d-close.jpg`
**The owner said, before seeing the third:** "Another thing: they look too rigid. Cloth physics feel a bit off, but the body and face look too much like clay, not skin, which is important. Body proportions and width, angles feel a bit off too, and there seems to be no muscle or fat"
**Body sizes, measured:** the US Army's 2012 survey (ANSUR II, public file of 4,082 men, tools.openlab.psu.edu), the 57 who are 72.5 to 75.5 in tall, 195 to 225 lb and under 38.5 in at the waist, scaled to 74 in. Real against ours, inches: chest width 11.7 against 16.6 (far too wide, now 12.6 without cloth); waist width 12.9, 13.0; hips 14.0, 14.0; neck around 15.8, now 15.6; upper arm bent 14.9, 14.5; wrist 7.2, 7.0; foot 11.4, ours was 11.3 with the shoe on, now 11.7. These are soldiers, not ballplayers; no table of ballplayers' girths was found.
**Changed (Claude's defaults):** chest, shoulder and back muscle, a little belly; upper arm and forearm muscle that tightens as the elbow bends; thigh, knee and calf under the cloth; a new face (brow, cheekbones, jaw, nostrils, lips, eyes in sockets); skin with pores, a thin shine, redder spots, faint veins; sleeves and trousers sag, and loose cloth trails 45 ms behind the body (a simple trick, not a cloth simulation).
**Cost on this computer (not a phone):** shaping one figure 8 to 9 ms, up from about 4; 12,700 to 14,500 points. Code 50.5 KB (21.6 KB zipped); motion data unchanged. Speeding it up comes with look 2.
**Not changed:** the skeleton and its angles, which come from the motion files. Its shoulders sit about 2 in lower than the survey's: for the architect.
**Still wrong:** the glove; the ear is a flat disc; shade on the face is blotchy up close; the shoulder nearest the camera is still a bit round; the crowd is soft blotches; hands simple; no number or lettering.
**The owner said:** "Lets try a bit more. Define the goals clearly first." With 17 phone screenshots of professional hitters and pitchers. They stay out of the repository: they are news photos of real people, used only to see how bodies, cloth and light behave. No face, club, logo or number is copied.

## Goals for the fifth version (Dec 23, 2026; the owner: "Yes, go with these goals")
**The one goal:** beside a photo, at the size a phone shows, the first thought is "a ballplayer", not "a figurine".
| # | Goal | What the photos show | What ours does | Done when |
|---|---|---|---|---|
| 1 | Cloth | mostly smooth; a few long folds from the crotch, behind the knee, at the armpit and over the belt | small lumps everywhere, like crumpled paper | smooth areas are most of the cloth; every fold starts at a joint or the belt |
| 2 | Legs | full thighs and seat, tapering hard to the knee and ankle | nearly straight tubes | the taper reads from the side and the front, checked against the survey |
| 3 | Neck and shoulders | shoulders slope down from the neck; open V collar with an undershirt | round shoulder caps, closed round collar | one slope from neck to sleeve, no ball |
| 4 | Head | cap sits low with a curved brim; helmet guards the cheek on the pitcher's side; faces are evenly lit and readable | plain dome, flat brim, blotchy shade | the face reads at phone size; no blotches up close |
| 5 | Hands and gear | gloves with straps, shoes with laces, belt loops, trouser piping, a real open fielding glove | plain lumps | each is recognizable without a label |
| 6 | Dirt | clean, or one smear on a hip, thigh or knee | patches on both knees and the shirt | one smear at most, and some players clean |
**Not in this round:** poses and joint angles (the motion session's), lettering and logos, tattoos and jewelry, phone speed (look 2).
**Order if time runs short:** 1, 2, 3, 4, 6, 5.
**Stop rule:** this is the last round on this body. If it still reads as a figurine, the body built from formulas is the limit, and the choice goes to the owner and the architect: a sculpted body model (better, a bigger download) or a simpler style on purpose.

## Look 1, fifth version (Dec 23, 2026): `look1e.jpg`, same command; `look1e-close.jpg` (face), `look1e-more.jpg` (the slugger, and the plain player after release)
| # | Goal | Result, by eye unless a number is given |
|---|---|---|
| 1 | Cloth | met: mostly smooth, folds start at the crotch, knee, armpit and belt. The batter's trousers may now be a little too smooth |
| 2 | Legs | met: around the trousers, thigh 28 in, above the knee 18, calf 17, ankle 13; the survey's bare legs 25.5, 16.7, 16.0, 9.5 |
| 3 | Neck and shoulders | mostly: open V collar and undershirt, no ball; the batter's near shoulder is still bulky |
| 4 | Head | partly: brim curves, the helmet has a cheek guard, the face reads; the cap's crown is still plain, the ear flat, some patchy shade up close |
| 5 | Gear | mostly: glove with fingers, web and laces, shoe laces, belt loops, piping, glove straps. Fingers simple; the piping has a small break at the hip |
| 6 | Dirt | met: one soft smear or none |
**Checked:** all four players, both motions, six moments; nothing tears.
**Cost on this computer (not a phone):** shaping one figure about 6 ms; 14,600 to 16,800 points. Code 52.8 KB (22.6 KB zipped); motion data unchanged.
**The owner said:** (waiting)
