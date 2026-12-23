# Card 4: swings that differ
*Brought up to date Dec 23, 2026, after the first session's log (commit b6bb002). After card 5.*

**What:** first one swing the owner loves, then 4 to 6 kinds of swing that can be told apart from a stick figure.
**The owner:** "Even if we make batters stance toggleable, the fact that pitcher windups and delivery vary wildly as well as batter swings is an issue." And: "Ideally these models would be compatible with the engine, like toggling stance and lift angle."
**Comes in:** the first session's swing and the owner's verdict on it; the table of five hitters' stills in `log.md` (shapes and order, no speeds); any new video from the owner; `finish.py` as the pattern for solving a stretch of motion inside joint limits; MLB 2026 ranges (471 batter-sides, 1st / 50th / 99th percentile): bat speed 65 / 71 / 77 mph, swing length 6.3 / 7.3 / 8.2 ft, tilt 23 / 32 / 41 degrees, attack angle 1.5 / 9.5 / 17.5, direction -11 / -1 / 10.

**Already there, don't redo:** the load, no dead wait after the front foot lands, hips opening before the chest, two finishes (both hands, top hand let go), the front toe lifting, attack angle and bat speed as dials in real units, left-handers, `from_engine`.
**Still one swing underneath:** the style dials fade out before contact. Between three invented players the joints now differ by 4.0 in at -100 ms and 3.9 at contact (1.9 and 1.7 before the last fixes). The gain is mostly posture, because a crouch now stays; the front knee differs most at contact (6.7 in), the front elbow least (1.9).

**What the dials reach today** (measured at commit 950e9899; the owner asked, Dec 23): in the stance, feet 19 to 28 in apart, belt up to 6 in lower, bat 50 to 80 degrees up, hands 51 to 60 in high. A crouch lasts through contact. **Not adjustable yet:** a wide or narrow stance is gone by landing (all land 31.4 in apart unless `stride` says otherwise), and every bat meets the ball 29 degrees below level, whatever the player: MLB's tilt runs 23 to 41. Make both real dials here.

**Do:** whole base motions (suggested: high leg kick, toe tap, no stride; short and flat, long and lifted; one hand or two at the finish), then the measured dials **through contact**, then small habits from the id. Each base rests on a photo series, video or measured data, named in the log. The waggle and the settling at the end are by eye today: check them against video if there is some.
**Looks:** 1, six batters as stick figures side by side, moving. 2, three of them with a body. 3, one clip each for the ones the owner keeps.
**Done when:** the owner can tell the six apart with no face, uniform or number; the bat meets the ball within an inch for all; `audit.py` is clean for all six; the hands and elbows, not only the legs, clearly differ at -100 ms and at contact. Measure with `distinct.py`, run from `docs/design/graphics/`: `python ../../../tools/lib/audit/r24arch/gfx/distinct.py`.
**Not here:** different pitch locations (piece 6).
