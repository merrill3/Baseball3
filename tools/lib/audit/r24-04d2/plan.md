# 4d2 (743): plan, written and pushed before any new rate is read
Measuring only; spent seasons 631 to 634; nothing under `js/`; no build proposed. Proof shown first: levers off `7aa3cff8`, `joined2` `954ebf17`, both "all checks passed" (seed 7, 1,000 games, this repository).

## The code in words
`familiar` (`pitch.js:79`): points x looks already had today; the share of pitches not read x .9577 a point, the timing's spread x .9925, a mishit's lost speed x .9951. `CPU.pitch.times`: the game's first pitcher throws fastballs x 1, .745, .699 by look. A lever gives only the line (0, 1, 2 looks), not a step: the first look against the second at `points` p is a step of p; the third look is where the two differ.

## Arms (`arms.js`, lever files in `arms/`, each `joined2` and one lever more), four seasons each
`p0`, `p1` (the base), `p4`, `p8`; at 4 points one word set to 1: `u4` (unread), `t4` (timingSd), `q4` (square); `p1f` (1 point, fastballs flat). After part 2: `pS` and `pSf`, S the whole number nearest the size that gives +2.05 strikeouts (chosen after rates are seen, by that rule). If S is 4 or 8 only `pSf` is new.

## Rows (the sums are 739's: `lib739.py` imported, its own levels; my reader and `out/` are in this folder; each season read alone)
1. **Gain, first look less second**, starters, starts of 18 batters or more: strikeouts, walks, wOBA paired (same hitter, same start); misses a swing, fouls a swing, swings and chases with no strikes, wOBA on contact against own levels within those starts. All hitters, and home hitters alone. **Second less third**: the same in starts of 27 or more.
2. **Straight line:** the gain on `points` 0, 1, 4, 8 by weighted least squares; a bend is a quadratic term past two errors, or a point more than two errors off the line.
3. **Words:** `p4` less `u4`, `t4`, `q4`; do the three shares add up to `p4` less `p0`?
4. **Which step carries the strikeouts:** 739's swap of one step at a time (misses, fouls, swings, zone, calls).
5. **The size:** strikeouts +2.05 from the line, its range from both errors; the other rows at that size from their own lines, beside MLB's home hitters.
6. **Who gets first looks:** strikeouts, walks of 100 batters and misses of 100 swings, raw less the league's: starters' look 1, 2, 3, relievers all; regular starters (over 70 % of their batters as a starter) beside. Also the same pitcher in both roles.
7. **Rows to judge:** strikeouts against own levels by batters faced 1-3, 4-5, 6-9, 10-18, 19-27; second look to third; innings 1 and 2-3 less 4-6, all pitchers; relievers' first three batters less their 4 to 9; strikeouts in all, raw. MLB's error: the larger of the count's (a game as a unit) and the years'. "How often a right model lands": bar two of MLB's errors, the model's draw on four seasons, both noises in.
Ours' error: the larger of the games' and the four seasons' spread. Different means past two errors. Balls in play a game are printed beside MLB's first. MLB: 2024 to 2026 by 739's `fetch.sh`, outside the repository, counts only.

## Mine, told beforehand
1. A point is worth .25 to .45 strikeouts of 100 between first and second look: 3 in 5.
2. `unread` carries more of the strikeout gain than the other two words together: 3 in 5.
3. At the size that gives +2.05, contact breaks: the second look's wOBA on contact is up on the first by more than MLB's by two errors: 3 in 5.
4. At that size walks go further the wrong way (-.5 or lower; MLB's near 0): 3 in 5.
5. At that size the second look to the third is past two errors from MLB's -.2 ± .5: 4 in 5.
