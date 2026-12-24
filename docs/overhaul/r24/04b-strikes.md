# Step 4b: strikes by count

*Ship, **try 1 of 2**; Opus medium, a cloud session; branch `claude/r24-04b-strikes`; reports `state.md` **476** (the trial) and **477** (the ship). Two halves with a stop between, as in step 4. Aim by pitch type is **not** here: it is step 4b2, and only measured (section "Not here").*

**The question.** With step 4's pitch choice in, does each count see as many pitches in the zone as MLB's?

## Where we are (*measured*, `state.md` 473, two seasons)
`CPU.pitch.zone`, the chance of aiming in the zone by count, was fitted while pitchers threw the old mix. Step 4 moved fastballs toward the counts behind and away from two strikes, and `zoneType` aims a fastball in the zone 0.215 more often than any other pitch, so strikes by count moved a second time. Zone % less MLB's: 3-0 **+3.0**, 0-2 **-2.1**, 1-2 **-2.9**. Walks fell from 8.94 to 8.51 because of it (474).

## What is built
**One table of 12 numbers, `CPU.pitch.zone`, refitted. Nothing else.** A start: `tools/lib/audit/r24-04/reader/zone-levers.json`, which passed every line of step 4's rule on seeds 122 to 127.

**MLB's targets:** zone % in each of the 12 counts, every pitch, from the cache, the seasons by the map's rule 7. 2026 records the zone lower (454): read it apart, and leave it out if it doesn't agree. Say which zone each side uses; the engine's is one fixed zone. Compare with the 2024-25 line noted in `tune.js`, and say if it is off.

## Gates
| | Gate | Band | Lever |
|---|---|---|---|
| 1 | Zone % by count, mean miss over the 12 counts, weighted by MLB's pitches | proposed by the trial from the noise, at most 0.7 points | the table |
| 2 | Each count's zone % | at most 1.5 points off, 3-0 at most 2.5 (few pitches); the trial may show a band to be too tight before the rule is fixed | its cell |

## Guards
- **Walks and K % against MLB, not against today's:** `BB %` 7.79 to 9.19 and `K %` as in step 4's `rule.json`. **Walks will probably go up, to about 8.8: expected, no fault.**
- Everything else step 4's rule guards from seasons (runs, HR, whiffs by type and role, BABIP, use by type and role, spread of K %, starters' innings, relievers' innings), plus **step 4's five gates as guards.** Same league in both arms: paired and unpaired noise, the larger.
- **First-pitch strikes and the walk spread between pitchers** stay where they are: Command's work (`first`, `aimZone`) rests on this table.
- Script guards as in step 4, but skip what a 12-number table can't touch, and name what was skipped and why (arsenals, pitcher generation, the save's size).
- **Printed:** zone % by type and by batter's side, called strikes, chase by count, the by-pitch card, the platoon edge.

## The first half: the trial (`js/` unchanged on the branch)
1. Read 454, 458, 472 to 475, and this file. Write `tools/lib/audit/r24-04b/fork.md` before any result.
2. Fit on seeds 104 to 109. Freeze. Play 110 to 121. Step 4's stored build seasons there are today's engine (check it on one seed).
3. The rule for the shared judge: `lint` clean; `chance` at 85 % or more at 12 or 24 seasons; today's engine and a half-way build at 15 % or less; one bad build that matters in play. Judge seeds **209 to 232**, never played.
4. Run the tests on the scratch build past the first failure.
5. **Stop and report (476).** If no table passes within about two hours of runs, that is the report.

The second half (the build, tests, the judge once, 477) comes after the second reader and the architect's ruling. **A second reader in its own session comes first** (map 2b, 6b; it replaces the architect standing in): report 476b.

**Predictions (the architect):** the reader's table needs only small changes; walks 8.7 to 8.9; runs up about 0.05; K % down 0.1 to 0.3; the tight guard is relievers' four-seamers (31.45 against a ceiling of 31.80). *The owner's prediction:* asked for, before the trial's result.

## The second half: build and judge (477)
*Rulings: `state.md` 476a and 476c, which win over anything above.*
1. Merge the work branch in. Put the 12 numbers of `trial.patch` in `js/`; its comment says 2024-25 for ten counts, 2021-25 for 0-2 and 1-2. Nothing else in `js/`.
2. "Starters deeper in games": draws `deep test`, `d1`, `d2`, `d3` pooled for the 5+ runs line, the same bar of 8, run side by side so `test.js` doesn't grow by minutes. Move expected numbers and the checksum where the build really changes them, and list each.
3. Commit the build, then the rule (already as ruled; change no band). Every test and script guard before the judge.
4. **The judge once, on all of 209 to 232:** head seasons first, then the build. No look at a part of it. A miss is a miss: stop and report.
5. 477 prints strikes % by count, the paired change in relievers' four-seamers, walks beside 8.00, and the by-pitch card. Don't write that strikes by count match MLB: zone % does.

## Not here
**Aim by pitch type and side** (4b2). It isn't a new goal: R2.3's "location by type" (k4c to k4f) tried to ship it four times and was closed (329). See `state.md` 475. Nothing about it is built in this step.
