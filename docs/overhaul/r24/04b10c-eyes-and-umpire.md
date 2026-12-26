# Step 4b10c: how high a pitch looks, and the shape of the umpire's zone (build behind levers, off by default)

**One goal:** on the same places, our hitters swing and our umpire calls as MLB's do. Then walks should come back by themselves; **never fit to the walk rate.** Report in `state.md` section 526. Branch `claude/r24-04b10c`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 524 and 524a; `js/core/pitch.js` `look`, `call`, `callEdge`; `js/core/manager.js` `swing`; in `js/core/tune.js` `CPU.swing` and the umpire's table (step 4b5; `state.md` 483, 483a only if needed). Copy scripts, don't rewrite: `tools/lib/audit/r24arch/habits.py` (with `homeedge.py`), `tools/lib/audit/r24-04b10b/` (its paper thrower, `whowalks.py`, season reader).

**Always on in this step:** arm A of 4b10b (`tools/lib/audit/r24-04b10b/arms/a.json`), unchanged but for part 0.

**Part 0, small, on paper:** sinkers' and sweepers' aim scatters more to the side than up and down (axis of the whole oval 41 degrees in MLB, ours 52 and 49). Fix by their aim's scatter only; nothing else in A may move.

**Part 1, the hitter's eyes (H).** Today he judges a pitch by where it crosses. MLB's hitters swing at slow pitches as if they were .4 to .5 ft higher than they end, and at fastballs as if .1 to .2 lower. Give the swing decision the height a pitch *seemed* to be heading for: the place it crosses plus a share of its fall (or rise) against what he expects from a fastball-like path. Try first **one share times the pitch's own movement and speed gap**, so that types follow from physics; use a number by type only for what is left over, and say how much that is. A hitter who reads the pitch (the engine's own read, `readChance`, Recognition) should be fooled less: check on MLB that better hitters' curves sit lower or not. Only the decision to swing moves; where the bat goes on a swing doesn't, unless you show it must.

**Part 2, the umpire (U).** His edges by direction: sides, low, high (524a's table), all three MLB years beside each other. Fit to 2024 to 2026 together. Say what 2026 alone would give (challenges moved MLB's zone).

**How to work:** on paper first (A's places, our habits against MLB's by type, count and place; `whowalks.py`'s sum gives the balls). Then arms **H**, **U**, **HU** on seeds 104 to 107; judge HU once on **361 to 364**, beside A and today's game on the same seeds. Write the expected numbers down before the seasons.

**What it must show (whole curves)**
| Measure | Now (A) | Passes at |
|---|---|---|
| Swing % by type group, strikes and height (524a's table, all 33 rows) | up to 29 points off | no cell with over 1,000 of ours more than 6 off; mean gap under 3 |
| Swing % beside the plate by side distance, the same way | read | no worse than now |
| High curves at 3-1 | 69 % against 8 | under 20 |
| Called strikes by inch, sides / low / high | up to 18 off | within 4 each |
| Balls a 100 pitches on the same places | 38.1 against 36.3 | within .5 |
| Walks; strikeouts; runs | 10.45; 22.1; 4.72 | *read:* 7.2 to 9.2; 21 to 23.5; 4.1 to 4.8 |

Read as well: misses a swing by type and height (more swings at low slow pitches bring more misses), hard contact by height, chase by hitters' and pitchers' skill, **pitchers' true walk spread (2.95, MLB about 1.5) and Command's worth (.22)**, walks with the bases full, `whole.py --where`.

**Stop rules:** two tries at most. If places pass and walks still leave the band, stop and show by place and count where they come from. If strikeouts leave the band, report it; don't retune misses. Tests in `CLAUDE.md` with levers off (checksum `8f71bea7`), and `gametest.js 1000 7` with them on. **Don't commit downloaded packages (`.whl`) or MLB data.** Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
