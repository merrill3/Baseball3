# R2.4: the big test's rule, read by someone who didn't write it

*Dec 25, 2026; an independent reader on `claude/r24-rule-read-1`; brief `rule2.md`, report `state.md` 501. My own scripts on the raw pitches of 2021 to 2026. No game was played; `js/` and the rule's files are untouched. "Measured" is my number; "guess" and "my pick" are marked.*

**Verdict: the arithmetic is right, but the rule is blind to things a manager would notice, and a few gates need a ruling before the big test's seasons are seen.** All 28 MLB numbers came back, and 27 of 28 limits. 2026's mending is sound. My three faults all pass.

## Worst first
1. **All three planted faults pass, with 0 gates and 0 guards out** (measured). I shuffled MLB 2025's results among pitches alike in type, count, place and role, so only the named thing stops mattering. Then I ran the 84 inputs of the rule that could move through `judge2.py`; the rest stayed at MLB's number, by argument.

| Fault | MLB 2025 | With the fault | Rule |
|---|---|---|---|
| **Same or opposite hand stops mattering** (misses a swing, same / opposite) | 26.2 / 24.7 % | 25.3 / 25.5 % | passes |
| **Third time through costs a starter less** (runs per 100 pitches, 1st to 3rd time) | -.09 to +.31 | -.03 to +.18 | passes |
| **A four-seamer's speed stops mattering** (missed under 92 / at 98+ mph) | 17.4 / 26.8 % | 21.0 / 21.7 % | passes; four checkpoints see it, 11 may be out |

   These are the dugout's own decisions: who bats, when to pull a starter, who throws hard. The rule holds *which pitches* are thrown by side and time through, never what they cost. The first is live: `map.md` 4c says our platoon edge is about half of MLB's. The rule also has no line for steals, double plays, errors or the home side's edge, and how far apart players are is only recorded. *My pick:* add runs per 100 pitches by hand and by time through, and misses by speed, as guards, with limits set from MLB before the seasons are read.
2. **The two "misses low" gates mean almost nothing** (measured). They allow 4.1 and 2.2 points, because hitters missed more low pitches in 2026. **Today's engine passes both** (-1.4 and -.8, against 1.3 and .7). The rise is real, not the mending: with the same hitters and one fixed edge for all three years, misses just under the zone went 41.6, 42.5, 45.0 %. "All four misses up and down hold" is worth only its upper half.
3. **Walks are too loose, and it isn't chance** (measured). Chance is .06 points; the limit is .74. In 2026 umpires' called zone shrank (its bottom edge rose .06 ft and its top fell .05), and walks rose to 8.7 %. So the average mixes two zones. One point more walks still passes 18 % of 501's drifting trial. *My pick:* choose which zone the game plays, then allow about .4.
4. **The rule means "MLB of 2024 to 2026", nothing wider** (measured). By my limits MLB's own 2023 misses at least 8 gates: runs, homers, BABIP, doubles, liners, flies, misses, run value. As a target that's fine; as "would a real season pass?", the answer is only for these three.

## The five nobody owns
| Gate | Is the limit fair? | Size in a team-game (arithmetic) | My pick |
|---|---|---|---|
| **Four-seamers missed at the bottom** (17.4, MLB 9.8) | Real: six seasons sit at 9.1 to 10.2. The limit should be about **1.2 to 1.3**, not 1.7: the packet's chance error is a noisy draw (.85; counting gives .64). Fails either way | .03 extra misses | **keep; give it a step** |
| **Misses by height and type** (2.9, limit 1.15) | Fair but the strictest. Chance alone gives .57, and MLB 2021 itself fails (1.5). 2024 and 2025 are read against a pool that holds them, so only 2026 sets the limit | not one number | **keep; same step** |
| **Hits on pop-ups** (5 in 1,000, MLB 15) | Fair: MLB's six seasons run 13 to 16 | **.02 hits, one in about 40 team-games** | **guard or recorded:** true, but nobody would see it |
| **Curves' run value** (.33 off, limit .25) | Weak. Chance alone gives an MLB season's worst type .18; 2021 to 2023 all fail (.57, .38, .32). Ours is likely real (±.04): curves too good for the pitcher | .04 runs | **recorded until step 6** |
| **Fouls by type** (1.44, limit 1.29) | A hair too tight. **MLB 2022 fails it too (1.40)**. It counts 2,400 splitters off the zone like 70,000 four-seamers in it. Weighted by contact, ours is .96 and an MLB season .5 to .6, so the miss is real but small | small | **weight it by contact, then a guard** |

**For scale,** the two misses that *have* a step are bigger: grounders +.12 hits a team-game, flies -.08.

## What I checked and found right
- **Pitch places:** flying each pitch from its release by its own numbers gives the recorded height within .005 ft (90 % of pitches) at the plate's front in 2021 to 2025, and at its middle (8.5 in) in 2026, in every month. Four-seamers read .06 ft low, curves .12.
- **Edges:** 545 hitters seen before; top +.200 and bottom -.028 ft, as `ruler.py` has it. New hitters (9.8 % of pitches) get the average shift, which is a little rough. If the bottom edge were .02 ft wrong, 2026's low misses would move 1.3 points, not the whole rise.
- **The gates:** counting numbers match to three digits. Numbers that need a model of MLB's hitters match within .3 points with my own model. Limits match within 7 %, but for four-seamers at the bottom.
- **A small slip:** walks read 8.31, mine 8.27: walks in at-bats with a bunt try are counted on top but not below. It changes nothing.

## Too tight for a good engine?
**None of the 17 plain-number gates** (measured): each limit is at least twice an MLB season's chance error. The two worth easing are fouls by type and the worst type's run value. **Too loose to mean much:** both low misses, walks, and among the guards the inch of rise (1.7 ± 4.9 and -1.6 ± 3.5, so no effect at all passes) and hits on choppers (136 ± 46).

**Not verified:** the 252 guards' limits (only looked over), the 114 checkpoints' own limits, `p2c`'s stored numbers (taken as given), and how my faults would look in our engine rather than in MLB's data. 2021 to 2025's runs agree with the official ones the packet lists; I had no official 2026 figure. The scripts were scratch work and aren't kept.
