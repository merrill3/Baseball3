# Card 2c: the stance after MLB's data
*The shared rules of the engine and the art come first: `docs/overhaul/player-model.md` on branch `claude/optimistic-rubin-5osy34` (read with `git show`). Its open questions are the owner's: don't fill them in.*
*Dec 23, 2026. The owner: "Address the oddities first, then model stance after mlb data, the three points you gave me. Check for drastic differences in the swing and finish as well if possible." Starts when the first player session has solved the oddities and handed over. Three of card 4's dials, brought forward.*

**What:** the plain batter stands and meets the ball like a typical MLB hitter, and three dials reach the real range.
**Comes in:** `player/` after that hand-over; its log; the numbers below (Baseball Savant 2026, 231 batter-sides for the stance, 519 for the swing; remake them from the CSV downloads `/visuals/batting-stance` and `/leaderboard/bat-tracking/swing-path-attack-angle`; no player's name in any file).

| | Ours | MLB 1% / middle / 99% | Do |
|---|---|---|---|
| **1. Feet apart** | 24 in; dial 19 to 28 | 17 / **30** / 43 | plain 30; dial 17 to 43; the width shapes the stride and landing instead of vanishing |
| **2. Open or closed** | 1 degree open; dial to 24 open, never closed | 50 open / **10 open** / 5 closed | plain 10 open; dial over the whole range; the front foot comes back to its landing spot in the stride |
| **3. Contact ahead of the body** (from the midpoint of the hips) | 25 in with the hips where they are at the top of the leg lift, 18 as in the stance | 22 / **31** / 39 | plain 31. **An input, not a trait of the player's:** the engine decides each ball's depth and direction, and the pose follows; without a ball, 31. First find out at which moment Savant places the hips |

**The architect's check of the swing and finish** (commit 02fb212d, measured MLB's way):
| | Ours, four batters | MLB 1% / middle / 99% | |
|---|---|---|---|
| Bat speed, mph | 67 to 77 | 65 / 72 / 78 | fine |
| Attack angle, degrees | 7 to 15 | 2 / 10 / 18 | fine |
| Tilt, degrees | 33 to 38 | 24 / 32 / 41 | fine, a little steep |
| Swing length, ft | 6.3 to 8.3, by where it starts | 6.3 / 7.3 / 8.2 | fine |
| **Direction at contact, degrees to the pull side** | **6 to 8** | -9 / 2 / 13 | plain is nearer the pull end than most |
| **Contact depth with that direction** | deep, yet pulled | deep hitters mostly go up the middle or the other way | **doesn't fit together: point 3 should cure it** |
| **Contact point** | the same for all four | differs by 17 in | point 3 |
| **Top hand lets go in the finish** | 45% of random hitters; the plain one keeps both on | 12 of 17 professionals (a 2019 ISBS study; small) | **70%** (the owner, Dec 23: "Yup, raise the one-handed finish to 70%") |
The rest of the finish has no MLB numbers, only the owner's stills: hands' height, bat, lean and weight stay with them.

**Our range beside MLB's** (random hitters from `from_engine`, 1% to 99%, commit 0286790f; the owner asked, Dec 23):
| | Ours | MLB | |
|---|---|---|---|
| Feet apart, in | 19 to 29 | 17 to 43 | half the range missing: point 1 |
| Open, degrees | 1 to 23 | -5 (closed) to 50 | point 2 |
| Contact ahead of the hips, in | 22 to 28 | 22 to 39 | the front half missing: point 3 |
| **Direction, to the pull side** | **5 to 9** | -9 to 13 | almost no variety, and nobody goes the other way: let it follow contact depth, as MLB's does |
| Tilt, degrees | 34 to 39 | 24 to 41 | no flat swings: card 4's dial |
| Attack angle; bat speed; length | 4 to 18; 66 to 78; 7.4 to 8.1 | 2 to 18; 65 to 78; 6.3 to 8.2 | fine |

**Can extreme dials together make a body do the impossible?** The owner asked; **yes, today** (`tools/extremes.py`, run from `player/`, about a minute):
| Batters | Broken |
|---|---|
| One dial at an end | 2 of 30 (standing very tall; a flat bat) |
| Two dials at their ends | 51 of 420 |
| Every dial at an end | 155 of 250 |
| Random hitters, as the game would make them | 13 of 250 |
What breaks: a leg or arm too short to reach (up to 2.3 in), the back wrist (up to 119 degrees), the front knee folding (155), the bat into the back. Ranges are about to grow, so this gets worse unless fixed.
**So, first of all, a guard: the body wins over the dials** (the architect's default). After the dials are added up, every pose is brought back inside the limits by the smallest change (hips lower until the legs reach, the foot lifts less, the bat turns toward what the wrist can hold), smoothly over time, as `finish.py` does for the finish. Don't shrink the ranges to hide it: that would take the variety away.

**The limits themselves come before the guard,** because it enforces them. Today they are the first session's judgement, except the separation limit (from Morishita's measured hitter). Set each from a published range of motion and name it. First comparison with two common clinical tables (read from search summaries only, the tables themselves not opened): wrist bent back 60 to 70 degrees (ours 70, but ours counts bend and sideways cocking together), forearm turn 80 each way (ours 80), elbow bend 140 to 150 (ours 140), knee bend 135 to 150 (ours 125: tighter), neck turn 60 to 80 (ours 85: **looser**). Those are ordinary people, slowly, in a clinic; **use athletes' numbers where they exist** (the owner, Dec 23). The clearances (bat to back, forearm to forearm) come from our body's own thickness.

**How a dial behaves with the guard** (the architect's default; the owner asked, Dec 23): every dial keeps its full range, and the guard returns the nearest pose a body can hold. **What the engine decides never gives way** (bat speed, attack angle, each ball's contact depth and direction), because the picture must match the result. **Looks give way first** (bat wrap, hands, kick height, then crouch and width), each by as little as it takes. The dial just changed gives way last. The function returns both what was asked and what was given, so a page can show it ("asked 43 in, got 39").

**Do** (the order is the owner's: "Go with that order"): the limits, the guard, then the three points in order; keep the bat speed, attack angle, the measured turn, and the hips-chest order and gap the owner approved. If meeting the ball further out front changes the study's joint angles at contact, say by how much. Then the finish's share of one hand.
**Looks:** 1, moving stick figures, today beside new, from the side, the pitcher and above, plus the ends of each dial. 2, one render. The owner says yes between them.
**Done when:** the plain batter sits within 1 in or 2 degrees of MLB's middle on all three; `tools/extremes.py`, with the new ranges put in, shows **no broken batter in any of its four groups**; the bat still meets the ball within an inch; the owner says yes.
**Not here:** the other dials (card 4), pitch location (piece 6). No strain or injury model: joint limits only keep drawn poses possible. Injury risk belongs to the engine, later (the ratings architect, after the owner's remark there: "I dont want us to be too involved in it, but joint strain is prolly a cause of injuries").

**Joint limits to bring inside here** (moved from card 3, Dec 23): rerun `player/audit.py` after the swing session hands over and clear what is left; at commit b6bb002 it was the back wrist in the stance and load (74 to 75 degrees, limit 70), the neck as the front foot lands (89, limit 85), and the low croucher's front ankle (52, limit 50).

**After the hand-over (f309034):** the ranges now live in `player/params.py`, so read the dial ends from there (`R` in `tools/extremes.py` still holds the older ones). The 70% one-handed finish is already in. Left over: 5 of 40 generated hitters with the front grip more than 30 degrees past the limit just after contact, 5 with a limb 0.8 to 1.4 in short.
