# Step 4c: facing the opposite hand is worth what it is in MLB (measure, then build behind levers, off by default)

**One goal:** the platoon edge has MLB's size and MLB's parts, for left-handed and right-handed hitters each. **Never fit to wOBA;** fit the parts, read wOBA last. Report in `state.md` section 533. Branch `claude/r24-04c`. Opus, medium. You are the only session changing `js/`.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 532a (the table), 501b, 460, 527b (part 3, survivors), 528 and 529 (how timing makes a miss and contact); in `js/core/tune.js` and `js/core/pitch.js`: `PLATOON`, `TYPE.*.side`, `CPU.swing.seem`, `SWING.mistime`, `SWING.pass`, `CPU.pitch.place`. Copy, don't rewrite: `tools/lib/audit/r24arch/{platoon,homeedge,hitspread,whole}.py`, the season way of step 4b10e.

**What is known** (opposite hand less the same, the same hitters in both; MLB 2024 to 2026, 393 and 758 hitters / ours, C2 on four seasons)
| | wOBA | K % | BB % | HR % | wOBA on contact |
|---|---|---|---|---|---|
| Left-handed hitters | +43.5 ± 3 / +6.0 | -2.4 / -1.8 | +2.1 / +.2 | +1.3 / 0 | +45 ± 4 / +1 |
| Right-handed hitters | +19.3 ± 2 / +6.0 | -.8 / -2.3 | +1.3 / 0 | +.3 / 0 | +21 ± 3 / -2 |

Exit speed of all balls hit, opposite / same hand (mph), left-handed hitters: sinkers 85.5 / 81.4 (ours 82.8 / 82.1), sliders 83.6 / 79.6 (81.3 / 80.2), sweepers 82.6 / 77.3 (80.2 / 78.6), four-seamers 83.8 / 83.4 (81.2 / 81.2). Right-handed: sinkers 85.8 / 83.6, sliders 83.3 / 81.1, sweepers 81.7 / 79.3, **four-seamers 83.0 / 84.4,** changeups 80.2 / 82.1. The mix of types by side already fits.

**Survivors (the owner, Dec 26):** a left-handed hitter who still faces left-handers is one the club trusts there (23 % of their plate appearances; ours 28), so MLB's edge is if anything too *small* for a hitter drawn at random. Read it by how often a hitter faces the same hand, and in Triple-A and Single-A (Savant's minor league search, as 527e did) before you choose a target.

**Part 1, paper: where does the edge sit?** On MLB, with the hitter held, split it in order: types and counts; place; swings and takes; called strikes; misses; then on contact: exit speed, launch, direction, and what is left at the same three. For contact, ask what differs at the same type and place: the swing's timing, its angle, bat speed, or how far off the barrel. *Is it one thing (the ball comes from behind the hitter, so it is read later) or several?* Fit on 2024 and 2025, read on 2026. Then the same split on ours. Ten lines and one table; push.

**Part 2, build.** The smallest rule that gives MLB's parts, one mechanism if part 1 shows one. It should come from the pitch's side and path (types differ: four-seamers and changeups go the other way for right-handed hitters) and not from a flat bonus. Keep the levers off by default. Average results over both hands stay where they are: what one side gains the other gives. `PLATOON` may go if the new rule replaces it; say so.

**Part 3, seasons.** Told numbers written down, 104 to 107 (two tries at most), judged once on **385 to 388** beside the game as it is.

| Measure (same hitters) | MLB | Now | Passes at |
|---|---|---|---|
| wOBA, left-handed; right-handed | +43.5; +19.3 | +6; +6 | +33 to +54; +13 to +26 |
| wOBA on contact | +45; +21 | +1; -2 | +33 to +57; +12 to +30 |
| Strikeouts | -2.4; -.8 | -1.8; -2.3 | -3.2 to -1.6; -1.6 to 0 |
| Walks | +2.1; +1.3 | +.2; 0 | +1.4 to +2.8; +.7 to +1.9 |
| Homers | +1.3; +.3 | 0; 0 | +.8 to +1.8; 0 to +.7 |
| Exit speed by type and side (the rows above) | | | each gap within 1.2 mph of MLB's |
| How much the edge differs between hitters, true sd, left; right | 5; 10 points | 7; 15 | no wider than now |
| Runs; homers; strikeouts; walks | 4.45; 1.144; 22.3; 8.2 | 4.45; 1.13; 22.4; 8.2 | 4.35 to 4.54; 1.104 to 1.185; 21.8 to 22.9; 7.9 to 8.6 |
| `whole.py`, typical curve; `hitspread.py` | 1 | 1.6 | no worse than 1.7; no spread farther from MLB by more than its error |

Read as well: the edge by count, by pitcher's role, and by how often the hitter faces the same hand; how often managers send up the opposite hand (ours: too rarely; that is the clubs' step, don't mend it).

**Stop rules:** two tries. If part 1 can't say why contact against the same hand is weaker at the same type and place, stop: write the puzzle down with its full tables for an outside question. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
