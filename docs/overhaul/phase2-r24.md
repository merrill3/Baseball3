# Phase 2 after R2.3: the tools fix, the contact pass, then R2.4

**R2.4's order, status and loose ends are in [`r24/map.md`](r24/map.md) since Dec 23; it wins over this file.** Plans from step 2 on are written there, one file each.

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

### 2.2 c1: the contact levers measured (Opus medium, a Duet thread session (owner's rule, Dec 19: Opus medium work goes to Duet); tools only, ships nothing; report assigned at dispatch)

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

**Files:** `tools/lib/audit/r24c1/` (`fork.md`, the arm runner, the measure, `out/`); `coupling.json` and `coupling.md`. Report in `state.md` **394** in the usual form; the completion message "report pushed".

### 2.2a c1's fixes from the second reader (`docs/overhaul/reviews/c1-reader.md`, `state.md` 386, answered in 389; these override 2.1–2.2 where they differ)
**Measures**
- (R1-1) **`ifh`** is read only with `speed.js` (game-seed prefixes `c1-s<seed>-L<Speed>:`); MLB's side is `runningdefense.js`'s FanGraphs + Savant table (2024–25, not cache v2): level 2.10–3.58 over 24.9–29.8 ft/s, slope 0.30 end to end / 0.34 fitted; that table's own spread is the band, labelled "two seasons". The head's value is re-measured in step 2 (j3m's 4.30 / 0.70 was the combined engine before it shipped).
- (R1-2) **`gb_dir` like for like:** MLB's `hc_x`/`hc_y` is where the ball was fielded or landed, so the engine's side is the **fielded point's angle** (the replay's first touch), with the launch direction `sp` read beside. Each lever is judged on the fielded angle; if c1 can't get it from the replay, it says so and judges on `sp` with the definition gap named.
- (R1-3) **One reader of cache columns for both sides** (`stand`, the engine's angle as above, `hc_x`/`hc_y`), not `r23j3m/run.js`; j3m's shares are not priors.
- (R1-4) **The HR target is label-free:** HR by launch-angle band (MLB's per band beside the head's), and the ledger's label-free conversion groups. LD HR / FB HR (Statcast labels against the engine's LA bands) are read-only lines.
- (R1-5) Bloop and weak-fly terciles: **cut points fixed at the head's p90 values** for every arm. (R1-6) Bootstraps resample **batter-seasons**.
**Levers and bounds**
- (R1-7) The depth tables (`depthLoss` mul, `depthLA` deg, `depthPull` deg) are swept by **one factor *s* on each table's deviation from neutral** (1 for `mul`, 0 for `deg`), at s = 0.5 and 1.5; the coupling rows use *s* as the unit.
- (R1-8) **The carry lever is `BALL.liftFull`** (and `BALL.lift`), bounded so the flight fit's residual on R2.3c's real air balls (`flightfit-r23c1.json`, checked through `B3.ball.flight` on its EV × LA grid before the sweep) stays inside its own noise. A *shape* change (LD carry down, FB carry kept) has no key: it is a mechanism, named in branch (ii), not built in c1. `dragPow` dropped (same fit risk, no separate job).
- (R1-9) **`TYPE.*.reach`** (the bat's radius, all types scaled together; not `BALL.reach`, the fielders' catch height); its arm reads K %, whiffs, fouls and pitches per PA.
- (R1-10) **Added singles:** `SWING.pathPull`, `SWING.launchCurve` (the over-the-ball side: hard grounders), `SWING.sprayAng`, `BAT.launchSd`. **Out:** `foulLine` (the field's geometry, a rule, not a lever); `pathLA`, `insidePull`, `sprayBase` (named, not swept: covered by `pathPull`, `pullAt0` and `sprayTop`).
- (R1-11) **The fielding keys** are named in `fork.md` from `ball.js` (`FLD.first`, the infielders' `react`, catch-to-throw), one or two, bounded by (R1-12); their arms read errors, ROE, DP and doubles. **The full list (17 singles):** attack, depthPull *s*, sprayLA, sprayTop, pullAt0, pathPull, sprayAng, TYPE reach, depthLoss *s* (+ depthDeep), depthLA *s*, launchCurve, launchCurveUnder, launchSd, liftFull (+ lift), the fielding key(s), wallBack, **ofDeep + grassOn** (R1-13: j3b2's bloops-against-triples lever, triples read beside).
- (R1-12) **The bound rule (before data):** for a fitted key, the range over which the number it was fitted to (named from its report) stays inside that number's band; for a free key, ±50 % of the head's value (a table's *s* 0.5–1.5). Each bound with its reason in `fork.md`.
- (R1-14) **Held** means "at the head's value or moved toward its band, never worse" (GIDP and K % already sit outside on fresh seeds).
- (cost, R1-11, R1-25) Season caches on 73–75 for every arm; `speed.js` (1,000 games a Speed cell, three Speeds, seeds 73–75) only on the head, the confirm arms and the arms of attack, TYPE reach, depthPull *s* and the fielding keys; ledgers for the head, the confirm arms and any arm whose engine cache costs under two minutes to read against MLB's, otherwise the top three levers by conversion.
**Noise and the fork**
- (R1-15) **The SE of a paired difference is pooled per measure over all arms** (common random numbers, about 50 df), not each arm's three seeds; the reshuffle's seeds 64–69 don't feed it.
- (R1-17) **Decidability first:** in step 2, each target's engine SE at this N against its band's half-width; a target whose half-width is under 2 SE is marked **under-powered**, and the fork reads its effect size, not its band.
- (R1-19) **The solve:** each row weighted by 1 / its band's half-width, a ridge penalty on each lever's move in units of its bound; the smallest lever set that reaches each target (5.7: one lever per target).
- (R1-18) **The confirm arm runs on the fit seeds 73–75 and on fresh seeds 91–93** (unused: checked); the fork reads 91–93. 79–90 stay c2's.
- (R1-16) **The fork, in order:** (a) the solve can't reach a target inside the bounds → **(ii)**, and the confirm arm runs at the best reachable point; (b) otherwise, at the confirm arm: **(iii)** first, if two or more targets miss their linear prediction by more than 2 pooled SE (the lever set isn't trusted); then **(i)** if every powered target is inside its band (the point inside and within 1 SE of it); else **(ii)**.
- (R1-21) **The pair-arm rule as a formula:** standardised miss = (head − band centre) / band half-width; a lever's effect on a target = per-unit effect × its bound range / that half-width; the two most-missed targets whose top levers (largest |effect|) have **opposite signs on the other target** get one pair arm (their two top levers); the second pair: the next two such targets; ties by the larger summed |effect|.
**Read beside (R1-20):** pitches per PA, foul share; errors, ROE, DP, BABIP, the earned share; triples, outfield assists; the GB / LD / FB / PU mix and each type's BABIP; platoon splits; the `ball` Speed test's ratio; a season's time. Each named in c2 as gated, held or expected to stay put.
**Charter and tools:** (R1-22) seed prefixes new (`c1-s73…`), written in `fork.md`; (R1-23) every *hypothesis* above is restated in the report as *measured* or dropped; (R1-24) coupling rows: `head` = c1's starting commit, `checksum` 709832db; (R1-26) one arm runner that applies the arm in its own sandbox and calls `engine.js`'s `exportSeasons` (its `hook`), checked first: the head through the runner reproduces gametest's checksum and seed 73's parity line.

### 2.3 c1b: the contact's shape, three mechanisms measured (Opus medium, a Duet thread (owner's rule); tools only, ships nothing; report `state.md` **398**)

**Why** (*measured*, c1, `state.md` 394, 396): the swept keys can't do the contact pass even together (branch (ii), and (iii)'s additivity test fired on fresh seeds). c1 named three limits with one root, the shape of the contact itself: **(A) the exit-speed tails** (too few 95–105 mph balls, too many 110+: grounders at 110+ 3,472 against MLB's 2,217 over the same games; air balls at 110+ give 0.252 HR a team-game against 0.100, while a ball's HR chance per speed × angle cell is near MLB's); **(B) grounders' spray by speed** (MLB pulls 39 % of grounders under 55 mph rising to 67 % at 75–80; the head 31–33 % flat to 95 mph); **(C) liners' catch** (LD BABIP .662 against .627, +0.27 runs; no swept key moves it by 0.15 runs). c1b measures each and prototypes a fix **in the sandbox only** (as b2's `protolib.js`), so c2 can ship mechanisms and levers together. Not a shipping attempt.

**Reuse:** c1's runner, reader and bands (`tools/lib/audit/r24c1/`: `run.js`, `arms.js`, `measure.js`, `speed.js`, `bands.json`, the pooled-SE rule, the decidability rule); seeds: fit / sweep **73–75**, fresh check **91–93** (the head's numbers on both exist in c1's `out/`); 79–90 stay c2's; seed strings `c1b-s<seed>…`.

**Step 0:** `tools/lib/audit/r24c1b/fork.md` before any number: each part's measure, the prototype's form and its one or two parameters with bounds, the targets by id from c1's `bands.json` (plus the exit-speed histogram below), and the fork. Commit it.

**(A) The exit-speed tails.**
1. *The target:* exit speed by launch-angle band (< 10, 10–25, 25–50, 50+) in 5 mph bins, MLB (cache v2, pooled 2024–26, by season beside) against the head (73–75), as shares of balls in play; and the same split by the batter's bat-speed tercile (cache `bat_speed`; the engine's own swing speed), so a tail is placed in the hitters or in the contact.
2. *What makes the tails in the engine:* read `pitch.js`'s exit-speed path (the bat speed and its swing spread `BAT.batSd`, `square` / Barrel, `collision`, `offLoss`, `timeLoss`, `locLoss`, `evSd`, the squared-up share) and **sweep the keys c1 didn't** (`batSd`, `collision`, `offLoss`, `timeLoss`, `evSd`; each ±50 % or its fitted number's band, c1's bound rule), reading the histogram's tails (95–105, 110+) and the held numbers.
3. *A prototype if no key reaches:* one sandbox term that compresses the top of the exit-speed distribution (for example, the collision efficiency falling off above a speed, or the squared-up share capped by bat speed), its form written in `fork.md` before it runs, one or two parameters fitted on 73–75 to the 95–105 and 110+ shares, then read on 91–93: the HR-by-launch-angle bands, hard grounders, the liners' and hard fly balls' conversion, runs, HR, K %, doubles.

