# The packet routine: why packets failed, and how to stop wasting them

Dec 19, 2026 (architect session 2; drafted in `state.md` 332, **adopted by the owner in 333**: all six rules, R5 in its softer form, in `part1-charter.md` 5.11; the guard against over-adjusting in 5.12; T1 after the current queue, T2 now, T3 by the architect, T4 started. Every routine packet runs in the cloud: owner's choice).

## 1. The goal

A shipping packet should fail **only because the engine can't do what MLB does**, never because the rule was written wrong, the target was out of reach, or a known limit was hit again. Failures of that last kind cost the owner usage and teach nothing.

**How we'll know it's working:** every packet's outcome gets one cause class (section 4, the outcomes log). Over the next wave, *spec errors* and *known limits* should fall to near zero, and *noise* should stay rare.

## 2. What went wrong (wave B, Dec 18–19)

About ten shipping attempts, none shipped. Sorted by root cause, not by symptom:

| Root cause | Where it hit | What it cost |
|---|---|---|
| **A. The rule was written wrong** (the architect's spec): gates that can't all pass at once, a target on the wrong definition, a bar given to the wrong packet, rollups left off a list | r2 (total errors belonged to r2 + r3; ledger rollups), j3b (K % gate against its own ledger list), k4d (zone box against the engine's attack zone) | 3 packets |
| **B. A target out of reach, or a known limit hit again** | k4e and k4f repeated k4d's cell cap; k2's first try had one lever for two targets; j3b2's outfield offset carried bloops and triples, which pull apart | 4 packets |
| **C. A guess used as an input:** a hypothesis written as a cause, then built on | 307's "sampling noise" (it was correlated offsets); 297's "no cost to runs" for the deeper outfield (it cost doubles and triples) | 2 packets |
| **D. A new process rule shipped untested** | the noise check widened bands for HR's level (308), then for the starting point's level (323) | 2 corrections mid-packet |
| **E. No stopping point** | k4 ran five times on one structural limit | 2–3 packets |
| **F. Side effects not looked for:** a mechanism moves a number nobody gated | j3b's doubles and triples; r2's runs | 1–2 packets |
| **G. A small, cool sample** | seeds 1–3 run cooler than 4–9 (runs 4.38 against 4.63); hair-line misses and passes | noise-sized verdicts |
| **H. Overhead:** every packet re-downloads the cache, re-makes its "before", re-writes its own judge; relays through the owner; parallel packets on the same files | every packet | usage and time |

Real misses (the system working): r3's earned share (a scoring-rule gap, found by r4), j3b's opposite-field home runs, and j3f, j3g and k4m's findings. These are worth paying for.

**The pattern:** A, B, C and F are one thing seen four ways. The architect wrote packets faster than it checked them, and nobody else read them before they ran. Every one of those errors was visible from numbers already in an earlier report.

## 3. Rules (for the charter, once the owner marks them)

Already adopted: the noise check (5.6), a lever per moved target (5.7), no loosening (5.8), the reach check (5.9), the plan review (5.10).

**R1. A second reader before dispatch** (fixes A, B, C, F). After the plan review, one cheap independent reader (a Sonnet cloud session, or a sub-agent, given only the packet text, the earlier reports it names and the charter) tries to find why the packet will fail. It answers three questions in under a page: can every gate pass at once? Is any target out of reach, or a limit already hit? Which number will move that nobody gated? The architect answers each finding in the packet's `state.md` section before dispatch. The author can't see the author's own blind spots, and every error in table A–C was one.

**R2. A stopping rule: two strikes per goal** (fixes E). A goal (say, "location by type") gets at most **two shipping attempts**. After the second failure, the next step must be a measuring packet that names the limit, or closing the goal with the shortfall logged. ~~A third build needs the owner's OK.~~ **Changed Dec 22, 2026 (owner's choice): a third build goes by the third-try rule, `part1-charter.md` 5.11 R2 (doors A, B, C); a fourth needs the owner's OK.** k4 would have stopped after k4d.

**R3. Claims are labelled** (fixes C). Every causal statement the architect writes is marked *measured* (with the report it comes from) or *hypothesis*. A hypothesis can't be a packet's input; it can only be one branch of a written fork, or the question of a measuring packet.

**R4. A new process rule gets a dry run** (fixes D). Before a rule about rules is adopted, it is replayed on one or two finished packets' data. The noise check, replayed on r2's seeds, would have shown the HR level on day one.

**R5. A pass must replicate** (fixes G). A packet that passes on seeds 1–3 is re-judged on seeds 4–6 before the architect merges it. A level part must pass on both; a spread part is read on the six together (the softer form, adopted). This costs one extra set of seasons per *passing* packet only.

**R6. Side effects are listed** (fixes F). The plan review's item 3 gains a step: the coupling map (T2) lists every gated number the levers have moved in past sweeps; each is gated, given a lever, or named as expected to stay put.

## 4. Tools (each built by a packet; owner's OK first)

**T1. One rule format and one judge** (fixes A and H). Today every packet writes its own `judge.js`, and the lists in prose drift (rollups missed, contradictory gates). Instead: each packet's rule is a small JSON file (gates, bands, definitions by id, seeds, levers and their targets, the ledger's exempt parts), and one shared `tools/lib/audit/rule/` reads it and does three things:
- `lint`: every gated number has a lever or an "unmoved" label; a moved ledger class pulls in its rollups and groups automatically; no two gates contradict on the starting engine; every target names a definition the engine uses;
- `noise`: the noise check from the pinned base kit (T3), spread only;
- `judge`: the verdict, by seed, as every report prints today.

One Opus medium packet builds it from the judges r3, k4d, k4e and j3b2 already wrote.

**T2. The coupling map** (fixes B and F). A table of which lever moved which gated number, and by how much, compiled from the sweeps already run (k4b, j3c, j3f, j3b, j3b2, k4c to k4f, r3's fits). The reach check and the side-effect list read it instead of being worked out by hand. One Sonnet packet compiles it from the existing outputs, and every later packet appends its own sweeps.

**T3. The pinned base kit** (fixes H, G). For each Phase 2 head: the "before" (ladders, seasons on seeds 1–9, the ledger) and the noise runs, made once and stored with the head, so packets on that head reuse them instead of re-running 15–30 minutes each. k4e and k4f already did this by hand from k4d's runs. Made by the architect, or a Sonnet packet, after each merge that changes play.

**T4. The outcomes log** (measures the goal). `docs/overhaul/outcomes.md`: one row per packet with its cause class (pass, real miss, spec error, known limit, noise, process), the architect's and owner's predictions, and what the routine should have caught. Reviewed at each hand-off. It's the only way to tell whether the routine works.

## 5. The routine, start to finish

**Before a wave:** which goals it serves and each goal's strike count (R2); which packets touch the same files, and their merge order; the base kit is current (T3).

**Before each packet:** the plan review (5.10), with the coupling map (R6, T2) and claims labelled (R3); the rule as JSON and linted (T1); the reach check (5.9); the second reader (R1); predictions logged (T4).

**After each packet:** the review; replicate on seeds 4–6 if it passed (R5); its cause class in the outcomes log (T4); its sweeps appended to the coupling map (T2); the strike count updated (R2).

**Cost:** R1 is one short Sonnet session per packet. R5 is one set of seasons per pass. T1 to T3 are three packets, built once. Against one wasted Opus packet each, they pay back after about two avoided failures.

## 6. What this doesn't fix

- **Structural limits are still found by running into them**, just sooner (the reach check), and only once (R2).
- **The engine's coupling is real:** fixing one number will keep moving others. The coupling map makes that visible; it doesn't remove it.
- **Real misses will still happen,** and should. The goal is that they're the only misses.

## 7. Not over-adjusting (owner's choice, 333; charter 5.12)

The goal isn't zero failures. A packet that fails because the engine can't do what MLB does is the system working, and it's recorded as a good outcome with what it taught. The routine never loosens a rule, drops a gate, skips a measurement or withholds a mechanism to avoid a failure. The outcomes log is also read for the opposite drift: packets that all pass easily, or goals closed after one miss.

## 8. The routine's packets (all in the cloud: owner's choice)

- **T2, the coupling map** (Sonnet, now; report `state.md` 334): compile `tools/lib/audit/coupling/coupling.json` and a readable `coupling.md` from every sweep already run (k4b, k4c–k4f, j3c, j3d, j3f, j3b, j3b2, r3's fits, s1, n1 and any other `tools/lib/audit/r23*/out/` sweep): for each lever, each gated number it moved, the size per unit of the lever, the head it was measured on and the report. Plus `tools/lib/audit/coupling/append.js`, so a packet adds its own sweeps. Stale entries (an older head) are marked, not dropped. Tools only.
- **T1, one rule format and one judge** (Opus medium, after the current queue: r5, b1, k2, j3t; report then assigned): `tools/lib/audit/rule/` with the JSON rule schema, `lint`, `noise` (spread only, from the base kit) and `judge`, built from r3's, k4d's, k4e's and j3b2's judges, and checked by re-judging those four packets' outputs to the same verdicts.
- **T3, the pinned base kit:** made by the architect after each merge that changes play.
- **T4, the outcomes log:** `docs/overhaul/outcomes.md`, kept by the architect.

## 9. Claude's defaults added after the independent review (Dec 19; `state.md` 348)

- **A "rules changed" note at every hand-off:** one page listing each rule, gate or definition changed since the last hand-off, why, whether it made a rule stricter or looser, and whether it came before or after which packet's data.
- **The packet template:** a packet's completion message says only "report pushed", with no verdict or numbers (so the architect's checks, such as the noise check, are done before the result is seen); step 0 (the noise check) stays committed by the packet before its build.
- **Read, not gated:** the engine's extra-inning rate (extra-inning games and placed runners a team-game) against MLB's, in r6's review (the architect reads it) and L1's report.
