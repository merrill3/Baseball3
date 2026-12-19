# R2.3: the final and mid-point review (second half), Dec 19, 2026

Reviewer: an independent Claude session, read-only (nothing in `js/`, `tools/` or the docs changed but this file). Branch `claude/r23-final-review-2`, from `claude/optimistic-rubin-5osy34` at `4d50f5b` (checksum 709832db). Read: CLAUDE.md, the Stopped at line, DESIGN.md 1, 7, 8, 10.1, charter 5, `phase2-r23.md` 2, 5, 6.3, `routine.md`, `outcomes.md`, the Dec 19 reviews and readers, `defaults.md` (Dec 18–19), `state.md` 337, 340, 342, 352–380. **Ran** on fresh seeds no fit or judge has used: `seasontest.js` 64–69 (plus 70 alone, for the time), `r23r6/measure.js` and `r23j3b2/measure.js` 64–69 (via `r23x2/league.sh`), `runledger.js` on two three-season engine caches (64–66, 67–69) against audit-cache-v2 (hashes verified, 2,141,219 rows), both ladders on 64 and 67, `driftcheck.js reshuffle`, `boxdump.js --seeds=71,72 --per=15 --plays`, `gametest.js 1000 7`, `test.js`, `e2e/save-check.js`. Outputs are scratch, not committed; every number below can be re-made with those commands.

**Bottom line.** The engine scores like MLB (4.48 runs, HR 1.14, ERA 4.15, errors 0.44 on six fresh seeds), and r6's errors package is the cleanest work in R2.3: every error, wild pitch and earned-share number sits inside MLB's 2024–26 range on seeds it never saw. j3b3 got the totals right through offsetting errors that a player will see: too many ground-ball singles, home runs off line drives instead of fly balls, hard fly balls pulled 46 % against 37 %. Two tool problems undercut the next work. The engine-cache exporter has been blind to r3/r6's between-pitch events since they shipped, so the run ledger misreads about 0.1 runs. And the reshuffle test passes overall only because the ladders dilute a league line and ledger that each fail the 1 % rule alone. No test was switched off. One test was rewritten after it failed, and its claim is now false on the head.

## 1. Findings, ranked by what a player of the game would notice

