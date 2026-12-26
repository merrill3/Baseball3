# Step 4b10d: look for a fastball early, wait with two strikes (build behind a lever, off by default)

**One goal:** on the same types and places, our hitters' misses change with the strikes as MLB's do. Strikeouts should then come back by themselves; **never fit to the strikeout rate.** Report in `state.md` section 527. Branch `claude/r24-04b10d`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 526, 526a; `js/core/pitch.js`: where a swing's timing is drawn (`swing.timing`), `resolve`, `expect`; in `js/core/tune.js` `SWING` (`noStrike`, `oneStrike`, `twoStrike`, `slow`, the timing numbers) and `CPU.swing`'s timing if any. Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{bystrikes,ksum,misscount,homeedge}.py`, `tools/lib/audit/r24-04b10c/` (its pickle maker `he.py`, season reader).

**Always on:** `tools/lib/audit/r24-04b10c/arms/hu2.json`, unchanged.

**What MLB shows** (526a, 2.1 million pitches): from none to two strikes, on the same places, misses fall 15.6 points on breaking pitches, 17.6 on changeups and splitters, 5.2 on fastballs (ours 7.0, 8.9, 7.9), while the bat comes 4 to 6 degrees later on every type.

**Part 1, on MLB (short).** By strikes (and balls: ahead 2-0, 3-1 against 0-0), type group and velocity: Savant's `attack_direction` and `miss_distance`, on the same places. Is it a shift of the whole timing curve, a narrower curve, or both? Whole curves, not means. Does 2024 agree with 2025 and 2026?

**Part 2, the lever.** A lean of his timing by strikes (ms: early before two strikes, later with two), the same number for every type, so that the types' differences follow from their speeds. Then refit `noStrike`, `oneStrike`, `twoStrike` beside it, since they stood in for it. A number by type only for what is left over, and say how much that is. A better reader (Recognition) should need the lean less: check on MLB that it is so, or leave it out.

**Watch:** a later bat sends balls the other way and earlier bats pull. Pulled share and hard contact by strikes are read beside MLB's (same places, 95+ mph a ball in play: breaking 28.7 / 29.7 / 27.9, ours 32.0 / 31.1 / 26.3; changeups 27.1 / 28.3 / 28.6, ours 34.0 / 32.8 / 28.7). The league's launch and direction curves were fitted in 512 to 522: they may not get worse.

**How to work:** paper first (the same swings, new timing), told numbers written down, then seasons 104 to 107 (two tries at most), judged once on **365 to 368** beside HU2 and today's game on the same seeds.

| Measure | Now (HU2) | Passes at |
|---|---|---|
| Misses by type group and strikes on the same places (9 cells) | up to 4.8 off | none over 2 |
| Misses by type (8) and strikes, all swings | up to 7 off (sweepers with two) | none over 3 |
| Misses with two strikes by height, fastballs and slow pitches (`misscount.py`) | up to 11 off | no cell with over 300 of our swings over 5 |
| Misses in all by strikes | 26.6 / 26.8 / 25.9 against 25.8 / 25.8 / 24.4 | within 1 |
| Launch, direction and exit-speed curves (`whole.py --where`) | read | typical gap no more than .2 worse |
| Strikeouts; walks; runs; homers | 23.8; 9.0; 4.38; 1.09 | *read:* 21 to 23.5; 7.2 to 9.2; 4.1 to 4.8; 1.05 to 1.2 |

Read as well: fouls a contact with two strikes (ours 53, MLB 51.5), curves' and changeups' wOBA, strikeouts by times through the order, Contact's and Velocity's worth.

**Count foul tips as misses** (MLB's `foul_tip`; ours has none) and weigh counts by how often they happen: 4b10c's `ks.py` did neither.

**Stop rules:** two tries. If the nine cells pass and strikeouts still leave the band, stop and show by count where they come from. If something is off and you can't show why, write the puzzle down with its tables and stop. Lever off: every test in `CLAUDE.md`, checksum `8f71bea7`; lever on: `gametest.js 1000 7`. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
