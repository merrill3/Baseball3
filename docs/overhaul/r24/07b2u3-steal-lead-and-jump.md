# Step 7b2u3: the steal, the lead and the jump as MLB measures them (paper)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 661. Paper: nothing in `js/` or `tools/tests`; no candidate; no new seeds (667 to 670 may be replayed). Four parts.*

## Why (658a, 659a)
Step 7b2u2 set when we try. Who tries is still wrong: our runners differ by their jump (out on 12, 19, 35 of 100 tries, quick to slow; 9.2 points between runners beyond speed, MLB 4.1), MLB's by a lasting habit beyond speed (.5 to .7 in log odds). 658 took MLB's jump to be unmeasured. **It is measured:** Savant's basestealing table gives, for each runner and season, chances, tries, steals, men caught and picked off, the lead, and the lead at release on tries. Before a candidate changes what a jump is worth, that is read.

## Read only this
`CLAUDE.md`; this brief; `tools/lib/audit/r24-07b2u2/HANDOFF.md` (the copy, the arm `arms/when.json`, how a season is played and recorded); `tools/lib/audit/r24-07b2u/HANDOFF.md` and `runner.py`, `habit.py` (658's readers of the runner's part); `stealMargin`, `steal`, `stealOdds` in `js/core/ball.js` and `STEAL` in `js/core/tune.js`; the architect's `tools/lib/audit/r24arch/habit.py` for how the table is read. **Don't read `state.md` or other papers whole.** A reader prints counts, never a name: **no player's name in any committed file or output** (the table has names; keep ids only, and keep the downloaded files outside the repository).

## Part 1. The table, and what its columns are
From `baseballsavant.mlb.com/leaderboard/basestealing-run-value` as csv (`csv=true`; `type=Run`, `target_base=2B` and `3B`; seasons 2024, 2025, 2026 one at a time; also `type=Pit` and `type=Cat` if they answer; a plain generic User-Agent; one request at a time). Columns seen: `n_init`, `rate_sbx`, `n_sb`, `n_cs`, `n_pk`, `n_bk`, `r_primary_lead`, `r_secondary_lead`, `r_sec_minus_prim_lead`, and the same three for tries (`_sbx`). **Say what each counts by test, not by its name:** set totals beside 658's chances, pitches and tries; say what `n_init` is. If a column can't be pinned down, say so and don't use it.

## Part 2. The runner (MLB)
With sprint speed joined (`/root/w/sprint-YEAR.csv` as 658 used it):
- The lead, the lead at release, and the gain between them, in all and on tries: 10th, 50th, 90th across runners; each one's tie to speed; how much of each is there the next year.
- Tries beyond speed: by a model that takes chance out properly (not my crude count), how much runners differ, and how much of that the lead and the gain explain.
- **What a jump is worth:** men caught of 100 tries by the runner's gain on tries (thirds), speed held; and the same by the lead. Say the spread between runners in men caught beyond speed and chance (658: 4.1 points, error 1.3) and how much of it the gain carries.
- Selection: a runner's mean on tries is from the tries chosen. Say what that does to each row, and read the all-chances columns beside the tries' columns.

## Part 3. The pitcher and the catcher (MLB)
If the tables answer: how tries against, the lead allowed and men caught differ between pitchers and between catchers beyond chance; by the pitcher's hand; what lasts to the next year. Otherwise from 658's own rows by pitcher.

## Part 4. Ours, like for like, and what a candidate needs
On the arm `when` (`hbfw2` + `CPU.steal.when`), seeds 667 to 670: the same rows for our runners (our lead in feet, our gain by release, tries and men caught by them, by speed), read by the same code. Then one table: each MLB row, ours, and which number of ours sets it (`STEAL.secondLead`, `BALL.lead`, Baserunning's `lead` and jump, `STEAL.adapt`, `steal.green`, `steal.judge`, `steal.min`). **Name what a candidate would change and what stays unmeasured. Propose nothing fitted as an input.**

## Told by the architect (each with what would overturn it)
1. MLB's men caught differ by under 8 points of 100 between the quick and slow thirds of gain at equal speed (ours 23): 7 in 10. *Overturned if the gain on tries is worth as much in MLB as in ours.*
2. Leads differ between runners by about 2.5 ft, 10th to 90th (my count 9.0 to 11.5); ours by under 1 ft: 3 in 5. *I haven't read ours.*
3. Beyond speed and chance, runners' tries differ by .5 to .75 in log odds: 4 in 5. *Overturned if a proper model gives what my crude count gave or less.*
4. The lead and the gain together explain under half of that: 3 in 5. *If more, the habit is mostly the lead, and the candidate is a lead, not a new draw.*
5. Pitchers differ more than catchers in tries against, beyond chance: 7 in 10.

## Report (section 661)
Every row with its count, its error, and the 10th, 50th, 90th; what cancels; told and got; what isn't verified; your context at the end. Stop at four parts: no candidate. Branch `claude/r24-07b2u3`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