| # | Finding | Evidence | Logged where the next work sees it? |
|---|---|---|---|
| 1 | **Contact is wrong in ways that offset.** Ground-ball singles +0.27 runs a team-game; home runs off line drives +0.26 and off fly balls −0.27 (the engine's HRs come off lower launch angles: 0.285 LD HR a team-game against MLB's 0.095); hard fly balls pulled 45.7 % [MLB 36.8–38.6]; opposite fly balls' HR rate 6.8 % [4.9–5.4]; weak fly balls fall for hits .264 [.316–.327]; bloops .642 [.666–.673] | ledger 64–66 / 67–69 (§3); `b64–69` measures against `mlb.txt` | **Partly.** Grounders and infield hits: yes (the 🚩 contact pass). The HR launch mix, the hard fly balls' pull and weak fly balls: no |
| 2 | **The audit tools can't see r3/r6's events.** `tools/lib/audit/engine.js` replays `placed / sb / cs / adv / pa` but not `wp / pb / bk / poe / sbe`. So the exported base state doesn't move on those events, and their runs are missing from the score column: the cache reads 4.376 runs against the seasons' 4.476 (−0.100, every seed). The ledger's "running between pitches −0.099 (engine 0.024)" is this artefact, and those runs land in the PA classes' rate, context and advance columns instead. `base-r24.json`'s ledger rows were pinned on it | `engine.js` lines 70–90; `b6*.txt` against `m6*.txt` | **No.** Nothing in the plan or x2's report names it |
| 3 | **The staff is used unlike MLB's.** Starters 5.29 innings and 87.8 pitches a start [5.0–5.2, 83–85]; share of innings 59.3 % [56.9–58.8]; **busiest reliever 81.9 (12 leagues, 3 inside) against the owner's 84–96**, so 342's "the engine's 87.8 passes" doesn't hold on this head (b2 saw 81.9 on 25–30 too); about 40 qualified pitchers a season [46–58] | `season-s64..69` | Partly (the bullpen entry rule; the 🚩 workload line). The target's miss is not logged |
| 4 | **The league is too even.** Team wins SD 6.9–9.2 in all six seasons [MLB about 12]: few 95-win or 65-win clubs. No .600 SLG hitter in 9 of 12 leagues [1–2 a league]; .300 hitters 2–8 [5–10]; RBI leaders 104–130 [120–145] | seasontest flags | Old (DESIGN 7's power tail); not on R's list. It matters most in franchise mode |
| 5 | **GIDP 0.618 on fresh seeds [MLB 0.640–0.663]** (x2's 58–63: 0.619). `pivot` was fitted to 0.653 on seeds 1–6 on j3b3's point, which didn't have r6. r6's wild pitches, balks and pickoff errors move runners off first, and j3s2 passed it inside j3b3's widened band (0.608–0.712) | `b64–69` | No |
| 6 | **Steals light:** 0.66 a team-game [B-Ref 0.68–0.74], attempts 0.84 [0.88–0.94]; SB % 78.2 [77–79] fine | `m64–69` | Read in x2, not logged |
| 7 | **Placeholders a player meets:** Lift (a shown tendency) has about no run value: whole slope −0.24 at j3b3's point and 0.09 on fresh seed 64 [MLB +1.94] (j3b's paired worth −1.2 to −1.5 runs per MLB SD [+1.86 to +5.81]); Game Calling is shown and inert (owner's choice, 351); `PIT.soft` 0.89, a league-wide level constant that the first-half final review set to go with Gate 1, survived because d3's rule was never re-run on the shipped point (`state.md` 4242); `RUN.mishitBox` 0 (the owner's f5 mechanism, built off); no intentional walks (IBB 0 against MLB's 0.11 a team-game) and no bunts | §6 | Game Calling and Lift: yes. `soft`, `mishitBox`, IBB and bunts: no |

Everything else is small: AVG .2458 and OBP .3185 sit a hair over MLB's top (.245, .318), SLG .3987 a hair under its bottom (.399), K % 22.68 sits 0.1 over the top, and doubles 1.533 sit 0.01 under the bottom on these six seeds (x2's six read 1.562, inside). All are noise-sized.

## 2. The league on fresh seeds 64–69 (item 2)

MLB 2024–26 is the three seasons' range (B-Ref via `tools/lib/realera.js` and `r23r1.json`; cache v2 for GIDP, K %, the contact rows). **Bold** = outside MLB's own spread (the stopping rule).

| measure | engine (mean; SD) | MLB 2024–26 | | measure | engine | MLB 2024–26 |
|---|---|---|---|---|---|---|
| runs | 4.476 (0.044) | 4.39–4.48 | | errors | 0.436 | 0.42–0.45 |
| HR | 1.140 (0.016) | 1.12–1.16 | | ROE / adv-only | 0.220 / 0.147 | 0.21–0.23 / — |
| K % | **22.68** (0.41) | 22.1–22.6 | | WP / PB | 0.295 / 0.051 | 0.29–0.30 / 0.05 |
| BB % (no IBB in the engine) | 8.78 | 8.2–8.9 all; **7.9–8.6 unintentional** | | balks / POE | 0.036 / 0.036 | 0.032–0.041 / ~0.033 |
| AVG / OBP / SLG | **.2458 / .3185 / .3987** | .243–.245 / .312–.318 / .399–.404 | | CI / steal throws | 0.022 / 0.011 | 0.019 / ~0.010 |
| doubles / triples | **1.533** / 0.143 | 1.54–1.60 / 0.13–0.14 | | earned share (team) | 0.9176 | 0.914–0.919 |
| GIDP | **0.618** | 0.640–0.663 | | SB / CS | **0.659 / 0.183** | 0.68–0.74 / 0.20 |
| ERA | 4.15 | 4.07–4.17 | | starter IP / pitches | **5.29 / 87.8** | 5.0–5.2 / 83–85 |
| busiest reliever | **81.9** | 84–96 (owner) | | top starter | 201.7 | 207–214 (under ~210) |

Runs sit at MLB's top edge (x2's 58–63 read 4.488, just over it; the twelve seeds together 4.48). Every seed's runs fall in DESIGN.md 7's 4.35–4.55. One outlier worth knowing: seed 68's DL strikeout leader has 341 K and a K-BB % of 39.1 (1 league in 32 I read; seasontest's band is 230–290, and MLB's leaders in 2024–25 had 228 and 255).

