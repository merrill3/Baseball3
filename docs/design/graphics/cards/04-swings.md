# Card 4: swings that differ
*The shared rules of the engine and the art come first: `docs/overhaul/player-model.md` on branch `claude/optimistic-rubin-5osy34` (read with `git show`). Its open questions are the owner's: don't fill them in.*
*Stance width, open to closed and contact depth come before this card, in card 2c (the owner, Dec 23).*
*Brought up to date Dec 23, 2026, after the first session's log (commit b6bb002). After card 5.*

**What:** first one swing the owner loves, then 4 to 6 kinds of swing that can be told apart from a stick figure.
**The owner:** "Even if we make batters stance toggleable, the fact that pitcher windups and delivery vary wildly as well as batter swings is an issue." And: "Ideally these models would be compatible with the engine, like toggling stance and lift angle."
**Comes in:** the first session's swing and the owner's verdict on it; the table of five hitters' stills in `log.md` (shapes and order, no speeds); any new video from the owner; `finish.py` as the pattern for solving a stretch of motion inside joint limits; MLB 2026 ranges (471 batter-sides, 1st / 50th / 99th percentile): bat speed 65 / 71 / 77 mph, swing length 6.3 / 7.3 / 8.2 ft, tilt 23 / 32 / 41 degrees, attack angle 1.5 / 9.5 / 17.5, direction -11 / -1 / 10.

**Already there, don't redo:** the load, no dead wait after the front foot lands, hips opening before the chest, two finishes (both hands, top hand let go), the front toe lifting, attack angle and bat speed as dials in real units, left-handers, `from_engine`.
**Still one swing underneath:** the style dials fade out before contact. Between three invented players the joints now differ by 4.0 in at -100 ms and 3.9 at contact (1.9 and 1.7 before the last fixes). The gain is mostly posture, because a crouch now stays; the front knee differs most at contact (6.7 in), the front elbow least (1.9).

**What the dials reach today** (measured at commit 950e9899; the owner asked, Dec 23): in the stance, feet 19 to 28 in apart, belt up to 6 in lower, bat 50 to 80 degrees up, hands 51 to 60 in high. A crouch lasts through contact. **Not adjustable yet:** a wide or narrow stance is gone by landing (all land 31.4 in apart unless `stride` says otherwise). Bat tilt, measured MLB's way (the swing's plane over the last 40 ms), comes out at 33 to 38 degrees and only follows the other dials (MLB 24 to 41); it has no dial of its own. (An earlier version of this card compared the bat's slope at contact, 29, with MLB's tilt: a different number.) Make both real dials here.

**What real stances cover** (Baseball Savant, 2026, read Dec 23; 231 batter-sides for the stance, 519 for the swing; in the game's files no names):
| | 1% | 10% | Middle | 90% | 99% | Ours today |
|---|---|---|---|---|---|---|
| Feet apart, in | 17 | 23 | **30** | 37 | 43 | 19 to 28, plain 24: **too narrow** |
| Stance, degrees (minus is open) | -50 | -30 | -10 | 1 | 5 | -24 to -1; never closed |
| Off the plate, in | 20 | 24 | 27 | 30 | 32 | fixed |
| Depth in the box, in | 17 | 24 | 28 | 32 | 34 | fixed |
| Contact ahead of the body, in | 22 | 27 | 31 | 36 | 39 | 18 to 25, by which moment the hips are measured: **too deep** |
| Tilt, degrees | 24 | 27 | 32 | 37 | 41 | 33 to 38, no dial |
**They mix freely:** among these stance and swing numbers nearly every pair is only loosely linked (0.35 or less, over 209 batter-sides). The exception: hitters who meet the ball further out front pull it more (0.56). So free dials are true to life, and a few set types alone would not be.

**The dials to have** (the architect's list; the owner asked for the whole spectrum and for creativity, Dec 23; what is picked goes first):
1. **Setup:** feet apart, open to closed, off the plate, depth in the box, knee bend, bend at the waist (separate from the knees), weight front to back, hands height and distance from the body, bat upright to flat, wrap.
2. **Trigger:** what the front foot does (kick, toe tap, heel lift only, slide, nothing) and how high; stride length and direction (toward the plate, straight, away); hand load; separation.
3. **Clock:** when each part starts and how long it holds: early and slow, late and sudden, a pause at the top. Nothing sets this today.
4. **Swing:** bat speed and attack angle (read from the engine), contact depth (from the engine, ball by ball), tilt (art only, MLB's own spread, linked to attack angle at about r 0.32; the engine's Swing Path is attack angle, not tilt: agreed with the ratings architect, Dec 23), swing length (nobody holds it; let it come out of the others).
5. **Finish:** one hand or two, how high, how long it is held, falling toward the plate or staying tall.
6. **The player's second self:** with two strikes, a shorter kick, wider feet, hands choked up; how much is each player's own. The engine already swings slower with two strikes.
7. **Fooled or on time:** the engine works out each swing's timing error. Early: weight out front, arms ahead, a hand coming off. Late: hands jammed, body behind. A dial of the moment, not of the player.
8. **Habits between pitches:** two or three small ones from the id (a tap of the plate, a glove tug, a slow bat circle), always in the same order.
9. **A stance that changes:** the coach's adjustment shows on the body (hands lower, feet closer), and age slowly quiets the kick. It touches the game's design (`docs/gameplay/decisions.md`, "Adjusting"), and is open question 2 of the shared page; here the dials only have to allow it.

**Not dials, the same for everyone:** planted feet, hips before chest, joint limits, the bat meeting the ball. Extremes that can't go together are brought back inside the limits by card 2c's guard.

**Do:** whole base motions (suggested: high leg kick, toe tap, no stride; short and flat, long and lifted; one hand or two at the finish), then the measured dials **through contact**, then small habits from the id. Each base rests on a photo series, video or measured data, named in the log; 3, 6, 7 and 8 have no source yet. Test: `tools/extremes.py` with every new dial added, no broken batter.
**Looks:** 1, six batters as stick figures side by side, moving. 2, three of them with a body. 3, one clip each for the ones the owner keeps.
**Done when:** the owner can tell the six apart with no face, uniform or number; the bat meets the ball within an inch for all; `audit.py` is clean for all six; the hands and elbows, not only the legs, clearly differ at -100 ms and at contact. Measure with `distinct.py`, run from `docs/design/graphics/`: `python ../../../tools/lib/audit/r24arch/gfx/distinct.py`.
**Not here:** different pitch locations (piece 6).
