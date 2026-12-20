# The playbook: R2.4 to the end of R2.5, one Duet thread a step

*Written Dec 20, 2026 by the architect (session 3), `state.md` 409. Claude's default, flagged to the owner: with the weekly usage limit near, each step runs as one Duet thread that does the architect's job and the builder's. The owner only pastes prompts and answers the stops. Every step's detail is in `phase2-r24.md` section 3 and the charter; this file holds the shared rules (section 0), the prompts (section 1) and what to paste next (section 2).*

## 0. Rules every thread follows (read before anything else)
1. **Read first:** `docs/plan.md`'s Stopped at; `state.md`'s last three sections; `docs/overhaul/routine.md`; `docs/overhaul/part1-charter.md` section 5 (5.1–5.13); `docs/overhaul/phase2-r24.md` section 3 (the outline) and 2.5 / 2.6 (goals A and B closed, their named limits); `docs/overhaul/defaults.md`'s last 20 rows; CLAUDE.md.
2. **Branches:** start from `claude/optimistic-rubin-5osy34` at its head; build on `claude/r24<step>` (for example `claude/r24a-spin`). **Never touch `main`.** When the step's own gates pass and its fork says ship or measure-done, merge the step's branch into `claude/optimistic-rubin-5osy34` and push it (the architect's merge, delegated here). A failed ship (a strike) merges its tools and report only, never its `js/` changes.
3. **Plan before building (the routine):** write the step's plan as a new subsection of `phase2-r24.md` section 3 (forms, parameters and bounds, targets and bands, one lever per moved target (5.7), the pre-set fork, the seed plan), then the plan review's seven answers (5.10) and a one-line prediction and main risk, in a new `state.md` section. Commit before any number.
4. **The second reader (R1), independent:** start a sub-agent (Sonnet if you can choose, read only) with the plan, the reports it names and the charter, and ask it to find why the step will fail (gates that can't pass together, targets out of reach, a premise an earlier report already refutes, numbers moved with no gate or lever, definitions that differ, seed misuse). Write its findings to `docs/overhaul/reviews/<step>-reader.md`, answer every one in the `state.md` section (accept, or reject with the reason), and fix the plan before building. **The last three readers each found blockers in the architect's plan: take them seriously.**
5. **Reach before build** (5.9): when a mechanism isn't built yet, check its reach first (transforms on logged data, or the levers at their bounds on one seed). If the targets are out of reach, the step stops as a measuring packet (no strike) and names what would reach.
6. **Seeds** (charter 5.13): choose and fit on one set, read once on a fresh set; the noise check (5.6) on six seeds the unchanged engine never fitted; the judge on six more, read once, level parts on the six-seed mean (R5). Fresh seed numbers never used before: check with grep (`state.md`, `tools/`) and write the plan's seeds down before any run. Used so far: 1–6, 64–69, 73–75, 79–90 (79–84 and 85–90 reserved by the closed c2, never read), 91–93, 97–99 (reserved, never read). Start new sets at 101.
7. **Strikes** (R2): each goal gets two shipping attempts. **A third build needs the owner's OK: stop and ask.**
8. **Claims:** every claim labelled *measured* or *hypothesis* (R3). Scope-shaping defaults at the top of the report; each default also into `defaults.md`. A new outcomes row in `outcomes.md`. Commit and push after every step of the work.
9. **Gates before a merge:** `node tools/test.js` (all tests passed); `node tools/gametest.js 1000 7` (all checks passed; a changed checksum recorded in the report); for a ship, also `node tools/calibrate.js --part=fit` then `node tools/calibrate.js`, `node tools/seasontest.js`, `node tools/e2e/boot-check.js`, and the drift kit (`tools/driftcheck.js`; rows that move re-pinned with the reason, ladders only under the reshuffle rule).
10. **Docs:** update `docs/plan.md`'s Stopped at (one line) and add 1 to its Docs version with a note; DESIGN.md's ratings section for anything a ship changes; the owner's game text rule (never "he", "him", "his" or "a man" in game text).
11. **Stop and ask the owner** (end the thread with a line starting **OWNER:**, one short question with two or three options and your pick) for: a third build of a goal; changing or dropping an owner's choice (`defaults.md` rows marked owner's choice, DESIGN.md); anything a player sees that isn't decided; the merge into `main`. Otherwise decide, label it Claude's default, and go on.
12. **The thread's last message:** what was done (two or three lines), the fork's branch, any OWNER question, and **"Next: paste prompt <ID>"** from section 2.

## 1. The prompts (paste one into a new Duet thread)

**P-M: R2.4m, the seam gap measured** (a measuring packet)
> Baseball3 ratings overhaul, step R2.4m (the seam gap measured). Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is `phase2-r24.md` 3.2's first bullet (Savant's spin-direction leaderboard against the cache's `spin_axis`; the seam deviation by type, its spread across pitchers and whether it repeats year to year, using caches v2 and v3 (`runbook.md`); the fork: r ≥ 0.5 → a shown per-pitch seam part is possible, else hidden noise only; also the fastball's value against rise-for-slot and VAA, engine and MLB). Tools only, ships nothing. Branch `claude/r24m-seam`. End with the playbook's last message.