**(B) Grounders' spray by exit speed.**
1. *The target:* pull / center / opposite of grounders by exit speed (5 mph bins) and by launch angle within grounders (< −10, −10–0, 0–10), MLB against the head (c1's fielded angle and `sp` agree within 0.1).
2. *A prototype:* one sandbox term adding pull to a grounder by its exit speed (a ramp from MLB's under-55 level to its 75–80 level, flat above), applied after the spray so fly balls and the foul line are untouched; its form and bounds in `fork.md`; fitted on 73–75 to the three grounder shares, read on 91–93 with K %, the foul share, GIDP, errors and ROE, infield hits (`speed.js`), and the ledger's grounder groups.

**(C) Liners' catch.**
1. *Where the liners' extra hits fall:* line drives (10–25°) by exit speed × direction × hang time (or distance) cell, the hit rate MLB against the head, and who catches them in the engine (the replay's fielder): infield or outfield, in front or behind.
2. *What sets it:* the outfielders' and infielders' catch on a liner (`FLD` / `POS` reaction and route keys, `BALL.reach` the catch height, the liner's flight), each swept as c1 swept, reading the liners' BABIP and the ledger's liners group; a prototype only if a measured cause has no key (named in `fork.md` after part 1's numbers, before part 2 runs: the one place this packet adds to `fork.md` mid-way, committed before part 2's first number).

**The fork (pre-set, per part):** **(i)** a key reaches the part's targets on 91–93 with the held numbers held or moved toward their bands → c2 fits that key; **(ii)** only the prototype reaches → c2 builds that mechanism in `js/` (its form from c1b); **(iii)** neither → the part is a named limit, logged, and c2 ships without it. Then **the joint check:** the chosen keys and prototypes of all three parts together, one arm on 73–75 and 91–93, to show whether they add (the targets read against each part alone). The held numbers: runs, HR, K %, BB %, doubles, triples, GIDP, the earned share ("held" = at the head's value or moved toward its band, c1's rule).

**Read and report:** what each part does to infield hits and their Speed slope, the opposite-field fly balls' HR %, weak fly balls and bloops, pitches per PA, and a season's time; every claim labelled *measured* or *hypothesis* (R3).

**Gates:** `js/` and `tune.js` unchanged at the end; `test.js` all tests passed; `gametest.js 1000 7` checksum 709832db; `fork.md` committed before the first `out/` commit (and part C's addition before its part 2's first number).

**Files:** `tools/lib/audit/r24c1b/` (`fork.md`, the prototypes as sandbox patches, the runners, `out/`); coupling rows for every arm (`append.js`, head = c1b's starting commit, checksum 709832db). Report in `state.md` **398**; the completion message "report pushed".

### 2.3a c1b's fixes from the second reader (`docs/overhaul/reviews/c1b-reader.md`, `state.md` 399, answered in 400; these override 2.3 where they differ)
**Order and the patch**
- (R1-12) **The parts run in order A → B → C:** B's map is fitted on A's chosen arm's exit speeds, and C's sweep runs on the head **and** on A's chosen arm (one more arm a key).
- (R1-10) **Prototypes patch a loaded copy of `pitch.js` / `ball.js`** (the source at the `ev` and `sp` lines, as the R2.3 arms did), not `resolve`'s output, so `mis`, the slice's sidespin and the fouls' exit speed stay consistent. The runner check is repeated through the patched copy with each term off: seed 73's league line reproduced exactly.
**Part A**
- (R1-3) **Bat speed like for like:** the engine's swings filtered to Savant's competitive rule before reading; tercile cut points fixed at MLB's (hitter-season means, 100+ competitive swings) and applied to the engine's hitter-season means; plus **exit speed by swing-level bat-speed bin (2 mph) on contact**, both sides: it separates the hitters' spread from the contact's.
- (R1-4) **Bands for the histogram:** each (5 mph bin × LA group) cell's band = MLB's three-season range widened to pooled ± batter-season bootstrap SE; under-powered cells marked before the fit. **The fit is a weighted residual over all bins** (1 / half-width), never two shares with two parameters.
- (R1-7, R1-8) **The keys, by namespace and with the shape keys added:** `SWING.batSd`, `SWING.collision`, `SWING.offLoss`, **`SWING.offPow`**, `SWING.timeLoss`, `SWING.evSd`, **`SWING.batCap`**, the bar's **`loss` / `pow`**, `SWING.locLoss` (absolute range 0 → 0.02 a foot, the head's 0 having no ±50 %), **`PIT.soft`**. Each bound's source written (`collision` and `offLoss` were set by runs holds: their fitted number is runs 4.3–4.6).
- (R1-9) **The prototype's primary form is a mean-preserving contraction** (EV' = m + k (EV − m), m the ball's own cell mean by LA band or its `top`), one parameter; the top-only cap is the contrast arm. (R1-21) "Mean-preserving or top-only" is open until step 2's sweep; "which balls the bat makes" is *measured* as cell counts, *hypothesis* as a cause.
**Part B**
- (R1-1) **The term is a target-share map:** a pull shift (degrees) by exit speed, positive below about 90 mph and **negative above 100** (two or three knots), fitted to MLB's pull share **by 5 mph bin** (MLB's hump: 38.6 % under 55, 67.3 % at 75–80, 53 % at 105+; the head flat 31–33 % then 75 % at 110+). The three c1 grounder shares are the pooled read.
- (R1-2) The by-speed table is % of the bin's fair grounders on both sides; the term is applied before the fair test, and the fair share, fouls, K % and pitches per PA are read.
**Part C**
- (R1-5, R1-6) **The MLB-side target is the LA-band (10–25°) hit rate by exit speed × direction cell** (and by distance where `hit_distance_sc` is present on both sides, if the exporter can write it); the fielder and depth reads are engine-only description, not targets. Part C's level target is c1's LA-band BABIP.
- (R1-11) **C's candidate keys:** `BALL.reach`, `catchAt`, `catchSd`, `diveReach`, `FLD.route`, `FLD.first`, the outfielders' `POS` react, `ofDeep`. **Co-targets, not held:** the hard fly balls' ledger group (already −0.138: a key that catches more liners and more hard fly balls fails) and doubles. A key reaches only if liners move toward their band **and** hard fly balls don't move away.
- (R1-19) **The map from part 1's pattern to the action, written now** (the mid-packet commit only picks a row and names the parameters; its hash is quoted before part 2's first number): excess in infield cells → infield keys (`FLD.first`, infield `POS` react); in outfield cells in front → outfield react / `FLD.route`; behind → depth / `ofDeep`; mostly at 105+ mph → A's tail (no C work); in 10–25° cells over 8.3 ft → `BALL.reach`. One prototype template a row, its parameter range and bound in `fork.md` at step 0.
**Forks, noise, seeds**
- (R1-13) **A decidability line per part before its sweep** (c1's rule); an under-powered target forks on **effect ≥ 80 % of its miss with the held numbers not worse**.
- (R1-14) Pooled SEs for the new measures come from c1b's own single arms (df stated); until then differences are "unscaled".
- (R1-15) **Each part's variant and parameter chosen on 73–75 only; 91–93 read once per part and once for the joint arm**, every 91–93 number labelled "second use of 91–93". 79–90 untouched.
- (R1-16) **The joint check's rule:** prediction = head + the sum of each part's paired effect on 73–75; the joint's SE = the larger of the pooled SE and its own three-seed SD / √3; **"adds"** if at most one target in six misses by > 2 SE and the held numbers aren't worse; otherwise c2 is planned from the joint arm, not the parts. A part in branch (iii) is left out of the joint arm.
- (R1-17) No c1 run reused unless the runner check holds; seed strings `c1b-s<seed>…`. (R1-20) **The smallest set that reaches a target; one key a target**; a prototype competes on the same rule.
**Read beside (R1-18):** A: mean EV, hard-hit %, barrel %, squared-up %, max EV per hitter, EV by pitch type, `mis`, fouls' exit speeds, weak fly balls and bloops, every EV-based ledger group, and the batting ladders' Barrel and Raw Power rows (a contraction changes every hitter's ladder: c2 would refit the steps). B: `babip_gb`, runs, DP by route, the fair / foul split, pitches per PA, ROE. C: doubles, triples, outfield assists, the hard-fly and pop-up ledger groups, tag-ups and steals that read catch times.

### 2.4 c2: the squared-up ceiling (goal A, the exit-speed tails; strike 1; Opus medium, a Duet thread (owner's rule); diagnose in the sandbox, then ship; report `state.md` **403**)

**Why** (*measured*, c1b, `state.md` 398, 401): the contact pass split into three goals (Claude's default, flagged; `defaults.md` Dec 20), and A goes first. c1b located the tails **in the contact, not the hitters**:
- at every competitive bat speed from 66 mph up, the engine's share of balls at 110+ is 1.6–11× MLB's, and its 95–105 share is 3–9 points short; mean EV at a bat speed is 1.4–2.4 mph under MLB's at 68–80 mph and over it above 82;
- **exit speed by pitch type runs backwards:** FF 86.0 (MLB 90.9), SI 86.7 (89.4); CH 88.2 (86.1), FS 88.4 (86.7), CU 88.5 (87.5);
- the max EV of a hitter-season is 118.1 (MLB 111.2); squared-up 41.6 % (43.0) is near MLB's, so the problem is not how often the ball is squared up but **what a squared-up ball gives**;
- lowering the off-center loss fills 95–105 but leaves 110+ (the read arm); a top-only cap at 102.5 takes 110+ to 0.31 % (below MLB's band) and fills 95–105 only half way (27.0 against 30.1–30.9), breaking HR (0.99), runs (4.32) and doubles.

**The engine today** (`pitch.js` 375–420): `top = along × (collision × pitch speed × plateShare + (1 + collision) × bat)`, then the losses multiply it down (off-center `offLoss` to `offPow` × `square` × `soft` × familiarity × `chaseOff`; along the bat `bar`; the depth's `depthLoss`; timing `timeLoss`; the edge), and noise (`bar.sd`, `evSd`) is added on both sides of the result. The ceiling is not a ceiling: noise can carry a squared-up ball above the most the swing can give, and nothing in the losses depends on the pitch's speed except through the timing error.

**Two hypotheses (R3: *hypotheses*, to be measured in step 1 before anything is built):**
- **H1, the ceiling leaks:** the noise above `top` makes the 110+ tail and the 118 mph maxima; MLB's exit speed sits under a hard physical ceiling for a given bat and pitch speed.
- **H2, the pitch-speed share is lost in the losses:** the formula's pitch-speed term exists, but some loss grows with pitch speed (timing, perceived speed, the depth) and more than cancels it, so fastballs come off softer. Fixing it shifts the fastballs' and sinkers' balls (about half of all balls in play) up by several mph: *reach (worked out, hypothesis)*: a +3 to +5 mph shift on FF / SI balls moves mass from the 80–95 pile-up into 95–105, the bin the cap alone could not fill.

**Step 0:** `tools/lib/audit/r24c2/fork.md`, committed before any number: the decomposition's measures, the two mechanisms' forms and parameters with bounds, the targets and bands, the levers (one per moved target), the fork below, and the predictions. Reuse c1b's runner, reader, bands and histogram (`tools/lib/audit/r24c1b/`; c1's `bands.json`); seed strings `c2-s<seed>…`.

**Step 1, the decomposition (sandbox, 73–75; c1b's seeds, already used for choosing):**
1. **MLB's side (cache v2):** exit speed on competitive swings by bat speed (2 mph) × pitch speed at release (2 mph) for squared-up and all contact; the slope of exit speed on pitch speed at fixed bat speed (MLB's `q × plateShare`, to compare with the engine's `collision × 0.9`); the 99th percentile and max by bat-speed bin (the ceiling's shape); exit speed by pitch type at fixed bat speed.
2. **The engine's side:** each contact's `top`, every loss factor, the noise drawn and the final EV, logged through the patched `pitch.js` copy (c1b's `proto.js` way, R1-10); the same tables. **Which term reverses the pitch-type order** (the loss with the largest FF-minus-CH difference) and **how much of 110+ sits above `top`** (noise over the ceiling) are the two answers.
3. **The decomposition's fork (pre-set):** (a) H1 holds if ≥ 50 % of 110+ balls have EV > `top` × (1 − their losses) before noise, i.e. the noise carried them; (b) H2 holds if one named loss explains ≥ 50 % of the FF − CH gap from MLB's at fixed bat speed. **Neither holds → stop: c2 becomes a measuring packet that names the limit** (not a strike; goal A's two strikes stay unused) and reports what the decomposition found.

**Step 2, the mechanisms (built in `js/core/pitch.js` and `tune.js`, only those step 1 supports):**
- **M1, a one-sided ceiling** (if H1): the noise is taken below `top` only (one parameter: the share of the noise's spread kept above `top`, 0 → 1, the head 1), or `top` itself is the cap with a soft knee (one parameter: the knee's width in mph). The form is chosen in `fork.md`, not after the data.
- **M2, the pitch-speed share restored** (if H2): the named loss is made independent of pitch speed by MLB's measured rule (for example, the timing loss read against the pitch's *perceived* time rather than its speed, or the depth loss in time not feet), one parameter at most, fitted to **MLB's EV-on-pitch-speed slope at fixed bat speed** (step 1's table), never to the histogram.
- **One lever per moved target (5.7), named now:** the 110+ share → M1's parameter; EV by pitch type (FF − CH) → M2's parameter; **runs → `SWING.collision`** (the formula's own constant, which sets the level of every squared-up ball, so it hides no one type's error, tie-breaker 3); **HR → `SWING.bar.pow`** (the barrel's top: c1b's sweep moves HR +0.49 across its range with the 110+ tail moving +1.98, so it is fitted after M1); **doubles → not given a lever:** *hypothesis* they follow the 95–105 fill (c1b's cap broke them by emptying 100–110); if they break, it is reported, not fitted. `PIT.soft` is **not** a lever (R2.5 retires it).

**Step 3, the refit and the gates (ship):**
- `node tools/calibrate.js --part=fit` (the rating steps: a ceiling changes Barrel's and Raw Power's worth), then `node tools/calibrate.js`; `test.js`, `gametest.js 1000 7` (a new checksum, recorded), `seasontest.js`, `boot-check.js`.
- The batting ladders (`tools/batladder.js`): Barrel and Raw Power rows re-read; the pitch ladders' EV columns.
- The drift base: `base-r24.json`'s ledger and league rows read on the shipped engine; rows that move are re-pinned in c2's commit with the reason, ladders never re-pinned without the reshuffle rule (R2.4t's rules).

**The pass rule (pre-set; judged on the six-seed mean of 85–90, R5; the noise check first on 79–84 with the unchanged engine, 5.6, widening bands if it fails the whole rule more than 1 in 10):**
1. **R_A** (c1b's weighted residual over the histogram's cells) at most **60 %** of the head's on the judge seeds (head 2,984 on 73–75; the cap reached 87 %);
2. `ev_110p` inside its band (1.37–1.83) and `ev_95_105` at least **28.5** (≥ 75 % of the way from 24.0 to 30.1);
3. **the pitch-type order right:** FF and SI above CH, FS and CU at fixed bat speed, and the FF − CH gap within ±1.5 mph of MLB's;
4. max EV per hitter-season (mean of the top 10) within 2 mph of MLB's;
5. **held:** runs 4.3–4.6, HR in its band, K %, BB %, doubles, triples, GIDP, the earned share at the head's value or moved toward their bands (c1b's 2-pooled-SE rule); the ledger's EV-based groups not moved away by more than 2 SE.
**The fork:** all five → ship (goal A done); 1, 2 and 5 but not 3 → ship M1 only and log the pitch-type order as a named limit for R2.5 (not a strike if M2 was never built); any of 1, 2 or 5 fails → **strike 1**, the engine left at the head, and c2's report names what the next attempt (strike 2) would change. A third build needs the owner's OK (R2).

**Read and report (not gated):** B's and C's targets on the shipped engine (grounder spray by EV, liners' BABIP by cell, `lg_hard_fb`), so c3 and c4 are planned from the new contact; hard-hit %, barrel %, squared-up %, fouls' EV, weak fly balls and bloops, opposite-field FB HR %, infield hits and their Speed slope, pitches per PA, a season's time.

**Gates:** `fork.md` before the first `out/` commit; step 1's fork answered before any `js/` change (its commit hash quoted in the report); seeds: choices on 73–75 (and 91–93 for a second read, labelled), noise 79–84, judge 85–90 read once; 79–90 never used for a choice. Coupling rows for every arm (head = c2's starting commit). Report in `state.md` **403**; the completion message "report pushed".

### 2.4b c2's fixes from the second reader (`docs/overhaul/reviews/c2-reader.md`, answered in `state.md` 402; these override 2.4 where they differ)
**Step 1 decides reach before any `js/` change**
- (R1-1) **The counterfactual reach stop:** after the decomposition, M1 (c1b's knee, c about 107.5) and M2 (each pitch type's EV moved to MLB's conditional efficiency, below) are replayed as **transforms on the logged balls** (c1b's `proto.js` way), alone and together, on 73–75. If the best joint point can't show `ev_95_105` ≥ 28.5 with `ev_110p` in 1.37–1.83 (and max EV within 2 mph), **c2 stops as a measuring packet** (no strike) and names what would reach. 28.5 is not lowered (5.12). My 402 reach check was wrong: c1b's cap is a trade-off curve, so M2 must supply nearly all of the +4.5, not "the rest".
- (R1-2) **H1 redefined:** the ceiling is the physical one, `top` with no losses (MLB's side: 1.23 × bat + 0.23 × release, as `balls.js` 84 already uses). Measured on both sides: the share of 110+ balls above the ceiling and the EV / ceiling tail (p99, share ≥ 0.95); and the engine's 110+ share with `nEv` set to 0. **H1 holds** if the noise-free 110+ share is inside its band, or the engine's EV / ceiling tail is wider than MLB's by more than 2 SE. (The old test, "EV above `top` × (1 − losses)", is just `nEv` > 0 and could not fail.)
- (R1-3) **M1's form is c1b's:** a knee on the final EV after the launch angle, applied to fouls' `out.ev` too, at `pitch.js` 420–436 (`ev` feeds `out.contact` and `mis`). The noise-only form is a diagnostic, not a candidate (its reach is the `evSd` key's, about −0.8 on 110+).
**H2 and the benchmark**
- (R1-4) **More H2 candidates:** besides the timing loss, the speed-driven *where* spread (`velo^veloSd`, `life`) through the quality map and `u = offQ / fair`; `fair`'s narrowing with the type's speed; `bar.perMs × tm` and `depthLoss` (through `tm`'s spread, `TIMING.sdPow`); the location terms by type. **Attribution in a multiplicative chain:** each factor's log-share of the FF − CH difference, plus a selection line (the different contacts each type puts in play). **If the dominant term is the *where* spread or `fair`** (the same spread sets whiffs, fouls and K %, `veloSd` fitted to MLB's whiffs), M2 is not built: the fork goes to "M1 only, the pitch-type order a named limit".
- (R1-5) **The benchmark is efficiency:** EV / (1.23 × bat + 0.23 × release) by pitch type, and by release-speed bin within a type, balls in play, computed the same way on both sides. M2 is fitted to two numbers: the within-type slope (across pitchers' speeds) and the between-type gap. **MLB's conditional order is written into step 1's output before criterion 3 is judged;** if SI or CU isn't above CH at fixed bat speed in MLB, criterion 3 is rewritten from MLB's order before the engine's numbers are read (`fork.md`, pre-data). Criterion 3 covers FF, SI, FC, SL, CU, CH, FS (no ST yet, R1-12).
**The fit, the gates, the seeds**
- (R1-6) **The fit is one solve:** M1's c, `bar.pow` and `collision` together on 73–75 against 110+, HR and runs (order: M1 → `bar.pow` → `collision`, iterated to convergence); M2 against the type gap. **Stop** if `collision` leaves 0.114–0.342 (c1b's measured bounds).
- (R1-7) **Criterion 4 uses c1b's `maxev_mean`** (the mean of hitters' season maxima, 300+ PA), within 2 mph of MLB's; this bounds M1's c at about 108 or below.
- (R1-8) **Seeds:** the second read uses fresh seeds **97–99** (`c2-s97…`), not 91–93 (already read twice); `calibrate.js --part=fit` and the drift kit keep their own fixed seeds (never 79–90); the head's R_A on 85–90 is read once with the judge; R_A's noise floor (head against head on 79–84) is reported, to show 60 % is above noise.
- (R1-9) **Held or toward their bands, added to criterion 5:** barrel % and hard-hit %. (R1-10, R1-11) Triples (over) and GIDP (under) reported as they move; doubles have no lever, so a break is reported, not fitted.

### 2.4c c2m: the swing ceiling's spread and the joint reach (goal A; measure, ships nothing; Sonnet, a cloud session (Claude's default: a tightly specified read on c2's own tools); report `state.md` **405**)

**Why** (*measured*, c2, `state.md` 403, 404; the owner's choice, Dec 20: "measure once more" before any build for goal A): c2's reach stop fired with no strike. What it left open: (1) the swing ceiling C = 1.23 × bat + 0.23 × release is **narrower in the engine than in MLB** with the same mean bat speed (balls in play with C ≥ 115: 12.2 % against 16.2 %; 105–110: 36.0 against 30.7); (2) the engine is **short at 0.90–1.00 of the ceiling** (23.5 % against 29.4 %) and over it above 1.0 (2.6 against 0.6); (3) the pitch-type order runs backwards through the three losses that read the timing error (depth 0.31, bar 0.15, time 0.05 of the FF − CH gap). c2's transforms reached at most 24.7 at 95–105 (28.5 needed) without the spread of C. c2m asks whether all three together can reach, and what makes C narrow.

**Reuse:** c2's patched runner and reader (`tools/lib/audit/r24c2/`: `proto.js`, `run.js`, `ev.js`, `step1.js`), its logged parts, its bands; c1b's histogram and R_A. **Seeds 73–75 only** (seed strings `c2m-s<seed>…` if a re-run is needed; c2's logs may be reused if its runner check reproduces); 79–99 not read.

**Step 0:** `tools/lib/audit/r24c2m/fork.md`, committed before any number: the measures, the three transforms and their parameter grids, the reach rule and the fork below.

**Part 1, what makes C narrow** (both sides, competitive swings, *measured*):
1. Bat speed per swing: its distribution (2 mph bins) on all competitive swings, on contact (fair and foul), on balls in play; and its within-hitter spread (each swing's bat speed minus the hitter-season's mean), on the same three sets.
2. The contact rate (contact per swing) by swing bat speed, absolute and within hitter: does the engine let fewer fast swings make contact than MLB?
3. Release speed of balls in play by pitch type, and C's spread split into its bat and pitch parts (variance shares).
4. **The answer, in one line per candidate:** the swing's own spread (`BAT.batSd`, `SWING.batCap`), the fast swing's contact cost (`SWING.speedCost`, `effort`), the hitters' spread (the ratings' bat speed), the pitch speeds; each with its share of C's narrower top.

**Part 2, the joint reach check** (transforms on the logged balls, 73–75):
- **T1, the timing-driven losses made speed-neutral:** depth, the bar's timing part and the timing loss evaluated with the timing error scaled to the league's mean pitch speed (so each loss keeps its average size but no longer grows with pitch speed); λ 0 → 1 (0.25 steps).
- **T2, a ceiling relative to each swing's `top`:** a soft knee on EV / `top` at a ∈ {0.95, 0.98, 1.00, 1.02}, the excess above a halved (c2's family).
- **T3, C's spread matched to MLB's:** balls reweighted by C bin (1 mph) so the engine's C distribution is MLB's (an upper bound on what fixing the spread can do), μ 0 → 1 (0.25 steps, the weight's power).
- The grid T1 × T2 × T3, each point read on `ev_95_105`, `ev_110p`, `maxev_mean`, R_A, hard-hit %, barrel %, mean EV and FF − CH at fixed bat speed (c2's standardization).

**The fork (pre-set):** the reach rule is c2's: `ev_95_105` ≥ 28.5, `ev_110p` in 1.37–1.83, `maxev_mean` within 2 mph of MLB's, and R_A at most 60 % of the head's.
- **(i) A point with T3 at μ 0 reaches** (T1 and T2 alone): c2b builds T1 and T2 in `js/` (strike 1, full routine).
- **(ii) Points reach only with T3 > 0, and part 1 names one cause with ≥ 50 % of C's narrower top that is a key:** c2b builds T1 and T2 and fits that key to MLB's C spread (strike 1).
- **(iii) Points reach only with T3 > 0, and the cause is not one key** (the hitters' spread, or several): c2m names the mechanism; the architect writes it up for the owner before any build.
- **(iv) No point reaches, even at T3 μ 1:** goal A's 95–105 target is out of reach for these mechanisms. The architect then puts two choices to the owner: ship the bug fix alone (T1 + T2, gated on the pitch-type order, MLB's +0.21 slope, 110+ and `maxev_mean`, with 95–105 logged as a named limit), or close goal A.

**Read and report:** the efficiency distribution (c2's table) at the chosen point; doubles and HR through the transforms (*hypothesis*: transforms don't replay the ball's flight, so HR and doubles are estimated from each ball's c1b cell rate and labelled so); every claim *measured* or *hypothesis*.

**Gates:** `js/` and `tune.js` unchanged; `node tools/test.js` all tests passed; `gametest.js 1000 7` checksum 709832db; `fork.md` before the first `out/` commit. Report `state.md` **405**; the completion message "report pushed".

### 2.4d c2m's fixes from the second reader (`docs/overhaul/reviews/c2m-reader.md`, answered in `state.md` 404; these override 2.4c where they differ)
- (R1-1) **R_A is reported, not a reach gate**, with its floor printed first (every cell at ≥ 95 mph made perfect: about 69 % of the head, *derived*), because 69 % of R_A sits below 95 mph (grounders at 75–95, fly balls at 85–95) where no top-end transform reaches. **The reach rule:** `ev_95_105` ≥ 28.5, `ev_110p` in 1.37–1.83, `maxev_mean` within 2 mph of MLB's. (My 2.4c called this "c2's rule" while adding R_A to it: wrong.) The 75–95 pile-up is reported as its own finding for c3 and the owner.
- (R1-3) **Step 0 re-runs the head on 73–75** with c2's `run.js` (the logs and cache v2 are not committed: download v2 per `runbook.md`, then the runner check against c1b's head line), adding the fields below.
- (R1-2) **T1 is a factor transform, not a timing change:** per release-speed bin and per factor (`dLoss`, `fTime`, `fBar`), each factor raised to the power that gives the bin the league-mean-speed bin's mean log factor (λ the share, 0 → 1). It does not change which swings make contact; say so beside every T1 number.
- (R1-5) **T2 is dropped** (c2's `diag.md` answered it: a soft ceiling on EV / `top` gives at most 26.5; `top` is not a ceiling where `dLoss` > 1).
- (R1-4) **T3 reweights the swing's bat speed** (2 mph bins) **within pitch type** and within the competitive filter, weights capped and smoothed in thin bins; FF − CH at fixed bat speed is unchanged by construction (not read); `maxev_mean` is unchanged (a max is not a weighted mean). T3 is labelled an upper bound on a *mix*, not on a mechanism.
- (R1-6, R1-9) **Part 1 is variance components** of C on balls in play: between hitters, within a hitter, contact selection (the bat-speed mix of swings against that of balls in play), and pitch speed, both sides. c2 already shows the engine's top at a fixed bat speed is not narrower (p99 1–3 mph above MLB's), so part 1 looks at the hitters' spread and contact selection first. A key is "named" only if it maps to exactly one component; **no key arm is run** (that would be c2b's step).
- (R1-7) **MLB's swing data:** coverage by outcome reported; hitter-seasons with ≥ 300 tracked swings; the within-hitter SD with and without the competitive cut; MLB's within-hitter figure labelled an upper bound (tracking noise). A "narrower" conclusion is named only if it holds for the **between-hitter** spread.
- (R1-8, R1-10) **The fork, terminal (the owner's last measuring step):** report the smallest T3 share at which a point reaches (with T1 at its best).
  - **(i) T1 alone reaches:** c2b builds T1's mechanism (strike 1).
  - **(ii) Reaching needs T3, and part 1 puts ≥ 50 % of the narrower C in the between-hitter spread:** goal A's 95–105 moves to **R2.4c (generation: the talent's tails)**; c2b ships T1's bug fix now, gated on the pitch-type order, MLB's +0.21 slope, 110+ and `maxev_mean`.
  - **(iii) Anything else, including no reach:** the owner gets two choices: ship the bug fix alone (as in ii) or close goal A. No further measuring packet.
  - Every "reaches" is a read on the search seeds (73–75), labelled so; the test is c2b's on 97–99.

### 2.5 Goal A closed (the owner's choice, Dec 20; `state.md` 407)
Named limits: `ev_95_105` 24.0 (MLB 30.5), the pitch-type order (FF − CH −2.3 against +5.3), the 75–95 pile-up (69 % of R_A). Carried: the fast-swing contact slope (the engine's contact falls with swing speed, MLB's rises: c2m, 405) to R2.4c and R2.5's review; the 75–95 pile-up to c3.

### 2.6 c3: the grounders' spray (goal B, strike 1; Opus medium, a Duet thread (owner's rule); a reach check on transforms first, then ship; report `state.md` **409**)

**Why** (*measured*, c1, c1b `state.md` 394, 398; the owner's gate, Dec 19: grounder direction, hardness and infield hits, visible as the game screen's spray dots, M4b): the head's fair grounders are pull / center / opposite **16.3 / 16.8 / 12.4 %** of fair balls against MLB's **25.2–25.5 / 11.1–11.3 / 7.0–7.4**; **a third of grounder contacts go foul past the line** (33.7 %); infield hits run 4.3 % with a Speed slope of 0.64–0.67 (MLB 2.5–3.0 % and 0.30–0.34). c1b's pull map moved `gb_pull` only 26 % of the way and sent half the grounders foul (K % +2.6, BB % +0.9, GIDP −0.12): **the spray is too wide, not only centered wrong**. c1b named the mechanism (*hypothesis*): a narrower grounder spray, the depth curve's spread on low balls.

**The engine today** (`pitch.js` 453–470): `pull = pullAt0 − pathPull·path + byTime − insidePull·inside + sprayLA·lift⁺ + sprayTop·lift⁻ + sprayAng·(la − sprayMid) + N(0, noise)`; `byTime` is the depth curve `SWING.depthPull` (+75.7° at the deepest knot to −87.0° at the most out front, `tune.js` 922), so the contact depth's spread (from the timing error) is a spray spread; the noise is `sprayNoise` 23° × (`sprayBase` 0.78 → 1 at the glancing edge). A ground ball with |sp| > `foulLine` is a foul.

**Step 0:** `tools/lib/audit/r24c3/fork.md` before any number: the decomposition's measures, the transforms and grids, the reach rule, the mechanism candidates with their parameters and bounds, one lever per moved target, the fork, the seed plan and the predictions. Reuse c1b's runner, reader and bands, and c2's patched-runner way of logging (`proto.js`), extended to log each grounder's spray terms (no new draw).

**Step 1 (sandbox, seeds 73–75, the head re-run with the runner check):**
1. **MLB's side (cache v2):** grounders (LA < 10) on competitive swings: the fair share of grounder contacts (fouls with LA < 10 against fair ones; Statcast has EV and LA on fouls, not their direction); fair grounders' spray angle (from `hc_x`, `hc_y`, c1's definition) by EV bin (5 mph) and by LA band (< −10, −10–0, 0–10): its mean and SD by bin.
2. **The engine's side:** the same tables, fouls with their spray, and each grounder's spray terms (the depth term, the noise, inside, the LA terms, the path term). **The decomposition:** the variance of grounder spray by term, and which term carries the excess over MLB's SD (fair grounders, by EV bin; MLB's SD of fair grounders is a lower bound on the whole spread, since foul grounders lose their direction; compare like with like: the engine's fair grounders against MLB's).
3. **The reach check (transforms on the logged grounders):** **N**, each grounder's spray pulled toward its bin's center by a share ν (0 → 0.6), by term (the depth term alone, the noise alone, both), and **S**, c1b's pull map (λ 0 → 1); the grid N × S. A grounder that ends inside the lines turns fair; one pushed past `foulLine` turns foul. Read: `gb_pull`, `gb_ctr`, `gb_opp`, the fair share of grounder contacts, MLB's SD by bin. *Hypothesis* (not replayed): what a foul turned fair does to the PA (K %, BB %, pitches per PA), estimated from the head's own count-to-outcome rates.
4. **The reach stop (pre-set):** the best point must put all three grounder shares inside their bands and the fair share of grounder contacts within 2 SE of MLB's. **If no point reaches, c3 stops as a measuring packet (no strike)** and names what would reach; then, as with goal A, the owner gets two choices (build what step 1 names, or close goal B). No further measuring packet.

**Step 2 (only if the stop doesn't fire): the mechanism in `js/core/pitch.js` and `tune.js`.** The narrowing is built on the term step 1 names (for the depth term: the depth curve's knots flattened toward the center by a share, or the depth's spread on low balls narrowed; for the noise: a grounder-specific `sprayNoise` share), its form chosen in `fork.md` before the data, one parameter. **One lever per moved target (5.7), named now:** `gb_pull` (the center) → `SWING.pullAt0`'s grounder part or the map's level (one parameter); the spread → the mechanism's share; **infield hits and their Speed slope** → *hypothesis*: they fall as grounders leave the opposite side and center; if the band isn't reached, `BALL.ifhit`-side keys are named in `fork.md` from c1's sweep (`infXfer`, c1's infield-hit lever); **runs → `SWING.collision`** (c2's level key; tie-breaker 3 holds: it hides no one type's error). K %, BB %, pitches per PA and GIDP are **held**, not fitted (a foul turned fair moves them: the report shows by how much).

**Step 3 (ship):** `calibrate.js --part=fit` then `calibrate.js`; `test.js`; `gametest.js 1000 7` (the new checksum recorded); `seasontest.js`; `boot-check.js`; the batting ladders (Swing Path and the spray rows); the drift kit (`base-r24.json` rows that move re-pinned with the reason, R2.4t's rules).

**The pass rule (pre-set; the noise check first on 79–84 with the unchanged engine, 5.6; judged on the six-seed mean of 85–90, R5):**
1. `gb_pull`, `gb_ctr`, `gb_opp` each inside its band (or ≥ 75 % of the way with the other two inside);
2. the fair share of grounder contacts within 2 SE of MLB's;
3. infield hits and their Speed slope moved toward their bands by at least half the miss;
4. **held** (c1b's 2-pooled-SE rule): runs 4.3–4.6, HR, K %, BB %, doubles, triples, GIDP, pitches per PA, the earned share; the ledger's grounder groups not moved away by more than 2 SE.
**The fork:** all four → ship (goal B done); 1, 2 and 4 but not 3 → ship, and infield hits logged as a named limit for R2.5; 1, 2 or 4 fails → **strike 1**, the engine left at the head, the report names what strike 2 would change. A third build needs the owner's OK (R2).

**Seeds:** step 1 and the fit on 73–75; a second read on **97–99** (fresh); noise 79–84; judge 85–90 read once. Coupling rows for every arm. **Read and report (not gated):** grounders' EV (the 75–95 pile-up, carried from goal A), the ledger's GB 1B class (+0.27), DP by route, errors and ROE, opposite-field FB HR %, the liners' BABIP (c4's start). Report `state.md` **409**; the completion message "report pushed".

### 2.7 c4 (written after c3's report)
C, the liners' catch with the doubles moved elsewhere (c1b's named mechanism), or folded into R2.5 if c3 leaves it small; with the full routine and its own two strikes.

## 3. R2.4: spin and seams, the sweeper, generation and the Overall (the outline; each packet written in full, with the routine, before its dispatch)

The roadmap's row R (`docs/plan.md`): "R2.4a–c spin and seams, the sweeper, generation and the Overall", then R2.5 (layered calibration, the independent review, the merge into `main`). R2.4 starts after the contact pass ships or closes.

### 3.1 Plan check against the code (docs version 331; light, the architect, Dec 19)
1. **`GEN.hitLinks`** still holds Session 31's sizes (`players.js` 55: `contact,rawPower` −0.5, `contact,vision` −0.4, `contact,discipline` −0.35). **Owner's choice** (`spec.md` 82): cut to MLB's size, fitted to zone contact × bat speed −0.43 to −0.59 (the physics alone gives −0.53, E2). Not built: R2.4c.
2. **No sweeper:** the engine has seven types (FF SI FC SL CU CH FS); MLB's sweepers sit inside SL in every fitted table (`tune.js` 635, 1291). R2.4b splits ST out: its movement, usage, whiff and run value from cache v2, a pitch card entry, generation of who throws one. **The type's name on screen** ("Sweeper", ST) is the standard one; no other shown change.
3. **Movement is a fitted blend** (speed, arm angle, extension, a Spin nudge, Mastery, a small efficiency link, a hidden per-pitcher draw: `pitch.js` 119–177). The ⚠️ proposal (backlog item 19, the owner's "emphasize it", Dec 13) builds it as spin (Magnus, from active spin) + a measured seam part. **It changes an owner's choice** ("Movement = Spin + Mastery", Dec 11): Mastery would keep the pitch's consistency (scatter, hung pitches) and leave the movement's size to Spin, efficiency and the seams. **Answered (`state.md` 388, measured on cache v2):** consistency carries almost no value once shape, velocity and slot are held (r −0.17 to +0.12), while shape relative to the slot does (rise with slot held +0.26, VAA +0.45). So **Mastery stays the movement's quality** (the owner's choice unchanged), and in R2.4a it becomes the skill of turning spin into useful shape (efficiency and the seam part); scatter and hung pitches stay small (Claude's default, S; the owner can overrule).
4. **The Overall** (`overall.js`): Barrel's table split by MLB's parts as R2.2's stopgap; Lift's edge not priced (and Lift's run value is about nil on the head, 381 finding 7); Speed and Baserunning at no floor; relievers on their own scale. R2.4d re-prices it on the shipped engine's paired worths.
5. **Carried here by the final review (381):** the league too even (team wins SD 7–9 against MLB's about 12; few .600 SLG and .300 hitters): R2.4c, with the stars (HR leaders about 41 against 45–60, R2.2's note). `PIT.soft` 0.89 (d3's rule never re-run on the shipped point): **R2.5** (Claude's default: a level constant belongs with the layered calibration, after generation moves the talent). Lift's worth (a shown tendency with no run value): R2.4d prices what it has; the contact pass (c1's arms read Lift's slope) says whether a lever brings it back.
6. **The routine's T1** (one rule format and one judge; adopted, "after the current queue", 333) is still unbuilt. **Claude's default (S):** build it before R2.4's first shipping packet (it can run beside c1: tools only, its own folder); option not taken: keep hand-written judges.

### 3.2 The packets, in order (each a goal of its own for R2's count)
- **R2.4m, the seam gap measured** (measure, Sonnet): Savant's spin-direction leaderboard (spin-based against observed axis, per pitcher and type; `baseballsavant.mlb.com` is allowed), its definition checked against the cache's `spin_axis`; the seam deviation by type, its spread across pitchers, and whether it repeats for the same pitcher year to year (split halves, seasons). **The fork (pre-set):** repeats (r ≥ 0.5 year to year) → a shown per-pitch seam part is possible; doesn't → hidden noise only. Also: the fastball's value against rise-for-slot and VAA (388), engine and MLB.
- **R2.4a, movement as spin + seams** (ship, Opus): active spin to inches by one flattening curve, the seam part from R2.4m, efficiency made real; held: each type's movement spread, the hung-pitch gaps, the pitch ladder (no pass lost). Mastery as the spin-to-shape skill (388).
- **R2.4b, the sweeper** (ship, Opus medium): ST split from SL in the fitted tables (movement, whiff, chase, usage by arm angle), generation of arsenals with it, the pitch card. Held: SL's own numbers on MLB's SL-without-ST.
- **R2.4e, the adjustable inputs** (ship, Opus medium; added Dec 22 on the owner's direction that adjusting is a key part of the game, `state.md` 419; runs after b, before c): a saved adjustment on top of a player's natural draws (a pitch's efficiency, axis and grip; a hitter's stance and path), each with its cost; no adjustment = the same game exactly; no screen. **Also here (423): own draws that differ from league to league** (a saved salt for new leagues; old saves keep theirs).
- **R2.4c, generation** (ship, Opus medium): `GEN.hitLinks` cut to MLB's size (the owner's choice), then the talent's tails (stars: HR leaders, .600 SLG, .300 hitters) and the teams' spread (wins SD about 12), each against MLB's 2024–26 seasons; the gates re-read on six fresh seeds.
- **R2.4d, the Overall re-priced: moved to R2.5c** (owner's choice, Dec 22; `phase2-r25.md`), so R2.4 ends with c (ship, Sonnet or Opus medium by size): every rating's paired worth on the shipped engine (`tools/lib/value.js`), Contact and Barrel apart, Lift's edge, Speed and Baserunning, relievers.
- **Then** the R2.4 final review (one independent Opus session) and R2.5.

**Order (Claude's default, S):** m (if yes) → a → b → f (added Dec 23, 3.8) → e (added Dec 22) → c → d: movement first because the sweeper is defined by its movement, generation before the Overall because the Overall prices the generated players. Option not taken: generation first (it waits on nothing, but the Overall would be priced twice).

### 3.3 R2.4m: the seam gap measured (measure, ships nothing; Sonnet, a cloud session; branch `claude/r24m-seam`; report `state.md` **412**; read with 3.3a)

**Why.** R2.4a needs numbers for "movement = spin + seams": how much of a pitch's movement spin explains, how much is left, whether the rest belongs to the pitcher, and whether hitters miss it more. The architect's premise check (`state.md` 410, *measured* on 2024–26) already answers the outline's first fork (the gap repeats, r ≥ 0.5 for every type), so this packet reproduces that and answers the harder questions. **What was seen before this plan is named in 410; the tests that decide are on data not yet looked at (2021–23 whiffs).**

**Definitions (fixed):**
- **Board:** Savant's `leaderboard/spin-direction-pitches?year=Y&min=50&pitch_type=ALL&pov=Pit&csv=true`, 2021–2026. `pitch_type=ALL` is needed: without it the board returns four-seamers only. Types FF SI FC SL ST CU CH FS (KC is inside CU on the board; the cache keeps KC apart, so join CU to CU + KC pooled).
- **Measured axis** = `hawkeye_measured`; it equals 360° − the cache's `spin_axis` (the board is the pitcher's view, the cache the catcher's; median difference 1.8°). **Movement axis** = `movement_inferred`. Seam angle = movement − measured, wrapped to ±180°, sign flipped for left-handers.
- **Seam inches (across)** = hypot(ivb, hb) × sin(seam angle): the part of the movement at right angles to the spin's push. It needs no lift curve. **Along** = hypot(ivb, hb) × cos(seam angle).
- **The cache's `hb` is already arm side + for both hands** (`zones.breaks`): never flip it again.
- Unit: a pitcher-season-type with ≥ 50 pitches on the board and in the cache; whiffs need ≥ 80 swings. Every interval is a 95 % bootstrap over pitchers (1,000 draws).

**Part 1, the gap by type** (v2 + v3): mean, SD across pitchers and p10 / p90 of the seam angle and the seam inches; then the seam inches' residual after active spin, arm angle (and its square) and velocity, within type; year-to-year r of both (adjacent seasons, pooled), and three seasons apart.

**Part 2, the spin curve:** along inches = K × S / (S + s0), S = active spin (rad/s) × ball radius / release speed (ft/s), K and s0 shared by all types, fitted on 2024–25 and read on 2026. Report each type's mean residual, its SD, and R² in all. Then the same with one factor a type.

**Part 3, does the gap fool hitters?** Within type, the partial r of whiff % with the seam inches, holding velocity, ivb, hb, arm angle (and its square) and active spin; on v2 (seen) and on **v3, 2021–23 (not yet looked at: the deciding read)**. One table, both, with intervals.

**Part 4, the four-seamer's value, engine against MLB** (state 388's two numbers): partial r of whiff % with ivb (velocity and arm angle held; MLB +0.26) and with VAA (velocity held; MLB +0.45). Engine: seeds **101, 102, 103**, one season each. **The engine export leaves ivb, hb, arm angle, VAA and spin blank** and the game log doesn't keep them: fill them through `exportSeasons`' `hook` → `ctx.extra`, as `tools/batladder.js` does (`breakOf` / the thrown pitch's `vz`, `hx`, `vaa`, `eff`, `rpm`; `pit.armAngle`). First check on one game that every row is filled and the signs match MLB's (four-seam ivb about +16, hb arm side +, VAA about −5). Same ≥ 250 pitches and ≥ 80 swings as 388, and the engine's year-one spread of ivb, VAA and arm angle beside MLB's, because a narrower spread alone lowers r.

**The fork (pre-set; each line read on its own):**
1. **Per type:** the residual seam inches repeat at r ≥ 0.5 (interval's low end ≥ 0.4) → R2.4a may give that type a pitcher-owned seam part; otherwise it is hidden noise for that type.
2. **One curve is enough** if every type's mean residual is within 1.0 in on 2026; otherwise R2.4a uses the per-type factor.
3. **The gap has its own whiff value** for a type only if v3's interval excludes 0 **and** its sign matches v2's; otherwise the seam part only moves inches in R2.4a and gets no whiff term. Eight types are read, so one lone pass near the edge is reported as such.
4. **The engine under-values fastball shape** if its interval lies wholly below MLB's for ivb or VAA → a target for R2.4a; otherwise R2.4a leaves it alone.

**Limits to state:** the seam angle's inferred axis rests on the same movement as the inches, so low-spin sliders' angles are noisy (read inches, not degrees); mislabelled pitch types; correlation isn't cause: a whiff link is a *hypothesis* about deception, never "measured" as one.

**Gates:** `js/` unchanged; `node tools/test.js` prints `all tests passed`; `node tools/gametest.js 1000 7` prints `all checks passed`, checksum 709832db; the fork copied to `tools/lib/audit/r24m/fork.md` and committed before any `out/` file; scripts re-runnable from the committed code (raw board files stay out of git). No strike is at stake.

**Plan review (5.10), in short:** gates can all pass (nothing ships); no target to reach; no gated number moves; no lever; definitions checked against the data (410); fit 2024–25, read 2026 and v3; no known limit repeated. **Prediction (the architect):** 1 passes for every type, the sweeper weakest; 2 fails (sliders and sweepers off by more than 1 in); 3 holds for the sinker and slider at most; 4 VAA is under-valued. **Main risk:** part 3's holds don't remove a pitch-type label effect.

### 3.3a R2.4m's fixes from the second reader (`docs/overhaul/reviews/r24m-reader.md`, answered in `state.md` 411; these override 3.3 where they differ)
1. **Part 4's engine side** doesn't go through the export's rows: `vaa` is derived there from columns the engine leaves blank, so a filled value is dropped. Aggregate per pitcher-season-type inside a wrapper in `exportSeasons`' `hook` (each pitch's `vaa`, `vz`, `hx`, speed, `pit.armAngle`, swing and whiff from the result), and write one small table a season. One call: `seasons: 3, seed: 101` (three calls into one folder would overwrite each other). `engine.js` stays unchanged.
2. **Active spin is the board's `active_spin`** (0–1), never `alan_active_spin_pct` (worked out from movement: circular). S = active_spin × spin_rate × 2π/60 × (1.45/12) / (release_speed × 5280/3600), spin rate and speed from the board.
3. **Part 3 has two hold sets:** A, 3.3's; B, A plus ivb², hb², ivb × hb, ivb × arm angle, hb × arm angle. Fork line 3 fires only if a type passes on **both**. Print the R² of the seam inches on each set.
4. **Season terms:** remove each type × season's mean from every variable in parts 1, 3 and 4 (both sides) before any r. Print v3 also by season (2021 holds the sticky-substance crackdown).
5. **Too few pitchers is its own answer:** print n and the interval's half-width; over .15, a type that doesn't pass reads "not decidable", not "no whiff value".
6. **Part 4 also reads slopes:** whiff points per inch of ivb and per degree of VAA, same holds, MLB recomputed here with its interval. Fork line 4 fires only if **both** the r and the slope lie wholly below MLB's interval (no overlap).
7. **Three more reads for R2.4a:** the correlation of the same pitcher's seam part (residual inches) between types; the along-inches residual's year-to-year r; each type's correlation of the seam inches with active spin and velocity.
8. Fork line 1 reproduces seen data (410); the report says so.

### 3.4 (closed, 439) R2.4a: movement with a seam part, and Mastery's unseen quality (ship; goal "movement", **try 1 of 2**; Opus, a cloud session; branch `claude/r24a-spin`; report `state.md` **418**; read with 3.4a)

**The owner's choice (Dec 22, `state.md` 416):** Mastery carries the pitch quality that doesn't show as movement. It still adds some inches; two pitches that move alike can play differently, and the better-mastered one gets more whiffs. No new rating. This amends "Movement = Spin + Mastery" (Dec 11).

**Why** (*measured*, 412, 414 to 416): four-seam ride moves the engine's whiffs 2.45 points an inch against MLB's 0.91 (2024-26) and 1.16 (2021-23); almost all of it is `TYPE.FF.moveSd`, fitted in Session 19 so whiffs spread like MLB's. In MLB, speed and shape explain only 10 to 36 % of the whiff spread between pitchers of a type, in both three-season sets, and most of the rest repeats. The seam part is the pitcher's own for all eight types and has its own whiff link for FF and SL only.

**The build (`js/core/tune.js`, `pitch.js`, `ratings.js`; constants in `B3.tune`, each with its source):**
1. **The seam part.** One draw a pitcher and type from the player's id (`B3.ratings.residOf`, never saved): inches across the type's usual movement direction (norm [ivb, hb] turned 90 degrees, R2.4m's sign), mean 0 (the type's model already holds the mean seam part), SD = R2.4m's residual SD by type (FF 0.96, SI 1.59, FC 1.32, SL 2.45, CU 2.28, CH 2.28, FS 1.88; the engine's SL still holds sweepers, so SL's is re-read on SL + ST pooled). Draws are independent between types (412: near zero but SI-CH +.27, a named limit).
2. **Where its room comes from.** Each type's total spread (`MOVE.model.sd`) is held: the seam part comes first out of the own draws (`ev`, `eh`), then out of Mastery's inches. Mastery's inches are what is left. **`unit` must stay at today's values** (it is worked out from Mastery's step today, so a smaller step would silently make every other inch count more).
3. **Mastery's unseen quality,** `MOVE.play[type]`: the *where* spread x exp(play x Mastery's z), z in the league's SDs of its steps, mean-centred so the league's whiffs don't move. No inches, no draw.
4. **Movement's own whiff effect** cut to MLB's: `TYPE.moveSd` for FF (then SI if its slope is off by the same test).
5. **The seam whiff term,** FF and SL only: a small factor on the same spread, + for FF and - for SL in R2.4m's sign, fitted to MLB's slope with ivb and hb held.
6. **`B3.tune.moveParts(type, ...)`** returns a pitch's spin inches and seam inches from R2.4m's per-type law, for later screens and the Player Development lab. **No screen or game text changes in this packet:** showing the split is an undecided product choice.
7. The current `effLink` stays (measured directly on pitcher-seasons); swapping it for the spin law isn't needed. Default.

**Step 0, before any `js/` change (the reach check, 5.9):**
- MLB's targets on 2021-26 pooled (season means removed, intervals over pitchers), by type: whiff SD between pitchers less sampling noise; whiff points an inch of ivb and of hb (velocity, arm angle and the other axis held); the seam slopes for FF and SL (+ST pooled for SL). SL pooled with ST everywhere, as the engine's SL.
- The same reads on the head, seeds 104-106, all seven types.
- In a sandbox (the hook of `r24arch/ride/ride.js`), items 1 to 5 at their first fitted values on seed 104. **Reach stop:** if no setting puts gates 1, 2 and 3 inside together, stop as a measuring packet (no strike) and name what would reach.

**Gates (all on judged seeds; level parts on the six-seed mean, R5):**
1. **Ride:** FF whiff points an inch of ivb inside MLB's pooled interval.
2. **Spread:** each type's whiff SD between pitchers (less noise) within 15 % of MLB's; for a type outside at the head, no farther from MLB than the head.
3. **Movement held:** each type's SD of ivb and of hb between pitchers within 5 % of the head's; the means within 0.2 in.
4. **Seams:** the seam part's SD by type within 10 % of its target; the FF and SL seam slopes inside MLB's intervals; no other type gets a term.
5. **Mastery's worth:** a Mastery z's runs effect, paired, within 20 % of the head's, and two equal-moving pitches with Mastery 40 and 70 differ in whiffs in the right direction for all seven types.
6. **The league:** runs, HR, K %, BB %, whiff %, BABIP by the bands and the noise check of charter 5.6; the ladders and the hung-pitch gaps lose no pass they have at the head.
7. **Tests and cost:** `test.js` (new tests for items 1 to 3 and 6, tests changed only where the design changed, each named), `gametest.js 1000 7`, `seasontest.js`, `e2e/boot-check.js`; a season's time at most 5 % over the head's.

**Expected to move, named (R6):** Spin's and efficiency's worth on four-seamers falls with gate 1 (R2.4d re-prices it; report both, paired); the VAA slope (1.6x MLB's) should fall too, read only; K % spread between pitchers is read. If the league's level moves, the only lever is `play`'s and `moveSd`'s centring, never another key.

**The fork:** all seven pass -> ship on the branch for the architect's merge. Gate 1, 3, 4, 5, 6 and 7 pass but 2 misses for one or two types -> not shipped, reported to the architect as try 1 used, with the named part. Anything else -> try 1 used, `js/` left at the head, and the report says what try 2 would change.

**Seeds:** fit 104-106; noise check 107-112; judge 113-118, read once. 101-103 were diagnostics.

**Outliers (backlog item 22), read only:** MLB's and the build's share of pitchers beyond 2.5 SD by type and axis. No gate and no lever.

**Prediction (the architect):** gates 1 and 3 to 5 pass; gate 2 is the risk (CH and CU, whose hidden draws are smallest); K % drifts about 0.3 points before centring. **Main risk:** `play` and `moveSd` both act on one spread, so Mastery's worth (5) and the spread (2) pull against each other.

### 3.4a R2.4a's fixes from the second reader (`docs/overhaul/reviews/r24a-reader.md`, answered in `state.md` 417; these override 3.4 where they differ)
**The spread budget (blockers 2 and 3; replaces 3.4 item 2).** By type and axis, in this order: Spin and efficiency as today; the seam part at its SD; **Mastery's inches at a chosen SD `MOVE.mIn[type]`**, on the quality line, never above "the most that fits" in the reader's table (FF 1.57, SI 1.71, FC 1.58, SL 2.63, CU 2.57, CH 1.28, FS 1.44); then **each axis's own draw is refilled** so that the axis's total is today's `sd`. Every variance must be at least 0 (a test). Start at the most that fits, FF at 0.8 (range 0.4 to 1.57): on the four-seamer Mastery holds 80 % of the ride's variance today, so its unseen quality would read as ride.

**The seam part.**
- SL uses the slider-only 2.45. The sweeper is R2.4b's; no SL + ST pooling anywhere in this packet.
- The vector for +1 in, in [ivb, arm-side hb]: [hb_n, -ivb_n] / |n|, n the type's norm. A test pins its sign against R2.4m's formula.
- **A seam inch is an inch:** it is thrown, so it counts in `moveHook` and in the approach angle like any other inch (R2.1d's rule: the hooks read the break as thrown). The FF and SL seam term is what is left **with ivb and hb held**, on both sides, so it isn't a second count. "No other type gets a term" (gate 4) means no separate seam term.

**Movement's whiff effect on the four-seamer (blocker 1; replaces 3.4 item 4).** `moveSd` is split in two: the pitcher's **usual** move (this throw's break less its scatter) gets its own, lower exponents, fitted to gate 1; **this throw's scatter** against the usual keeps today's [0.3, 0.8], so a hung fastball costs what it costs now. FF only; SI's slope is read.

**`step`, `unit` and what reads them (fix 6).** `step` and `unit` keep today's values and today's readers (fatigue's loss, `usePull`, the CPU's mix, the card's mix). Mastery's thrown inches come from the new `mIn`; `q`'s rating part is scaled to them only where the ball's break and its hook are worked out.

**`play` (fix 10).** `pit.mz[type]` = the Mastery steps over `stepsSd`, as `scatterOf` reads them, set beside `pit.scat`; fatigue doesn't touch it. The factor is exp(play x mz - c), c one constant a type so that the league's mean factor is 1 on generated leagues (seeds 104-106). **`c` is the only level key.**

**Step 0 (fix 7):** run on an edited copy of `js/core/` outside git, not through a hook. Grid on seed 104: `mIn.FF` 0.4 / 0.8 / 1.2; the usual exponents at 0 / 0.25 / 0.5 of today's; `play` solved for gate 2 at each. The best two points are read on 105 and 106. **The reach stop covers gates 1, 2, 3, 5 and the hanger rows of 6.** If they can't all pass, stop with no strike.

**Gates, changed:**
- **1:** MLB recomputed on 2021-26 with velocity, arm angle and hb held; print it before any engine number.
- **2:** foul tips dropped from MLB's whiffs (the engine has none); 80 swings and 250 pitches on both sides; the band is 15 % or 2 standard errors of the difference (bootstrap over pitchers), whichever is wider.
- **4:** the engine's seam inches are the draw itself; the SD line is a build test, the slopes are the gate.
- **5:** a Mastery z on **every** pitch of the arsenal at once, paired, within 20 % of the head's runs; by type only the direction is gated, the sizes reported.
- **6:** the ladders judged with `tools/driftcheck.js` against the pinned base and its own rule, on the base's seeds; exempt and reported: the Spin and movement rows gate 1 moves. **The hanger rows are not exempt.**
- **3:** a "within 5 %" miss inside 2 standard errors is a pass, and is said.

**Named movers (R6), read and reported, not gated:** Spin's and efficiency's worth; starters' innings and Stamina; the pitch mix; SI's and FC's launch angle; the VAA slope; K % spread; the ledger. **Existing saves:** pitchers' shown ride and break shift a little, because the draws come from the id. Flagged to the owner; no text changes.

**The fork, simpler:** all seven gates pass -> ship on the branch for the architect's merge. Any miss on the judged seeds -> try 1 used, `js/` left at the head, and the report gives what missed, by how much and why (R2's rule needs all three). The reach stop -> no strike.

### 3.4b R2.4a, the re-run (after the reach stop, `state.md` 418 and 420; overrides 3.4 and 3.4a where they differ)
Still **movement, try 1 of 2**: the first run never read a judge seed. Opus, medium, cloud, branch `claude/r24a-spin2`, report `state.md` **422** (421 answers the reader). **These gates were changed after the first run's results were seen**, so the second reader checks each one for loosening.

**Start** from `tools/lib/audit/r24a/candidate.patch` (point E). Two changes, four-seamer only:
1. **`mIn.FF` = 0:** Mastery adds no inches to the four-seamer; the own draws take the room. Its quality there is all `play`. (With Mastery on the ride, its unseen quality reads as ride, and Spin has to be cut to fit.)
2. **`MOVE.spinPlay.FF`:** Spin's own small link, the *where* spread x exp(spinPlay x Spin's z), beside `playOf`. No other type.

**Levers, fitted on 104-106:** f 0 to 0.4; `play.FF` 0.05 to 0.10; `spinPlay.FF` 0 to 0.03; k as before; `playC` for level. Every other type stays at E's values, except the changeup: its own `usualSd` split may be used if its hanger row needs it. Start: f 0.1, play .07, spinPlay .015.

**Gates that change:**
- **3, the means:** on the **same pitchers** on both sides (units in both leagues on a seed), 0.2 in as before. The SDs stay on all units.
- **6, the hanger rows:** inside MLB's interval, as before; **or**, only for a row where the head's own six-seed mean is within one seed-SD-of-the-mean of the limit, the build's paired difference from the head on the same six seeds is no worse than 2 of its standard errors and the row is no more than 0.15 past the limit. Seeds 113-118, build and head.
- **New 8, Spin:** four-seam whiff points per SD of spin (velocity and arm angle held) inside MLB's 0.72 to 1.23.
- **New 9, efficiency:** the same per SD of spin efficiency (spin held too): no farther from MLB's 0.21 than 1.0 (the head is 2.4 away).
- **Noise check:** gate 3's means are left out of the common widening factor (the same-pitcher read replaces it); the noise of 8 and 9 is included. If the factor still passes 1.5, stop and report before the judge.
- Gates 1, 2, 4, 5 and 7 are unchanged; gate 5's direction by type must be run.

**The reach check** is one point: if the start, after at most four fitting rounds, passes 1 to 6, 8 and 9 on 104-106, build and judge on 113-118. Otherwise the reach stop.

**Tests:** the 9 that fail with the candidate are worked through one by one; a test may be changed only where it pins a number this packet moves on purpose, each listed with why. **The manager's rule** (a better slider is thrown at least as often as usual, Session 34) must hold in the code, not by changing its test.

**Prediction (the architect):** 1, 3, 4, 5, 8 and 9 pass; gate 2 on the four-seamer is the risk (it reads high when f rises), then the changeup's hanger row.

### 3.4c The re-run's fixes from its second reader (`docs/overhaul/reviews/r24a2-reader.md`, answered in `state.md` 421; overrides 3.4b)
**Levers, all defined, fitted on 104-106:**
- `TYPE.FF.usualSd` = f x [0.3, 0.8], f 0 to 0.4 (start 0.1). `TYPE.CH.usualSd` = g x [0.5, 0], g 0 to 1 (start 1, today's).
- `mIn.FF` = 0. `play.FF` 0.05 to 0.08 (start .07). `seamPlay` FF 0 to 0.15, SL -0.15 to 0 (start at E's). `playC` by type for the level, as in `fork.md`.
- **`MOVE.spinPlay.FF`, 0 to 0.05 (start .03), works on the pitch's own spin rate, not the rating:** z = (Spin's part + the own spin draw, in rpm) / the type's rpm SD in `MOVE.model`, without the fade. MLB's number is about spin rate, and an adjusted spin rate (R2.4e) will then count by itself. The *where* spread x exp(spinPlay x z).

**Gates (the rest as `fork.md` and 3.4b):**
- **1:** MLB's interval is `out/mlb.txt`'s, 0.75 to 1.12.
- **3, means:** the same pitchers, within **0.10 in**. And each type's share of pitches within 0.5 points of the head's.
- **5:** worth within 20 %, and all seven directions run.
- **6, hanger rows, fixed now; no row's status depends on a judge seed's head value:** all, FF, SI, SL, CU and FS inside MLB's interval on 113-118. FC isn't judged (printed). **CH: the build at most 2.51 on twelve seeds, 113-124** (the head's nine-seed 2.31 + 0.20). The build less the head is printed, not gated: its noise is about 0.29 on twelve seeds, so a line at +0.20 would fail an unchanged engine one time in four.
- **8, spin rate:** four-seam whiff points per SD of the unit's **mean rpm** (velocity, arm angle held) inside 0.72 to 1.23. `season.js` writes `rpm`.
- **8b:** the same with ivb and hb held too, inside 0.04 to 0.52.
- **9, efficiency:** per SD, spin rate held, inside **-0.10 to 1.21** (MLB's low end; its value + 1.0: Claude's default).
- **Noise check** on 107-112 without gate 3's means, with 8, 8b and 9. MLB's intervals (1, 4, 8, 8b, 9) are never widened. Factor over 1.5: stop and report.

**The reach check on 104-106:** gates 1, 2, 3, 4, 5 (worth and directions), 8, 8b, 9, the league line and the hanger rows but CH and FC. Not the ladders. CH is printed; above 2.7 there, use g. At most four fitting rounds.

**The manager's test** (a Mastery-75 slider thrown "about as often": within 0.03; the candidate reads 0.032): first read it over 12 fixture ids on the head and on the build. Mean difference inside 0.03 on the build: the test is changed to that mean with the same 0.03, listed as a test change. Outside: the CPU mix's `moveExpect` leaves the seam part out, and the mix is read again.

**Seeds:** fit 104-106, noise 107-112, judge 113-118, CH's hanger also 119-124.

### 3.4d R2.4a, on to the judge (after the second reach stop, `state.md` 422 and 423; overrides 3.4c where they differ)
Same session and branch as 3.4c's run (`claude/r24a-spin2`), report `state.md` **424**. Still try 1 of 2. Start from `tools/lib/audit/r24a2/candidate.patch` (point P2). Everything in `r24a2/fork.md` stands but this:

1. **`MOVE.mMid` is centred on the pitches thrown,** not on every generated pitcher: each type's mean Mastery z weighted by pitches thrown at the head on 104-106 (`r24arch/spinworth/sys.js`: FF -0.097, SI -0.012, FC -0.203, SL -0.037, CU -0.245, CH -0.059, FS -0.142). Then the build moves the average pitch the league throws by nothing, by construction.
2. **Gate 3's mean line, replaced:** the build's **own** part of each type's shift, worked out from the formulas and weighted by the pitches the head throws (`sys.js`), at most **0.05 in** on each axis, on the judge's leagues (113-118). It has no luck in it. As a check on bugs, the played mean over all pitches thrown is within **0.30 in, or 2 standard errors** (bootstrap over ids, both sides) if that is wider; both are printed for every line. The SD and pitch-share lines stand.
3. **Fresh own draws for the judge.** Own draws come from ids that repeat in every league (422). Every season read of the noise check and the judge runs on a copy that salts the ids' draws with the seed (as `r24a2`'s SALT copies), the same salt on the head and the build. Tests, ladders and the drift check stay unsalted.
4. **The reach check, once more, on 104-106 unsalted** with the new `mMid`: `playC` may be refitted once; no other lever moves. Pass on `fork.md`'s reach lines with the new mean line -> build. A miss -> the reach stop.
5. The new gate text goes into `tools/lib/audit/r24a2/fork2.md`, committed before any new number.

**3.4d's additions from the reader's second read** (verdict: go; all accepted, the last one is the architect's):
- **Gate 3, a third part:** head and build are also played with own draws zeroed (`residOf` all 0, efficiency at the median) on 113-118: the same pitcher and type, weighted by the head's pitches, each axis within 0.05 in. It sees a wrong sign, norm or constant, which the formula line can't. If scatter noise makes it read high, say so; don't widen it. (On 104-106 the formula line is zero by construction and proves nothing there; run the zeroed-draws line in the reach check too.)
- **The salt:** `residOf` only, prefix = the seed; `season.js` with `SALT` = that seed on both sides, or its seam read takes the wrong draws. Gate 5's replays aren't salted.
- `tune.js`'s comment on `mMid` is brought up to date.
- **One last fitting round before the reach check, on 104-106 over the three sets of draws of 422** (as they are, and the two salted ones), to bring thin lines toward the middle: `seamPlay.SL` (reads -1.06, -1.12, -1.12 against -1.13; MLB -0.86), `spinPlay.FF` (0.86, 0.76, 0.78 against 0.72; 8b's ceiling 0.52 limits it) and `playC`. Nothing else moves. The reach check then passes only if the point passes on **all three** sets, FC's and CH's hanger rows printed as before.

**The ruling on 3b (`state.md` 425):** "the head's pitches" = the normal head's, as `fork.md` defines head. At the judge 3b also needs the rest (`zero.js`: played less formula) within 0.05 in on every line. The build goes on from `r24a2/candidate2.patch`; report **426**.

### 3.4e R2.4a, try 2 of 2 (after the judged miss, `state.md` 428 and 429)
Same design, same session and branch as 3.4d (`claude/r24a-spin2`), report `state.md` **431** (430 answers the reader). Start: `tools/lib/audit/r24a2/build.patch`. `fork.md`, `fork2.md` and the rulings stand, but for what follows; it goes into `tools/lib/audit/r24a2/fork3.md` before any new number.

**The fitting seeds are now 104 to 124** (21 seasons, all spent; salted by seed). **The judge is new: 125-130, the changeup's hanger 125-136.** Never read before the judge.

**What moves:**
1. **The changeup's hang:** `TYPE.CH.moveSd` = h x [0.5, 0], h 0.5 to 1, with `usualSd` held at [0.5, 0], so only this throw's scatter changes. (The lever g in 3.4c can't touch a hang at all: it scales a pitcher's usual movement. The architect's error.)
2. **Spin through the ride, less through its own link:** f 0.15 to 0.30 and `spinPlay.FF` 0.006 to 0.0165, fitted together on gates 1, 2, 8, 8b and 9.
3. **`mMid` centred on the pitches thrown in all 21 seasons,** not three.
4. `playC` for level; `play.FF` 0.05 to 0.08 if gate 2 or 5 needs it. Nothing else.

**Gates that change (after a judged miss, so said plainly):** only **3a and 3b**. Band: 0.05 in, or 2 standard errors of a six-league mean of that line (from the 21 leagues' seed SD) where that is wider; 3b's rest line stays at 0.05 without exception. Reason: on the splitter a perfectly centred build misses the old line about four times in ten. **Unchanged: 8, 8b, CH's 2.51 and every other line,** though three of the four misses were on or next to them.

**New, before the judge: the chance to pass.** From the 21 fitting seasons, 10,000 sets of six (twelve for CH's hanger) drawn at random, build and head paired; the share of sets that passes **every** season-read gate at once. The judge is played only if that is **80 % or more**. Up to five fitting rounds. Below 80 % after them: stop, no strike, and report which lines hold it down. The share is optimistic (fitted on those seasons); print it by line as well, and with each season left out of the fit's own target where that is cheap.

**Then** the judge once, all gates, the fork as before. A miss is try 2 used; the third-try rule (charter 5.11 R2) then applies.

**Prediction (the architect):** 8b and CH's hanger can both be centred; the price is efficiency nearer its top (about 1.0 of 1.21) and the ride near 0.97. If a line keeps the chance under 80 %, it is CH's hanger.

### 3.4f Try 2's final form (after the third read and `state.md` 430; overrides 3.4e where they differ)
**Levers:**
1. **`h` is dropped,** and so is g: neither moves a hanging changeup by a measurable amount. CH stays as built.
2. **New, `MOVE.spinRide.FF`: the pitch's own spin draw moves the ball.** Inches of ride a z of the draw `s` (today that draw changes the shown spin rate and nothing else), taken out of the own vertical draw's room, counted in the break, the hooks (`moveOwn`) and the budget test. Start 0.25, range 0.15 to 0.35, fitted to **MLB's 0.59 in of ride per SD of spin rate** (velocity, arm angle held). `r24arch/spinworth/spinride.patch` has it.
3. `spinPlay.FF` 0.010 to 0.0165 (start .0145); f 0.10 to 0.30 (start as built); `play.FF` .05 to .08; `mMid` on the pitches thrown in the 21 seasons; `playC` for level.

**Gates:** as 3.4e, with
- **3a, 3b:** 2 standard errors where wider than 0.05, **never over 0.15 in**; 3b uses 3a's standard error; all 14 bands written in `fork3.md` before the judge; 3b's rest stays 0.05. (On the fitting leagues 3a is zero by construction: no evidence.)
- **New 10:** ride per SD of spin rate inside 0.59 +- 0.15 in.
- The noise factor stays 1.1 and isn't computed again.

**The chance to pass, defined:** each round's point is played on all 21 salted seasons, both sides, 3b's zeroed runs too. Each of 10,000 trials first resamples the 21 seasons (the fitted point's own error), then draws six (twelve for CH's hanger) from those **with replacement**, the same seeds for build and head; pooled statistics are worked out again on each set's units, not averaged over seasons. Bands are fixed first. **80 % or more, all season-read gates at once,** and the 80 % doesn't move. Printed: by line, and 8, 8b and 9 together. At most five fitting rounds; to save time a round may be read on 8 seasons first, but the decision is on all 21.

**Judge:** 125-130, the changeup's hanger 125-136, once.

### 3.4g Try 2's judge: 24 seasons (after `state.md` 431 and 432; for the second reader, then the judge)
- **The point is round 2's, `r24a2/build2.patch`,** with no further fitting.
- **The judge is 24 fresh seasons, 125-148,** head and build on the same seeds, salted by seed, each with its zeroed-draws season for 3b. CH's hanger reads the same 24. Never read before.
- **Every band is a number and stays as wide as in `fork3.md`,** also where it was worked out as 2 standard errors of six seasons. No band is worked out again from the 24. Where a rule says "or inside 2 standard errors" (gates 2, 3's SDs and 3c), the wider of the fixed width and **24-season** standard errors counts, so those lines get tighter, never looser.
- One pooled read of all 24, once. No look at part of them first, no more seasons after.
- Before it: the ladders, a season's time, `seasontest.js`, `boot-check.js` on the build. A miss there is a miss.
- The rest of the fork as before. A miss = try 2 used, and the third-try rule applies.

**3.4g's edits from the fourth read** (all accepted):
- **`r24a2/fork4.md` holds every line's band as a number,** taken from round 2's 104-124 run as `fork3.md` defines them for six seasons (gate 2 by type, 3's SDs in %, 3c in inches, 3a and 3b by line, BB %, whiff % and BABIP), and a judge script loads those numbers: it works out no band or standard error from the judged seasons, doesn't rescale by the number of seasons, reads CH's hanger on all 24, and has gate 10. Both are committed, and the script tried on 104-124, before seed 125 is played.
- The clause "the wider of the fixed width and 24-season standard errors" is dropped: the fixed width counts.
- Gate 5's replays stay on `r24a-125` to `-130`.
- The report names the weak lines: efficiency (its band lets five times MLB's worth pass), gate 2's "no farther than the head", and 3a on the splitter.

### 3.4h The measuring pass after two failed tries (charter 5.11 R2; `state.md` 435). Nothing ships and no try is at stake
**Question:** why does a hanging changeup cost more in the build than at the head (+0.146 +- 0.066 over 45 seasons), and is there a lever that undoes it without losing anything else?
**Start:** `r24a2/build2.patch`. **Seeds:** 104-148 only, all spent, salted by seed, the same for every arm. The rule and the reading are written to `tools/lib/audit/r24a3/fork.md` before any number.
**Arms,** each the build with one changeup part put back, its own draw refilled to the held spread, `playC.CH` refitted to the head's changeup whiff % (one step), on all 45 seasons:
1. `seam.CH` 0. 2. `seam.CH` 0 and `mIn.CH` at the head's size (both don't fit the spread together). 3. `play.CH` 0. 4. The CPU's mix blind to the changeup's seam inches (`moveExpect`). 5. All of them (a control: must read the head's 2.33 within noise). 6. The build with `playC.CH` at -0.002 (is it the level?).
**Reads:** the CH hanger paired with the build and with the head, mean and standard error; its two tenths apart (the least-breaking and the most-breaking tenth, runs per 100 pitches, whiffs, chases, balls, hard contact), since a rise can come from either end; who throws the changeups (Mastery, usual break); the changeup's other lines (spread, SDs, share).
**A sharper read, if the 45 can't tell:** the same changeup replayed hung and sharp with everything else and the random numbers equal, for the league's own changeup pitchers, build against head.
**A lever counts** only if it is shown to move the hanger: the paired effect at least 2 standard errors, or the replay's. Then the reach: with it, the chance to pass (`chance.py`, all 45 seasons, a judge of 24, all lines at once) is **85 % or more**. The bands don't move, CH's 2.51 included.
**Forks, for the architect to apply:** a named, measured cause + a lever that works + the reach shown -> door A. A cause but no lever in this design -> door B needs a different mechanism shown in a sandbox. Neither -> door C.

### 3.4i The one reach check before a third build (charter 5.11 R2, door A's third condition; `state.md` 437)
**Nothing ships and no try is used.** Start: `r24a2/build2.patch`. Seeds 104-148 (spent), salted. Same tools as 436 (`r24a3/`), new files in `r24a4/`, the rule committed first.
**The change, from MLB and not from the arms:** the CPU's mix doesn't see the seam part, **for any type** (`moveExpect` without the draw `m`; everything else of the pitch still seen). `playC` refitted once by the replay for every type so whiffs a swing equal the head's; `mMid` refitted once. No other lever moves.
**Point P** = that. **Point Q, only if P is under the bar** = the same for the changeup alone (436's A4 as it stands is not Q: Q takes P's refit rule for CH, and its lines are read anew). No third point.
**The bar, unchanged:** 85 % to pass a judge of 24, resampled from all 45 seasons, all 104 lines at once with 3b, bands as in `r24a2/bands.json`.
**Also read:** each type's share slope on seam inches beside MLB's (`r24arch/seammix/`), and every line that leaves its band on the 45.
**The end is written now:** P or Q at 85 % or more -> door A, the third and last try (its plan goes to the second reader first, then the build and a judge on 149-172). **Both under -> door C:** movement closes with its limit named, `js/` stays, R goes on to the sweeper. No more points, seasons or bars after that.

**The end (`state.md` 438, 439): P 22.0 %, Q 77.7 %. Door C. Movement is closed;** 3.4 to 3.4i are history. `r24a2/build2.patch` is kept.

### 3.5 R2.4s: a season never stops for want of a hitter (bug fix; Sonnet, a cloud session; branch `claude/r24s-nobody`; report `state.md` **440**)
**The gap** (438): `gameTeam` (`js/core/staff.js` 340) won't play a day-to-day hitter, while the call-up rules (`topUp`, `healthyOf`) count that hitter as healthy. With enough day-to-day knocks at once nobody is called up and the season throws. Pitchers have an emergency recall (`pickStarter`'s `recall`); hitters don't.
**The fix (Claude's default), only where `fail(... 'has nobody to play' ...)` stands today,** so every season that finishes today stays the same to the last pitch:
1. An emergency recall: the best healthy reserve hitter, first those who can play the position (`moveCost` not null; by `overallAt`, or `hitValue` at DH), else the best of the rest at the emergency cost. Past the option clock, moved to `active` and logged `{ emergency: true }`, as the pitcher's is. With `opts.preview` nothing is changed or logged.
2. No healthy reserve hitter: the best on-hand day-to-day hitter plays (never one on the injured list), as a sore pitcher may today; counted in `info`.
3. Only then `fail`.
Not changed: who counts as healthy each morning, the signings, the 13-of-a-kind rule, any rating or number.
**Gates**
- The checksum stays **709832db**, `gametest.js 1000 7`'s fingerprint is unchanged, and six head seasons (seeds 118-123) give the same results and transactions before and after (a hash of each).
- The season that stops (438: seed 123 in `r24a4/season4.js`'s point P, on a scratch copy) finishes, with the recall in its log.
- New tests: many day-to-day hitters → the recall, by position and by the rest; the option clock passed; the preview changes nothing; no healthy reserve → a day-to-day hitter plays; your own lineup card and your own roster moves; the morning after, the roster is legal (26 on hand, at most 13 of a kind as the rules stand).
- All tests, `seasontest.js`, `boot-check.js`.
**Also read, no change:** how near the head comes (over those six seasons, the fewest hitters fit to play on any team-day, and how many team-days have 9 or 10); whether any other `fail(` in `js/core/` can stop a season or a game for want of a player, one line each.
**No second reader** (Claude's default): a bug fix with a byte-identical gate; the architect reads the diff.


### 3.6 R2.4bm: the sweeper measured (measure, ships nothing; Sonnet, a cloud session; branch `claude/r24b-measure`; report `state.md` **441**)
**Why first:** a new pitch type touches about twenty tables. The ship packet (3.7) needs every number and band written down before its first build, so that no line is found late, as in R2.4a.
**What the architect has read** (*measured*, cache v2, 2024-26, all pitches): sweepers are 7.4 / 7.7 / 8.3 % of pitches and rising, sliders 14.7 / 14.4 / 13.1, slurves about 0.5. Against a slider a sweeper is 3.7 mph slower (82.5 against 86.1), breaks about 9 in farther to the glove side with about the same rise, comes from a lower slot (31 against 39 degrees, pitcher-seasons), and is missed a little less (31.4 against 33.4 % of swings). Of pitcher-seasons with 500+ pitches, 41 % throw one at least 3 % of the time, 66 % a slider, 17 % both.
**Read from the code:** `P2.json`'s movement models have the slider alone, so SL's movement in `MOVE.model` is likely already without sweepers; the pitch mix (`tune.js` `use`) and the whiff levels were fitted with sweepers and slurves inside SL (`tune.js` 1291). To be confirmed table by table.
**The questions**
1. **The list.** Every place in `js/` that holds or assumes a pitch type (tables, groups, defaults, fallbacks, names shown, saves), with file and line, and for each number: was SL fitted on SL alone or with ST and SV? Proof is the script or report that made it, else "not known".
2. **MLB's numbers for ST, and for SL alone,** in each table's own form and with the script that made SL's: the movement model and its residual SDs, spin efficiency and its link, scatter, speed off the four-seamer and its spread, whiff, chase, zone and location shares, called strikes, contact by exit speed and launch angle, run value, usage by count and by batter's side, the hanger row. 2025 as the tables use it, with 2024 and 2026 beside it. Each with n and a 95 % interval over pitchers.
3. **Who throws one:** the share of starters and of relievers with a sweeper, by throwing hand and arm slot; with a slider, a curve or neither; how much each is thrown when a pitcher has both; whether pitchers who throw both separate them (speed, break).
4. **The slurve (SV):** nearest to ST or CU in speed, ride and break, each over the type's SD between pitchers? It joins the nearer (Claude's default).
5. **Same batter side against opposite:** whiff and run value for ST and SL. Sweepers are known for a wide gap (*hypothesis* here); does the engine's own rule from break side (G-PLAT) give MLB's gap at ST's break? Worked out on the head by code reading and a small run with an ST made in a scratch copy.
6. **A first build in a scratch copy only:** ST added with question 2's numbers, SL's refitted ones in, generation by question 3, no other tuning. Six spent seasons (104-109, salted), head beside it. Print every league line, whiff and run value by type, and Mastery's and Spin's worth. **It says what moves; it is not tuned.**
7. **Noise:** the SD between seasons of each line in 6, so the ship packet can set its bands and its judge's length from it.
**Rules:** `js/` on the branch stays 709832db. Nothing is fitted to make a line pass. A number that can't be measured is written as such. The fork for 3.7, set now: if in question 6 ST's and SL's whiff, movement and usage all land within MLB's intervals or within reach of one existing lever each, 3.7 ships it as a table split; if a line has no lever, it is named and settled before 3.7 goes to its reader.
**No second reader for this one** (Claude's default): it has no gate and ships nothing. 3.7 gets one.

### 3.7 R2.4b: the sweeper ships (goal "sweeper", **try 1 of 2**; Opus medium, a cloud session; branch `claude/r24b-sweeper`; report `state.md` **445**; read with its reader's answers)
**Start:** `r24b/build.patch` on the head, 441's MLB tables. **Owner's choice (Dec 23): arsenal sizes follow MLB,** so a sweeper comes on top of a pitcher's pitches.

**What is built**
1. **The type ST** everywhere `r24b/list.md` names, with 441's values for its movement, spin, scatter and speed. The slurve stays with the curve. Name "sweeper", one color; the pitch card looked at in a browser at both sizes.
2. **Who throws one,** drawn from the player's id so that no other draw of a league moves: 441's shares by role, arm slot and slider or not. **The sweeper is added,** within today's limits (starters 6, relievers 4). At the limit it replaces a pitch that is neither the first fastball nor the slider. The "swap" share (a sweeper instead of a slider) stays, so the slider's own share stays MLB's. An added sweeper gets its **own** Mastery, drawn as any other pitch's (role, tier, the Velocity link), not a copy of another pitch's. Sizes themselves are not redrawn here (3.8).
3. **Platoon by type** (`spec.md` 52, G-PLAT): `TYPE[t].side`, a factor on both `PLATOON` numbers, 1 for every type but ST.
4. Old saves: no change to any player; a pitcher there has no sweeper.
5. `overall.js`: ST in the breaking group, with a value measured the way the others were if the tool does it unchanged, else the slider's (R2.5c prices it all again).

**Levers, one per moved number:** `TYPE.ST.reach` (sweeper whiffs), `TYPE.SL.reach` (slider whiffs), `CPU.pitch.use` for the eight types (their use), `TYPE.ST.side` (the sweeper's platoon gap). Nothing else is tuned. If runs or walks leave their band, stop and report: there is no lever for them here.

**Gates** (MLB 2025, 95 % intervals over pitchers, from 441)
| | Line | Must be inside |
|---|---|---|
| 1 | ST speed, ride, side (median pitcher-season) | the interval, or a quarter of the SL-ST gap |
| 2 | ST whiff / swing | 30.46 to 32.86 |
| 3 | SL whiff / swing | 32.05 to 34.12 |
| 4 | Use, % of pitches: ST; SL | 6.8 to 8.7; 13.3 to 15.6 |
| 5 | Use, the other six | no farther from MLB 2025's (`out/mix.txt`) than the head, or within 0.5 points |
| 6 | ST whiff, same side less opposite | 4.61 to 8.35 |
| 7 | Who throws one, by role; with a slider too | 441's intervals (30 generated leagues) |

**Guards** (must not get worse; all numbers in a file before the judge)
- Runs, HR and K% inside `r24a2/bands.json`'s bands. BB%, BABIP and whiff % of all pitches within its bands of the head.
- Whiff by each of the other six types: within 2 standard errors of the head at the judge's length, at least 0.5 points.
- Run value per 100 of SL and ST: inside MLB's interval, or no farther from it than the head's slider plus 2 standard errors.
- Mastery's and Spin's worth over the league within 20 % of the head's.
- The ladders and the drift check: at most 1 % of the values change verdict without a named reason (ST's own and SL's are named).
- All tests (those whose lists lack ST updated, each listed), `gametest.js 1000 7`, `seasontest.js`, `boot-check.js`, an old save plays on, a season's time at most +5 %.
**Read and named, not gated:** ST's exit speed (goal A's closed limit), chase and called strikes (the slider misses alike today), the hanger row, use by role and by batter's side (3.8's), Mastery worth more on a sweeper than on a slider (441).

**How it runs**
1. `fork.md` first, with the bands' rules, before any season.
2. Fit on spent seeds 104-148 (salted; at most four rounds). The first read is the reach: do the levers put gates 2 to 6 inside at once?
3. **The chance to pass,** as in `r24a4/fork.md`: resample the fitting seasons first, then draw a judge's length; all gates and season-read guards at once. **At least 85 %.** The judge's length is 6, 12 or 24 seasons, the shortest that gets there, chosen on this read.
4. Every band in `bands.json`, the judge script tried on a spent set, both committed and pushed. A line with no lever near its limit is settled with the architect **before** the judge.
5. The judge, once, on fresh seeds from 149 up. Pass: `js/` ships on the branch. Miss: `js/` back to the head, the build kept as a patch, try 1 used.
**Under 85 % after the rounds:** stop and report; no try is used.

### 3.7a The reader's answers (report 444, `docs/overhaul/reviews/r24b-reader.md`; all eight findings accepted; **these override 3.7 where they differ**)
1. **Who throws one:** 441's shares are targets, not inputs. `GEN.sweeper` is refitted on the 30 leagues to gate 7 **before any season** (start: `RP.both` 0.19). Gate 7: starters and relievers in 441's intervals; "a slider too", share of all pitchers: 12.9 to 19.2. The engine's "has" is "in the arsenal", reserves included. Ids repeat between leagues, so the report gives the spread over leagues, not a standard error from 30.
2. **Curve whiffs get a lever,** `TYPE.CU.reach`, aimed at the head's own level.
3. **Gate 5:** |build - MLB| at most |head - MLB| + 0.5, both on the same seeds; MLB is `mix.txt`'s 2025 row (FF 32.0, SI 15.6, FC 7.5, CU 9.0, CH 10.4, FS 3.4).
4. **The six types' whiff guard:** |build - head| at most the larger of 0.5 and 2 standard errors of the paired difference **at six seasons**, whatever the judge's length. The run-value guard's standard error is the paired one too.
5. **The first fitting point is the reader's,** which passed gates 2 to 6: `use` FF 2.38, SI 1.45, FC 1.70, SL 1.10, ST 1.06, CU 0.84, CH 1.01, FS 2.5; ST reach 1.085, side 1.9.
6. **Mastery's and Spin's worth:** a new script on generated-league staffs (a league's own pitchers, sweepers included, each pitcher's rating moved up and down 12.2 points, paired, in **runs**), the same leagues on the head and the build. **It is a guard only where it can be read:** it fails if the whole 95 % interval of build / head lies outside 0.80 to 1.20; an interval wider than 0.4 is "not decidable", reported, no fail. Written and run on the head **before** the first fitting round. `worth.js`'s test staffs hold no sweeper: printed, never judged. **There is no lever for it, so a fail at the fit goes to the architect before the judge.**
7. **Old saves:** no flag. `main` still writes version 1 saves, which the overhaul doesn't load (the clean reset, owner's choice), so no player holds a save this can change. Test saves must load and play on; their slider use falls from 22.3 to 17.3 %: named.
8. **Gate 1 in numbers:** speed 81.49 to 83.55, ride 0.15 to 1.60, side -16.32 to -11.30.
9. **The ladders and the drift check run inside the fitting rounds,** not after. `ratingstats.js`'s pitch lists get ST. If the 1 % guard fails for reasons beyond SL and ST, stop and report.
10. **Read and named:** the Overall of pitchers given a sweeper (starters +0.8, relievers +1.8; R2.5c prices it), the ratings that shift through the balance step, the save's size (about 3.6 MB), use on test staffs.
11. `side` reaches `readOf` and `unread()` by passing the type through; a type without one plays exactly as today (checksum with no sweeper generated and the old weights: 709832db).
**The fork is written with these rules before any season. The gate changes above were made before any judge seed was played.**

### 3.8 R2.4f: arsenals and the pitch mix (owner's direction, Dec 23: "match mlb. We'll have to reconsider pitch frequency/mix as well"; outline, written in full after 445)
**What is wrong today** (*measured*, `r24b/mix.py`, MLB 2024-26 and the head's six seasons):
- **The computer doesn't look at the batter's side.** Changeups are 9.5 % of pitches to the same side and 9.8 to the other; MLB 4.4 and 15.5. Sinkers 15.5 and 15.7, MLB 21.8 and 11.6. Sweepers in MLB 11.3 and 5.2; curves 6.4 and 10.4.
- **The count barely matters:** only "behind" (more fastballs) and the put-away pitch. In MLB sinkers fall from 19 % on 0-0 to 7 on 0-2, changeups rise from 7 to 12 to 14.
- **Arsenals are too small,** relievers' above all: 2.5 pitches against 3.9 (owner's choice now: MLB's). A pitcher's most used pitch is 43 % in MLB, then 28, 16, 9, 4.
- **By role:** starters throw too few four-seamers (29.7 against 32.1) and too many cutters (12.0 against 8.1); relievers too many four-seamers (37.2 against 30.9) and too few curves, changeups and cutters.
**The step:** first measured (MLB's use by type, side, count and rank of the pitch; what the platoon gaps by type do when the mix changes), then shipped: sizes and types by role in generation, the mix by side and count in the manager. The sizes move here from R2.4c. **To watch:** the platoon edge is worth more once pitchers choose by side; more pitches means more unfamiliar ones (`familiar`); Mastery is spread over more pitches; the Arsenal number.
**The data: 2021-26, caches v3 and v2** (owner's direction, Dec 23: "We should prolly use 2021 to 2026 data"; how, Claude's default). My read by season (`r24b/mix-years.py`, 4.26 million pitches) says the seasons can't simply be pooled, because the mix is moving: sweepers 2.4 % in 2021 to 8.4 in 2026, four-seamers 35.6 to 30.8, sliders 16.7 to 13.1. So:
- **How often each type is thrown** (the level): 2024-26, today's game.
- **How each pitch's use changes by batter's side and by count** (the pattern): all six seasons, each season's use against its own level. Steady over the six seasons for the slider, sweeper and changeup by side. **Tested first, type by type:** a pattern that has moved (the sinker's and the curve's by side: log ratio -0.28 to -0.67 and 0.21 to 0.51) takes 2024-26 only.
- **The hanging pitches are not here:** all types together have their own step, 3.10.
- **Every type by side x count (8 x 2 x 12 cells) is read,** six seasons making the thin ones (3-0, 0-2 splitters) usable.
**Goal "mix", 0 of 2 tries. Order: b → f → e → c.**

### 3.9 R2.4a again: movement, the third and last try (owner's choice, Dec 23; `state.md` 446; written in full after R2.4f)
`r24a2/build2.patch` rebased on the engine with the sweeper and the mix, with the changeup's hang on MLB's by `MOVE.scType.CH`. First a reach check on spent seasons (at least 85 % to pass, resampled first), its plan through the second reader, then one build and one judge on fresh seeds. The first try's gates stay; none is loosened. Under 85 %: movement closes for good. **Order now: b → f → h (3.10) → a (third try) → e → c.** The hanger rows' MLB numbers change with six seasons (the splitter's above all), so 3.10 settles every hanger before this try's bands are written; the reader is asked whether any gate got easier.

### 3.10 R2.4h: hanging pitches, every type (owner's direction, Dec 23: "add the check for R between hanging and bad location into the plan. Id do it for other pitches too"; outline, written in full after R2.4f)
**1. What a flat pitch costs** (runs per 100 pitches, the flattest tenth less the sharpest, location and count held; *measured*, `r24arch/chhang/out.txt`; the game: six salted seasons of the head)
| | MLB 2021-26 | The game | |
|---|---|---|---|
| Four-seamer | 1.38 [1.20, 1.57] | 1.42 ± 0.08 | fits |
| Sinker | 1.52 [1.26, 1.78] | 1.34 ± 0.11 | fits |
| Slider | 0.29 [0.03, 0.56] | 0.37 ± 0.11 | fits |
| **Cutter** | 0.56 [0.18, 0.94] | 1.41 ± 0.22 | too much |
| **Curveball** | 0.75 [0.42, 1.09] | 1.45 ± 0.17 | too much |
| **Changeup** | 1.95 [1.60, 2.29] | 2.49 ± 0.16 (2.33 on 45 seasons) | a little too much |
| **Splitter** | 2.34 [1.51, 3.17] (2024-26 only; by season 3.71, -0.21, 2.54) | 0.31 ± 0.12 | far too little |
The splitter's weight was set to 0 on 2025 alone (252), the odd season out. Dials: `MOVE.scType` by type. The sweeper is read here too.
**2. Where a flat pitch ends up** (*measured*, `r24arch/hangloc/`; 2024-26; share over the heart of the plate, flattest tenth less sharpest; 2021-23 agrees on every type)
| CH | FS | ST | CU | SI | FC | SL | FF |
|---|---|---|---|---|---|---|---|
| **+13.2** | **+10.6** | +7.0 | +5.3 | +3.7 | +3.5 | +1.8 | **-3.9** |
A flat changeup is over the heart 25 % of the time, a usual one 18, a sharp one 12; far off the plate 32 against 49. A flat four-seamer goes the other way. **The engine has no link at all:** a throw's own break never moves where it crosses.
**The step:** a link by type from the throw's own scatter to where it crosses (height above all), league location by type held; then the weights by type refitted with it in. **They must be fitted together:** a flat changeup in the zone is also fewer balls, so the link lowers its cost where the weight raises it (MLB's changeup row is 1.12 with location free, 1.95 with it held).
**To settle first:** how much of the link is just the ball dropping less (inches of height an inch of break), and the splitter's small sample. **Goal "hangers", 0 of 2 tries.**
