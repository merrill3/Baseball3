# Card 3: the body, from the hips out
*Rewritten Dec 23, 2026, after the live test (2b) ended. Moved ahead of 2c because the owner asked for it.*

**The owner (Dec 23, on the live page):** "The render still looks kinda inhuman, especially at the hips. Push back when needed". On the live test itself: its work is done, "done well". Earlier: "Realistic uniforms(like creases and dirt) and proportions would be nice".
**What:** the player drawn live gets a body that reads as human in every pose, hips first.

**What is wrong now** (the architect, by eye; `03-before.jpg`, made with `node tools/poses.js OUTDIR`):
1. The seat is one round ball stuck on behind (`figure.js`: one sphere a side, melted into a tube). It has no crease under it and no hollow at the side, and it does not change shape as the thigh lifts.
2. The side piping runs under the seat like the edge of a diaper, breaks at the hip, and stops short on the thigh.
3. Belt to collar is a stiff box. Pelvis and chest share one straight line (`up`), so there is no waist bend, no hollow in the lower back, and the belt always sits square to the chest.
4. The pelvis never tips forward or back. The swing study measured it (`pelvTilt` in `player/measured_swing.json`: -11 in the stance, -25 at -200 ms, +7 at contact, +14 after) and nothing uses it. Check in the data which sign is which before using it.
5. The thigh leaves the trunk as a pipe at a crotch that sits too high; the front of the hip does not fold.

6. **Too wide** (the owner, Dec 23: "arent some of the prototypes too wide, around shoulder and hips?"). Measured by the architect in the stance, clothes on, inches at each player's own size, against ANSUR II men of about the same height and weight (clothes off; middle value, and the 95th percentile). Ours includes cloth, about an inch, and the feet are apart, so read it as a guide:
| Player | Hips, ours (2 in above the hip joints) | Hips, real | Shoulders, ours | Shoulders, real |
|---|---|---|---|---|
| Plain, 74 in | 16.7 | 13.8 (14.6) | 21 | 20.4 (21.6) |
| Slugger, 77 in | 18.6 | 14.9 (16.5) | 24.3 | 21.9 (23.4) |
| Sparkplug, 69 in | 15.6 | 13.3 (14.1) | 19.4 | 19.8 (20.8) |
| Kicker, 75 in | 16.7 | 13.5 (14.5) | 21 | 19.8 (20.8) |

   Hips are about 2 to 4 in too wide on all four; shoulders are clearly too wide only on the slugger, a little on the kicker. Aim for the real middle value plus thin cloth, and take the same table with the new body. All four have the same shoulder joints before scaling (14.8 in apart); those stay, the flesh around them changes.

**The architect's pick: change the body, don't patch it.** 2b set a stop rule: if the body made from formulas still reads as a figurine, that is its limit. It does. The head already comes from MakeHuman's sculpted human (public domain, CC0; the data folder inside the Python package `anny` 0.6.2, read by `live/face.py`). The same folder holds the whole body, skeletons, and skin weights (`rigs/standard/`, `3dobjs/base.obj`), and shape dials (`targets/`). Use only that CC0 folder; no SMPL-X.

**Do:**
1. The sculpted body, athletic, in the sizes 2b measured (ANSUR II, `live/log.md`), driven by our joints. Joint places from the motion stay exactly as they are: hands on the bat, feet on the ground.
2. A pelvis that tips about the line between the two hip joints (this moves no joint), and a spine that shares bend and twist over at least three parts between pelvis and chest. Swing: the study's `pelvTilt`. Pitch: not measured; derive it from how far the thighs lift, and say so in the log.
3. Keep volume at hips, knees, shoulders and elbows when bent (plain skin weights pinch there).
4. The uniform on top of that body: looser than the skin, seat and thigh that fold, belt that follows the pelvis, piping that runs unbroken from belt to shoe down the outside of the leg.
5. Height and build stay dials; the four players must stay four different bodies. Keep the faces, gear, cloth look, dirt and page the owner approved.

**Looks, a yes from the owner between them:**
1. Shape only: plain grey, fitted clothes, no texture. The six poses of `03-before.jpg`, old above new. Hips first: settle them before the shoulders.
2. The same poses in the full uniform.
3. The live page moving, on the owner's phone (a new private link or the same one updated).

**After look 1** (the owner, Dec 23): "Also, the neck shoulder part for the athletes are wayy too buff". Measured on commit 7448aba: from the top of the head down to the shoulder tip real men have 12.4 to 13.1 in, ours 9.3 to 10.6, so the flesh on the shoulders sits 2 to 3.5 in too high and buries the neck (worst on the slugger). Shoulder width is right. Fixed and shown in grey before the uniform goes on.

**Rounds:** at most two tries on one look before asking the architect. Show the owner pictures or motion and one plain question.
**Done when:** the owner sees nothing inhuman in the six poses or in motion; joint places match the motion data within .1 in; the page shapes a figure in no more than about twice today's time (2.8 ms on the cloud computer) and says its download size; no script errors at 390x844 and 1280x800.
**Work only in** `live/` (and this card's log lines in `live/log.md`). `player/` belongs to the swing session, which is still fixing the front shoulder and elbow: the arms and finish in today's motion data are the old ones, so don't judge or fix them. New motion data comes in later through `export.py`.
**Not here:** new motions, clubs' uniforms, expressions. The joint limits that used to be on this card: `audit.py`'s swing items go with 2c, the pitcher's (neck 120, front knee 152 to 154, back knee 132; limits 85, 125, 125) with card 5.