**P-A1: R2.4a, movement as spin + seams** (ship; goal "movement", strike 1)
> Baseball3 ratings overhaul, step R2.4a (movement as spin + seams), strike 1 of its goal. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is `phase2-r24.md` 3.1 item 3 and 3.2's R2.4a bullet, with R2.4m's report (`state.md`) deciding whether the seam part is shown or hidden noise. Mastery stays the movement's quality (the owner's choice) and becomes the spin-to-shape skill (388). Held: each type's movement spread, the hung-pitch gaps, the pitch ladder (no pass lost). Plan, reader, reach, build, gates, merge. Branch `claude/r24a-spin`. End with the playbook's last message.

**P-A2: R2.4a, strike 2** (only after P-A1 failed)
> Baseball3 ratings overhaul, step R2.4a, strike 2 of its goal. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. Read strike 1's report (`state.md`) and its "what strike 2 would change"; plan strike 2 from it with the full routine (a new reader). If strike 2 also fails, don't plan a third: end with an OWNER question (close the goal with its limits named, or a third build). Branch `claude/r24a-spin2`. End with the playbook's last message.

**P-B: R2.4b, the sweeper** (ship; strike 1. For strike 2, use P-A2's wording with "R2.4b" and branch `claude/r24b-sweeper2`)
> Baseball3 ratings overhaul, step R2.4b (the sweeper), strike 1 of its goal. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is `phase2-r24.md` 3.1 item 2 and 3.2's R2.4b bullet: ST split from SL in the fitted tables (movement, whiff, chase, usage by arm angle) from cache v2, generation of arsenals with it, the pitch card's entry (the name "Sweeper", ST, is the standard one: decided); held: SL's own numbers on MLB's SL-without-ST. Branch `claude/r24b-sweeper`. End with the playbook's last message.

**P-C: R2.4c, generation** (ship; strike 1. Strike 2: P-A2's wording, "R2.4c", branch `claude/r24c-gen2`)
> Baseball3 ratings overhaul, step R2.4c (generation), strike 1 of its goal. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is `phase2-r24.md` 3.1 items 1 and 5 and 3.2's R2.4c bullet: `GEN.hitLinks` cut to MLB's size (the owner's choice, fitted to zone contact × bat speed −0.43 to −0.59), then the talent's tails (HR leaders 45–60, .600 SLG and .300 hitters) and the teams' spread (wins SD about 12), against MLB's 2024–26 seasons. Also read c2m's finding (`state.md` 405–407): the engine's fast swings make less contact while MLB's make more, and the hitters' bat-speed spread is a quarter of the narrower swing ceiling; say whether generation touches either (report, not a gate, unless the plan's reach check makes it one). Branch `claude/r24c-gen`. End with the playbook's last message.

**P-D: R2.4d, the Overall re-priced** (ship; strike 1. Strike 2: P-A2's wording, "R2.4d", branch `claude/r24d-overall2`)
> Baseball3 ratings overhaul, step R2.4d (the Overall re-priced), strike 1 of its goal. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is `phase2-r24.md` 3.1 item 4 and 3.2's R2.4d bullet: every rating's paired worth on the shipped engine (`tools/lib/value.js`), Contact and Barrel apart, Lift's edge (Lift costs about 2 runs per 600 PA for an average hitter today: `docs/gameplay/dev/audit.md`; price what it has), Speed and Baserunning, relievers. The Overall is shown to players: its scale and meaning stay as decided; only its weights change. Branch `claude/r24d-overall`. End with the playbook's last message.

**P-R4: the R2.4 final review** (one independent review)
> Baseball3 ratings overhaul: the R2.4 final review. Read `docs/overhaul/playbook-r24-r25.md` section 0 (rules 1, 8, 10, 11, 12 apply; you build nothing). You are an independent reviewer of everything merged since R2.3's final review (`state.md` 381 to now; `git log`): run every gate in rule 9 on six fresh seeds (rule 6), read each step's report against its plan and its reader, and list findings (blocker / fix / note) in `docs/overhaul/reviews/r24-final-review.md` and a `state.md` section. Blockers become a fix step (paste P-FIX next) or an OWNER question if they touch an owner's choice. Work on `claude/r24-review`; merge only the review files. End with the playbook's last message.

**P-FIX: a fix step from a review** (repeatable)
> Baseball3 ratings overhaul: the fix step for the latest review's blockers (`state.md`, the newest review section). Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. Fix only the blockers listed (each a small packet of its own if it changes the engine: plan, reader, reach, build, gates); notes go to `docs/plan.md`'s backlog. Branch `claude/r24-fix<N>`. End with the playbook's last message.

**P-25: R2.5, layered calibration** (ship; strike 1. Strike 2: P-A2's wording, "R2.5", branch `claude/r25-calib2`)
> Baseball3 ratings overhaul, step R2.5 (layered calibration), strike 1. Read `docs/overhaul/playbook-r24-r25.md` section 0 and follow it. The step is R2.5 in `docs/overhaul/phase1-plan.md` (layered calibration and its targets) and `docs/plan.md`'s roadmap row R, with: `PIT.soft` 0.89 retired or re-fitted (`phase2-r24.md` 3.1 item 5); **the pitch-type guardrail** (MLB's run value per 100 pitches by type, and ground balls / liners / fly balls / popups' run values, each within a band set before the run: a stop, not a note; `phase1-plan.md` 317); **goal C folded in** (the liners' BABIP .662 against .627, c1b `state.md` 398 part C: the liner-only first-step template reached BABIP but cost doubles; the doubles must come from elsewhere); goals A and B's named limits read and reported, not gated (`phase2-r24.md` 2.5, `state.md` 409); the logged misses from `docs/plan.md`'s backlog ("Logged by the R2.3 final review") read and either fitted or named. Branch `claude/r25-calib`. End with the playbook's last message.

**P-R5: R's independent final review** (the milestone's one review agent)
> Baseball3 ratings overhaul: milestone R's independent final review. Read `docs/overhaul/playbook-r24-r25.md` section 0 (rules 1, 8, 10, 11, 12 apply; you build nothing). Review the whole of Phase 2 as merged on `claude/optimistic-rubin-5osy34` against `docs/overhaul/spec.md` and the charter's Decision Ledger: run every gate in rule 9 on six fresh seeds, the drift kit, the browser checks (`tools/e2e/`), the save checks (`tools/e2e/save-check.js`; a save made on `main` loaded and played, if the save format changed), and list findings in `docs/overhaul/reviews/r-final-review.md` and a `state.md` section. Blockers → P-FIX. If none: write the merge's summary for the owner (what R changed, what the player will notice, the named limits) and end with **OWNER: merge `claude/optimistic-rubin-5osy34` into `main`?** Work on `claude/r-review`; merge only the review files. End with the playbook's last message.

**P-MAIN: the merge into `main`** (only after the owner says yes to P-R5's question)
> Baseball3: the owner's OK is given to merge `claude/optimistic-rubin-5osy34` into `main` (milestone R). Read CLAUDE.md and `docs/plan.md`. Merge, run `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/seasontest.js` and `node tools/e2e/boot-check.js` on `main`, push, move milestone R to Done in `docs/plan.md` (Docs version + 1), set Stopped at to "R merged; next: design and gameplay (`docs/gameplay/charter.md`, the Player Development planning resumes)", and remind the owner to sync the planning project.

## 2. What to paste next
| After | The thread's result | Paste next |
|---|---|---|
| (now, after the usage reset) | — | **P-M** |
| P-M | either branch (shown seam part or hidden noise) | **P-A1** |
| P-A1 / P-A2 | shipped, or stopped as a measurement (no strike) and the next step can go on without it | **P-B** |
| P-A1 | strike 1 | **P-A2** |
| P-A2 | strike 2 | answer the OWNER question; if "close", **P-B**; if "third build", tell the thread "the owner OKs a third build" in a new thread with P-A2's wording |
| P-B | shipped / measured | **P-C** |
| P-C | shipped / measured | **P-D** |
| P-D | shipped / measured | **P-R4** |
| any step | an OWNER question | answer it in the same thread; it ends with its own "Next" |
| P-R4 or P-R5 | blockers | **P-FIX**, then the review again (P-R4 or P-R5) |
| P-R4 | no blockers | **P-25** |
| P-25 | shipped (or a strike 2 closed with the owner) | **P-R5** |
| P-R5 | no blockers, and the owner says yes | **P-MAIN** |

Strikes on B, C, D or R2.5 follow the same pattern as A (strike 1 → its strike-2 prompt; strike 2 → an OWNER question).
