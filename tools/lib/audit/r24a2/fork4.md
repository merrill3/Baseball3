# R2.4a, try 2's judge: every band as a number, written before any seed from 125 on is played

`phase2-r24.md` 3.4g with its edits (ruling: `state.md` 432 and 433), over `fork3.md`, `fork2.md` and `fork.md`. Nothing here changes after this file is committed.

- **The build:** `build2.patch` (round 2's point), no further fitting. The salted copies differ from it only in `residOf`'s two salt lines.
- **The judge:** seasons **125-148**, head and build, each also with own draws zeroed; the first two salted by seed (`125-` ...). Played once, read once, all 24 pooled. No partial look,
  no refit, no more seasons after. **CH's hanger reads the same 24.**
- **Every band below is fixed** (`bands.json`), worked out once from round 2 on 104-124 as `fork3.md` defines them for six seasons (`bands.py`, standard errors of 1,000 draws). `judge.py`
  loads them; it works out no band or standard error and rescales nothing by the number of seasons. Tried on 104-124: 104 lines, none missed (`out/judge-trial.txt`; `chance.py`'s numbers).
- **Gate 5:** Mastery's worth on `r24a-125` to `r24a-130`, not salted, within 20 % of the head's; all seven directions above 0.
- **Before the judge, on the build:** the ladders on seed 58 with `driftcheck.js` (unnamed flagged at most 1 %), a season's time (at most +5 %, alternating single runs, median of
  three), `seasontest.js` (seeds 1, 2, 3), `boot-check.js`, `gametest.js 1000 7`, all tests. A miss there is a miss.
- **The fork:** all pass, it ships on this branch. Any miss: try 2 used, `js/` and the tests back at the head, the build kept as a patch.

## The four-seamer, seams, league
| Line | Band |
|---|---|
| 1 ride | 0.75 to 1.12 |
| 8 spin rate | 0.72 to 1.23 |
| 8b spin rate, break held | 0.04 to 0.52 |
| 9 efficiency | -0.1 to 1.21 |
| 10 ride per SD of spin (inches of ride, the plain SD) | 0.44 to 0.74 |
| 4 seam FF | 0.39 to 0.97 |
| 4 seam SL | -1.13 to -0.55 |
| 6 hanger all | 0.953 to 1.503 |
| 6 hanger FF | 1.182 to 2.076 |
| 6 hanger SI | 0.656 to 1.81 |
| 6 hanger SL | -0.345 to 1.012 |
| 6 hanger CU | 0.099 to 1.95 |
| 6 hanger FS | -2.198 to 1.605 |
| 6 hanger CH | at most 2.51 |
| 6 league.runs | 4.285 to 4.615 |
| 6 league.hr | 1.0399 to 1.2401 |
| 6 league.k_pct | 21.785 to 23.215 |
| 6 league.bb_pct | -0.3025 to 0.3025 |
| 6 whiff | -0.98483 to 0.98483 |
| 6 babip | -0.00572 to 0.00572 |

(BB %, whiff % and BABIP: build less head. Hangers: runs per 100 pitches, the mean of the 24 seasons.)

## By type
| Line | FF | SI | FC | SL | CU | CH | FS |
|---|---|---|---|---|---|---|---|
| 2 whiff spread, points | 4 to 5.581 | 2.978 to 4.311 | 4.618 to 7.048 | 6.455 to 9.006 | 6.031 to 8.415 | 5.887 to 8.213 | 6.82 to 10.533 |
| 2, the head counts as outside beyond MLB +- | 4.791 +- 0.79 | 3.644 +- 0.664 | 5.833 +- 1.186 | 7.73 +- 1.276 | 7.223 +- 1.192 | 7.05 +- 1.163 | 8.677 +- 1.774 |
| 3 SD of break, build against head, % either way: ivb | 5.5 | 6.3 | 8.61 | 5.5 | 11.69 | 8.33 | 14.06 |
| 3 SD of break, build against head, % either way: hb | 5.5 | 6.63 | 8.94 | 5.5 | 10.37 | 8.19 | 13.54 |
| 3a own shift, in: ivb | 0.064 | 0.05 | 0.05 | 0.05 | 0.052 | 0.057 | 0.14 |
| 3a own shift, in: hb | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| 3b own draws zeroed, in: ivb | 0.064 | 0.05 | 0.05 | 0.05 | 0.052 | 0.057 | 0.14 |
| 3b own draws zeroed, in: hb | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| 3b rest, in: ivb | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| 3b rest, in: hb | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |
| 3c as played, in: ivb | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.324 |
| 3c as played, in: hb | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 |
| 3 pitch share, points | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 |

Gate 2's second way to pass stands: where the head on the judge's seasons is outside its own half-width (second row), the build passes if it is no farther from MLB than the head.
3a and 3b's rest leave out the few pitches of pitchers not in their league at the start; 3b's weights are the normal (salted) head's pitches.

## What a pass will not prove (from the fourth read, said beforehand)
- **9, efficiency:** the band's top is 1.21; MLB reads 0.21. The build passes at about five times MLB's worth.
- **2, "no farther than the head":** a type can pass outside its band if the head is worse.
- **3a, the splitter's ride:** a real shift of up to 0.14 in passes.
