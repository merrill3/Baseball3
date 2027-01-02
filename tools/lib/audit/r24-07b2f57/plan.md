# Plan, 7b2f57 (745): the hand-mark sweep. Written before any of MLB's values was counted
**Already seen when this was written (code only):** the chain of readers behind 717's 75 rows (`lib48.py` down to `lib24.py`), and that no steal reader (`r24-07b2u*`) names `hc_x` or `hc_y`. No MLB value.

## How a row is classified
Follow every column a row counts, filters on or weights by, back to Savant's own column. A row reads:
- **a** the hand mark's DEPTH: distance from home, a cut by it, or a distance from the mark to a base or a man;
- **b** the mark's direction only, for any of its balls; **c** the tracked point; **d** neither.
- A row that uses more than one is listed under each, the nearest to (a) first. "Present or missing" of a mark (a null test) is not depth; said where it happens.
- A depth read from the mark only as a fallback counts as (a), with the share of the row's balls it touches.

**Words.** Any text match in the play's description that decides the row's numerator, its out-of or who is counted. Three kinds: an ADVERB ("sharply", "softly" and the like); a KIND word that filters ("bunt", "lines out", "deflected by"); a word that IS the thing counted ("throwing error by"). Only the first two can follow the result by accident.

## What is re-counted
1. Rows under (a): with the tracked depth in place of the mark's, on the same plays; old beside it. If no row is under (a), the (b) rows are re-counted with the tracked DIRECTION left out or in, to bound what the mark can do there.
2. Rows with a filter word: the word's share on plays that made no out, one, two; then the row without the word, using Savant's own `bb_type` and `events` in its place.
3. Inputs of `t16f`: which MLB positions each was fitted to, and whether the reader took the mark's depth. Where it did and the plays are at hand, the same target by mark and by track.
Error: the larger of the count's and the three years'. Past one error = |new - old| over the OLD row's error (the same balls are in both, so this is a size, not a test). Each old value must equal `r24-07b2f48/out/rows.txt` to rounding before a new one is printed. Nearer or farther: |ours - new| against |ours - old|, ours from 722's printed rows.

## Told beforehand (mine)
1. None of the 75 reads the mark's depth: 4 in 5. 2. Five rows read its direction (A's strips): 9 in 10. 3. No adverb in any of the 75: 9 in 10. 4. The filter "lines, flies, pops out or into" moves no row of C, D, E past one error when `bb_type` replaces it: 2 in 3. 5. At least one input of `t16f` came from the mark's depth: 2 in 3.
