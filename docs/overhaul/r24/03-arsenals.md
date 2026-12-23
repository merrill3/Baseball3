# Step 3: arsenals

*Ship, **try 1 of 2**; Opus medium, a cloud session; branch `claude/r24-03-arsenals`; report `state.md` **461** (the trial) and **464** (the ship). It runs in two halves with a stop between them: the trial and its rule, then, after a second reader, the build. MLB's numbers: `state.md` 454 (`tools/lib/audit/r24-02/out/front.txt`, `part1`, `part2`, `part3`); ours: 459.*

**The question.** Do pitchers own as many pitches as MLB's, and the ones that suit them, by role?

## Where we are (*measured*, 459)
| | ours | MLB 2024-26 |
|---|---|---|
| Pitches owned at 3 %: starters / relievers | 4.40 / 2.91 | 4.91 / 3.83 |
| With a four-seamer | 79 / 69 % | 95 / 88 |
| With a sinker | 59 / 42 | 71 / 65 |
| Relievers with a cutter / changeup | 14 / 29 | 34 / 49 |
| Changeup and splitter together, against chance | 0.95 | 0.16 starters, 0.07 relievers |

## What is built (`players.js`, `GEN` in it; new players only, a saved league keeps its pitchers)
1. **Sizes** by role from MLB's shares (2 to 7 pitches).
2. **Which pitches,** by role and hand, with a pull for the pairs MLB keeps apart (changeup with splitter, cutter with slider, slider with sweeper) or together (sinker or cutter with sweeper).
3. **Shape's pull,** only for the types where MLB showed it on a season not used in the fit: sinker, slider, sweeper, splitter (arm angle, spin, ride for the arm angle, speed). The rest by role and hand. **The cutter gets none** (454).
4. **The sweeper's own draw (`GEN.sweeper`) goes into the same draw,** so one mechanism decides an arsenal. If that can't keep the sweeper's shipped shares, it stays on top as today.
5. **A pitcher's own order of use:** today a pitch's use comes from its type and movement alone. If the shares of the 1st to 6th pitch miss MLB's after 1 to 4, each pitcher gets a hidden pull per pitch, drawn from the id as the other own draws are (never saved).
6. `CPU.pitch.use` refitted, so each type's league use lands on MLB's by role as near as one number a type allows.

**Not here:** choice by side and count (4), aim (4b), the platoon edge (4c), movement (7), handedness (12).

## Gates (targets 2024-26 unless 454 calls the row steady)
| | Gate | Band | Lever |
|---|---|---|---|
| 1 | Mean size, starters and relievers | MLB's interval, widened to at least ± 0.10 | `GEN.size` |
| 2 | Share with each size | ± 4 points | `GEN.size` |
| 3 | Ownership, 8 types x 2 roles | ± 5 points | the type weights |
| 4 | The five pairs above | inside MLB's interval, or ± 0.10 of the lift | the pair pulls |
| 5 | Shape: the slope of owning on arm angle (SI, ST) and on ride (SI) | right sign and within half of MLB's | the shape pulls |
| 6 | Mean share of the 1st, 2nd and 3rd pitch by role | ± 2.5 points | item 5 of the build |

Gates 1 to 5 are read on generated leagues (30 or more, about a minute), so they carry little noise; 6 on seasons. *The bands are the architect's; the trial may show one to be wrong, and then it says so before the rule is fixed.*

## Guards (no worse than the head, bands from its own seasons' noise)
League runs, HR, K %, BB %; whiffs by type; use by type and role; the spread of K % between pitchers; Mastery's and Velocity's worth; the sweeper's shipped lines (445) but for its use, which gate 3 and item 6 replace; starters' innings and the relievers' busiest; ladder values; **the season's time (within 5 % of the head's) and the save's size (the head's 3.96 MB, printed with the export's);** an old save opens and plays on with its pitchers unchanged.

**Expected to move, named:** more pitches a pitcher means each is thrown less and the better ones lead less, so pitchers may get slightly worse or better; `Overall` averages Mastery over more pitches; roles go by the Overall. If the league's level moves past its guard, the only levers are `use` and `GEN.roleGrades`, and the report says by how much. **Read, not gated:** splitters' speed (83.9 against 86.5 mph), the sweeper's (81.6 against 82.5), the by-pitch card, relievers' role changes, the Arsenal number on the player page.

## The first half: the trial (nothing in `js/` is changed on the branch)
1. Build it in a scratch copy, kept as a patch.
2. Fit on generated leagues and on seasons of seeds 104 to 109; then play **six other old seasons (110 to 115)** that no fit has seen, head and build.
3. Write the rule as a file for the shared judge: `lint` with no fault, `chance` at least 85 % at 12 seasons, today's engine and a build half-way there at most 15 %.
4. Name every guard's script and run each on today's engine.
5. **Stop and report.** One point at which every gate and guard passes together, or which don't and why. **If no such point is found in about three hours of runs, that is the report:** the plan changes, no try is used.

## The second half: the build (after the architect and a second reader)
**Fixed by `state.md` 465 and 466:** `trial.patch` of round 4 with `TYPE.ST.reach` 1.105; the rule file's bands as frozen; the judge on **seeds 161 to 184** (24 seasons, replacing the line below); the two tests re-sized as 466 says.

The patch goes into `js/` with its tests; the rule file is frozen; the judge plays once on **seeds 161 to 172**; the usual tests; the by-pitch card; the seasons are committed.

**Predictions (the architect):** gates 1 to 5 land easily, being draws; 6 needs item 5; runs move less than 0.05; the save grows by 3 to 5 %; the hard guard is relievers' whiffs by type, since a reliever's added third and fourth pitches come with a full Mastery while MLB's are the lesser ones. If so, a Mastery step down by a pitch's rank at birth is the honest lever, fitted on MLB's whiffs by rank.

- **The owner's prediction (before the trial, Dec 23):** relievers' strikeouts about the same: "the extra pitches are worse but they surprise batters".

## A pitcher's lesser pitches are worse, but by less than they look (*measured*, `r24arch/rank/`, MLB 2024-26, against the same type, side, count and role)
| Whiffs a swing, points | 1st | 2nd | 3rd | 4th | 5th |
|---|---|---|---|---|---|
| Relievers, ranked by this season's use | +0.6 | +0.7 | -1.5 | -2.1 | -4.8 |
| Relievers, ranked by **last** season's use | +0.4 | +0.7 | -0.0 | -0.9 | -2.5 [-4.9, -0.1] |
| Starters, this season's | +0.4 | +1.2 | -0.6 | -1.2 | -2.9 |
| Starters, **last** season's | +0.3 | +1.2 | -0.4 | -0.9 | -1.5 [-2.7, -0.4] |

- The first way mixes cause with luck: a pitch that goes badly gets thrown less that same season. **The second way sizes the Mastery step by rank** if gates or guards need it; a trial that uses it may refine it (pitchers with both seasons only, so relievers' 5th rests on 69).
- `moveUse` already makes our better pitches the more used ones, so part of this gap exists in the engine: read the engine's own table the same way first, and add only what is missing.
