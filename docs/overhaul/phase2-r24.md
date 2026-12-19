# Phase 2 after R2.3: the tools fix, the contact pass, then R2.4

Dec 19, 2026 (architect session 3; based on docs version 330; Phase 2 branch `claude/optimistic-rubin-5osy34`, never `main`). The order is the owner's (`state.md` 375, 381–382): the tools fix, the 🚩 contact pass, then R2.4. Report sections in `state.md` are pre-assigned below. Branches for this file's packets are named `claude/r24*` (the watcher, `tools/watch-packets.sh`, follows that pattern).

## 1. R2.4t: the exporter replays the between-pitch events; the ledger rows re-pinned (Sonnet, cloud; tools only, ships nothing; report `state.md` **384**)

**Why** (*measured*, the R2.3 final review, `state.md` 381, finding 2): `tools/lib/audit/engine.js`'s `gameLines` replays `placed / sb / cs / adv / pa` but not the five events r3 and r6 added: `wp`, `pb`, `bk`, `poe` (all from `moveAll`, `js/core/game.js` 382–390: `bs` the bases before, `to` after, `sc` the runs) and `sbe` (`stealError`, 684–700: the same three fields). So the exported base state doesn't move on them and their runs never reach the score columns: the kit's pooled ledger (seeds 58–60) reads engine score columns **4.380** against transitions 4.500 and the seasons' own runs (about 4.47), and the ledger's "running between pitches" reads **0.024 against MLB's 0.123** (`kit-709832db/ledger-s58-n3.txt`). The missing 0.1 lands in the plate-appearance classes' rate, context and advance parts instead. The A5 parity gate (`node tools/audit.js engine-cache --report`: the cache's runs equal `seasontest.js`'s for the same seed) has been failing since r3 for the same reason. `js/` is not touched: the checksum stays **709832db**.

