# Ratings overhaul, Phase 2: R2.3 (the gates re-pointed), plan check and packets

*Written by the architect on Dec 13, 2026 (branch `claude/optimistic-rubin-5osy34` at `5e5b200`, R2.2 done, Docs version 270), from `phase1-plan.md` section 3 row 2 (its R2.3 part), `state.md` 180 and 187–188, `phase2-r22.md` (the gates and the Test integrity rule) and `spec.md`. Every choice here is Claude's default unless marked otherwise. Duet runs the packets on stacked branches; the architect reviews and merges each into `claude/optimistic-rubin-5osy34`.*

## 1. Plan check against the code (the drift check; docs version 270)

The handoff's "Based on: docs version 270" matches the branch. Row 2's R2.3 list, item by item, against `tune.js`, `pitch.js`, `ratings.js`, `players.js`, the fetch tools and the docs:

| # | Item | Found in the code | Consequence |
|---|---|---|---|
| 1 | `hit_distance_sc` into `PITCH_REQUIRED` | Absent (`tools/lib/audit/sources.js` 15). `reduce.js`'s `COLUMNS` is built from it and `cache.js` reads by header, so adding it flows through; no reader depends on column positions. | As planned (R2.3a). |
| 2 | Publish as `audit-cache-v2`, keep v1 | **Mismatch.** `audit-fetch.yml`'s publish job has `TAG: audit-cache-v1` hard-coded, and "each publish replaces every asset". Run as it is, it would overwrite v1. | R2.3a adds a `tag` input; publish refuses `audit-cache-v1` unless a confirm box is ticked. |
| 3 | Re-run the sets | Only the three `sc` sets are needed. The `lb` and `mlbapi` artifacts from v1's runs are still on GitHub until **2027-03-11** (runs `48702765865` and `48704224420`; checked today). v1's sc runs took about 40 min each. | v2 = three new sc runs plus those two old runs, in one publish. About 2 hours of Actions time, no chat usage. |
| 4 | Refit with `tools/replay.js` | **Mismatch.** `replay.js` reads raw Savant CSV days (Session 21's 12 Wednesdays), not the cache, and it has no fitter (`--tweak` only). | R2.3a teaches it `--cache=DIR` (v2); R2.3c adds the fit. |
| 5 | "Every 2024–2026 air ball" | The flight is run with no park (air 1 = the league's mean park, `BALL.air.ref` 806 ft). The real balls come from 30 parks, Denver's at 5,200 ft. | Denver's home games are left out of the fit (Claude's default). Weather is noise. |
| 6 | The ball's meaning | **Flag.** `BALL.live` 1 is "MLB 2024's own ball" (owner's choice, Session 64). A pooled 2024–2026 drag would quietly change what 1 means. | The shape constants are fitted on all three seasons; the base drag is set on 2024's balls, so 1 still means 2024's ball. 2025's and 2026's drag factors are reported as info only. |
| 7 | Side effect of the refit | The fielding constants (`reach`, `glove`, `catchAt`, `bounceFric`) were fitted in Session 21 on real balls through *this* flight, so hang times feed them. | R2.3c re-runs `replay.js`'s field part before and after. A drift over the bar is a stop, not a silent refit. |
| 8 | Launch angle tied to contact quality | Not shipped (`state.md` 180: the fit reached MLB's shape, but HR went to 1.48). The knobs are unchanged: `BAT.launchK` 15, `launchSd` 16. | R2.3d, starting from 180's settings, after the flight refit. |
| 9 | `PIT.soft` retirement and G-SOFT's rebuild | Since R2.0b, `PIT.soft` (0.89) is one league-wide constant (`pitch.js` 357, `sq`). It has no per-pitcher part, so retiring it is only a level move: at 1, every ball is met a little worse and runs fall. No ladder row measures the engine's G-SOFT. | R2.3b builds the G-SOFT row (engine vs MLB: split-half SB 0.27, true SD 0.51 mph). R2.3d removes the key and re-levels. |
| 10 | 187's items 2–5 | Pull width 0.63×, fair-ball held r −0.04 [−0.16], G-SQ worth 5.1 [2.27, CI 0.29–4.40], K spread about 2 points high (median 24.1 [21.8]): all still as in 187. | Items 3–4 go into R2.3d (same levers); items 2 and 5 into R2.3e. |
| 11 | Vision and Discipline ladder rows | `batladder.js` has 3 Vision rows and 2 Discipline rows (237–257). | R2.3b. |
| 12 | Gate 1 from movement, **slot novelty** and tunnel context | `readOf` still multiplies the unread share by `PIT.deception` (1). No slot-novelty code exists (`tune.js` 565 only mentions it). **Conflict:** spec 6.6 (owner's choice) says Arm Slot has no rarity term (G-SLOT fail). | **Pushback:** slot novelty is dropped from Gate 1, and the slot acts only through its physics (approach angles, ride, platoon). Gate 1 = movement and tunnel context against Vision. Second half. |
| 13 | Deception and Aim removed | The keys went in R2.0b, but the pins are still live: `PIT.deception` 1 (`readOf`), `PIT.aim` 0 (`manager.js` 109). The nibble payoff (Session 34, owner's choice: nibbling pays with good Command) is keyed on `aim < 0`. | Zone intent must carry the nibble payoff when Aim goes. Second half. |
| 14 | Synergy pairs per G-SYN | **Already done:** no pair code is left in `js/core/` (R2.0b; spec 6.2). | Off R2.3's list. |
| 15 | Movement hooks per type | Hung-pitch gap too strong for SL (1.95 runs per 100 against MLB's 0.33) and FS (1.58 against −0.21); FC's Spin sign and FS's Spin effect (R2.1d); per-type `unit` from `MOVE.bridge.type`. | Second half. |
| 16 | Craftiness measured first | `craftiness` is inert (`ratings.js` `INERT`). Measuring it needs only the cache (H3's pairing lift, split halves and seasons). | Tools only, so it can run alongside any packet. Second half. |
| 17 | The catcher's game calling | Catchers have only `framing`. "Its own rating or part of one" is **the owner's to decide**: a new rating shown on the page is product design, and the owner ruled out hidden skill traits (R2.2s). | Recommendation: its own shown catcher rating, at the value floor, labelled unmeasured. The question is asked when the second half starts; it blocks nothing before then. |
| 18 | Stale comments | `ratings.js` 23 says `pit.soft 1` (the value is 0.89). `players.js` `GEN.inert` calls Spin and Extension "without a hook yet" (they have been live since R2.1; only their draw is still independent). | Fixed in passing by R2.3d. |

Docs: nothing else stale for R2.3. DESIGN.md 10.2's older wording is already labelled and waits for R2.5.

## 2. The packets (first half)

Stacked branches, one at a time: `claude/r23a-fetch` from `claude/optimistic-rubin-5osy34`, then each later packet from the merged branch after the architect's review (full reviews again; no lean run). **Never merge into `claude/optimistic-rubin-5osy34` or `main`.**

| Packet | Model, effort | Depends on | What |
|---|---|---|---|
| **R2.3a The fetch plumbing** | Opus, medium | — | the column, the workflow's tag, `replay.js --cache` |
| *(the fetch)* | GitHub Actions | a merged | the architect dispatches sc2024–2026 from the branch, then publishes v2 (owner's OK, Dec 13) |
| **R2.3b The measuring rows** | Opus, medium | a (runs during the fetch) | Vision and Discipline ladders, the G-SOFT row, the five one-seed pitch rows on seeds 2–3 |
| **R2.3c The flight refit** | **Opus, high** | b, v2 published | v2's parity check, then the flight constants on every 2024–2026 air ball |
| **R2.3d Launch from contact quality; `PIT.soft` retired** | **Opus, high** | c | 180's launch shift on the new flight, soft out, the runs re-levelled, G-SQ worth, fair-ball held r |
| **R2.3e The pull width and the strikeout spread** | **Opus, high** | d | 187's items 2 and 5 |

### The split: no Opus-high packets (owner's choice, Dec 13)
The owner's rule: split the Opus-high packets into smaller Opus-medium ones that Duet can run, even if there are many more packets and reviews. The split puts **every judgement call with the architect**. A packet either measures and reports (no tuning shipped), or it ships settings the architect named, with one lever at most. A medium packet never picks between levers. If it would have to, that's stop rule 3. The detail under R2.3c–e below still holds. This table says which packet does which part (each one from the merged head of the one before; Opus medium unless marked):

| Packet | Does | Ships to `tune.js` |
|---|---|---|
| **R2.3x the drift guard** (after b, before c1) | `tools/driftcheck.js` and its noise base (below) | nothing |
| **R2.3c1 v2 parity and the flight fit** | **Step 0, the guard's band (the architect's review of R2.3x):** set the band's multiplier (and floor) so the reshuffle test, a change that only reshuffles random play, flags **at most 1 %** of values (today 9 % at 2×); report the multiplier and the rate; re-pin the base. Then c's steps 1–2: rows per day and shared cells against v1, v2's manifests committed; a parity miss stops it before the fit. Then `tools/flightfit.js`, the fit and the report (rms, cells, HR, held-out, per-year factors) | nothing: the constants are proposed |
| **R2.3c2 the carry spread and the joint refit** (the architect's review of c1; `state.md` 200) | **Step 0:** the guard's league line based on 9 seeds (bands by SD, the 1 % reshuffle rule kept; ladders stay on 3). **Step 1, measure:** the real distance residual (after c1's model) split into park, game (weather: the balls of one game share it) and ball parts, with `hit_distance_sc`'s own noise named as part of the ball part, not removed. **Step 2, the joint refit:** the flight constants refit **with the spread in**, each ball's home run counted as a probability over the spread (Monte Carlo or quadrature); `hookFrom` held at 13 (the hook stays pull-side); 3 starts, the best reported with the others' rms | nothing: constants and the two SDs proposed |
| **R2.3c3 ship the flight and the spread** | c's steps 4–5 with the architect's chosen constants and spreads: the per-ball carry draw made where the contact is made (`pitch.js`, into the contact object, so `B3.ball.flight` stays deterministic for a given contact and `replay.js` can pass 0), the per-game draw at the game's start: field replay, `parks.js`, the league; a run hold only on the lever the architect names | the flight constants (+ the named hold) |
| **R2.3c4 the fielders on real balls** (the architect's review of c3, `state.md` 206) | Refit `BALL.reach`, `glove`, `catchAt` and `bounceFric` with `replay.js`'s field part on every 2024–2026 ball in play from cache v2 (Denver out), against real hits and total bases on balls kept in the park, by exit speed × launch angle cells (equal weight). Then set `SWING.offLoss` back to 0.34 (c3's hold undone) and read the runs. Ship if the in-park hits and TB on real balls land within ±.003 of real; if the runs then sit outside 4.3–4.6, hold them with `offLoss` alone (named) | the fielders; `offLoss` 0.34 (± the named hold) |
| **R2.3f1 infield hits and liner doubles, measured** (`state.md` 208 (b), 210) | **First, the replay's own bias:** `replay.js`'s field part plays every ball with a right-handed batter and mirrors the left-handed ones, so a left-handed batter's shorter run to first (about a step) is lost. Add the batter's side and re-read the gap. **Then the race on slow rollers** (under 90 mph, under 10°): engine against MLB by exit speed × spray, and where the engine's time goes (the fielder's react, charge, catch-to-throw `POS[2]`, throw; the runner's `RUN.read` and speed). Each candidate swept alone (±20 %) for its effect on in-park hits and TB, the liners and the grounders apart. **The liners at 10–25°** (doubles 6.7 % against 5.3 %): where they land against the outfielders' depth and reads (Session 66's `react` and `FIELD` spots). Report the levers that close each gap and their side effects | nothing: a table |
| **R2.3f2 ship the infield and liner levers** | The levers the architect names from f1, then `SWING.offLoss` back to 0.34 (c3's hold undone); if the runs leave 4.3–4.6, `offLoss` alone holds them (named). Report the exit speed (p50), the G-SQ residual and the batter rows | the named levers; `offLoss` |
| **R2.3f3 the center tappers** (`state.md` 214) | Measure which fielder takes the engine's center tappers (under 70 mph) and where their time goes. Then ship **one** of two pre-named levers by a pre-set rule: (A) `BALL.onRunFree` up, or (B) the pitcher's catch-to-throw (`POS.P[2]`) down. Ship the one that puts center tappers under 70 mph at real ±.03 (.089), infield hits per team-game in 0.80–0.86, and keeps the soft grounders' in-park hits gap within ±.003. Neither passing is a stop. No run hold | one lever |
| **R2.3f4 the on-the-run cost, capped** (`state.md` 216) | The on-the-run cost becomes `onRun` × min(feet past `onRunFree`, `onRunCap`) (`onRunCap` new): the cost of an off-balance throw is mostly fixed, and the run itself already costs time through speed. Fit `onRun` and `onRunCap` jointly (`onRunFree` 8 held) on the replay. Ship if center tappers under 70 mph land at .089 ± .03, infield hits at 0.80–0.86 a team-game and the soft grounders' in-park hits gap within ±.003. **If not, ship nothing:** the excess is accepted and R2.3 goes on to d1 (no f5). No run hold | `onRun`, `onRunCap` |
| **R2.3d1 the launch-and-soft sweep** (replaces the old d1–d3's first two) | **Step 0:** re-pin the drift base on the merged head (`state.md` 218a). A grid, measure only: launch shift share 0 / 0.25 / 0.5 / 0.75 / 1 (180's settings re-fitted on the new flight at share 1) × `PIT.soft` 0.89 / 1. At each point: runs, HR, ground balls, exit speed by band, fly balls' edge, G-SQ worth, fair-ball held r, the G-SOFT row, the stars, the sinkers' pop-up rows, **B4-SWPATH C1 bat (Lift's worth; the owner's "Lift slightly better", CI 1.86–5.81) and AVG**; and the hold each needs from `offLoss` alone and from the squared-up exit-speed lever alone | nothing: a table |
| **R2.3d2 ship the launch, `PIT.soft` retired** (`state.md` 219) | Launch shift share 0.5 (d1's re-fit settings scaled to it); `PIT.soft` deleted (= 1); `SWING.offLoss` alone fitted to the runs' mean 4.40 on seeds 1–3. **Pre-set rule:** ship if HR stays in 1.07–1.21 on every seed and B4-SWPATH C1 bat sits in 1.86–5.81 on seeds 1 and 2. If not, ship the fallback (d1's point: share 0.5, soft 0.89 kept, `collision` 0.2277) and say soft stays | the named settings |
| **R2.3d3 `PIT.soft` decided by paired replays** (`state.md` 221) | `tools/swingpath.js` (paired replays, 2,000 games, seeds 1 and 2) at both points: today's shipped fallback, and d2's soft-1 point (`PIT.soft` deleted, `offLoss` 0.272, collision 0.2277, share 0.5). **Pre-set rule:** ship the soft-1 point if its Lift worth, in runs per MLB SD of mean LA (R2.2e's unit, MLB 3.79 [1.86–5.81]), sits in the interval on both seeds, and HR stays in 1.07–1.21 on seeds 1–3. Else keep the fallback, and soft's retirement moves to the second half with Gate 1 | soft deleted, or nothing |
| **R2.3g the 40-man roster check** (`state.md` 219) | A bug: `seasontest.js`'s 40-man roster check failed on 3 of d1's swept seasons (CHD twice, NM) and passes on the base. Reproduce it on d2's engine (or d1's settings), find the cause in the roster code, fix it, and add a test that fails before the fix | the fix |
| **R2.3d4 why Lift stopped paying, measured** (`state.md` 223) | Paired replays (`swingpath.js`'s design), Lift +1 SD and Ground-ball −1 SD against 0, on today's engine. Split each side's run change by batted-ball type × outcome (pop-ups, fly balls by distance band, liners, grounders), whiffs and walks. Name which part flipped since R2.2e (3.1 runs per SD): the launch shift's under-curve (`launchCurveUnder` 0.19 → 0.61, more pop-ups when a ball is met under), the flight refit, `offLoss`, or the fielders. Report each candidate lever's effect on Lift's worth (each swept alone) **Plus the curve, like with like (`state.md` 223b):** `tools/lib/audit/r23-ideas/lift.js` on an engine cache (`node tools/audit.js engine-cache --seasons=3`) against cache v2: hitter-seasons' wOBA by mean launch angle, by power tercile. MLB rises to a peak at 18–21° and dips past 21°. The engine peaks at 15–18° and falls faster; its league mean LA is 14.6 against 13.4. Name the cause of the early peak and the steep fall | nothing: a table |
| **R2.3d4b the opposite-field fly ball, measured** (`state.md` 229) | Three fits in order, each on its own target, nothing shipped. (1) `BALL.sliceLift` refit alone on cache v2's real air balls (`tools/flightfit.js`, all other flight constants held at c3's), on the opposite-field cells only (15°+ toward the opposite field): the distance gap toward 0 and the replay's opposite-field HR rate toward real. (2) With that, `SWING.sprayLA` swept to bring the engine's opposite-field share of fly balls to MLB's (35 %, d4's definition). (3) With both, `SWING.attack` for a league mean LA of 13.4. Then report runs, HR, the paired Lift worth (seeds 1 and 2), the curve (`lift.js`: peak bin, slope), the opposite-field fly balls' HR rate (MLB 5.0 %, 95+ mph 19.3 %), and the `offLoss` hold the runs would need | nothing: three proposed values |
| **R2.3d5 ship the fly-ball fix** | d4b's three values plus the `offLoss` hold. **Pre-set rule:** ship if runs 4.3–4.6 on seeds 1–3, HR 1.07–1.21, the league mean LA within 13.4 ± 0.7, the curve's slope 1.9 ± 1.0 and the opposite-field fly balls' HR rate within 5.0 ± 2.5 %. The 18–21° peak is reported, not required (d4: no listed lever moves it). Else stop and report | the three values and the hold |
| **R2.3f5 a mishit slows the batter** (owner's choice, Dec 14; `state.md` 219b) | The batter's time out of the box grows with how badly the ball was mishit (the mapped off-center loss: a jammed or topped swing leaves the box late), so tappers lose the race and the 70–90 mph grounders don't. One new size, fitted on the replay. Ship if center tappers under 70 mph land at .089 ± .03, infield hits at 0.80–0.86 a team-game and the soft grounders' in-park hits gap within ±.003. Else ship nothing | one size |
| **R2.3h the outfielders cut liners off** (owner's choice, Dec 14; `state.md` 219b) | **Measured first (the architect, cache v2 against the replay, 2024 liners landing 180–330 ft):** the engine's liner doubles are picked up about twice as far past their landing as MLB's (230–280 ft: 81 against 45 ft; 280–330: 56 against 27), while its singles match (56 against 57 at 180–230). Doubles share by landing band: engine 8.5 / 22.6 / 70.7 %, MLB 15.0 / 19.5 / 58.7 %. **Build:** an outfielder takes the angle to the point where the ball can be cut off after its landing (the earliest reachable point on its path, bounces and roll included), not the landing spot. That's geometry, not a fit. Ship if the doubles share is within ±3 points in the 230–280 and 280–330 bands, pickup minus landing within ±10 ft there, and the in-park hits and TB gap is no worse. Else ship nothing | the route |
| **R2.3e1 diagnose** | where the pull spread narrows (foul pulled grounders, `sprayNoise`, per-hitter spray), and whether the K offset is the league's level or Contact's spread | nothing |
| **R2.3e2 the pull fix** | the lever the architect names from e1 | one lever |
| **R2.3e3 the strikeout fix** | the lever the architect names from e1 | one lever |

**The drift guard (owner's request, Dec 13; the form is the architect's).** The risk with medium packets is a quiet drift: a number nobody named moves and nobody reads it. A separate packet that audits each packet would repeat the review and still read only what it thinks of. A tool that reads everything every time catches more, for less. So R2.3x builds one, once:
- `node tools/driftcheck.js BASE.json AFTER.json` compares every row of both ladders, plus the whole league line from `seasontest.js` seeds 1–3, against a pinned base. The league line is runs, AVG / OBP / SLG, K %, BB %, HR, doubles, triples, steals, errors, ERA and its spread, starters' innings, pitches per game, the HR leaders, .600 hitters, the season's time and the save's size.
- It prints every value that moved by more than its **noise band**, largest first, and marks each as named or not named. A value is named when the packet's report gives its row id under "Moved".
- **The noise band:** R2.3x runs today's engine on seeds 1–3, twice where a run isn't deterministic. Each value's band is twice its seed-to-seed spread, with a floor for rows that are identical across seeds. The base and the bands are committed as `tools/lib/audit/drift/base-r23.json`.
- **In every packet from c1 on:**
  - The gates add `driftcheck.js` against the latest merged base.
  - Every unnamed move over its band must be either explained in the report or reported as a miss. It is a stop if it touches an owner's choice.
  - Once a packet is merged, the architect re-pins the base.
- **Its tests:** made-up ladders with a named move, an unnamed move and noise; the exit code is not 0 when an unnamed move exists.

**Duet runs only Opus medium (the owner, Dec 13), so every packet here is Opus medium.** The architect's way to use that: packets that ship nothing can be bigger than a Sonnet-sized packet (R2.3c1 holds the parity check and the fit). The measuring packets may design their own measurements; only the choice of a lever stays with the architect. Shipping packets stay small, with one lever.

**Interim runs:** a measuring packet doesn't hold the runs. A shipping packet holds them only with the lever it was given. If they still leave 4.3–4.6, it reports and stops, and doesn't add a lever. The second half is split the same way when it is planned: a measuring packet before every mechanism, and the mechanism written out in the packet so a medium run only builds it.

### The gates (every packet; carried from `phase2-r22.md`, the architect's rules)
- `node tools/test.js` (all tests passed); `node tools/gametest.js 1000 7` (all checks passed); `node tools/seasontest.js` for seeds 1, 2 and 3, each **under 90 s** (owner's choice). **The league's runs 4.3–4.6 a team-game on each seed, the mean near 4.4**; HR 1.07–1.21.
- `node tools/batladder.js --links=both` and `node tools/pitchladder.js` **before and after** (the base: the latest pinned drift base, `tools/lib/audit/drift/base-r23.json`; R2.3g's review: bat 71 / 31 / 5, pitch 107 / 27 / 8 on seed 1). Every pass → miss flip gets a line saying which row and why.
- The browser checks (`boot-check.js`, `player-page-check.js`, `library-check.js`) are the architect's (Duet has no browser): say so.
- **Who re-runs what (owner's choice, Dec 13: Duet runs the checks that need only Opus medium):** Duet runs every Node gate above, both ladders included, and reports the numbers. The architect reads the test diffs and re-runs only `test.js`, `gametest.js 1000 7` (its checksum against Duet's) and the three browser checks. A ladder or season run is repeated only when a reported number looks off or a row flips from pass to miss.
- Commit and push after each step. The report goes into `state.md` as the next section (189 is this plan), with a hand-off line. Don't bump the Docs version, and don't edit `CLAUDE.md`, `README.md`, `DESIGN.md`, `ARCHITECTURE.md` or `docs/plan.md`: write any change they need as proposed text in the report.
- Label each small decision "Claude's default" in the commit message and in `state.md`.
- **Test integrity (owner's choice, Dec 13):** a packet never loosens a test to pass it: no wider tolerance or bar, no catch-all `try`, no bigger sample, no removed assertion. The only exception is a test named in the report under its own heading **"Tests changed"**, with the before and after, the evidence (the base code's own result on several seeds) and why it is noise and not drift. The architect accepts or reverts each one. A real drift is reported as a miss, not absorbed.

### Stop rules (any one ends the packet)
1. A gate fails and can't be fixed cleanly inside the packet's own job.
2. A change would alter an owner's choice (DESIGN.md 10, `spec.md` 6, `phase1-plan.md` 9, or a code comment marked "owner's choice"). **`BALL.live` stays 1 and the park carry (`BALL.air.k`) doesn't move** (owner's choices, Sessions 64 and 31).
3. The runs can only be held with a lever off the packet's list. Report the fit you reached instead.
4. The channel says the credit limit was reached: finish nothing new and push what's there.

On a stop: keep everything committed and pushed, write what stopped it, what was tried and what would unblock it, and don't start the next packet.

### R2.3a The fetch plumbing (Opus, medium; tools only)
- `sources.js`: add `hit_distance_sc` to `PITCH_REQUIRED` (after `hc_y`). Add it to the audit test fixture's days (`tools/tests/fixtures/audit/`, invented values) and check it in `audit.test.js`'s round trip. A fixture that gains a column is not a loosened test, but list it under "Tests changed".
- `audit-fetch.yml`:
  - A `tag` input (publish only; default `audit-cache-v2`) feeds `TAG`.
  - Publish stops, uploading nothing, when the tag is `audit-cache-v1` unless a new `overwrite_v1` boolean input is ticked (default off).
  - The descriptions and the runbook's step 5 name the input.
  - Nothing else in the workflow changes. The fetch job's permissions stay read-only.
- `replay.js`: `--cache=DIR` reads the balls in play through `cache.each(dir, onRow, {cols})`, with the same fields as `readReal`. Keep raw CSV as the fallback.
  - On a cache whose manifest lacks `hit_distance_sc`, stop with a plain message: "needs audit-cache-v2".
  - `--years=2024,2025` filters the seasons.
  - `--skip-park=COL` leaves out the balls from games where `home_team` is COL.
- `runbook.md`: a short "v2 (R2.3)" section covering the three sc runs, publishing with the old `lb` and `mlbapi` run IDs (48702765865, 48704224420) and the tag, and that v1 stays.
- Gates: `test.js`, `node tools/audit.js check`, and `actionlint` if it's available (or say it isn't). No engine change, so no ladder or season run.

### The fetch (the architect, after R2.3a is merged)
- Dispatch with `gh api` (`workflow_dispatch`, `ref` = `claude/optimistic-rubin-5osy34`): sc2024, sc2025 and sc2026, one after another (the concurrency group queues them).
- Then `publish` with `run_ids` = the three new runs, 48702765865 and 48704224420, and `tag` = `audit-cache-v2`.
- The architect posts the five run IDs and the release's asset count in `state.md`.

### R2.3b The measuring rows (Opus, medium; tools only, during the fetch, on cache v1)
- **Vision ladders** (row 2's note, Dec 12): whiff per swing and chase, each by pitch class (fastball, breaking, off-speed); a ladder by count (ahead, even, behind, two strikes); one by platoon (same and opposite hand); and the read against movement (whiff per swing by the pitch's break against its type's norm, terciles).
  - The slot rows are dropped (plan check 12).
- **Discipline ladders:** zone swing and chase by count and platoon; take value (runs per 100 takes, scored with MLB 2025's run value by count, as `L1.discipline.swing_take`).
- Each row is built on B1's population and definitions, so the MLB side reads off cache v1 as the other rows do. One function per family, not one per row.
- **The G-SOFT row** (`pitchladder.js`):
  - P5's definition: each pitcher-season's exit-speed residual against the full model (D), on 250+ batters faced and 30+ balls in play in each half.
  - The engine's split-half SB and true SD sit beside MLB's (0.269 [0.044, 0.432], n 289; true SD 0.51 mph). Re-read the MLB side from `tools/lib/audit/out/P5.json`; don't refit it.
  - The engine side is measured on the engine's own pitch log, with as many seasons as the row needs for 289-ish pitchers (say so).
- **The five one-seed pitch rows** from R2.2d2 (P6.across.k.2025, vaa_SI, haa_SI, R21f.eff_link.FC_h, R21f.hanger.all): re-read on seeds 2 and 3, and report all three seeds.
- **Before and after:** the ladders' new rows on today's engine are R2.3's base for the packets that follow (`r23b-base.json`).
- Gates: `test.js`; the ladders run twice (the base and a repeat on the same seed, which must be identical).

### R2.3c The flight refit (Opus, high)
1. **v2's parity check** (stop on a miss):
   - Rows per day match v1's committed manifests (`tools/lib/audit/manifest-sc20xx.json`).
   - Per month, the shared columns' values match v1's (the count of differing cells, by column). Savant revises some values. A differing share under 0.1 % of cells on a column is noise; report it either way.
   - `hit_distance_sc` blanks by `bb_type`.
   - v2's manifests are committed under `tools/lib/audit/v2/`, and v1's stay where they are.
2. **The fit** (`tools/flightfit.js`, new, which reuses `replay.js`'s flight part):
   - **Data:** every 2024–2026 air ball. That means fair balls in play, not bunts, launch angle 6–70°, exit speed 70+ mph, |spray| ≤ 45°, `hit_distance_sc` present, and Denver's home games left out (plan check 5). Expect about 200,000.
   - **Constants:** `drag`, `dragPow`, `lift`, `liftFull`, `sliceLift`, `hookLift`, `hookFrom`, `hookTo` (`dragRef` held).
   - **Objective:** the distance gap's rms over exit-speed × launch-angle × spray cells (`replay.js`'s cells, with three spray bands: pulled, center, opposite), each cell weighted equally, plus the home-run count against the real one.
   - Fit the shape on all three seasons. Then set `drag` on 2024's balls alone (plan check 6), and report 2025's and 2026's drag factors as info.
   - Hold out every fifth game (by `game_pk`) and report the held-out rms too.
3. **Report:** rms before → after (Session 21: 23 ft on 4,296 balls); the cell table; home runs by exit speed × launch angle, real against the engine's; the per-year factors.
4. **The side effects:**
   - `replay.js`'s field part on 2024's balls in play, before and after: hits per ball and total bases per ball. A move of more than .005 in either is a stop (plan check 7); report it rather than refitting the fielders.
   - `node tools/parks.js`: New Mexico about +9.6 %, Salt Lake about +7.1 %. A drift is reported; `BALL.air.k` is never moved (stop rule 2).
5. **The league:** the gates, plus HR per team-game and the HR leaders.
   - If the runs leave 4.3–4.6, hold them with `SWING.offLoss` or `BAT.contactSd` (R2.2's order), and label the hold as temporary, since R2.3d re-levels.
   - `BALL.live` never moves.
   - If HR leaves 1.07–1.21 with the runs held, report it; don't chase it here.

### R2.3d Launch from contact quality, `PIT.soft` retired (Opus, high)
- **Start:** `state.md` 180's settings, re-fitted on the new flight:
  - `BAT.launchK` 29.1, `launchSd` 6.0, `launchBase` 0.66, `attack` 16.1, `launchCurve` 0.045, `launchCurveUnder` 0.19, `offUnder` 0.77.
  - **Targets:** shares 43.8 / 22 / 23.8 / 10.4; LA spread 28.5 (hitters' median 27–28.5); exit speed by band 86.5 / 93.4 / 90.0 / 82.0; fly balls' edge over grounders 7.2 mph.
- **`PIT.soft` retired:** the key is deleted, along with its factor in `pitch.js`'s `sq` and its mention in `ratings.js` (and fix plan check 18's two comments).
  - A test that pinned it goes under "Tests changed".
- **Re-level with less exit speed per squared-up ball** (187 item 4, the architect's ruling), not more `offLoss` hold.
  - **Target:** G-SQ worth inside [0.29, 4.40], toward 2.27.
  - Re-read the fair-ball held r (187 item 3) and report it; MLB's is −0.16.
- **Levers allowed:** the launch knobs above, `SWING.offLoss`, `offPow`, `BAT.contactSd`, `heightLA`, the squared-up exit-speed lever (name it), and `SWING.timeLoss` (the fair-ball held r's cause).
  - **Not allowed:** `BALL.live`, the park carry, and the flight constants that R2.3c set.
- **The rows to watch:**
  - G-SOFT (the engine's pitcher residual should now come only from the physics: report its SB and true SD against MLB's 0.27 / 0.51 mph);
  - L1.shape.gb and the sinkers-down pop-up rows, the pitch ladder back toward 116;
  - the stars: HR leaders [45–60], .600 SLG hitters (0–2 a league today);
  - HR 1.07–1.21 and the runs.
- **Stop rule 3 applies:** if the runs and HR can't both sit in their bands with these levers, stop and report the closest fit. Don't add a lever.

### R2.3e The pull width and the strikeout spread (Opus, high)
- **Pull width 0.63×** (187 item 2): the hitters' pull % p5–p95 is too narrow, against MLB's spread.
  - Measure first where it narrows: pulled grounders going foul, `sprayNoise`, or the spray per hitter.
  - The fix may not touch Swing Path's sizes (R2.2e's fit; owner's choice, "Lift slightly better").
  - Report the pull width and the mean.
- **Strikeouts' spread** (187 item 5): the hitters' K % sits about 2 points high at every percentile (median 24.1 [21.8]).
  - Read the league's K % against MLB 2022–2026 (22.1–22.7) first: a level offset is the league's K %, a fix to the whiff or two-strike levels; a spread error is Contact's table.
  - Fix the one the data names, and keep walks and the ladders' K rows.
- Gates as every packet.

## 3. The second half (planned after R2.3e's review; not yet packets)

In order:
- **Gate 1:** movement and tunnel context against Vision; slot novelty dropped (plan check 12). `PIT.deception` and its factor are removed.
- **Zone intent and adaptive locating:** Aim is removed, and zone intent carries the nibble payoff (plan check 13), sized to G-AIM.
- **The movement hooks per type:** the SL and FS hung-pitch gaps; FC's Spin sign and FS's Spin effect.
- **Craftiness:** measured first. It is tools only, so it can run alongside any packet from R2.3b on.
- **Craftiness built, and the catcher's game calling:** the owner's question in plan check 17 comes first.

Then **the mid-point independent review** (owner's choice): a few seasons read as a whole league, the placeholders gone, the season's time; one session.

## 4. Decisions in this plan (Claude's defaults unless marked)
1. v2 reuses v1's `lb` and `mlbapi` runs (no re-fetch).
2. The workflow's tag becomes an input, and overwriting v1 needs an explicit confirmation.
3. Denver is left out of the flight fit; `drag` is set on 2024's balls so `BALL.live` 1 keeps the owner's meaning.
4. A refit that moves the fielding replay by more than .005 is a stop.
5. Slot novelty is dropped from Gate 1 (spec 6.6, owner's choice).
6. Synergy pairs come off R2.3's list (done in R2.0b).
7. The catcher's game calling: a question for the owner (recommendation: its own shown rating at the floor).
8. R2.3b's measuring rows run during the fetch, on cache v1.

## 5. The final review's checklist (the architect, Dec 14; owner's OK, `state.md` 219c)
Beyond the gates and the ladders, the final review of R2.3's first half:
1. **A run ledger:** the engine's gap to MLB's runs split by batted-ball type × outcome, strikeouts, walks, baserunning and fielding, so offsetting errors show (tools only).
2. **The 2026 holdout:** every fit shipped in R2.3 re-read when fitted on 2024–25 alone and checked on 2026.
3. **A box-score smell test:** a fresh agent reads about 30 random box scores and play-by-plays and flags what a fan would find odd.
4. **The stopping rule:** a gap counts as closed when it sits inside MLB's own spread across 2024–26. Smaller gaps aren't chased.
5. **The scope cap:** after f5 and h, any new gap is logged, not turned into a packet.

## 6. The second half: plan check and packets (the architect, Dec 18; based on docs version 286)

The hand-off's "Based on: docs version 286" matches the branch (`claude/optimistic-rubin-5osy34` at `ed4ec21`). The owner's inputs: Lift choice A (`state.md` 241: the Lift fix built with Gate 1, late or misread contact softer and to the opposite field); **the catcher's game calling is its own shown catcher rating, "Game Calling", at the value floor, labelled unmeasured (owner's choice, Dec 18, asked at the start of this session)**; the run ledger is a gate (the final review, 239–240).

### 6.1 Plan check against the code

| # | Item | Found in the code | Consequence |
|---|---|---|---|
| 1 | Gate 1: the read against movement | `readOf` (`pitch.js` 184) still multiplies the unread share by `pit.deception` (pinned 1, `tune.js` 78). The movement part already exists: `readChance` grows the unread share by `PITCH.moveHide` per 1 of move, and `fool` scales how far an unread pitch fools. No tunnel or previous-pitch term exists. | Gate 1 = today's movement terms + a tunnel term (the previous pitch's early path) + `deception` deleted. The movement half is mostly built, so j1 measures it against MLB before anything is added. |
| 2 | Lift's mechanism (A) | The spray already has a timing term (`pitch.js` 413: `sprayPerMs × tm`), and the off-center loss already reads timing. But the opposite-field fly balls come mostly from `sprayLA × lift` (an under-hit ball pushed the other way), which carries no exit-speed loss of its own (231 (a)). An unread pitch changes the *where* (`expect`) and, for CH/FS, the timing (`foolTime`), not the depth of contact. | The fix moves the opposite-field push from "met under" to "late or misread", where the exit-speed loss already lives: an unread pitch is met deeper (later), and `sprayLA` shrinks. Idea 2's data (219b: −0.54 mph and about 1.1 in deeper at the farthest tenth of break deviation) is the size's anchor. |
| 3 | The slice's form | `BALL.sliceLift` is one constant; d4b showed its form can't shorten the 10–30° opposite balls without lengthening the 40–70° ones (230 step 1). | j2 fits a form with an angle term in the flight alone (tools only). |
| 4 | `PIT.soft` 0.89 | Still live (`pitch.js` 356); d3's pre-set rule moved its retirement here, with Gate 1. | It's retired in j3 if the gates pass, as d3 said. |
| 5 | Zone intent | `zoneIntent` is stored (1–99), hidden on the pages (`library.js` 625 `HIDDEN_TEND`) and read by nothing. `manager.js` 109 reads `pit.aim` (pinned 0, `tune.js` 103). The nibble payoff (Session 34, owner's choice) is keyed on `aim < 0`. | m maps `zoneIntent` to a continuous aim, carries the nibble payoff on it, and deletes `PIT.aim`. Sized to G-AIM (spec row 44: split-half 0.77). No measuring packet first: the size is one number fitted to one named MLB target. |
| 6 | The sinker's whiffs | `TYPE.SI.miss` is 13.5 (MLB's), so the excess (22.5) comes from somewhere else: the bite, the chase term, the location, `vaa`, or the hooks per type. | s1 measures where it comes from before any lever is named. |
| 7 | The movement hooks per type | Unchanged since plan check 15: the SL and FS hung-pitch gaps, FC's Spin sign, FS's Spin effect. | s1, with the sinker. |
| 8 | Craftiness | Inert (`ratings.js` 60 `INERT`); stored, shown (`library.js` 285 "Crf"), with a Reference entry. Spec: no MLB proxy, so it's built to sit at the floor (0.05 per +10). H3's descriptive pairing lift (chase 1.18 after a matched early path) is the only data. | k1 measures whether MLB shows a stable pitcher-level (and catcher-level) pairing skill. k2 builds both ratings on the tunnel term from j3. |
| 9 | Game Calling (new) | Catchers have only `framing` (stored, shown, priced by `overall.js`). A new stored rating touches `players.js` (the draw), `ratings.js`, `reference.js`, `library.js`, `overall.js`, the player page and old saves. | k2. Old saves get a deterministic draw from the player's id, not a flat 50 (Claude's default: a flat 50 would make every old league's catchers alike). |
| 10 | The run ledger | `tools/runledger.js` needs an engine cache (`audit.js engine-cache --seasons=3`) and cache v2. `driftcheck.js` doesn't read it. | i adds the ledger parts to the drift guard with bands from the seed spread, so "any part moving more than 0.05 runs a team-game is a named move" is checked by the tool, not by hand. |
| 11 | The logged fielding gaps | The liner's first bounce (`bounceOn` 0.72 shared with the grounders' roll, 235); the center tappers (f5's mechanism built and off, 233); double plays +28 % with almost no line-drive double-ups (239 finding 6); runners' advancement on grounders −0.11 runs (239 finding 2). | n1 measures each, with its run effect in ledger units. |
| 12 | Off keys | `BALL.onRunCap` 1000, `BALL.mishitBox` 0 (with `mishitMid` / `mishitTop`), `contact.mis`: live code that changes nothing. | i lists them in one place in `tune.js`'s BALL header (comments only; 239 finding 9). |

**Not in this plan (need the owner, later; none blocks R2.3):** errors that give runners only an extra base (239 finding 3: DESIGN.md section 3 says "later"; it's a rule of play); wild pitches, passed balls and balks (finding 2: a new event in the game, so product design); a per-hitter spray direction (238: a new trait); too few soft fly balls (finding 5: a launch gap, not fielding; logged). The ledger keeps their runs visible.

### 6.2 Wave A: seven packets in parallel (six ship nothing, m ships) (all Opus medium, cloud sessions)

All of them start from `claude/optimistic-rubin-5osy34` at this plan's commit, each on its own branch, with its own new files (`tools/lib/audit/r23<id>/`). **Only m changes the engine.** The other six measure on the same engine, so their numbers stay comparable. Every packet keeps section 2's rules (the gates, test integrity, stop rules, the report as the next `state.md` section, no edits to the five docs). Because they run at the same time, **the `state.md` section numbers are assigned here** so the merges don't collide: i 243, j1 244, j2 245, k1 246, n1 247, s1 248, m 249. The architect's reviews take 250 on.

| Packet | Does | Ships |
|---|---|---|
| **R2.3i the ledger gate** | (1) `driftcheck.js` reads `runledger.js`'s JSON (`--ledger=F`, F from three engine seasons on seeds 1–3 against cache v2). Each ledger part (the rate parts, advancement, running, contact, conversion by group) is a value with a band, set by the same rule as the league line: re-pin `base-r23.json` with the ledger in, the band from the seed spread, and the reshuffle test flagging at most 1 % of values. (2) A part that moves more than **0.05 runs a team-game** is flagged even inside its band, unless named. (3) The off keys listed in `tune.js`'s BALL header (comments only). (4) Tests: a made-up ledger with a named move, an unnamed move and noise. | nothing in the engine |
| **R2.3j1 Gate 1 and Lift, measured** | **MLB (cache v2), per pitch:** (a) the misread proxy (219b's break deviation from the pitcher's usual for the type) and (b) a tunnel proxy (H3's matched early path with the previous pitch) against exit speed, launch angle, spray (pulled / center / opposite), whiff and chase, residualized by type × location × count. (c) MLB's opposite-field fly balls by exit speed and by every timing column the cache has (contact depth if present). **The engine, per ball:** the opposite-field fly balls split by which term of the pull formula sent them (`pathPull`, `sprayPerMs × tm`, `sprayLA × lift`, inside), with their exit speed. **A grid on today's engine (measure only, `B3_TWEAK`):** a misread-depth term (an unread pitch is met `misLate` ms later: 0 / 5 / 10 / 15 / 20) × `sprayLA` (2.25 / 1.5 / 1.0 / 0.5), with `deception` deleted at every point. At each point: runs, HR, mean LA, the opposite share and its fly balls' HR rate and exit speed (100+ mph share against MLB's 8 %), Lift's curve (`lift.js`: slope, peak), the paired Lift worth (`swingpath.js`, seeds 1–2), the per-pitch misread slope against (a), the ledger parts, and the `offLoss` hold each would need. | nothing: a table and the proposed point |
| **R2.3j2 the slice's form, fitted** | `flightfit.js` on cache v2's opposite-field air balls (d4b's cells, the carry spread by quadrature as `carryfit.js`): `sliceLift` made a function of launch angle with **one** new shape term (the packet picks the form from two named: a linear fall to 0 at `sliceTop` degrees, or `sliceLift × cos(LA)^k`), fitted jointly with `sliceLift`. Report the opposite cells' rms (train and held out), the mean gap at 10–30° and 35–50°, the opposite HR against real, and every cell. All other flight constants held at c3's. | nothing: two proposed values |
| **R2.3k1 Craftiness and Game Calling, measured** | Cache v2. (a) Per pitcher-season: the pairing lift (H3's chase and whiff lift after a matched early path, against the same pitches after an unmatched one): split-half SB and year to year, true SD. (b) Per catcher (pitcher-adjusted: the same pitchers with different catchers): the same lift and the called-pitch mix's results (runs per 100 pitches after the count and the pitcher), split-half and year to year. (c) Whatever is stable is reported as a size; whatever is noise gives the floor (spec 6.4). (d) The engine side: the tunnel term's run value per unit (from j1's grid if done, else a 2-point sweep of a test hook), so k2 can size both ratings at 0.05 runs per +10. | nothing: sizes |
| **R2.3n1 the fielding gaps, measured** | The replay and the engine, each against cache v2. (a) **The liner's first bounce:** a first-bounce factor for air balls on the outfield grass apart from `bounceOn` (the grounders' roll), swept on the replay: liner doubles share by landing band (219b's bands), pickup minus landing, in-park hits and TB. (b) **The center tappers** with f5's built mechanism (`mishitBox`) and with `onRunCap`, against .089 and infield hits 0.80–0.86. (c) **Double plays:** where the engine's +28 % GIDP comes from (the pivot's time, the batter's time to first, the infield's depth with a man on first, the share of grounders to the middle), and why line-drive double-ups are near 0 (does the runner ever freeze or go?). (d) **Runners on grounders** (−0.11 runs): extra bases taken and productive outs, by base-out state, against MLB. Each candidate lever swept alone, with its run effect in ledger units. | nothing: a table |
| **R2.3s1 the sinker and the hooks per type, measured** | (a) **The sinker's whiffs** (22.5 % against 13.5): split by zone and chase, by count, by location (low and away), by batter side, against MLB's sinkers in the same cells; name the engine term behind the gap (the bite, `surprise`, `chase` 0.7, `vaa`, the move, the hooks). (b) The SL and FS hung-pitch gaps (1.95 and 1.58 runs per 100 against 0.33 and −0.21), FC's Spin sign, FS's Spin effect: as at R2.1d, re-read on today's engine. (c) Each candidate lever swept alone: its effect on that type's whiffs, the league's K %, the runs, and the ledger parts. (d) What the K level would be if every type's whiffs sat at MLB's. | nothing: a table |
| **R2.3m zone intent** (the one shipping packet in wave A) | **The mechanism (written out here):** `pit.aim` becomes continuous, `aim = (zoneIntent − 50) / 50 × zoneK`, read where `manager.js` reads `pit.aim` today (with three balls still 0). `aimSide` and `aimZone` interpolate between their Nibbler / Balanced / Attacker columns, so aim −1, 0 and 1 behave exactly as they do today. The nibble payoff is keyed on aim below 0, scaled by `-aim` (aim −1 = today's nibbler). `PIT.aim` is deleted. **One lever:** `zoneK`, fitted so the engine's per-pitcher zone % beyond mix, count and stuff (G-AIM's adjustment, `tools/lib/audit/` H-family) has MLB's spread (spec row 44's data; report MLB's SD), on a generated league. **Pre-set rule:** ship if the fitted spread is within ±10 % of MLB's, runs stay 4.3–4.6 on seeds 1–3, and the league's zone % and BB % sit inside their drift bands. Else ship nothing. The tendency stays hidden on the pages (unchanged). | `zoneK`; `PIT.aim` deleted |

### 6.3 Wave B: the shipping packets (after wave A's reviews; mechanisms written out then)

In order, each from the merged head of the one before, each with **one** fitted lever at most and a pre-set rule. Their mechanisms are written out after the measuring packets' reviews (section 2's rule: a measuring packet before every mechanism).
1. **R2.3j3 Gate 1 and Lift shipped:** `deception` deleted, the misread-depth term and `sprayLA` at j1's named point, the slice's form at j2's, `attack` for the mean LA, `PIT.soft` retired if the rule passes (d3's carry-over). The rule is d5's (runs 4.3–4.6, HR 1.07–1.21, mean LA 13.4 ± 0.7, Lift's slope 1.9 ± 1.0, the opposite fly balls' HR rate 5.0 ± 2.5 %) plus the ledger: a part moving more than 0.05 must be one that j1 predicted. The hold, if any, is the lever the architect names from j1. `offLoss` is not the default, because the ledger shows it hardens the mishits.
2. **R2.3s2 + n2 the strikeouts and the fielding, on one run budget:** the sinker's lever, a reach per type (`TYPE[t].reach` × `SWING.radius`; `state.md` 251) shipped together with the liner bounce and the center tappers (from n1), because the ledger ties them: the strikeouts' runs come back (about +0.3), and the conversion excess gives them up (liners +0.20, soft grounders +0.11). Each part has a named budget in ledger units. The packet ships when every part lands inside its budget ± 0.05 and runs stay 4.3–4.6, with **no hold**. Claude's default: one packet, so the runs are never read halfway. If the review finds it too big for a medium run, it's split into s2 and n2 run back to back, with the runs read only after both.
3a. **R2.3k2a Game Calling's plumbing** (no effect on play; Opus medium in Duet; added Dec 18). A stored catcher rating `gameCalling` (1–99, beside `framing`), **inert** (in `ratings.js` `INERT`, like Craftiness today), with no engine read. **The draw:** from a hash of the player's id, not `rng`, for new and old leagues alike, so league generation, `gametest.js`'s checksum (893d326b) and every season stay identical. Its spread is like Framing's. **Saves:** `B3.save.VERSION` 3, with `STEPS[2]` adding `gameCalling` to every catcher by the same hash, plus a test that a version-2 save upgrades and plays on. **Shown** where Framing is shown: the Library's catcher ratings (`library.js` 283, column `Call`, Claude's default), the player page, the defense group (`library.js` 621), `library-pages.js`'s names. **A Reference entry** (`reference.js`): "Game Calling: a catcher's knack for calling a game: which pitch comes next. It helps a pitcher with less feel for sequencing most. Not measured against MLB: public data has no good measure of it, so it counts for a small, fixed amount." (Claude's default wording; no he / him / his.) `overall.js` gives it 0 while it's inert (k2 prices it). **Gates:** section 2's, plus the checksum and seasontest seeds 1–3 identical to the base (that's the test that nothing played changed). The browser checks are the architect's.
3. **R2.3k2 Craftiness and Game Calling built:** the tunnel term's size scaled by the pitcher's Craftiness and the catcher's Game Calling. Game Calling follows the charter's locked catcher-Craftiness form (`part1-charter.md` Category 2: an asymmetric floor and stabilizer with a small positional run value): a good caller lifts a weak pitcher's sequencing more than a strong one's, each sized at k1's number or the floor, 0.05 runs per +10. Game Calling: a stored catcher rating (the draw beside Framing; old saves drawn from the player's id), shown where Framing is shown (the Library's catcher columns, the player page), a Reference entry that says it isn't measured against MLB, `craftiness` off `INERT`, and both priced in `overall.js` at their worth. The browser checks are the architect's.
4. **R2.3s3 the hangers and Spin per type** (added after s1's review, `state.md` 251; Sonnet, or Opus medium in Duet). **The mechanism:** in `B3.tune.moveHook`, the throw scatter's share is multiplied by a new per-type weight `MOVE.scType` (default 1; s1 emulated it in `tools/lib/audit/r23s1/tweaks/`). Spin's on-line effect gets a per-type direction and size, `MOVE.spinType` (default 1 = today's), so FC's effect can turn positive and FS's negative. **Fit:** `scType` for SL and FS only, so their hanger rows (`pitchladder`, seeds 1–3) land on MLB's (SL 0.33, FS −0.21; s1 says about 0.15 and 0). `spinType` for FC and FS only, so `tools/lib/audit/r23s1/spin.js`'s engine effect lands on s1's like-for-like targets (FC +0.62, FS −0.37 in per z). **Pre-set rule:** ship if both hanger rows sit inside MLB's intervals, both Spin effects are within ±0.15 of target, K and runs move inside their drift bands, and no ledger part moves more than 0.05. Else ship nothing. Its own branch, from the head; it can run beside m (different code).
5. **Double plays and runners on grounders** (n1's levers): one packet only if n1 finds a lever with a clean run effect. Otherwise logged for the later fielding pass (the scope cap).

Then **the second half's final review, and the mid-point independent review (owner's choice) in the same session** (Claude's default: one fresh session reads a few seasons as a whole league, re-runs section 5's checklist with the ledger, and checks the placeholders and the season's time. That saves one cold start, and nothing in either list conflicts).

### 6.4 Decisions in this section (Claude's defaults unless marked)
1. **Game Calling is its own shown catcher rating at the floor** (owner's choice, Dec 18).
2. Wave A runs seven packets at once: six ship nothing and measure the same engine; m changes only the CPU's targets. Section numbers are pre-assigned.
3. Zone intent ships without a measuring packet first: one number, fitted to one MLB spread, behind a pre-set rule.
4. The Lift fix moves the opposite-field push from "met under" to "late or misread", sized by idea 2's per-pitch data; `offLoss` isn't the hold.
5. The sinker and the fielding gaps ship on one run budget, with no hold.
6. Old saves draw Game Calling from the player's id.
7. Rules of play (errors with extra bases, wild pitches) and a hitter's spray direction stay off this plan: they're the owner's to add later.
8. The final review and the mid-point review are one session.
9. **Models (owner's choice, Dec 18):** packets may run on Sonnet when the task isn't complicated or needs little review, at the architect's judgement; Opus medium otherwise. Wave A was all dispatched on Opus medium before this choice. Wave B's model is named per packet when its mechanism is written out.
