# Card 2b: players drawn live, a small test
*Dec 23, 2026. The owner's yes to the architect's question ("Ok let's go for it"). It answers one question, then stops. Runs before card 3.*

**The question:** can a phone draw our players moving, live in the browser, smoothly and good-looking enough that ready-made clips aren't needed?
**What:** one page, `docs/design/graphics/live/index.html`, that opens from disk with nothing to download: a batter swinging and a pitcher throwing, as simple solid figures.
**Comes in:** branch `claude/graphics` at commit b6bb0028, folder `docs/design/graphics/player/`: `motion.py` (`swing(t, **dials)` and `pitch(t, **dials)` give every joint's place), `players.py` (three invented players; the plain one is no dials), and the two `.json` files `motion.py` loads. Read them into a scratch folder with `git show`; don't merge or change that branch, another session is working on it. Python with numpy, scipy and pillow is enough; no Blender.
**The motion isn't final.** The swing's finish, load and hip-chest separation are being reworked in the other session, and the delivery is remade in card 5. Don't fix motion here. Make taking a newer version one command.

**Do:**
1. A script that writes the joints of all four players, swing and pitch, into a small data file loaded by a plain script tag (no fetching, no modules).
2. The page draws them on a canvas: rounded limbs, a torso, a head with a cap or helmet, bat, ball and glove, two flat uniform colors, light and shade, a shadow on the ground. Not stick figures, not the Blender body.
3. Controls: play at true speed and slowed; step by frame; turn the camera; pick the player; show one, or four side by side.
4. A small readout: pictures per second and the time to draw one.

**Measure and log:** time to draw a frame at 390x844 with one, two and four figures, in Chromium at normal speed and slowed four times (say plainly that this isn't a real phone; the owner's phone is the real test); the size of the motion data for one player, and what 1,000 players would take; what it would take to compute the motion in the page from a player's dials, so nothing is stored per player (an estimate, not built).
**Looks (two, not three):** 1, one still picture of the figure's style, batter and pitcher. The owner says yes. 2, the page, to try on their own phone.
**Done when:** the owner has tried it on their phone and said whether it runs smoothly and whether this look is good enough to go on with.
**Not here:** a game screen (the owner dropped the behind-the-batter camera on Dec 12; where players appear is a later choice), real uniforms, faces, new motions, anything outside `docs/design/graphics/live/` except the log.
**Rules:** `brief.md`'s rules hold. Never he, him, his or a man for a player. Log in `live/log.md`.
