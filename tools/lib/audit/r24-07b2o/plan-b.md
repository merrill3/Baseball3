# 637b: 637's outs on singles beside 632's and 634's. Told before the count (Dec 29, 2026)
Both tables are known to me; `both.py`, `cells.py` and `mlb.py` (whole) are read for what 632 counts. The steps between the two are not counted yet.

**What each counts, from the code**
- **632, 634:** a single, second base empty, under two out, launch angle 9.5 or more, an outfielder had it, no bunt, no error in the words, not Denver (ours: not Montreal or Denver), out at third on a try for third (a man put out at home had made third: not an out). Outs **of tries**.
- **637:** every out of the man on first on a single in the air (Savant's word for the ball, not the angle), any outs, second taken or not, any base, errors in, all parks. Outs **a season**.

**How:** `singles.py`, on 637's own rows (`x.pkl`, `o.pkl`): from 637's set to 632's, one condition at a time, each year alone, ours on 623 to 626 beside. No new reader; no season played. First check: MLB's 22, 11 and 9 outs must come back from my rows; if not, stop and find why.

**Told**
1. 22, 11, 9 come back within one play each (4 in 5).
2. The largest step is second base taken: the man on first behind a runner who scores, put out at third on the throw home (2 in 3). Two out is the next (1 in 2).
3. Under two out with second empty, center and right are level in my four seasons too, within two errors (3 in 4).
4. With second taken ours are out less often **of tries** in every field (2 in 3), and that is where 18 against 6 comes from.
5. Second to home: right's 24 against 8 shrinks as outs of tries; still short by two errors (1 in 2).
6. At least part of the gap is that ours has fewer such plays or tries, not surer ones (1 in 2).