**Do, in order** (commit after each step):
0. **The before** (no fix yet): `node tools/audit.js engine-cache --seasons=1 --seed=58 --out=SCRATCH --report` and keep its parity line (expected: fails on runs). `--report` rewrites the Phase 1 packet A5's files in `tools/lib/audit/out/` (`A5.json`, its brief): don't commit those changes (`git checkout` them); keep the parity line and the JSON in `tools/lib/audit/r24t/` instead.
1. **The fix in `engine.js`'s `gameLines`:** replay all five events: check `e.bs` against the replayed bases (a mismatch counts in `ctx.bad.bases`), set the bases to `e.to`, add `e.sc.length` to the batting side's score. **The runs go on the pitch they followed:** an event's runs are added to the `post_bat_score` of the last pitch line already written in that half-inning (Statcast credits a run on a wild pitch to that pitch's `post_bat_score`; a balk or pickoff error comes after the pitch it follows, and the steal error after the pitch of its steal, which may be a strikeout's last pitch). So the score columns stay continuous: within a half-inning, each pitch's `bat_score` equals the previous pitch's `post_bat_score`. Keep each line's fields until the game ends (or patch the one column) rather than re-parsing strings. If an event comes before any pitch of its half-inning (it can't today), count it in a new `ctx.bad.order`-style check rather than dropping it.
2. **A test** (`tools/tests/`, a new file or `audit.test.js`): play enough seeded games through `gameLines` with the events made frequent in the test's own sandbox (raise `B3.tune.WP.scale`, `WP.bk` and `ERR.stealThrow` there only) that **each of the five events occurs at least once**, and check per game: every `ctx.bad` count is 0; the score columns are continuous inside each half-inning; each side's sum of `post_bat_score − bat_score` equals the game's final score (the log's `end` event). Keep it under about 10 s. `test.js` must print all tests passed (325 or more).
3. **The gates on the fixed exporter:** `audit.js engine-cache --seasons=1 --seed=58 --report` prints **parity holds** (the cache's runs, PA, K, BB equal `seasontest.js`'s exactly); `gametest.js 1000 7` all checks passed, **checksum 709832db** (`js/` untouched).
4. **Do the ladders read the fixed columns?** Re-run `batladder.js --links=both --seed=58` and `pitchladder.js --seed=58` and compare their JSON with `kit-709832db/bat-s58.json` / `pitch-s58.json` (`driftcheck.js` with `--partial`, or a plain diff of the values). **If every value is the same**, the ladder rows of `base-r24.json` stand. **If any differs**, re-run both ladders on all six seeds 58–63 with `r23x2/make.sh`'s ladder jobs, replace them in the kit and re-make the whole base (`driftcheck.js base`, then `league`, then `ledger`, as x2 did), and say so at the top of the report.
5. **The ledger re-made and re-pinned:** with `r23i/ledgers.sh` against cache v2 (`runbook.md`, hashes verified): jobs `58:3` (the pooled reference) and `58:1` … `63:1` (the spread). Keep x2's ledgers in `kit-709832db/ledger-pre-fix/` (history) and put the new ones where they were. Then `driftcheck.js ledger base-r24.json --ledger=<the six> --ledger-seeds=58,…,63 --ledger-ref=<58:3> --run-seeds=58,59,60 --out=base-r24.json` (the same band rule as x2's: 4 × SD × sqrt(2/3), cap 0.05, the floors). **Self-check:** the kit's own reference run against the new base reads 0 values moved, exit 0.
6. **The band widening the backlog asked for at the next re-pin** (the final review's reshuffle test, 381: the whole base passes the 1 % rule at 0.56 %, but by kind the league line flags 3.96 % and the ledger 2.22 %, carried by the ladders' 1 / 2,344). **Rule, written before any run (Claude's default, S):** each kind (ladders, league line, ledger) must pass the 1 % rule **on its own**. Make two reshuffle runs on seeds **64–66 and 67–69** (`driftcheck.js make` from: ladders on seeds 64 and 67, `seasontest.js` 64–69, ledgers `64:3` and `67:3`; these seeds were read by the final review but never fitted or judged, so they are noise seeds under charter 5.13, and **from now on no packet judges on them**). Run `driftcheck.js reshuffle` with `--league-x` and `--ledger-x` ladders (for example league 3.5, 4, 4.5, 5, 6; ledger 4, 4.5, 5, 6, 7) and pick, for each kind, **the smallest multiplier whose flag share is at most 1 %**; never narrower than today's (3.5 and 4). Re-pin with it (`driftcheck.js league … --x=K` and `ledger … --x=K`); the ladders' 4.7 stays unless they fail alone. If no tried multiplier reaches 1 % for a kind, stop that kind at today's band and report it (don't go past 2× today's).
7. **Read and report (not gated):** the pooled ledger 58:3 before and after, part by part: the total gap, the running row (against MLB's 0.123), each outcome class whose rate, context or advance part moved by 0.01 or more, and the label-free split (count, quality, conversion and its four groups). **Re-state the final review's contact numbers** (381 §3: GB 1B +0.27, LD HR +0.26, FB HR −0.27, LD out +0.12, soft grounders +0.15, hard fly balls −0.15) as they read on the fixed ledger, seeds 58–60: the contact pass plans from these. And the runledger's self-check line (transitions against the score columns) before and after.

**Gates (all must hold):** parity holds (step 3); the new test passes, and `test.js` all tests passed; `gametest.js` 709832db; `ctx.bad` all 0 on every season exported; the self-check 0 moves (step 5).

**Out of scope:** `js/` (the dropped third strike charging no WP or PB, the LOB count: logged small fixes, not this packet); `runledger.js`'s method (its walk-off and inning-end approximations stay; report them only if the fixed exporter shows them larger than 0.01 runs).

**Files:** `tools/lib/audit/engine.js`, the new test, `tools/lib/audit/drift/base-r24.json`, `kit-709832db/` (the ledgers, the README's ledger lines, a `reshuffle/` folder with the two run files and the reshuffle output), scripts in `tools/lib/audit/r24t/`. Update `driftcheck.js`'s "latest base" comment with the new bands. No docs beyond `state.md` 384 and the kit's README (the architect writes the plan, the backlog and `defaults.md`).

**Report** `state.md` **384**, the usual form: "Defaults that shape scope" at the top; what was made; the gates; read and report; tests changed. The completion message says only "report pushed" (`routine.md` 9).

## 2. The contact pass (the 🚩 backlog item; owner's choice, `state.md` 375; widened by the final review, 381)

**The goal** (one goal for R2's strike count, 0 strikes so far): the engine's batted balls land, carry and convert like MLB's in the places a player sees them (the spray dots, M4b) and the run ledger names, without the offsetting errors the final review found. Two packets: **c1 measures** (the levers' reach on every contact target, the coupling rows the map lacks), **c2 ships** (written after c1, from its numbers). c1 is not a shipping attempt.

### 2.1 The targets (*measured*: j3m 372, the final review 381; MLB 2024–26 from cache v2)

| id | measure (definition: the script that computes it) | MLB | head (seeds) |
|---|---|---|---|
| `gb_dir` | grounders (LA < 10) pull / center / opposite, % of fair balls, ±15° on the batter's side, Savant `hc_x`/`hc_y` against the engine's `sp` (`r23j3m/run.js`, `mlb.js`) | 25.4 / 11.2 / 7.3 | 16.6 / 16.1 / 11.4 (combined engine, j3m) |
| `gb_ev` | grounders by exit speed, % of fair balls: < 80, 80–95, 95–105, 105+ (same scripts) | 95–105: 17.0 | 95–105: 11.1 |
| `ifh` | infield hits, % of balls in play at Speed 50 (level) and the slope a ft/s (30 against 70) (`r23j3s/speed.js`) | about 2.6; 0.30–0.34 | 4.30; 0.70 (j3m, combined) |
| `hr_bb` | HR a team-game off line drives and off fly balls (Statcast `bb_type`), **and** HR by launch angle band (< 20, 20–25, 25–30, 30–35, 35+), label-free, because the two sides label `bb_type` differently (plan review item 2) | LD 0.095 | LD 0.285 (381) |
| `hardfb_pull` | 95+ mph fly balls (LA 25–50) pulled, % (`r23j3b2/measure.js`, `hardFBPull`) | 36.8–38.6 | 45.7 |
| `opp_fb_hr` | opposite-field fly balls' HR % (same script) | 4.9–5.4 | 6.8 |
| `weakfb_hit`, `bloop_hit` | the low power tercile's weak fly balls (25–50°, < 80 mph) and bloops (60–80 mph, 15–35°) hit rate (same script) | .316–.327; .666–.673 | .264; .642 |
| ledger | GB 1B, LD HR, FB HR, LD out rate parts; the label-free conversion groups (soft and hard grounders, liners, hard fly balls) (`runledger.js`, **on R2.4t's fixed exporter**) | 0 by construction | +0.27, +0.26, −0.27, +0.12 (381, before the fix; R2.4t restates them) |

**Watched, not targets** (each will be named in c2 as gated with a lever, held, or expected to stay put: R6): runs, HR, AVG, OBP, SLG, BABIP, doubles, triples, K %, BB %, GIDP (grounders' direction moves double plays), errors and ROE (grounders' share and hardness move them), the earned share, mean LA, pop-ups, `wallBack`'s rows (below).

### 2.2 c1: the contact levers measured (Opus medium, cloud; tools only, ships nothing; report assigned at dispatch)

**Starts after R2.4t merges** (its ledger runs need the fixed exporter). **Seeds** (charter 5.13; Claude's default, 383): the sweep on **73, 74, 75**; c2's fit may reuse them; **79–84** are reserved for c2's noise check and **85–90** for its judge; nothing here reads 79–90. Check `state.md` and `tools/lib/audit/` for any use of 73–90 first.

**Step 0 (before any sweep number):** write `tools/lib/audit/r24c1/fork.md`: the lever list with each lever's range, the measures by id (2.1), the noise estimate's method, and the fork below. Commit it.

**Step 1, MLB:** every 2.1 measure by season (2024, 2025, 2026) and pooled, from cache v2 (`runbook.md`; hashes verified). The band of each target is MLB's three-season range, widened to the pooled value ± its bootstrap SE where the range is narrower (Claude's default).

**Step 2, the head:** every 2.1 measure and every watched number on seeds 73–75 (three one-season engine caches, `seasontest.js` on the same seeds, `speed.js` for `ifh`, one pooled ledger `73:3`), with the seed spread.

**Step 3, the sweep:** each lever below set alone to two values (its low and high bound, both stated with a reason in `fork.md` before the run), the rest at the head; every measure read as in step 2. **The levers** (each with why it's on the list; every causal claim a *hypothesis* unless a report is named):
- `SWING.attack` (*measured*, j3m: 72 % of j3b3's added infield-hit level, grows the 70–90 band);
- the depth link's spray, `SWING.depthPull` (scaled as a whole) and `SWING.sprayLA` (*measured*, j3m: two thirds of the Speed slope; *hypothesis*: it sends grounders opposite);
- `SWING.sprayTop` (*hypothesis*: topped balls pulled, so grounders' pull without the fly balls') and `SWING.pullAt0` (*hypothesis*: both pulls together, the contrast arm);
- TYPE `reach` (all types scaled together) (*measured*, j3m: 49 % of the infield-hit level);
- `SWING.depthLoss` with `depthDeep` (*measured*, j3m: the 70–90 band −2.28) and `SWING.depthLA`;
- `SWING.launchCurveUnder` (*measured*, j3m: −0.41 band; pop-ups, j3c);
- the flight's carry for low-angle balls (*hypothesis* for the LD HR / FB HR swap: liners carry too far, or the hard ones come off too low): the backspin's lift (`BALL` spin / lift keys that scale carry by launch angle; c1 names the keys from `ball.js` 77–121 and `pitch.js` 471) and `BALL.dragPow`;
- the infield's own fielding of grounders (*hypothesis*: the head's infield-hit level was already 1.35× before j3b3, `state.md` 360, so part of it is the fielders, not the balls): the one or two keys that set an infielder's first step or throw on a grounder (c1 names them from `ball.js`);
- `BALL.wallBack` (shipped at 0.1, a value chosen after j3t's data: the final review's "lever laundering"): what it moves (doubles, triples, HR off the wall, the ledger's FB 2B), so c2 can fit it to a named target or keep it with a written reason.
Two **pair arms** after the singles, chosen by a rule written in `fork.md` before the singles are read (the two levers with the largest effect on the two most-missed targets that pull in different directions). **Per arm:** three seasons (73–75) and `speed.js` at the game count `fork.md` sets (j3m's SEs as the guide); paired differences (common random numbers), SE from the three seeds.

**Step 4, the coupling rows:** append every arm to `tools/lib/audit/coupling/coupling.json` with `append.js` (new gated-number ids for 2.1's measures, the definitions above), on the head 709832db; re-render `coupling.md`.

**Step 5, the reach table and the fork:** for every target, the per-unit effect of each lever (± SE), and a least-squares solve of the linear model for the point that brings every target to its band's centre with the watched numbers held (runs, HR, K %, BB %, doubles, triples, GIDP inside their bands), within the levers' bounds; then **one confirm arm** at that point on 73–75 (how far the built point lands from the linear prediction). **The fork (pre-set):**
- **(i) all reachable:** every target inside its band at the confirm arm, each with one lever named for it (5.7): c2 ships that lever set, judged fresh.
- **(ii) part reachable:** the confirm arm lands some targets and not others, or a target's best lever is out of bounds: c2 builds the reachable part; each unreachable target is a named limit (what would reach it: a mechanism, named, not built), logged in the backlog.
- **(iii) not additive:** the confirm arm misses the linear prediction by more than 2 SE on two or more targets: c2's plan is written from the arms, with fewer levers, and the architect says why.
**Read and report (not gated):** grounders' and fly balls' direction by exit speed (5 mph) for MLB and the head; the HR rate by launch angle × exit speed cell for both (where the engine's HRs come from); what each lever does to the time a season takes.

**Gates (all must hold):** `js/` and `tune.js` unchanged at the end (arms set in the sandbox, as j3m's `arms.js`); `test.js` all tests passed; `gametest.js 1000 7` checksum 709832db; `fork.md` committed before the first sweep number (its commit before the first `out/` commit).

**Files:** `tools/lib/audit/r24c1/` (`fork.md`, the arm runner, the measure, `out/`); `coupling.json` and `coupling.md`. Report in `state.md` in the usual form; the completion message "report pushed".

### 2.3 c2 (written after c1's report)
A shipping packet from c1's fork, with the full routine: the plan review (5.10), the coupling rows, the reach check from c1, R1, predictions, the noise check on 79–84, the judge on 85–90 (R5: level parts on the six-seed mean), the ledger on the fixed exporter. It counts as strike 1 of the contact goal.

## 3. R2.4 (planned after the contact pass)

Not written yet.
