# Card 3: the body and its joints
*Brought up to date Dec 23, 2026, after the first session's log (commit b6bb002). Starts once the owner has judged the third swing clip and `claude/graphics` is merged into the architect's branch.*

**What:** one plain player whose body looks right in every pose the swing and the windup reach.
**Comes in** (all in `player/`): `body.py` and `player.py` (shapes, uniform, Blender), `motion.py`, `finish.py`, `audit.py` (run it before every render), `players.py`. Read `log.md` from "Hand-over" on: it has the install line, the commands and what was tried and dropped.
**The owner:** "the joints are a bit weird in the swings finish"; then, on the second clip, "the arms are overlapped at an inhuman angle at the finish".
**Decided:** the player is built from shapes by script, invented, with dials for height and build.

**Already fixed, don't redo:** the front wrist after contact (up to 99 degrees, now 75 at most); arms crossed in the two-hand finish; the bat through the helmet; the high kicker's folded knee in the swing; a crouched batter growing taller.
**Still outside the limits** (the architect's run of `audit.py`, and a first count on the pitch):
| Where | Now | `audit.py`'s limit |
|---|---|---|
| Back wrist, stance and load, all four batters | 74 to 75 degrees, for up to 0.9 s | 70 |
| Neck, as the batter's front foot lands | 89 | 85 |
| The low croucher: bat to spine; front ankle | 5.5 in; 52 degrees | 6.5; 50 |
| The low croucher's front elbow jolts just after contact | 168 g; the other three 43 to 60 | none set |
| **Pitcher's neck, end of the leg lift** | **120** | 85 |
| Pitcher's front knee in the leg lift; back knee after release | 152 to 154; 132 | 125 |

**Do:**
1. Joint limits from published ranges of motion, each source named (`audit.py`'s are the first session's judgement; the owner asked about them, Dec 23). If card 2c has set them already, check only what this card adds. Add the shoulders, which it doesn't check.
2. Make `audit.py` cover the pitch, then bring every joint inside. Move a pose only as far as its joint needs: the delivery itself is remade in card 5.
3. Elbows, knees, shoulders and wrists that keep their volume when bent; hands that hold a bat and a ball; a neck and head that sit right.

**Looks:** 1, six hard poses in grey (load, contact, just after contact, finish, lay-back, follow-through), front and side. 2, the same poses with the uniform. 3, one still at full quality and both motions as short clips. The owner says yes between looks.
**Done when:** no joint past its limit at any frame of either motion, for all four players (printed); `motion.py check` still matches the measured hitters and pitchers as it does today; the owner sees nothing weird in the six poses.
**Not here:** new motions, faces, clubs' uniforms.
