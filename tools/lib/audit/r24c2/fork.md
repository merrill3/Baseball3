# R2.4c2: the squared-up ceiling (goal A, strike 1); the rules, written before any number

The packet: `docs/overhaul/phase2-r24.md` 2.4, with 2.4b's fixes (they override 2.4 where they differ). Branch `claude/r24c2-ceiling`,
from `claude/optimistic-rubin-5osy34` at `df9ea3d`. Every choice here is **Claude's default** unless it quotes the packet. Written
before any c2 number exists (no c2 run has been made; c1b's published numbers are quoted where the packet quotes them).

Reused from c1b (`tools/lib/audit/r24c1b/`): `run.js`'s season runner shape (one arm, one season through `engine.js`'s
`exportSeasons` hook), `balls.js` (the histogram `evh`, `ev_95_105`, `ev_110p`, `maxev_mean`, the competitive-swing filter, the
batter-season bootstrap), `lib.js`'s bands (`band()`: c1's `bands.json` and `mlb-balls.json`), the R_A cells and weights
(`out/head.json`, fixed at c1b's step 2), `batch.js`'s job form, `speed.js`. New here (`tools/lib/audit/r24c2/`): `proto.js` (the patched
`pitch.js` that logs every contact's exit-speed parts), `run.js` (the c2 runner), `ev.js` (the step-1 reader, both sides),
`step1.js` (the decomposition, the tests, the reach check, the fork answer), and, only if step 1 says build, the step-2/3 scripts.

## 1. Seeds and seed strings (charter 5.13; 2.4, R1-8)
- **Step 1 and every choice: 73, 74, 75** (c1b's fit seeds, already used for choosing). The head is re-run through c2's runner on
  73–75 (the logging needs it); its league line must equal c1b's head line on 73 (section 2).
- **Second read: 97, 98, 99** (fresh: no `state.md` section or `tools/lib/audit/` output names them; checked by grep before step 1).
- **Noise check: 79–84** (the unchanged engine only). **Judge: 85–90**, read once, on the built engine and the head together.
- **79–90 are not read unless step 1 says build** (step 2). They are never used for a choice. `calibrate.js --part=fit`,
  `calibrate.js` and the drift kit keep their own fixed seeds (checked against 79–90 before use; if any overlaps, stop and report).
- **Seed strings:** `c2-s<seed>-L<Speed>:<n>` for Speed jobs (`speed.js`), `c2-` unused before (grep).

## 2. The runner and its check
- `run.js ARM SEED OUT`: as c1b's, but the sandbox re-evaluates **c2's patched copy of `js/core/pitch.js`** (the file on disk is
  untouched): `evOf` stores its parts for the swing in hand (no random draw, no change to any value), and the head plays exactly
  as the engine. Per contact (fair balls in play and fouls) it writes one line: game_pk, at_bat_number, pitch_number, r (X/F),
  pitch type, release speed (the pitch's `speed`), the swing's bat speed, ev, la, and the parts below.
- **The parts logged** (`pitch.js` 375–420): `top` (`along × (collision × speed × plateShare + (1 + collision) × bat)`), `along`;
  the multiplicative factors **fOff = 1 − lossOff**, **fOff0** = 1 − lossOff with `outside` set to 0 (the location part of the
  off-center loss, `chaseOff`), **fBar = 1 − lossBar** (with this contact's `nBar`), **fTime** = the timing factor
  (`1 − sq × timeLoss × v² × …`), **fLoc = 1 − locLoss × away**, **dLoss** (the depth's exit speed kept); the additive noise **nEv**;
  and u, `fair`, tm (ms), `outside`. A foul's parts are its `evOf(0, 0)` call's (both noises 0).
- **The runner check (before any number is read):** the head through c2's patched path on seed 73 reproduces c1b's head line for
  seed 73 (`r24c1b/out/arms/head/s73.line.json`: every value equal) and its parity (cache runs, PA, K, BB equal the season's); every
  season's `checks` 0; and on every logged fair ball, `top × fOff × fBar × fTime × fLoc × dLoss + nEv` rounds to the recorded `ev`
  (the 0.1 mph rounding and the floor at 20 mph aside; a mismatch share above 0.1 % stops the packet). If the check fails, nothing
  else runs.

## 3. The step-1 measures (both sides; `ev.js`)
**Ball sets.** A *ball in play* = type X, not a bunt, with exit speed, launch angle, bat speed and release speed (c1b's definition,
plus the two speeds). *Competitive swings* = c1b's filter per batter-season (top 90 % of swings by bat speed, plus every swing
≥ 60 mph with contact ≥ 90 mph), the same on both sides. The decomposition's tables (T1–T6) use **balls in play from competitive
swings**; the targets (`ev_95_105`, `ev_110p`, the histogram, `maxev_mean`) use **all balls in play** (c1b's definitions, unchanged).
MLB = cache v2, 2024–26 pooled (by season beside); the engine = the head on 73–75 pooled. **SE:** batter-season bootstrap, 200 draws
(MLB: within each season; the engine: within each seed), c1b's rule.

**Ceilings.** MLB's ceiling **C = 1.23 × bat + 0.23 × release** (Statcast's, `balls.js` 84). The engine's physical ceiling is its own
**`top`** (R1-2: no losses). The engine's EV / C (the MLB formula on the engine's balls) is read beside.

- **T1 (2.4 step 1.1):** mean EV by bat speed (2 mph) × release speed (2 mph), n ≥ 30 a cell, for all balls in play and for
  squared-up balls (EV ≥ 0.8 C, Savant's rule, both sides).
- **T2:** the slope of EV on release speed at fixed bat speed: the pooled within-bat-bin OLS slope (Σ S_xy / Σ S_xx over 2 mph
  bat bins), all balls and squared-up; MLB's beside the engine's `collision × plateShare` (0.205).
- **T3 (the ceiling's shape):** EV's p99 and max by bat-speed bin (2 mph).
- **T4 (H1):** the share of 110+ balls above the ceiling (EV > C on MLB's side, EV > `top` on the engine's); the EV / ceiling
  distribution's upper tail: p99 and **the share ≥ 0.95**; the engine's EV / C beside.
- **T5 (the efficiency benchmark, R1-5):** **eff = EV / C** (the MLB formula on both sides, the same computation), balls in play
  from competitive swings, by pitch type (FF, SI, FC, SL, CU, CH, FS; MLB's ST, SV, KC read beside only), and by release-speed bin
  (2 mph) within a type. **At fixed bat speed** = direct standardization: a type's value = Σ_b w_b × mean(type, b), b = 2 mph bat
  bins 60–86 mph, w_b = MLB's pooled share of competitive balls in play in bin b (renormalized over the bins the type fills with
  n ≥ 30; both sides use the same w). The same standardization gives **EV by type at fixed bat speed** (criterion 3's measure).
  - **The within-type slope:** d eff / d release, pooled within (type × bat bin) cells (Σ S_xy / Σ S_xx), the seven types together
    (and each type beside).
  - **The between-type gap:** standardized eff FF − CH (and every type against FF beside).
- **T6 (H2, the engine only):** the attribution below.

## 4. H1: the ceiling leaks (R1-2)
**H1 holds** if either:
- **(a)** the engine's **noise-free 110+ share** (every logged ball's EV recomputed as `top × Π factors`, i.e. `nEv` = 0, a transform
  on the logged balls: `nEv` feeds only `out.contact.ev` and `mis`, never the launch angle or the spray) is **inside 1.37–1.83**; or
- **(b)** the engine's **share of balls in play with EV / `top` ≥ 0.95** exceeds MLB's share with EV / C ≥ 0.95 by more than
  **2 SE** (SE of the difference = √(SE_engine² + SE_MLB²)).
p99, the 110+-above-ceiling share and the engine's EV / C version are reported beside and decide nothing.

## 5. H2: the pitch-speed share lost in the losses (R1-4, R1-5)
**The attribution (T6).** For each engine ball in play, log eff = log(EV / C) splits exactly into eight terms:
1. **ceil** = log(`top` / C) (the formula's own pitch-speed share and `along`: `collision`'s term);
2. **offLoc** = log(fOff / fOff0) (the off-center loss's location part, `chaseOff × outside`: candidate iv);
3. **offU** = log(fOff0) (the off-center loss without its location part: the where spread through `u = offQ / fair`, `fair`'s narrowing,
   `square`, familiarity, `soft`: candidates i and ii);
4. **bar** = log(fBar) (along the bat: `perFt × inside`, `perMs × tm`, `nBar`: candidate iii in part);
5. **time** = log(fTime) (the timing loss: candidate iii);
6. **loc** = log(fLoc) (`locLoss × away`: candidate iv; 0 at the head while `locLoss` is 0);
7. **depth** = log(dLoss) (the depth's loss through tm: candidate iii);
8. **noise** = log(EV / (EV − nEv)) (the additive noise, and the rounding).
For FF and CH, each term's **standardized difference** Δ_i = Σ_b w_b × (mean_i(FF, b) − mean_i(CH, b)) (section 3's weights); Σ Δ_i
= the engine's standardized Δ log eff (FF − CH). **The selection line** = the unstandardized difference minus the standardized one
(the bat-speed mix each type puts in play), reported with the terms. MLB's **Δ_MLB** = its standardized Δ log eff (FF − CH), the same
computation. **The gap** G = Δ_MLB − Δ_engine. **A term's share** of the gap = −Δ_i / G (for G > 0: a term that holds FF back
relative to CH explains a positive share).
- **H2 holds** if one term's share is **≥ 0.5** (2.4 fork b, as 2.4b defines it). If G ≤ 0 (the engine's FF − CH efficiency is
  already MLB's or above), H2 is false.
- **Which term is M2's (eligibility, pre-set, R1-4):** M2 may be built only if the dominant term is **time, bar or depth** (the
  timing-driven losses: candidate iii). If the dominant term is **offU** (the where spread or `fair`, candidates i and ii: the same
  spread sets whiffs, fouls and K %, `veloSd` fitted to MLB's whiffs), **M2 is not built** and the fork goes to "M1 only, the
  pitch-type order a named limit". If it is **offLoc or loc** (location by type, fitted in R2.3's zone work) or **ceil** or **noise**,
  M2 is not built either, for the same reason (not a pitch-speed loss with an MLB rule to restore), and the term is named.
- Beside (not deciding): the same attribution for SI, FC, SL, CU, FS against CH, and FF against every type.

## 6. MLB's conditional order and criterion 3 (R1-5 part 3, R1-12), written before the engine's numbers are read
Step 1 writes **MLB's conditional order** (standardized EV by type, section 3, with bootstrap SEs) into `out/step1.json` and
`out/step1.md` **first** (`step1.js` computes and writes the MLB part before it reads any engine file). **Criterion 3, as it will be
judged** (if the packet gets that far): for each pair (FF, CH), (FF, FS), (FF, CU), (SI, CH), (SI, FS), (SI, CU) whose MLB difference
is more than 2 SE from 0, the engine's standardized difference has **MLB's sign**; pairs within 2 SE of 0 in MLB are not judged; and
**the engine's FF − CH standardized EV gap is within ±1.5 mph of MLB's**. FC, SL are read beside (no gate). If MLB shows SI or CU
not above CH at fixed bat speed, this wording already covers it (the pair is judged on MLB's sign, or dropped if within 2 SE).

## 7. The counterfactual reach check (R1-1), on the logged balls of 73–75
**The transforms** (applied to every logged fair ball in play; fouls carry the same transforms for the read of fouls' EV only):
- **M1(c), c1b's knee** (2.4b R1-3): EV' = EV for EV ≤ c, c + 0.5 × (EV − c) above, **after** M2. Grid c = 100.0 to 115.0 by 0.5, and
  "none".
- **M2(λ), efficiency moved to MLB's conditional efficiency:** EV' = EV × (1 + λ × (r_{t,b} − 1)), r_{t,b} = MLB's mean eff / the
  engine's mean eff in (type t, 2 mph bat bin b) (competitive balls in play; bins with n < 200 on either side merged with the
  neighbour toward 72 mph until both have 200; balls outside 60–86 mph take the end bin's ratio). λ ∈ {0, 0.25, 0.5, 0.75, 1.0}
  (λ = 1: every type at MLB's efficiency at that bat speed; above 1 is not an MLB number, not tried).
- **Read at every grid point:** `ev_95_105`, `ev_110p`, `maxev_mean` (each hitter-season's max over the transformed balls, 300+
  PA, its mean), R_A (c1b's 54 cells and weights), hard-hit %, barrel %, `gb_ev_95_105`, mean EV by type (standardized).
- **The reach test:** a point **reaches** if `ev_110p` is in 1.37–1.83, `maxev_mean` within 2 mph of MLB's (111.19, c1b's
  `mlb-balls.json`), and `ev_95_105` ≥ **28.5** (not lowered, 5.12). **The best joint point** = among points with `ev_110p` in band and
  `maxev_mean` within 2 mph, the one with the largest `ev_95_105`.
- **Which set the stop reads (pre-set):** the **buildable set** = M1 if H1 holds, plus M2 only if H2 holds with an eligible term
  (section 5). **The reach stop fires** if no point of the buildable set reaches (if only M1 is buildable: the λ = 0 row). The full
  M1 × M2 grid is reported in every case (what would reach), labelled measured-on-transforms, not engine arms (*hypothesis* for
  how the engine would play: a transform moves no fielding, no run).

## 8. Step 1's fork (pre-set; its commit hash quoted in the report)
1. **Neither H1 nor H2 holds** → stop: c2 is a measuring packet (no strike). Report what the decomposition found.
2. **The reach stop fires** (section 7) → stop: a measuring packet (no strike). Report the best point of each set and what would reach
   (a named mechanism, not built).
3. **Otherwise** → step 2 builds the buildable set only (M1 if H1; M2 if H2 with an eligible term), as section 9.
Step 1's fork answer (`out/fork1.md`, `out/step1.json`) is committed and pushed **before any `js/` change**.

## 9. Steps 2 and 3, only if section 8 says build
**The forms in `js/core/pitch.js` and `tune.js`:**
- **M1:** `SWING.knee` = c (absent = off): after the launch angle, ev2 = ev ≤ c ? ev : c + 0.5 × (ev − c); the contact's `ev` and
  `mis` read ev2; a foul's `out.ev` reads the knee of `evOf(0, 0)` (c1b's `proto.js` placement, 2.4b R1-3). Bound c ∈ [100, 115]; also
  ≤ the c that keeps `maxev_mean` within 2 mph (R1-7).
- **M2 (one parameter p):** the named loss's size × (release / 88)^(−p) (the dominant eligible term's loss: `timeLoss`'s term, the
  bar's `perMs × tm` part, or `depthLoss`'s shortfall 1 − dLoss), `SWING.speedComp` = { term, p } (absent = off). Bound p ∈ [0, 3];
  fitted to two numbers (R1-5): MLB's within-type slope and the FF − CH efficiency gap (least squares, each weighted by 1 / its MLB SE).
- **The solve (R1-6):** M1's c, `SWING.bar.pow` and `SWING.collision` together on 73–75 against `ev_110p` (centre 1.60), HR (its band's
  centre) and runs (4.45): the order c → `bar.pow` → `collision`, each a secant step on two arms, iterated until all three are inside
  their bands or four rounds; M2's p fitted first (against the gap) and held. **Stop** (strike 1) if `collision` leaves
  0.114–0.342. Doubles have no lever (reported, not fitted).
- **Second read 97–99** (the solved point and the head): reported, not judged. **The noise check on 79–84** (the unchanged engine, the
  whole pass rule below re-centred on its own six-seed mean, charter 5.6; bands widened by one common factor until it fails at most
  1 in 10; the widened rule written to `out/noise.md` and committed before the judge). **R_A's noise floor:** head on 79–81 against
  head on 82–84, reported. **The judge, once, on 85–90** (the built engine and the head), the six-seed mean.
- **The pass rule (2.4 with 2.4b):** (1) R_A ≤ 60 % of the head's on 85–90; (2) `ev_110p` in 1.37–1.83 and `ev_95_105` ≥ 28.5; (3) section 6's
  criterion 3 (only if M2 is built); (4) `maxev_mean` within 2 mph of MLB's; (5) held: runs 4.3–4.6, HR in band, K %, BB %, doubles,
  triples, GIDP, the earned share, barrel %, hard-hit % at the head's value or moved toward their bands (not broken by more than 2
  pooled SE, c1b's rule), the ledger's EV-based groups not moved away by more than 2 SE. **The fork:** all → ship; 1, 2, 5 but not 3 → ship
  M1 only, the order a named limit; any of 1, 2, 5 fails → strike 1, the engine left at the head.
- **Ship steps:** `calibrate.js --part=fit`, then `calibrate.js`; the batting ladders' Barrel and Raw Power rows and the pitch ladders'
  EV columns; the drift base read on the shipped engine; `test.js`, `gametest.js 1000 7` (the new checksum recorded), `seasontest.js`,
  `boot-check.js`.

## 10. Coupling rows
Every engine arm (the head, and any step-2 arm) as rows through `append.js` (head = `df9ea3d`, checksum 709832db), and the reach
check's transform points as POINT rows of two new emulated levers (`PROTO.c2.knee`, `PROTO.c2.effMLB`) on the EV-based numbers only
(`ev_95_105`, `ev_110p`, `hard_hit_pct`), each marked `approx` with the note "a transform on logged balls, not an engine arm".

## 11. Predictions (before any number)
- **H1:** (a) fails narrowly (c1b's `evSd` sweep implies about 1.9 at `nEv` = 0); (b) holds: the engine's EV / `top` tail is wider than
  MLB's EV / C tail. H1 holds.
- **H2:** the gap G is large (about 5–7 mph of MLB's FF − CH difference); the dominant term is **offU** (the speed-driven where spread),
  so M2 is not eligible, and H2 holds but names a non-buildable term (or fails at 0.5).
- **The reach check:** the buildable set is M1 alone, and its best point gives `ev_95_105` near 24 (c1b's cap curve): **the reach stop
  fires**; c2 ends as a measuring packet. M1 + M2(1) together reaches `ev_95_105` of about 26–27, still short of 28.5 (R1-1's arithmetic).
- **Main risk:** the engine's top-of-distribution and the efficiency tables are thin above 84 mph of bat speed, so the M2 ratios at the
  ends rest on merged bins.
