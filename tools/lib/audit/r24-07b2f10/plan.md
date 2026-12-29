# 7b2f10 (report 654): the infield's level like for like. What I tell, and when
*"Through" below always means an outfielder ended with the ball, on both sides, of 1,000 low balls (launch under 10), unless a line says otherwise. Minus: ours lets too few through.*

**Seen already, so not guesses** (Dec 29, 2026): the brief, 621, 633, 651 to 651d and their numbers; the architect's four guesses in 651d. The fields of one hitter's positioning page, not its spread: every man of the seven on every time up, the park he stood in (0: the hitter's own), men on in three groups, no play and no fielder named. The engine's `hot()` (`js/core/ball.js`): **"gets by" is a man who had already reached the ball (`firstStop`) and didn't have it; the engine never says he touched it, the ball's path doesn't bend, and he is out of the play for 1.5 s.** So ours is "reached and lost past him", and a scorer's "deflected by" is only the part of it that he touched. The checksum with my counter: `8044a012`, the hand-off's.

## Part 1, the old bench (before it is run)
- The bench: the scratch engine of the hand-off (`pair.patch`, `N1`'s line), levers off `7aa3cff8` (met). `cause9.py`'s own way: MLB's low balls, everything tracked, starts `M`, four draws, the same balls both sides.
- **First control: 633's printed rows must come back** with the old count: `v0` -9.3, `P0` +12.9, `Q0` +13.6, `N1` +10.4, each within .7. If not, the bench isn't the same and nothing else is read from it.
- The new count: MLB's through also holds a ball off a glove that an outfielder picked up (`defl.pkl`, 651c). Nothing changes on ours. So the four arms must move alike, by the share of those balls: *arithmetic, told -9.5 (9 in 10).* `v0` about -19; `P0` +3.4, `Q0` +4, `N1` +1.
- By speed, `P0` `Q0` `N1`: too many through at 0 to 80, and at 98 up near level or too few (6 in 10). By degrees from the man (the usual spot nearest the ball's line): too many through far from him, still (6 in 10).
- Errors by games drawn again, and each year alone. The reading's own price (+3.2, squares) is kept beside, not taken off.
- **What decides "turned away by the count":** (a) if with the new count an arm's level is within 5 of zero, the level no longer turns it away; (b) the 66 cells and the plays run again are other gates, and whether *they* counted the unlike way is read from their scripts, and rerun if they did.
  Told: the plays run again don't use "through" (they passed then), the 66 cells do, by charged hits; the cells' misses shrink but don't all go (5 in 10).

## Part 2, the cells by feet aside
- `seas7.py CELLS RULE=fit ARM=like DEFL=1`, on `like`'s own four seasons. Told: "ours lets more through close to the man at 98 up" (+2 to +10) shrinks to under half (7 in 10), and "fewer through 10 to 25 ft aside at 90 to 98" grows (8 in 10).

## Part 3, MLB's own scatter
- **The source:** the hitters' positioning pages, 2024 to 2026: every man, every time up. It never saw which ball was hit or who had it, so it is outside the fit. *What it doesn't hold: the count, the outs, the pitcher, the man's name.*
- **The split.** (1) *The club's usual spot for that batter:* times up of one hitter from one side in one season in one ROAD park (so one fielding club) with the same men on. The spread about the group's own mean, freed for its mean (n less 1), the 10 ft square's 100/12 taken out. At home the club isn't named, so home times up are left out. (2) What the count and the outs explain of that: from the plays' list (they are in the pitch file), by man, within one game and batter's side, taken off as a share. (3) What a group's mean differs by from our rule's spot is the club's choice for the batter, or the club's habit, or the day: shown, not called scatter.
- **The reader first on planted scatter:** the real groups with their real sizes, middles drawn anywhere in the square, planted 0, 3 and 6 ft each way, squared to 10 ft. Mark: 3 and 6 read back within .3 ft; 0 reads under 1.5. If 0 fails the reader has a floor and I say it.
- **Distances:** 10th, 50th, 90th of a man's distance from his club's usual spot. Raw ones hold the square and the group's own mean's error, so they are found by planting: a bell, or two bells of unlike size, that gives back the raw spread and tails.
- Told, sd across; deep, ft, nobody on: short 4; 4. Second 5; 4. Third 4; 7. First 3.5; 5 (each within 1.5: 5 in 10). The 90th distance about 10 ft (6 in 10). *Smaller than 621's across, since the club's day and the batter are out.*
- **The level once more:** our seasons 631 to 634 with those pairs in `BALL.spot.inf` (`meas`), by direction, who ended with it. Told: -17 to -23 (6 in 10), a little under `tight`'s -17.6, because less scatter lets fewer through. *What "scatter" means decides it:* the club's day and habits that our rule lacks also let balls through in MLB, so 621's (all that is left about our rule) and this one bracket the truth. I'll say which I take and why.

## Part 4, the glove
- Balls by feet from the nearest man's usual spot, sideways, to the ball's line: 0 to 3, 3 to 6, 6 to 10, 10 to 15 ft. Usual spots are the four men's means by batter's side and first held or not, on each side its own. Nobody is charged. Three shares that add to 100: **an out** (someone out on the play); **an infielder or the pitcher or catcher ended with it and nobody was out** (hits, errors, choices); **an outfielder ended with it.** Errors shown apart. *MLB's error that ran through to an outfielder isn't told by first touch; I count how many errors there are, as the most it can move.* The scatter alike on both sides matters, so ours is `like`, with `tight` and today's beside.
- Told: within 6 ft of the man ours makes fewer outs at 98 up and lets more through (6 in 10); at 10 to 15 ft ours makes more outs and lets fewer through (7 in 10); infield hits too many mostly at 6 to 15 ft (5 in 10).

## Part 5, the pairs
- Legs against scatter: `meas` or `tight` less MLB (legs), today's less that (scatter). Reached against lost: all we reach less what gets by. Through against infield hits, outs beside. Error each; and the game's reading if one side only were mended. Sums are marked as sums.
- Told: legs alone would leave the game 9 to 14 too many through; scatter alone 15 to 20 too few (7 in 10).

*Anything read after this list was pushed and not told here is named so.*

**Part 3 read (Dec 29, 2026), before any level.** The first reader (`scat10.py`) passed its planted test and I doubted it all the same: it gave .2 to 1 ft deep at short and second. Its planted middles were spread evenly over the squares; the real ones pile up at one depth, and a true 2 ft deep then reads as 0. *A second reader (`pair10.py`), written after seeing that, fits the middles too and gives planted piles back within .1.* It says the same: short and second stand within about a foot in depth with nobody on (the rule keeps them on the dirt, and they stand at its edge). Told 4; 4 and 5; 4 ft: across right, **deep wrong**. The pairs for the reading arm `meas` (deep, across): first 4.3, 2.5; second 4.3, 4.1; third 7.5, 3.4; short 3.7, 3.4, which hold the infield in and back as far as outs, bases and count don't explain it. **Told for its level, by direction, who ended with it: -19 to -23 (6 in 10)**, 621's across being 5 to 6 at short and second.

**Got (654):** in `state.md` 654, "Told and got". The context passed the 250,000 stop without my seeing it (357,822).