## 3. The run ledger on the head (item 3)

Pooled three seasons, seeds 64–66 and 67–69: gap to MLB **−0.043 / −0.046** runs a team-game. The total hides about ±1.1 runs of class errors that cancel:

| part | 64–66 | 67–69 | what it is |
|---|---|---|---|
| ground balls (rolled up) | +0.277 | +0.242 | GB 1B +0.27 (3.02 a team-game against 2.44): the infield-hit / soft-grounder excess |
| line drives | +0.339 | +0.355 | LD HR +0.26, LD out +0.12, LD 1B −0.16 |
| fly balls | −0.303 | −0.301 | FB HR −0.27, FB 2B −0.07 |
| pop-ups | −0.241 | −0.243 | PU out 2.64 against 1.80 (partly the two sides' bb_type labels) |
| walks + HBP / strikeouts | +0.127 / −0.122 | +0.103 / −0.082 | more of both than MLB |
| running between pitches | −0.099 | −0.099 | **the exporter artefact (finding 2), not a real gap** |

**The label-free split** (balls in play by EV × LA × direction cell): count −0.356 / −0.360 (fewer balls in play: the extra K and BB), quality +0.178 / +0.183, conversion **+0.287 / +0.267**. That conversion splits into liners +0.276 / +0.273 (the line-drive HRs), soft grounders +0.154 / +0.151, hard grounders +0.085 / +0.074, and hard fly balls −0.155 / −0.151. **So: the engine makes fewer balls in play and turns the ones it makes into more runs than MLB's in the same cells.** Liners and grounders pay too much, hard fly balls too little, and the count, quality and conversion terms offset to within 0.05. The 🚩 contact pass covers the grounders. Nothing in the plan covers the line-drive / fly-ball home-run swap, the largest single pair in the table.

## 4. The 2026 holdout (item 4)

Refit on 2024–25 alone by each lever's measured slope (j3b3's reach check, `state.md` 340, the lever at its two bounds on seed 1: arithmetic, not re-run; Claude's default for this review, to keep it to one session):

| lever → target | shipped → 2024–25 refit | 2024–25 target, 2026's | 2026 miss | verdict |
|---|---|---|---|---|
| `depthDeep` → opposite FB 100+ % | 1.04 → 1.07 | 8.13, 7.63 | +0.50 pts (6.6 %) | inside MLB's 7.50–8.76; the year swing beats the fit's precision |
| `rollDecel` → doubles | 9.2 → **8.0** | 1.597, 1.542 | +0.055 (3.6 %) | 2026's dip sits at MLB's edge; a weak lever (−0.015 a unit) |
| `dareBat3` → triples | −0.395 → −0.391 | 0.136, 0.138 | −0.002 | holds |
| `pivot` → GIDP | 0.63 → 0.628 | 0.651, 0.646 | +0.005 | holds as fitted, but finding 5 misses on the head anyway |
| outfield offset → bloops | 15 (bound) → 15 | .6705, .666 | engine .642 | below every season: a real miss, not a year effect |
| `WP.scale` → WP + PB | 1.576 → 1.599 | 0.345, 0.34 | +0.005 (1.5 %) | holds (B-Ref, two decimals) |
| `WP.bk` → balks + POE | balks alone 0.039 → 0.032 in 2026 | | about +0.007 (10 %) | balks fell 17 % in 2026; about 0.002 runs |

**Couldn't do:** `ERR.ci`, `ERR.stealThrow`, `WP.k3` (no by-year source in the repo; B-Ref's XI and dropped-third counts weren't fetched); `ERR.adv` has no by-year target (B-Ref's E − ROE as a proxy moves +4 % into 2026). None of the shipped fits breaks on 2026 by more than MLB's own year-to-year swing.

## 5. Box scores and play-by-play (item 5)

