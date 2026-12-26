# 4b10e: numbers written before any season of the new arm (seeds 104 to 107)
**The paper tool** (`rethrow.js`): every pitch of S2's seasons thrown again at the same count, type and side with other levers. S2 re-thrown against S2 played, balls by place at 300, 800, 1,500 pitches up: 3.19, 2.92, 3.05 against 3.10, 3.01, 3.05.
**S2's own table** (104 to 107; the brief's was HU2's): own middle .105, .099, .093; scatter .057, .059, .063; height .157, .143, .164; balls 3.10, 3.01, 3.05. Ties of the first pitch with two strikes .49, with three balls .82.
**What makes the balls at 1,500 up (parts taken out one by one):** all 3.05; without own places 2.26; without the own miss 2.77; without Command 2.58; without Zone Intent 2.88. So no single part does it.
**What MLB shows** (`parts.py`, `aimmiss.py`, `slopes.py`):
1. *Own places, by parts:* a pitcher's own side belongs to the batter's side (.08 ft for all types together), hardly to all pitches (.05); ours had .10 and nothing. Height by type .14, by type and batter .08 (ours .17, .03).
2. *Counts:* the first pitch, behind, even or 0-1, two strikes and three balls each have their own draw; even or 0-1 and two strikes share one; with three balls pitchers are more alike.
3. *Aim against miss:* a foot more of scatter goes with .60 ft nearer the middle (ours .41), at every level of use, less with three balls. Ours fed only Command to the aim, not the hidden part of the miss.
4. *With three balls* what sets one pitcher's scatter apart is .8 to .9 of the usual (ours 1.07).
With 1 alone (own places at MLB's sizes) balls at 1,500 up stay at 3.00: the sizes of the places aren't the cause.
**The one number for regulars:** `PITCH.miss.regular.share` .78. 612 of our 618 pitchers with 1,500 pitches are starters, so it ties to the role. It narrows all that sets a starter apart (Command round starters' usual, own draws, Zone Intent).
**Arm C1** (`arms/c1.json`). **Told for 104 to 107:**
| | S2 played | C1 told |
|---|---|---|
| Balls by place, true sd: 300, 800, 1,500 up | 3.10, 3.01, 3.05 | 2.9, 2.5, 2.2 |
| Own middle; scatter; height at 1,500 up | .093; .063; .164 | .076; .054; .122 |
| First pitch with two strikes; three balls | .49; .82 | .45; .77 |
| Walk rate, true sd: 100 to 200; 350 up | 2.70; 2.63 | 2.5; 2.0 to 2.1 |
| Walks; strikeouts; runs; homers | | walks .2 to .4 lower; the rest as S2 |
| Command, ten points, runs per 600 batters | -3.35 | -2.65 |
