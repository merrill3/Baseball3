# Independent review of the architect's work, Dec 18–19, 2026

Reviewer: an independent Claude session, read-only (Dec 19). Read: CLAUDE.md, charter 5, `routine.md`, `outcomes.md`, `general-review-dec19.md`, `defaults.md` (Dec 18–19), `phase2-r23.md` 6.3, `state.md` 286–339, plus the unmerged b1 report (`claude/r23b1-bullpen`, 327), r6's first commits and `reviews/r6-reader.md`. I ran nothing; every number below comes from those documents.

**Bottom line.** I found no case of a gate loosened for a packet whose numbers had already been seen. The architect turned down that move several times (307 option 2, 323, 339). But four changes after a failure all moved toward passing. Each can be defended on its own. Together they deserve the owner's eye: the Lift gate (297), the 9.16 rulings (335), runs read as drift in r6 (336), and the "cool seeds" framing (323). I also found one real mislabel, the bullpen target. And the biggest structural risk is that **nobody owns the engine's absolute run level.**

## 1. Rule-bending

| Change | When | Verdict |
|---|---|---|
| r2 and k4c not re-judged under the new noise check (299) | before re-runs | **Legitimate.** This is 5.8 working. |
| **Lift gate → the balls-in-play slope** (297) | before j3g's data, but after j3e and j3f showed that no point passes the whole-slope gate (state 3978) | **Legitimate in substance; a redefinition after repeated misses in form.** j3g (305) confirms that MLB's slope is walks. The consequence is understated, though. The new gate is passed by the **unchanged head** (+0.16 inside [−1.11, +0.90], 298), and MLB's interval is about 2 runs wide, so it no longer constrains anything. "Lift is worth MLB's" now means that Lift has roughly zero run value in play, and its whole payoff waits on a walks tie in R2.4. Lift is a rating the player can see. The owner should mark Part 3 #2 knowing this. |
| **Level, not noise** (308) | after r3's step 0, before any judging (4375) | **Legitimate (stricter).** 311's and 312's "both tables, the stricter decides" are exemplary. |
| **Spread only** (323) | after j3b2 failed | **Legitimate (stricter; the verdict doesn't change).** But it is the second unplanned amendment to an owner's-choice rule in 24 hours, each made as a Claude default. Both should be on the owner's marking list, and R4 now exists for exactly this. |
| **9.16 strict reading + team-level earned share** (335) | after r5 failed; 322 had set beforehand that the architect rules on oracle disputes, but not the ruling itself | **Not a bend, but the riskiest call of the two days.** I agree with the reading of 9.16's text. Still, both changes that matter lower the earned share, and together they turn r5's fail (.926–.932 against a cap of .9265) into a pass (.920–.925, 321). They were made by the party that wanted the pass. "The ruling would be the same whichever passed" can't be checked. Ruling 2 was asserted before anyone checked what B-Ref reports, which breaks R3 within hours of R3's adoption. R1 caught it, and r6's step 1 confirmed it on **one** team-season (NYY 2024: 604 against 607). Check two or three more. The mitigations are real: r5 wasn't re-judged, and r6 runs on fresh seeds. |
| **Runs and HR read as drift in r6** (336, R1 fix (b)) | before data | **Timing is legitimate; in effect it is a structural loosening.** Runs is the headline target (4.3–4.6, CLAUDE.md), and r6 moves it (+0.015). Turning it into drift is safe for r6, but it continues a pattern: every time the level is out, it gets labelled "level" and parked. See section 6. |
| **"Seeds 1–3 run cool"** (323; Part 3 #9) | — | **A soft framing.** Seeds 1–3 are the fitting seeds and the drift base: the league line is the mean of seeds 1–3 (1178), `offLoss` was fitted so that seeds 1–3 land on 4.40 (1738), and j3b and r3 were fitted on seeds 1–2 and judged on 1–3 (4375, 4552). The per-seed SD of runs is about 0.09 (4258), so a gap of 0.25 between seeds 1–3 and seeds 4–9 is roughly 4 standard errors. That is more likely selection than luck, and it means the head's real level is about 4.55–4.63. |
| Total errors: 289's "about 0.5" → MLB's 0.42–0.45 (295) | — | **A minor procedural slip.** The architect changed the owner's number by tie-breaker 1; the owner's "Use MLB's" came afterwards (4059). It ended correctly, but a tie-breaker doesn't license editing an owner's choice. |
| `wallBack` 0.1 as a "named setting" in j3b3 (1q) | — | **Lever laundering.** The value comes from j3t's set, found after the data (339). Make it a fitted lever with a target, or set it from a measurement. |

## 2. Closures

- **k4 (five runs): too long, but closed for the right reason.** 312 had already shown the behind-cell cap (about 53 % against 57 %), yet k4e went out anyway (317). k4m, the measurement, was the right move and should have come before k4e. The close in 329 is the best ruling in the set: it refuses to change measured inputs to meet a gate. Cost: about two wasted Opus packets.
- **k2: should be relabelled.** It went out without R1, on a head whose unmatched bin is 36.7 % against MLB's 21.4 % (331 item 1). The architect predicted "the chase gradients land" (331), then "likely fails" a few hours later (338). The outcomes log records only the first prediction. Under the ship order, k2 has to be judged again on the head after j3b3 anyway, so call the current run a measurement.
- **Bullpen: closed too fast, and on a mislabel** (section 3). b1 (327) found real shape gaps. The engine's busiest reliever is a multi-inning middle man: 43 % of its outings run 4+ outs, against 27 % for MLB's busiest. Across all relief outings, 4+ outs is 38.8 % against MLB's 24.6 %, and roles are stiffer. A player managing a bullpen will see all of that. Part 1 reduces it to "a roster question". The general review also cites b1 while the outcomes log still says "running", and b1 hasn't been reviewed or merged.
- **Lift:** effectively closed by the redefinition (section 1).
- **Triples: j3t was right; j3b3 needs its exit written now.** The gap is about 0.07 triples a team-game (about 0.01–0.02 runs). The engine's added triples land in the gaps, while MLB's come on the right-field line and in a few parks (339). So j3b3 fits the count through the wrong cause. `rollDecel` is the main cause of the triples gap (66 %), yet it is assigned to doubles, which shows that "one lever per target" is satisfied in name only once levers are coupled.
- **Errors (four builds).** Each build found something real. But the total-errors shortfall was known from r2 (ROE and advance-only midpoints sum to 0.37, 4059), and it missed again in r3 and r5. In `outcomes.md`, r5's total-errors miss is classed "noise"; it is a **known limit**.

## 3. Owner's choices

- **The bullpen target is the clearest problem.** DESIGN.md 351 [59], "busiest reliever about 60–80", is a Claude default that the owner marked **Keep** (proposal row 59). b1 kept it as written and flagged **"Needs the owner"**. The general review instead calls it "the architect's stale number" and closes the gap against MLB's 89. Re-pointing an owner-confirmed target goes to the owner. They'll probably agree, as they did with errors, but it is their call.
- **Player-visible decisions marked after the fact instead of asked beforehand:** the 9.16 reading (ER and ERA everywhere; Part 3 #5) should be asked before r6 ships, not marked afterwards. Others: Game Calling reading the arsenal (331 item 6), Lift's near-zero worth, and no Blocking rating (295, acceptable since it adds nothing shown).
- I found **no** Claude default presented as an owner's choice. Every "owner's choice" row in `defaults.md` traces back to 294, 298, 299, 331 or 333.

## 4. The routine

**Likely to help.** R1 has already paid for itself: on r6 it found five gaps, including a target that was a hypothesis (steal-throw errors) and the unchecked premise about B-Ref (`r6-reader.md`). The plan review and the reach check would have stopped k4e, k4f and j3b's spec errors.

**What's missing:**
1. **No partial-ship path.** Every patch is all-or-nothing across 10–15 gates. j3b2 passes everything but triples; r5 missed by .003. **Nothing has shipped since k3 (Dec 18).** Closing a goal under R2 would leave the whole swing patch off the engine. Add per-packet *core* and *secondary* gates, written before the data: a failed secondary gate ships with a logged shortfall. Written up front, that isn't bending.
2. **Fit seeds kept apart from judging seeds, as a rule** (j3b2 did this on its own, 4552). Never judge a level on seeds that any lever was fitted on.
3. **An owner for the absolute levels** (runs, HR) on six or more fresh seeds.
4. **Integration:** patches are judged on separate heads (Part 2); the tag-up test failure is still open.
5. **A budget or time box** for R2.3's second half.
6. **Independent grading.** The architect writes the rules, rules on disputes, classes the outcomes and answers R1's findings itself. Have R1 or the final review assign cause classes, and log each R1 finding that was rejected.

**Redundant:** plan-review item 3, R6 and T1's lint overlap. Fold them into the lint once T1 exists.

**Will be gamed (unintentionally):** the labels decide which band applies, and the architect picks the labels: "unmoved" means drift, "level" means left out of the factor, a "named setting" isn't a lever, a measuring packet isn't a strike, and goal boundaries can be redrawn (r2 and r3 were merged into one goal). Charter 5.6 is now three paragraphs long, and that complexity is the attack surface.

**Over-correction risk:** R5 (level parts must pass on seeds 1–3 *and* 4–6), combined with the 0.25-run gap between seed sets, means that runs will fail R5 by construction. Expect a new wave of failures that the routine itself causes.

## 5. Direction

- **Partly converging.** r6 is likely to pass (R1 estimates 3 in 4), and j3b2 is one part away. k4 is closed. k2 is running and likely fails. But every pass still has to be re-judged on the combined head, and the run level is unresolved.
- **The ship order (errors, then the swing, then the tunnel) is sound:** errors have the smallest effect on play and are closest to passing, and k2 should be last. One caveat: the earned share sits at about .921 against a .9265 cap, and j3b3 changes the grounder mix and ROE runs. **Gate the earned share and total errors as drift inside j3b3.**
- **What I'd do differently:**
  1. Have the owner set j3b3's exit before it runs: if triples are the only miss, either ship with a logged shortfall or close.
  2. After r6 and j3b3, run a **level packet**: runs and HR on six or more fresh seeds, fitted on different seeds. Do it before k2, not at the final review.
  3. Make fit/judge seed separation a rule.
  4. Fix the outcomes log: b1 still says "running", r5 is mis-classed, and 16 of 18 rows have no prediction from the architect.
  5. Take the bullpen shape to the owner as a product question.

## 6. Other flags

- **Run level.** On seeds 4–9 the head reads 4.61–4.65 runs (4551) and 1.225 HR (4449), both over band. HR got an owner (j3b2 brings it in, 4603); runs did not. With r6 reading runs as drift and seeds 1–3 called "cool", the headline 4.3–4.6 check is running on in-sample seeds. Treat this as a P1.
- **Volume as a hazard.** About 1,300 lines of `state.md` and about 90 `defaults.md` rows in two days is more than one owner can realistically audit. Part 3's twelve rows help; a weekly one-page diff of which rules changed and why would help more.
- **Blinding.** j3b's noise check came after its numbers had been read (309, admitted). Keep step 0 committed by the packet itself before its build (as k2b does), and keep the verdict numbers out of the completion message.
- **Small checks:** the placed runner is about a quarter of the engine's unearned runs (321); compare the engine's extra-inning rate with MLB's before the earned share is pinned. The tag-up failure (Part 2) should be named in j3b3's report, and it is.
