# 7b2q9: the last candidate for the man on second on a grounder. What I expect, written before each read
**Written before any seed of 651 to 658 was played** (Dec 29, 2026). Seeds 643 to 650 are spent; these figures lean on their logged plays (`../r24-07b2q8/out/reach.txt`).

**The lever is in and proved with its keys absent:** `gametest 1000 7` on the patched copy: off `7aa3cff8`, `hbfw` `8044a012`, `second2` `2e192668`, `second2s` `a117a4ae`. With them: `second3` `c770531a`, `second3s` `6b00f59a`. So the arms differ from `second2`, `second2s` and each other there; the same is shown on a season (hashes of the logs) before anything is read.

## How two gates are read (settled now)
- **Short's slope by the clock:** "within two errors of -1.15" is read as every other two-error gate here: the pair's error (ours and MLB's .16). The distance in MLB's error alone is printed beside it.
- **The runners' 10th, 50th and 90th** are read, not gated: a season of ours has about three runners with 15 chances. Printed three ways: 15 chances over MLB's three seasons, one season with 8 or more (both sides alike), and the arm's rule put on MLB's own runners' own balls.

## Told: `second3`, the judged arm, four seasons
| Row | MLB | I expect | Passes |
|---|---|---|---|
| Second alone, none out: held up out | 31 65 3.6 | 30 66 3.2 | 97 in 100 |
| Second alone, one out | 27 69 3.5 | 31 66 3.3 | 97 |
| Second and third, none out: held up | 59 38 | 58 41 | 95 |
| Direction, slices within 10 | | 10 of 10 | 98 |
| Who, within 10 | | 5 of 5 | 98 |
| Short's slope by the clock | -1.15 (.16) | -1.15 (.15) | 93 |
| The infielder's own outs | 56 (4) | 57 to 59 (4) | 95 |
| *The failed throw (read)* | 7.2 (1.8) | 14.4 (1.9); 13 to 16 | *known miss* |
| Fast less slow in front, one mix | 6.9 (2.1) | 8 (2) | 96 |
| Between runners, one sd | 8.7 | 10.4 (1.1) | 87 |
| 628a's, A and B | | as `second2`: near the edge are first to third on a ground single (36.6, edge 37.5), B8 center (4.6, edge 5), the runner alone (27.3, edge 28.7), B1 right, B3 one out | 65 for all of them |
| **Every gate at once** | | | **1 in 2** |
- `second3s`: outs 54 to 55, failed throw 14.1 to 14.4, between runners 3 to 4 (misses if it were gated); every other row level with `second3`.
- **What Daring adds:** the spread between runners alone, 4 in 5. No other row more than two errors apart, but over some 32 rows one or two will be by luck.
- **Double plays, wild pitches (.328), runs (`hbfw` + .02, error .03), homers:** level.
- **Going rates on MLB's own balls:** `second3` about 50, 73, 89; `second3s` about 55, 71, 85.
- **Who cancels:** in front, the pitcher's ball too low against the third baseman's too high: still there, 3 in 5 (the lever doesn't touch either).
- **Against its own chances** (section 2 of `read646.py`): no row more than three errors out; if one is, the patch is wrong, not the rule.

## Build seeds 651 to 654: what would make me mend the patch
Short's going not the chance the arm's sizes give for the logged seconds; or any fielder but short moved against `second2` beyond luck. Nothing else. The sizes stay the hand-off's whatever is read.

# After the build seeds, before the judged seeds are played
**The patch is right, and nothing was changed** (`out/build-*.txt`; the logs of the four arms differ on every seed, `out/hashes-build.txt`).
- Short's slope by the clock from the log: `second3` -1.10 (.15), `second3s` -1.40 (.18), `second2` +.01 (.15).
- Every fielder's goes are within two of the draws' own errors of the arm's sizes, in both arms. Short's share stays (64.1; `second2` 62.9).
- `second3`: every gate but the read row reached. Outs 54 (5); failed throw 13.9 (1.9). `second3s`: the same, and the spread missed (none; MLB 8.7).

**Told for 655 to 658** (as above; what the build moved):
- `second3`: outs 53 to 61; failed throw 13 to 16; slope -.9 to -1.4; between runners 8 to 11.5; fast less slow 5 to 9; ten of ten; five of five.
- Every gate but the read row: **3 in 5** (up from 1 in 2). If one misses, first to third on a ground single, B8 center or the spread, and by under one error.
- `second3s`: only the spread (under 5) and the read row (12 to 15) miss.
- By side: the pitcher's ball to the right of him 10 or more too low, short in front 3 to 5 too high; no other cell out by two errors, give or take one by luck.
- *Homers and runs level with `hbfw`.*
