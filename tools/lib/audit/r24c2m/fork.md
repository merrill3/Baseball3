# R2.4c2m: the swing ceiling's spread and the joint reach (goal A; measure only); the rules, written before any number

The packet: `docs/overhaul/phase2-r24.md` 2.4c with 2.4d (2.4d overrides). Branch `claude/r24c2m-spread` from
`claude/optimistic-rubin-5osy34`. Every choice here is **Claude's default** unless it quotes the packet. Nothing new has been
run when this is committed. Quoted without a run: c1b's `head.json` (R_A cells), c2's published numbers (`state.md` 403).
Ships nothing: `js/` and `tune.js` are not touched. Tools only, `tools/lib/audit/r24c2m/`; reused unchanged: `r24c2/` (`proto.js`,
`run.js`, `check.js`, `ev.js`), `r24c1b/` (`balls.js`'s histogram and bands, `out/head.json`, `out/mlb-balls.json`).

## 1. Seeds, downloads, the re-run (2.4d R1-3)
- **Seeds 73, 74, 75 only** (the search seeds; every "reaches" is a read on them, labelled so; the test is c2b's on 97–99). 79–99 not read.
  Engine seeds stay numeric; no Speed job runs, so no seed string is used.
- **MLB:** audit cache v2 (`runbook.md`), downloaded with `gh api ... releases/tags/audit-cache-v2` to `/root/b3-audit/cache` (outside the repo).
- **Head re-run:** `node tools/lib/audit/r24c2/run.js head SEED DIR` for 73, 74, 75 (c2's runner and patched `pitch.js`, unchanged, so no
  new random draw). **No new logging field** (Claude's default): 2.4d R1-2 made T1 a factor transform, and the extra fields it lists
  (`inside`, `nBar`, `swingPath`, ...) were only for a real timing rescale, which is not run. The parts logged are enough: top, along,
  fOff, fOff0, fBar, fTime, fLoc, dLoss, nEv, u, fair, tm, outside. Part 1 needs every swing's bat speed and outcome, which the
  engine cache already has (`swing`, `bat_speed`, `description`, as `ev.js` reads them).
- **The runner check, before any log is read:** `r24c2/check.js` against c1b's head line (`r24c1b/out/arms/head/s<seed>.line.json`, every
  value equal), parity, `checks` 0, every contact matched, `top × Π factors + nEv` = EV for all but 0.1 % of contacts. If it fails, nothing else runs.

## 2. Ball sets and definitions (c2's, unchanged)
Ball in play = type X, not a bunt, with EV, LA, bat speed and release speed. **Competitive swings** = c1b's filter per hitter-season (top
90 % of swings by bat speed, plus every swing ≥ 60 mph with contact ≥ 90 mph), both sides. **C** = 1.23 × bat + 0.23 × release (both sides,
the MLB formula). Targets: `ev_95_105` and `ev_110p` on all balls in play, `maxev_mean` (hitters' season maxima, 300+ PA, MLB 111.19),
R_A (c1b's 54 cells), hard-hit %, barrel %, mean EV; FF − CH at fixed bat speed (c2's standardization: MLB's competitive bat-speed mix, 2 mph
bins 60–86, n ≥ 30). MLB = 2024–26 pooled; engine = 73–75 pooled; bootstrap by hitter-season within season/seed, 200 draws, c1b's rule.

## 3. R_A's floor, printed first (2.4d R1-1; *derived*, from `head.json`'s 54 cells)
R_A of the head = 2,984. Setting every cell at EV ≥ 95 (k mod 15 ≥ 10) to zero error leaves **2,053 = 69 % of the head**, because 69 % of
R_A sits below 95 mph (grounders 75–95, fly balls 85–95). **R_A is therefore not a reach gate**: it is reported beside every point, with
this floor. A top-end transform cannot take it below 69 %; the 75–95 pile-up is its own finding for c3 and the owner. Which of T1's effects
touches the 75–95 cells is read, not assumed (T1 acts on every ball, but only through three factors).

## 4. Part 1: variance components of C (balls in play; both sides; *measured*)
**Sets** (competitive filter on each): S = all tracked swings with a bat speed (not bunts); K = contact (fair or foul); P = balls in play.
**Unit:** hitter-seasons with **≥ 300 tracked swings** (MLB: a season; engine: a seed's season). **Components**, for a set Q with bat speed
b and hitter-season means m_h: between-hitter variance = Σ n_h (m_h − m)² / N; within-hitter variance = Σ (b − m_h)² / N (n-weighted;
sampling noise in m_h is reported: between's expected sampling part σ_w² / n̄). Reported in mph SD and in C (× 1.23).
1. **Bat speed, per set** (S, K, P): the 2 mph distribution; mean; total, between and within SD. **Within-hitter SD with and without the
   competitive cut** (R1-7c). MLB's within-hitter SD is an **upper bound** on the true spread (Statcast's tracking error adds variance the engine's
   exact bat speeds lack, R1-7b). **Coverage:** MLB's share of swings with a bat speed, by `description` and year (R1-7a); the engine's.
2. **Contact rate** (contact per swing, and ball-in-play per swing) by swing bat speed (2 mph bins), absolute and within hitter (bat − the
   hitter-season mean, 2 mph bins).
3. **Release speed** of balls in play by pitch type (mean, SD, share) and the **variance of C on P** split as Var(C) = 1.23² Var(bat) +
   0.23² Var(rel) + 2 × 1.23 × 0.23 Cov(bat, rel): the bat part's between / within, the pitch part, the covariance.
4. **The attribution (pre-set).** The gap ΔVar = Var_MLB(C | P) − Var_eng(C | P), in four components: **(a) between-hitter** (Δ of 1.23² ×
   between-hitter var of bat on **S**, the swings: free of contact selection and, being a variance of means, of tracking noise); **(b) within-
   hitter** on S (same, within; MLB's an upper bound); **(c) contact selection** = (ΔVar of the bat part on P) − (on S), the part of the gap that
   opens between swings and balls in play; **(d) pitch** = Δ of the release part plus the covariance. Reported with each side's
   `P(C ≥ 115)` and `P(105 ≤ C < 110)` (c2: 12.2 vs 16.2; 36.0 vs 30.7) and a **counterfactual (labelled, not an arm)**: the engine's hitter-
   season means rescaled about their grand mean to MLB's between-hitter SD (a), its within deviations rescaled to MLB's within SD (b), and
   both, on `P(C ≥ 115)` and `ev_95_105`'s weighting; how much of the C ≥ 115 gap each closes.
   **A "narrower" conclusion is named only if (a), the between-hitter spread, shows it** (R1-7). **A key is "named" only if it maps to exactly
   one component** (`BAT.batSd`, `SWING.batCap`, `SWING.speedCost`, `effort`: within-hitter; the ratings' bat speed: between-hitter; none is
   a pitch key); **no key arm is run** (a c2b step). Candidates' lines are *hypotheses* read off which component carries the gap.
5. c2 already shows (R1-9) that at fixed bat speed the engine's top is not narrower (p99 1–3 mph above MLB's): part 1 therefore looks at the
   hitters' spread and contact selection first. Read, not assumed.

## 5. Part 2: the T1 × T3 grid on the logged balls (all *transforms on logged balls*, not engine arms)
**T1, a factor transform, not a timing change** (2.4d R1-2; written beside every T1 number). Balls in play only (X). Release-speed bins of
2 mph (bins under 200 balls merged toward the league-mean bin); for each factor f ∈ {dLoss, fTime, fBar} and bin b, m_b = the bin's mean of
log f, m_ref = the bin holding the league-mean release speed. Each ball's factor becomes f^p_b with p_b = (1 − λ) + λ × m_ref / m_b
(so the bin's mean log factor moves a share λ of the way to the reference bin's), p_b clamped to [0.25, 4]; where |m_b| < 0.003 or its sign
differs from m_ref's, p_b = 1 (no change; the count of such bin-factors is reported). EV' = top × fOff × fBar' × fTime' × fLoc × dLoss' + nEv.
λ ∈ {0, 0.25, 0.5, 0.75, 1}. It does **not** change which swings make contact, the whiff / foul / fair call, the quality map or the launch angle
(it cannot: `tm` also sets whiffs, `radius`, `fair` and `core`; `fBar` needs `inside` and `nBar`, `dLoss` needs the swing path).
**T2 is dropped** (c2's `diag.md`: a soft ceiling on EV / `top` gives at most 26.5; `top` is not a ceiling where dLoss > 1).
**T3, the swing's bat speed reweighted** (2.4d R1-4), 2 mph bins, **within pitch type** (FF, SI, FC, SL, CU, CH, FS, other) and inside the
competitive filter: a ball in (type t, bin b) gets weight w = (q_MLB(b | t) / q_eng(b | t))^μ, then renormalized so each type's weight sum is
unchanged (type shares and the standardized FF − CH are unchanged by construction: stated, not read). q = shares of competitive balls in play
over bins 60–86 (bins below 60 or above 86 join the end bins); a bin with fewer than 30 balls on either side joins its neighbour toward 72;
weights capped to [0.2, 5]. **μ ∈ {0, 0.25, 0.5, 0.75, 1}**; μ = 1 is "the engine's bat-speed mix is MLB's" (an **upper bound on a *mix***,
not on a mechanism: it moves hitters, selection and counts together). `maxev_mean` under T3 is the **unweighted** value (a max is support,
not weight), so it is the T1 value; stated beside every T3 number. Weighted reads: `ev_95_105`, `ev_110p`, hard-hit, barrel, mean EV, R_A's
histogram (the cells' shares are weighted shares; R_A is reported, section 3).
**The grid:** λ × μ, 25 points. **Read at every point:** `ev_95_105`, `ev_110p`, `maxev_mean`, R_A (and as a % of the head, beside the floor),
hard-hit %, barrel %, mean EV, FF − CH at fixed bat speed (T1 moves it; T3 does not).
**The reach rule** (2.4d R1-1): a point **reaches** if `ev_95_105` ≥ **28.5** (not lowered), `ev_110p` in **1.37–1.83**, and `maxev_mean`
within 2 mph of MLB's (111.19). R_A is **not** a gate. **Smallest reaching T3:** among reaching points, the smallest μ (with T1 at its best λ,
i.e. every λ is tried and the smallest μ over them is quoted, with the λ), and the same as the share of the bat-mix gap closed (the shift in
`P(C ≥ 115)` as a share of the engine-to-MLB difference).
**Side read, not in the fork** (Claude's default, because T2's absence means `ev_110p` cannot come down inside the grid, and the owner will
ask what a ceiling adds): the same grid with c1b's knee after T1 and T3 (EV' = c + 0.5 (EV − c) above c; c = none, 100–115 by 0.5), best reaching
point per (λ, μ). Labelled a side read; the branch below reads the pre-set grid.
**Read and report:** the efficiency distribution (EV / C in 0.1 bins, competitive balls in play) at the best reaching point or the nearest one
(none: λ = 1, μ = 1); doubles and HR through the transforms are **not replayed** (a transform moves no ball's flight): *hypothesis*, estimated
from each ball's c1b cell rate (`out/head.json`'s per-cell hit rates where present) and labelled so. Coupling rows only if a lever point is added.

## 6. The fork (2.4d R1-8, R1-10; terminal)
Report the **smallest T3 share at which a point reaches** (T1 at its best), and read:
- **(i) T1 alone (μ = 0) reaches** → c2b builds T1's mechanism (strike 1).
- **(ii) Reaching needs μ > 0, and part 1's (a) carries ≥ 50 % of ΔVar(C)** (the between-hitter spread) → goal A's 95–105 moves to **R2.4c
  (generation: the talent's tails)**; c2b ships T1's bug fix now, gated on the pitch-type order, MLB's +0.21 slope, 110+ and `maxev_mean`.
- **(iii) Anything else, including no reach** → the owner gets two choices: ship the bug fix alone (as in ii), or close goal A. No further
  measuring packet.
Because T2 is dropped, `ev_110p` cannot reach its band inside the grid unless T1 or T3 lowers it; if the grid then has no reaching point the
answer is (iii) and the side read says what a knee would add. This is stated before any number, so the branch is not read back from it.
Every "reaches" is *a read on the search seeds 73–75*, not a result on a judge.

## 7. Gates
`js/` and `tune.js` unchanged (`git diff` against the base); `node tools/test.js` all tests passed; `node tools/gametest.js 1000 7` checksum
**709832db**; `fork.md` committed before the first `out/` file; seeds 73–75 only; commit and push after every step; report `state.md` **405**.
