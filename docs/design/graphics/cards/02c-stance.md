# Card 2c: the stance after MLB's data
*Dec 23, 2026. The owner: "Address the oddities first, then model stance after mlb data, the three points you gave me. Check for drastic differences in the swing and finish as well if possible." Starts when the first player session has solved the oddities and handed over. Three of card 4's dials, brought forward.*

**What:** the plain batter stands and meets the ball like a typical MLB hitter, and three dials reach the real range.
**Comes in:** `player/` after that hand-over; its log; the numbers below (Baseball Savant 2026, 231 batter-sides for the stance, 519 for the swing; remake them from the CSV downloads `/visuals/batting-stance` and `/leaderboard/bat-tracking/swing-path-attack-angle`; no player's name in any file).

| | Ours | MLB 1% / middle / 99% | Do |
|---|---|---|---|
| **1. Feet apart** | 24 in; dial 19 to 28 | 17 / **30** / 43 | plain 30; dial 17 to 43; the width shapes the stride and landing instead of vanishing |
| **2. Open or closed** | 1 degree open; dial to 24 open, never closed | 50 open / **10 open** / 5 closed | plain 10 open; dial over the whole range; the front foot comes back to its landing spot in the stride |
| **3. Contact ahead of the body** (from the midpoint of the hips) | 25 in with the hips where they are at the top of the leg lift, 18 as in the stance | 22 / **31** / 39 | plain 31; a dial. First find out at which moment Savant places the hips |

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
| **Top hand lets go in the finish** | 45% of random hitters; the plain one keeps both on | 12 of 17 professionals (a 2019 ISBS study; small) | about 70%; ask the owner which the plain batter should do |
The rest of the finish has no MLB numbers, only the owner's stills: hands' height, bat, lean and weight stay with them.

**Do:** the three points in order; keep the bat speed, attack angle, the measured turn, and the hips-chest order and gap the owner approved. If meeting the ball further out front changes the study's joint angles at contact, say by how much. Then the finish's share of one hand.
**Looks:** 1, moving stick figures, today beside new, from the side, the pitcher and above, plus the ends of each dial. 2, one render. The owner says yes between them.
**Done when:** the plain batter sits within 1 in or 2 degrees of MLB's middle on all three; 200 random hitters across the full ranges are clean in `audit.py`; the bat still meets the ball within an inch; the owner says yes.
**Not here:** the other dials (card 4), pitch location (piece 6).
