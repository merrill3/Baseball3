# Plan of 7b2f56 (report: `state.md` 725). Written and pushed before any row was read. Measuring and paper only; no verdict
**In-sample.** The bands and the three composites were fixed by the architect after 723's and 724's rows on these same seasons (631 to 634) were seen.

## How a composite is put together
- **The unit is one ball in play of one played season.** P, Q and R take every ball whose exit speed falls in a band from the setting the brief names for that band, with all its recorded columns (state, runner, what he did), from all four seasons. Its season number stays its "year" for the error.
- **Balls in the air are taken by the same rule** (their exit speed), since every ball has one; the brief's "from `t16f`" is for a ball with none. Both frames the readers use hold only launch under 10 degrees.
- **The bat's weights** (`wb`, the fair ruler: ours weighted to MLB's mix of bats) are worked out again on the composite with lib26's own `mix` and `bat`, never carried over from the arm.
- **Seam:** the brief's bands cut at 75 and 95. 722's rows and 723's nine cells cut at 75 and 90. So their "75 to 90" is all k75 (P, R) and their "90 up" is part k75, part k150.
- **A composite is not a season.** The balls come from games that went differently. Not read from it: runs; balls in play a game as a result (only as proof); anything that follows from the order of plays (who is on when a later ball is hit). k150's games hold more balls, so the hard band is a touch over-full: printed in the proof.
- **Null copies:** the four settings are also played with `BALL.nil` (722's null), and the same three composites are put together from them (Pn, Qn, Rn): the same rule on other draws, for noise only; no fourth composite.

## Which reader gives each row
Older readers run from a copy of the audit folder outside the repository (`/root/w/aud`), so nothing can write into another step's folder; their tables are copied to my `out/`.
| Row | Reader |
|---|---|
| Proof: balls in play a game, all and low | `proof56.py` (lib33's own count, by band) |
| a. In front by man and band, by state; feet | 723's `part2.py`, unchanged but for its frame (`run56.py`), 723's `rule.json` |
| a. Pick-up depth 10 25 50 75 90 | `part1.py`, on the same frame (both sides' 15 ft squares; ours' true feet beside) |
| b. Hits of 100 had by man and band | `part1.py`; by depth: 722's `other50.py`, pooled by 723's `over90.py` rule |
| c. Near second, third from 135 ft | 723's `part2.py`; wild throws: 722's rows |
| d. Infield hits, hits of 1,000, double plays | `other50.py` (fair ruler), 722's rows, `part1.py` by band: of 100 chances, and each band's share of the gap |
| e. The 75 rows | 722's `read50.py` table with `t16f` in today's place, then 723's `moves.py` |
| Part 2 | `part2.py` (mine) on 723's frame, with the batter's sprint joined from 717's |

**Part 2's measure.** Short, second, third; under 75 mph; nobody on; low balls he had (caught ones out), as 723. For each cell: had of 100, hits of 100 had, errors off. **The cell's excess = (our share of balls there x our hit rate) less MLB's same product, in hits of 100 had; its share is that over the whole excess (this scores the architect's line 5).** Beside it the rate part alone: our share x (our rate less MLB's). Depth and feet bands are MLB's own 10 25 50 75 90 for that man and ball.

## Told beforehand (mine)
1. P's infield hits 66 to 74 of 1,000 low balls: 3 in 5. 2. P's double plays of 100 chances under 44: 3 in 5. 3. The double plays waiting loses fall mostly (over half) at 75 to 95: 3 in 5. 4. P moves more of the 75 rows away from MLB than toward: 3 in 5. 5. Hits past MLB's 90th depth are still over 30 in P: 3 in 5. 6. P and Q are within two errors of each other in infield hits: 1 in 2. 7. Third's hard balls in front in P are within two errors of MLB: 3 in 5. 8. Short's soft surplus: the largest launch cell is under -20 degrees: 1 in 2.