30 games, seeds 71–72 (about 2,300 plate appearances). **The new events read right:** 21 wild pitches, 5 passed balls, 4 balks, 3 pickoff throws that get away, 2 catcher's interference, 2 dropped third strikes, the box's `WP: / BK: / PB:` notes, and the steal-throw line ("… and takes third on the throwing error", seen in gametest's scenarios: 10). **No he / him / his** anywhere in the text. What a fan would find odd:
1. **LOB undercounts** when an inning ends on a batter's out with a runner on third: the log records the runner as having crossed and drops it (seed 71 day 118, top 1st: bases loaded, ground out, "2 left on base"; the 10th of the walk-off game likewise). `game.js` 853 counts the bases after the play. Pre-existing.
2. **A dropped third strike charges no WP or PB**, so the box's WP total misses it. A wild pitch can't come on ball four (`walk()` runs first).
3. **No intentional walks and no sacrifice bunts** in the sample (the ledger confirms: 0 against MLB's 0.11 and 0.12 a team-game).
4. In the sample, first basemen catch 43 pop-ups and shortstops 8 (not checked against MLB: the cache has no fielder column).
5. **`boxdump.js` isn't random:** it takes the first game played each day, so New York (Bodegas) is in 15 of the 30. Pick by a seeded draw.

## 6. The mid-point check (item 6)

**A season takes 58.5 s alone in Node** (seed 70; 65–76 s with four other jobs running): under 90. The league as a whole is in §1 (findings 3–5) and §2. Placeholders and off keys are in finding 7. Beyond them: `ratings.INERT` holds only `gameCalling`; every other stored rating has hooks. `pit.deception` is gone (pinned absent, `ratings.test.js`). WAR totals 1,000.6, hitters' share 57 %. **`e2e/save-check.js` fails "export: wrong contents" (356 handed this here): the test, not the game.** The exported file is right (app baseball3, saveVersion 4, day 7), but the check still asserts `saveVersion === 2` (save.js `VERSION = 4` since k3). It has failed since saves went to 3, so it would also hide a real export bug.

## 7. The owner's accepted caveats (item 7)

| caveat | size against MLB (fresh seeds unless named) | logged where the next work looks? |
|---|---|---|
| grounder direction and hardness | pull / centre / opposite 16.6 / 16.1 / 11.4 % of fair balls against 25.4 / 11.2 / 7.3; 95–105 mph 11.1 against 17.0 % (j3m, 372) | **Yes:** `docs/plan.md` backlog, 🚩 first after R2.3, gated from the start |
| infield hits | about 1.6× MLB's level, Speed's slope 2× (360, 372); in the ledger GB 1B +0.27 runs, the largest class error | **Yes** (same item) |
| triples' zones | right gap 71 % of triples against 24 %; right line 1 % against 36 % (340) | **No:** only in `state.md` 339/340/377, `outcomes.md` and the Stopped at line (which gets overwritten). The "park pass" it names isn't in the plan |
| the ledger's three classes | FB HR −0.27, GB 1B +0.27, LD out +0.12 runs (plus the unnamed mirror LD HR +0.26) | **Half:** GB 1B rides on the contact pass. FB HR, LD HR and LD out are in no backlog item |

## 8. Code, tests and process (items 1 and 8)

**The diff** (`62a2e9f` = the last head with checksum 405e6d40, the first parent of r6's merge, to `4d50f5b`; `js/` and `tools/tests/`, 785+ / 74−): every `js/` change traces to a report. r2 (300): `ERR` cut by name, `adv` / `advIn`, the relay error. r3 (304): the `WP` grid, balks, pickoff errors, the dropped third strike. r5 (321): `earnedStep`. r6 (337): CI, `sbe`, the team flag `te`. j3b3 (340, 370): `devRead`, per-type `reach`, the depth tables, `attack` 10.35, `pathPull` 1.938 (owner's choice), `ofDeep`, `rollDecel`, `wallBack`, `pivot`, `dareBat3`. **Gates re-run here:** `gametest.js 1000 7` all checks passed, **checksum 709832db**. `test.js`: **all tests passed (324)**.

**Every test changed, judged:**
- `ball.test.js` errors 2 ± 0.7 % → 0.95 ± 0.33 %: re-aimed at MLB's ROE with the slack scaled. **Not loosened** (tighter in absolute terms).
- `ball.test.js`'s Speed test: one contact set → the mean of 20 at the same 2× bar (owner's choice, 377, after the one-set form failed at 1.977). **Loosened in effect, after the data.** It passes at about 2.18. Worse, its comment still says the adjustment makes "Speed move infield hits about as much as MLB's", while j3s measured 2× MLB's on this head. The test now guards a ratio, and the property it names fails.
- `pitch.test.js`'s timing fall-off measured from the best of −20 / −10 / 0 ms (was 0 ms), plus a new out-front-beats-deep check: a restatement after a failure (accepted in 369). Defensible from MLB's depth data, and the added check is stricter.
- `pitch.test.js` depth-link and `devRead` tests, `bridge.test.js` (sets j3b3's keys back to test the movement alone), `ratings.test.js` (`deception` pinned absent): scope-keeping, **not loosened**.
- `box.test.js` and `boxtext.test.js`: the identities extended for CI, `poe`, `sbe` and advance-only errors, and the line filter skips the new between-pitch lines: **extensions**.
- `game.test.js` and the new `earned.test.js` (cases B and D-after3 to `[0, …]`): the strict 9.16 reading. Consistent with its ruling, but see below.

**Process.** No rule was loosened for a packet that kept its verdict, and every owner's choice I traced is labelled as the owner's (375, 377, the commit `7976566`). But the pattern the Dec 19 review named continued. Four more changes after a failure, every one toward passing: doubles moved to the mean (R5's text supports it), the Speed test to 20 sets, the timing test's anchor (369), and j3b3 shipped past its failed ledger clause. Each went to the owner or was argued. Three things are wrong:
1. **j3b3's outcome is mis-classed.** `outcomes.md` calls the failed ledger clause a "spec error (impossible from the start)". The clause flagged GB 1B moving away from MLB, the same defect j3s (Speed 2×) and j3m (infield hits 1.6×) then measured. It was a **real miss inherited from j3b2**, and the ledger caught it. Classing it as the rule's fault teaches the opposite lesson.
2. **The 9.16 strict reading shipped in ER and ERA** without the owner's mark (general review part 3 #5, still open at 352). It is a rule of play a player sees, so charter 5.1 says ask. The independent review asked for it before r6 shipped.
3. **`defaults.md` stops at 370.** 375's and 377's owner's choices, x2's six defaults (379 says "each also in `defaults.md`": they aren't), 378's "no second reader" and 380's owed reshuffle are missing. And `wallBack` 0.1, a value picked after seeing j3t's data, still ships as a "named setting" (the Dec 19 review's "lever laundering"; not answered).

**The reshuffle test** (charter 5.6; owed by 380), base-r24 against seeds 64–66 and 67–69 relabelled: **0.56 % flagged overall (16 / 2,862): passes the 1 % rule.** By kind, though: ladders 1 / 2,344, **league line 3.96 % (8 / 202), ledger 2.22 % (7 / 316), the floor rows 3.0 %.** The ladders' 4.7× band is generous, and it carries the total. Among the flags (from a plain compare, since `drift.js` doesn't export its relabelling): BB % (8.85 on 64–66 against the base's 8.52 ± 0.26), the .600 SLG rows (a 0.001 floor on near-zero counts), the leaders, and the ledger's `group.hardGB` quality (band 0.005). **Widen the league and ledger bands to their own 1 %, or judge each kind on its own.**

## 9. What I'd do next, in order
1. **A tools packet before the contact pass:** teach `engine.js` the five between-pitch events (bases and score), then re-pin base-r24's ledger rows. Every ledger reading since r6 merged is off by the same 0.1 runs.
2. **Widen the contact pass's scope** to the HR launch mix (LD HR / FB HR), the hard fly balls' pull and the weak fly balls. They're the same contact model and the biggest offsetting pair.
3. **Re-check the busiest reliever (84–96) and GIDP on the head** and log both misses. Don't refit `pivot` alone (tie-breaker 3).
4. **Fix the outcomes row for j3b3** (real miss, inherited), **put 375 / 377 / 378–380 into `defaults.md`**, ask the owner to mark 9.16, and move the triples' zones and the ledger classes into the backlog.
5. **Small fixes:** `save-check.js`'s version assertion; the LOB count; a WP or PB on the dropped third strike; a random pick in `boxdump.js`; the Speed test's comment.
