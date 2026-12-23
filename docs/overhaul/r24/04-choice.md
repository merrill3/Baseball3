# Step 4: pitch choice

*Ship, **try 1 of 2**; Opus medium, a cloud session; branch `claude/r24-04-choice`; report `state.md` **472** (the trial) and **474** (the ship). Two halves with a stop between: the trial and its rule, then, after a second reader, the build. MLB's numbers: `state.md` 454, tables in `tools/lib/audit/r24-02/out/front.txt` ("STEP 4") and `part4.*`; ours: 459 (`tools/lib/audit/r24-02b/`, read `rerun.md`); arsenals as shipped: 470.*

**The question.** Does the computer choose its pitches by the batter's side and the count like MLB's?

## Where we are (*measured*, 459, before step 3's arsenals)
Our choice doesn't know the batter's side at all: a changeup goes to both sides alike (9.8 and 10.2 %; MLB 4.4 to the same side, 15.5 to the other). About 27 % of pitches would have to be other pitches to match MLB's table by type, side and count.

## What is built (`manager.js`'s `pitch`, its numbers in `B3.tune.CPU.pitch`)
1. **The table:** each type's weight x MLB's use in that count and side over the pitcher's own use (8 types x 2 sides x 12 counts), each cell on the seasons 454 says (starred cells six seasons, the rest 2024-26). It replaces `behind` (fastballs x 1.8). The weights are fitted until the *realized* table is MLB's: put in as they are, 6.9 % of pitches were still off in 459's trial.
2. **The put-away pitch stays, smaller** (*measured* for this step, `tools/lib/audit/r24arch/putaway/`, MLB 2024-26, 576 pitchers, best pitch by last season's whiffs): beyond its type, side and count, a pitcher's own best pitch gets **x 1.13** [1.11, 1.16] with two strikes and **x 0.94** [0.93, 0.96] before. `putAway` 1.8 becomes these two numbers. It is a rating idea of the game's (DESIGN.md 10), so it isn't dropped.
3. **Fastballs with a runner on second or third:** a factor that gives -4.4 points at the same side and count (`spec.md` 52, signed off, never built).
4. **Fastballs the 2nd and the 3rd time through:** factors that give -6.2 and -7.4 points for starters.
5. `use` and `relief` refitted, so use by type and role stays where step 3 left it.
6. **One place works out a pitch's weight.** Today `manager.js`, `overall.js` and `pitchcard.js` each write it out. The Overall counts sides and counts by the league's shares.
7. `TYPE.ST.reach` refitted once, if the sweeper's whiffs leave MLB's 31.5 (459 saw +1.1 when sweepers go mostly to same-side batters).

**Not here:** aim (4b); the platoon edge (4c: this step won't close it, 459); movement (7). **Read, not built:** the same pitch twice in a row (MLB a little likelier; it may be the day's plan, not a choice).

## Gates (the bands are the architect's; the trial may show one to be wrong, before the rule is fixed)
| | Gate | Band | Lever |
|---|---|---|---|
| 1 | Share of pitches that would have to move, 192 cells | at most 3 % (27 today) | the table |
| 2 | Changeup, sinker, sweeper: use to the same and the other side | ± 1.5 points of MLB's | the table |
| 3 | Best pitch, two strikes and before, over what the table says | 1.13 and 0.94, ± 0.06 | the two put-away numbers |
| 4 | Fastballs with a runner on second or third | -4.4 ± 1 point | its factor |
| 5 | Fastballs, 2nd and 3rd time through | -6.2 and -7.4, ± 1.5 points | their factors |

## Guards
Runs, HR, K %, BB %, whiffs by type and role, BABIP, use by type and role, arsenal gates 1 to 6 of step 3, spread of K % between pitchers, starters' innings, busiest relievers, Mastery's and Velocity's worth, ladders against `drift/base-r24b.json` **remade for the new head** (step 3 moved a few), a season's time (fastest of five, +5 %), old saves open. The save's size is printed, not gated. **Same league in both arms, but every game differs:** size each guard's noise both paired and unpaired and use the larger.
**Expected to move (459's trial):** runs about -0.09, K % +0.3, BB % -0.2. The level is set in R2.5b, so this is reported, not tuned away, as long as runs stay inside 4.285 to 4.615.
**Printed:** starters' and relievers' K %, the by-pitch card, the platoon edge by side (for 4c), times-through results (does a starter still get worse the third time?).

## The first half: the trial (nothing in `js/` is changed on the branch)
1. Read 454, 458 (the judge's how-to), 459, 466 to 471. Write the plan (`tools/lib/audit/r24-04/fork.md`) before any result. Read the realized table on **today's** engine first: step 3 changed the arsenals.
2. Build it in a scratch copy, kept as a patch. Fit on seasons of seeds 104 to 109. Freeze the point, then play 110 to 121, head and build, which this build hasn't seen.
3. The rule as a file for the shared judge: `lint` with no fault; `chance` at 85 % or more at 12 or 24 seasons; today's engine and a half-way build at 15 % or less; two bad builds that matter in play, played and caught. Its judge seeds: **185 to 208**, never played before.
4. Every guard's script named with a kept copy of the head as its first path, and run on today's engine.
5. **Run every test file on the scratch build past its first failure** (a failure hid another in step 3), and list each with its cause and the form it needs.
6. **Stop and report,** which passes together and which doesn't. If no point passes within about three hours of runs, that is the report.

**Predictions (the architect):** gate 1 lands near 2 %; runs fall 0.05 to 0.10; the sweeper needs its refit; the hard guard is BB %, because MLB throws more fastballs when behind than our x 1.8 does; fewer fastballs the third time through make starters a little better there. *The owner's prediction (Dec 23, before any result of this trial):* "Walks go down".

## The second half (the architect, Dec 23, after the trial; `state.md` 472, 472a)
- **The build is `tools/lib/audit/r24-04/trial.patch` as it stands,** `TYPE.ST.reach` 1.165. Nothing is retuned.
- **The rule is `tools/lib/audit/r24-04/rule.json` with one line changed:** `g BB%` 7.79 to 9.19 (472a). The put-away gate stays; the lever is 1 and 1.80.
- **The judge:** seasons 185 to 208, the head's first, then the build's (gate 3 needs last season's whiffs), once.
- **Tests to add with the build** (472's list): the batter's side, the runners' factor, times through for a starter and none for a reliever, the usual mix adding to 1 and matching what is thrown, `mix` 8 x 2 x 12 and positive.
- **Text to change with it:** DESIGN.md's rule on fastballs when behind, the Library's if it names it.
- **Before the build: a second reader** (473), on seasons 122 to 127.
- **The reader (473): READY WITH CHANGES;** ruled on in 473a. Nothing in the patch changes. Two guards' commands are corrected in `rule.json`. The strike table (`CPU.pitch.zone`) is **not** touched here; it is 4b's.
