# Card 5: deliveries that differ
*The shared rules of the engine and the art come first: `docs/overhaul/player-model.md` on branch `claude/optimistic-rubin-5osy34` (read with `git show`). Its open questions are the owner's: don't fill them in.*
*Started Dec 23, 2026, in its own session, with the owner's six clips.*
*Brought up to date Dec 23, 2026, after the first session's log (commit b6bb002). After card 3, before cards 2c and 4 (the owner: "Yup, do the pitchers before the batting stances").*

**What:** first one delivery the owner loves, then 4 to 6 kinds, plus the stretch.
**The owner:** "We need more focus on pitchers tbh. I havent even given reference photos for pitchers lol". The first session's windup had none: before the front foot lands it is by eye.
**How a player moves is for show** (the owner, Dec 23: "I wanna do C ... but not if it was destructive to game mechanics and realism"): it changes no result unless real data proves an effect; the bar is in the shared page, section 4.
**Read from the engine, never drawn again here:** arm angle, Extension, release height and side (`B3.tune.releaseOf`).
**Needs first:** references from leg lift to follow-through for at least three very different deliveries. Without them, say so and stop: no motion from general memory.
**Comes in:** `motion.py`'s pitch; `audit.py` (batting only: extend it to the pitch first); MLB 2026 ranges (563 pitchers, 1st / 50th / 99th percentile): arm angle 2 / 39 / 66 degrees, extension 5.4 / 6.5 / 7.3 ft, release height 4.2 / 5.7 / 6.6 ft; the owner's clips.

**What to ask for:** for each pitcher, from the side (the open side, facing the throwing arm's front) and if possible from behind: set, top of the leg lift, hands apart, front foot landing, arm laid back, release, finish. Side video beats all of it, because it gives the timing: ask for the frame rate, or whether it is slowed down.
**The six the owner is collecting** (measured arm angle, extension, 2024-26): Gore 46, 6.9 ft (high leg kick); Yamamoto 43, 6.5 (hardly any); Sale 10, 6.5 (low, long arm); Verlander 55, 6.0 (upright, very high release); T. Rogers -62, 6.1 (submarine, released 1.2 ft up); Glasnow 57, 7.4 (long reach). To learn motion from, never to copy, and never stored in the repository.

**Pitching is its own thing** (the owner, Dec 23: "Its high time we admitted pitching and batting mechanics differs wildly though"). What follows from it (the architect's defaults):
- The pitch gets its own motion file, its own checks and its own studies. It shares only the skeleton's bone lengths, the joint limits and the drawing with the swing. A fix made for the batter never carries over by itself (on Dec 23 the batter's new head place briefly moved the pitcher's head too).
- Pitchers differ more from each other than one average with dials can show. So build whole deliveries first, each solved from its own reference and the studies, and let dials vary a pitcher only around one of them.

**The six clips, all in hand** (screen recordings the owner sent the architect, Dec 23; not in the repository; the owner attaches them again in this card's session). Seen by the architect as one frame every quarter to third of a second:
| | Clip | Good for | Watch out |
|---|---|---|---|
| Sale | left-hander, square from the open side, slowed down | everything from leg lift to finish | how much it is slowed is not known |
| Yamamoto | right-hander, square from the open side, slowed down | everything; the foot is barely lifted | the same; the camera follows a little |
| Verlander | right-hander, square from the open side, slowed down, a runner on but a full leg lift | the high, upright release, the big front leg, the back leg coming all the way through | how much it is slowed is not known |
| Glasnow | right-hander, square but from the closed side (we see the back), slowed down, from the stretch | the long stride and reach, the stretch start, how far the chest folds over | the throwing arm's front and the glove are partly hidden; the camera follows |
| Rogers | right-hander, square from the open side, slowed down | the submarine: the trunk folds before the front foot lands and the arm goes up behind first | made last |
| Gore | left-hander, seen at an angle from the plate's side, slowed down | the high kick, the hands going up over the head with it, the rhythm | too much of an angle to measure lengths and most joint angles; an amateur clip, class of 2017, so not today's delivery |
Find the slow-down before using any timing: from front foot landing to release takes about 0.15 s in published studies (look the figure up and name the source), so count the frames between them. By eye that part is about 2 s of the Sale clip and 1.3 s of the Yamamoto clip.
What the first three show and ours lacks, by eye, to be measured: the hips are already moving toward the plate while the front leg is still coming down; the body sinks onto the back leg on the way; the front foot swings out and around, not straight down and out; the chest stays turned and back until the front foot is down; the back leg flies up high behind after release and the body keeps going. Something is always moving.

**Good already:** at landing, lay-back and release the pitch sits on published averages of elite pitchers. **All of the first review's pitching problems are still there** (that session worked on the swing):
- the back foot slides 1.5 in while it should be planted;
- the leg hangs: the front foot stays within an inch of its top for about 0.3 s, and within about 3 in for half a second;
- the chest turns fastest 52 ms after the hips (about 13 in one study of young pitchers);
- three invented pitchers are identical 0.4 s before release (0.0 in apart); only the arm's height tells them apart later (6.8 in at release).

**Do:** whole base motions (suggested: high kick, quick and compact, long and low, turned away from the plate, sidearm, over the top), solved inside joint limits as `finish.py` does for the swing; the leg lift keeps flowing; the back foot stays on the rubber until it should leave; hips and chest closer in time; then the dials: arm angle, extension, release height, tempo; then habits.
**Looks:** 0, one plain delivery (landing to release from the studies, the rest from what the clips share; nobody's own signature) put right, neck and stiffness first, as a moving stick figure, old beside new; the owner says yes before any more are made. 1, six pitchers as stick figures side by side, moving. 2, three of them with a body. 3, one clip each for the ones the owner keeps.
**Done when:** the owner can tell the six apart with no face, uniform or number; the release point is within an inch of the one asked for; planted feet stay still; `audit.py` is clean for all six; `distinct.py` (command in card 4) shows a clear difference at -400 ms and at landing, not only at release.

**Tested on the first session's model** (Dec 23): asked for arm angles from -60 to 66 degrees, the hand comes out within 7 degrees and at a sensible height (1.9 to 6.1 ft), so sidearm to over the top is within reach of one skeleton. It gets there by tipping the trunk and the arm around release only; the rest stays the same for all, which is what the base motions are for.
**Submarine: a kind of its own, for fun** (the owner, Dec 23), made last and not needed for done. The engine can't make one today: its lowest arm angle is -18 degrees.

**Joint limits to bring inside here** (moved from card 3, Dec 23; the architect's count): pitcher's neck at the end of the leg lift 120 degrees (limit 85); front knee in the leg lift 152 to 154 and back knee after release 132 (limit 125). `audit.py` does not cover the pitch yet: make it, first.

**From the live test (Dec 23):** the owner sent 17 pitcher and hitter photos in that session's chat (session "2b: players drawn live"; not in the repository). It read longer strides and more lean in them than our motion has. The swing session's and this card's measurements decide, not the photos alone.

**The owner on the pitcher (Dec 23, on the body's look 1):** "Although pitchers neck angle looks a bit unnatural, and the pitching motions look rigid". So this card has two named faults: the neck (120 degrees, above) and the stiffness. The swing session also found the pitcher's shoulder line drawn at the wrong tilt, the same double-counted lean as in the swing: 16 degrees glove side down at release where its key says 6 (`log.md` on `claude/graphics`). Fix that first.

**From the body session (0c0586f):** at release the throwing elbow snaps straight in a single frame and the upper arm's twist passes 180 degrees; the shirt at the armpit jumped with it. The snap is in the motion: fix it here.
