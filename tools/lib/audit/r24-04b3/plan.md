# Step 4b3: the plan and the predictions (written before the first result, Dec 24, 2026)

**The question:** in each of the 12 counts, how far is the game from MLB, which faults hide each other, and in what order should they be fixed? Nothing is built.

## The sides
- **Today:** the engine as it is. **B:** corners on 4b2's aim (`r24-04b4/reader/join2.json`, both patches, a scratch copy). Seeds 104 to 109 each.
- **MLB:** raw pitches, hashes checked. Main years **2024-25** (places, swings, whiffs, fouls, contact) with **2025's umpires** (480c's ruling; 2026 is recorded at another plane, so a table by place can't use it). Everything is read again on 2021-25 and on 2025 alone, to see whether an answer hangs on the years.
- wOBA uses one set of weights on both sides (`rule/mlb-card.json`). Bunts, pitchouts and automatic balls and strikes are set aside, and what that costs is said. Intentional walks are out.

## The parts
1. **The 12 counts:** plain rates for all three, then "at like places": our pitches, MLB's rate at that place, type and count. Errors: MLB by game, ours between seasons.
2. **The swap test:** seven parts, each a table by place, type and count: where pitches go (P), umpire (U), swings (S), whiffs a swing (W), fouls a contact (F), wOBA on balls in play (C), hit batters (H, small). Each engine gets MLB's version of one, of each pair, and of all.
   - **Tests first, or no result is read:** (a) each side's own counts through the chain give its own walks, strikeouts and first-pitch strikes within 0.03, wOBA within .001; (b) the fitted tables on their own pitches do so within 0.15 and .002; (c) all seven of MLB's parts give MLB's totals within the same.
   - **"Two faults cancel"** means: opposite signs, each at least 0.2 points of walks or strikeouts (.002 of wOBA), and at least 3 standard errors.
   - **Seasons decide:** the largest swaps are played in scratch copies (the engine's own choice is flipped just often enough to reach MLB's rate at that place, so hitters keep their differences).
3. **479f on both engines:** its own script's method, tested by giving 479f's numbers on MLB 2021-25 first.
4. **Whiffs near the edges:** size by type and count; the lines of code that set them, and which number could move them.
5. **Years:** every league line and gate in use, its years, whether MLB moved, what one rule would give.
6. **The drift list,** from the judges' saved seasons.

## Predictions
| | Guess | Sure |
|---|---|---|
| Today, MLB's umpire alone (2025) | walks +0.4 to +0.9, strikeouts -0.6 to -0.1 | 80 % |
| Today, MLB's swings alone | walks -0.2 to +0.4 | 70 % |
| Today, MLB's places alone | walks -0.9 to -0.4 | 75 % |
| Today, MLB's whiffs by place alone | strikeouts +0.1 to +0.6, walks within 0.1 | 80 % |
| Fouls alone | strikeouts within 0.4 | 60 % |
| The largest cancelling pair on walks is places against the umpire | yes | 70 % |
| All parts together give MLB's walks within 0.15 | yes | 85 % |
| B needs smaller swaps than today for walks, larger for strikeouts | yes | 70 % |
| Swings: too many at 0-2 and 1-2, too few at 3-2 off the zone | yes | 85 % |
| Umpire: our one edge is too tight at 3-0, too wide at 0-2 by about 0.1 ft each way | yes | 80 % |
| wOBA on balls in play by count: ours has less than half of MLB's spread (.345 at 0-2 to .422 at 3-1) | yes | 65 % |
| 479f on the engine: the count's arithmetic is steeper than the real change, as in MLB; ours has less behavior pulling back | yes | 60 % |
| Played seasons agree with the chain in sign on every swap over 0.2 | yes | 80 % |
| No single number in the engine fixes whiffs off two edges; the distance at `pitch.js` 264 would have to be round | yes | 75 % |
| 4b6 and 4b7 should be one step | yes | 55 % |

## Defaults (Claude's)
The years above; place cells of 0.05 ft (umpire) and 0.1 ft (the rest) near the edges; 0.3 ft is "just off"; the size that counts as cancelling.

*Known before writing:* 479 to 480b's numbers, among them whiffs off two edges (56 against 40), swings by count, and the walks chain (places about 0.65). So those rows aren't blind.
