# R2.4c1b: the contact's shape, three mechanisms measured; the rules, written before any number

The packet: `docs/overhaul/phase2-r24.md` 2.3, with 2.3a's fixes (they override 2.3 where they differ). Measuring only: every
key and every prototype is set in its own sandbox (the arm runner below, through `engine.js`'s `exportSeasons` hook, and in the
Speed job's own `loadCore()`); `js/` and `tune.js` end unchanged. Every choice here is **Claude's default** unless it quotes the
packet. Written after the c1 head's one timing run (seed 73 through c1's `run.js`: the same league line and parity as c1's, 80 s),
and before any c1b number exists. Branch `claude/r24c1b-shape`, from `claude/optimistic-rubin-5osy34` at `b92debc`.

Reused from c1 (`tools/lib/audit/r24c1/`): `arms.js` (its 18 levers, for the joint arm only if needed), `measure.js` (every c1
measure, held number and read-beside column, unchanged), `bands.json` (c1's bands, unchanged), the ledger through
`runledger.js` against cache v2, the Speed job's form (`speed.js`), the bootstrap by batter-season, the decidability rule and the
pooled paired SE (c1 `fork.md` 4 and 7). New here: `run.js` (the c1b arm runner), `proto.js` (the patched `pitch.js` and the
part C template hooks), `balls.js` (the new ball-level reader, both sides), `speed.js` (c1b's game strings), `batch.js`.

## 1. Seeds and seed strings (charter 5.13; R1-15, R1-17)
- **Fit / sweep seeds: 73, 74, 75.** Every key's arms, every prototype's parameter and every choice of variant are made on these
  only. A season cache is one season of the league made from the plain seed (it has to be, for the parity check), year 2027.
- **91, 92, 93: read once per part and once for the joint arm**, every number from them labelled **"second use of 91–93"** (c1's
  confirm arm read them first). A part's 91–93 read is **one batch fixed before it runs** (section 9 names each batch's members:
  the head, the part's best key point if one reaches on 73–75, the part's fitted prototype); no arm is added to a part's batch
  after any of its 91–93 numbers is read, and no choice is re-made from them.
- **Never read: 79–90** (c2's noise 79–84 and judge 85–90). The reshuffle seeds 64–69 feed nothing.
- **Speed job game strings (new prefix):** `c1b-s<seed>-L<Speed>:<n>`, n = 0 … 999, Speed 30 / 50 / 70. No earlier packet used
  `c1b-` (grep, before the first run). **No c1 run is reused** (R1-17): the head is re-run through c1b's patched runner on 73–75
  and 91–93 (its seasons are the same games as c1's head if the runner check holds; the ball-level reads below need them anyway).

## 2. The runner and its check (R1-10, R1-17, R1-26)
- `run.js ARM SEED OUT`: one arm, one season through `exportSeasons`. In the export's sandbox it (1) re-evaluates **a patched copy
  of `js/core/pitch.js`** (the file on disk is never changed; the copy runs in the sandbox's realm through `B3.pitch.resolve`'s own
  `Function`, as R2.3j3c's `tweak.js`) whose prototype terms read `B3.tune._c1b` and are **off when it is absent**; (2) sets the arm's
  keys on `B3.tune`; (3) installs part C's template hooks (off unless the arm names one); (4) records, read-only, one line per ball
  in play (the fielded angle, the first-touch fielder and point, the fielder's start, the ball's height crossing the middle
  infielders' depth, the hang time, the contact's `mis`) and per contact (fouls included: exit speed, LA, spray, swing bat speed);
  (5) the league line (`tools/lib/leagueline.js`) and parity, as c1's `run.js`. No wrapper draws a random number.
- **The patch** (the source at the `ev` and `sp` lines): after `const la = …;` the line `const ev2 = A(ev, la)`; the contact's `ev`
  and its `mis` (`1 − ev2 / top`) read `ev2`; the foul's `out.ev` reads `A(evOf(0, 0), null)`; the grounder spray term changes
  `pull` to `pull2 = pull − Bshift(ev2, la)` before `sp` (so before the fair test `|sp| > foulLine`), and the contact's `pull` reads
  `pull2`. With `_c1b` absent, `A` returns its input and `Bshift` returns 0.
- **The runner check (before any arm):** the head through the patched path on seed 73 reproduces c1's head league line for seed 73
  (`r24c1/out/arms/head/s73.line.json`, every value equal) and the parity line (cache runs, PA, K, BB equal the season's); every
  season's `checks` 0. If it fails, nothing else runs.

## 3. Bands, noise, decidability (shared by the three parts; R1-4, R1-13, R1-14)
- **MLB side:** cache v2, 2024 / 2025 / 2026, each measure by season and pooled. **Band** = the three seasons' range, widened to the
  pooled value ± its bootstrap SE where the range is narrower; bootstrap: batter-seasons resampled within each season, 200 draws
  (c1's rule). c1's own targets keep c1's bands (`bands.json`); the new measures' bands are made by `balls.js` the same way.
  Held numbers' bands: c1's (`bands.json`: runs 4.3–4.6, HR, K %, BB %, doubles, triples, GIDP); **the earned share's band:
  .905–.925** (DESIGN.md 7's errors row; cache v2 has no earned runs).
- **Engine SE at this N, step 2:** the larger of the head's three-seed SD / √3 and the binomial (or bootstrap) SE of its pooled value.
  **Under-powered** if the band's half-width < 2 SE; an under-powered target forks on its **effect size ≥ 80 % of its miss**
  ((arm − head) / (centre − head) ≥ 0.8) with the held numbers not worse, not on its band (R1-13).
- **Pooled paired SE (R1-14):** per arm and seed d = arm − head (common random numbers: the same league and game seeds); for each
  measure the variance of d about its arm's mean is pooled over **all c1b single arms** (part A's key arms and prototype grid
  arms, part C's key arms on both bases; df = Σ (3 − 1), stated in the report). Until that pool exists (during part A's own sweep),
  differences are called **"unscaled"**. SE of a three-seed mean difference = √(pooled variance / 3).
- **Held** (2.3; c1's rule, R1-14): runs, HR, K %, BB %, doubles, triples, GIDP, the earned share. A held number is **held** when it
  ends inside its band, or at the head's value, or moved toward its band; it **breaks** when it ends outside its band and moved
  away from it (or out of it) by more than 2 pooled SE. "Not worse" = not broken.
- **One key a target (R1-20, 5.7):** the smallest set that reaches a target; one key a target; a prototype competes on the same rule
  (a key that reaches beats a prototype; of two that reach, the one with the smaller held-number cost, in summed |std. move|).

## 4. Part A: the exit-speed tails
### 4.1 Measures (`balls.js`, both sides)
- **Ball in play:** type X, not a bunt, with an exit speed and a launch angle (c1's definition). **Shares are % of all balls in play.**
- **The histogram `evh`** (the fit's target): exit speed in bins **< 50, 50–55, 55–60, …, 110–115, 115+** (15 bins) × LA group
  **< 10, 10–25, 25–50, 50+** (4): 60 cells, each a % of balls in play. Each cell's band by section 3's rule.
- **The headline targets (the fork reads these): `ev_95_105`** (% of balls in play at 95 ≤ EV < 105, all LA) and **`ev_110p`** (% at
  110+, all LA); c1's **`gb_ev_95_105`** (% of fair, its own band) read with them.
- **The residual (R1-4):** R_A = Σ over the 60 cells ((engine − centre) / w)², w = max(half-width, 2 × the head's engine SE in that
  cell), fixed at step 2 from the head's read on 73–75, before any sweep arm. Cells where MLB's pooled share is under 0.05 % are left
  out; cells whose half-width < 2 SE are marked under-powered (they enter at the wider w). Never fitted on two shares alone.
- **Bat speed, like for like (R1-3):** swings (both sides) = pitches with a swing and a bat speed, bunts out; **competitive swings**
  = a batter-season's top 90 % of swings by bat speed, plus every swing ≥ 60 mph that made contact at ≥ 90 mph (Savant's rule as
  published; the same filter on both sides). **Terciles:** hitter-season mean bat speed over competitive swings, hitters with 100+
  competitive swings; cut points = MLB's pooled 2024–26 hitter-season terciles, applied to the engine's hitter-season means.
  Per tercile: the EV histogram over bins < 80, 80–95, 95–105, 105–110, 110+ (% of that tercile's balls in play), both sides.
  **Swing-level:** exit speed on contact by the swing's bat speed in 2 mph bins (competitive swings with a ball in play): mean EV,
  % at 95–105, % at 110+, both sides. These are reads (they place a tail in the hitters or in the contact), not targets.
- **Read beside (R1-18):** mean EV; hard-hit % (95+); barrel % (Savant's barrel: EV ≥ 98 with LA in its sliding window, 26–30° at 98
  mph widening 2–3° a mph to 8–50° at 116); squared-up % (EV ≥ 0.8 × (1.23 bat speed + 0.23 pitch speed), per contact, fouls in, as
  Savant counts); max EV per hitter-season (300+ PA, its mean); EV by pitch type; the engine's `mis` (mean, and its share ≥ 0.3);
  fouls' exit speeds (mean, % 95+); `weakfb_hit` and `bloop_hit` (c1's, cut fixed at 102.6); every EV-based ledger group (c1's four
  conversion groups). The batting ladders' Barrel and Raw Power rows (`batladder.js`) are read on the part's chosen arm only if
  one ladder run costs under 15 minutes; otherwise named as c2's refit job (a contraction changes every hitter's ladder).

### 4.2 The keys (R1-7, R1-8; namespace, head, arms, bound source)
Arms on 73–75 at both ends of each bound (one arm for `locLoss`, whose low end is the head).
| key | head | low / high arm | bound source |
|---|---|---|---|
| `SWING.batSd` | 3.8 | 1.9 / 5.7 | fitted (step 1.5, the fast-swing share, swings 75+ mph about 19 %): arms at ±50 %; read the competitive swings' 75+ share beside |
| `SWING.collision` | 0.2277 | 0.11385 / 0.34155 | fitted by runs holds (R2.3d2): arms ±50 %; its solve range is where runs stay in 4.3–4.6 |
| `SWING.offLoss` | 0.34 | 0.17 / 0.51 | fitted by runs holds (R2.3f2): as `collision` |
| `SWING.offPow` | 2.25 | 1.125 / 3.375 | fitted (R2.2d: HR 1.07–1.21 with AVG near .245): arms ±50 %; solve range where HR stays in its band |
| `SWING.timeLoss` | 0.245 | 0.1225 / 0.3675 | free (step 1.5; no current fitted number): ±50 % |
| `SWING.evSd` | 2.5 | 1.25 / 3.75 | fitted (Session 21: the EV 10th–90th percentiles): arms ±50 %; those percentiles read beside |
| `SWING.batCap` | 2.5 | 1.25 / 3.75 | fitted (R2.2b: MLB's swing-z tail, p99 2.45): arms ±50 %; the competitive swings' z p99 read beside |
| `SWING.bar.loss` | 0.135 | 0.0675 / 0.2025 | fitted by a runs hold (R2.2b): as `collision` |
| `SWING.bar.pow` | 1.8 | 0.9 / 2.7 | fitted (Session 23's Nelder-Mead on the 64 EV × LA cells): arms ±50 % |
| `SWING.locLoss` | 0 | — / 0.02 | head 0, so ±50 % has no range: absolute 0 → 0.02 a foot (R1-7; 0.02 is about Session 23's fitted scale for a foot off the edge, before it was zeroed) |
| `PIT.soft` | 0.89 | 0.445 / 1.335 | fitted (R2.2d2: runs and AVG): as `collision` |
**11 keys, 21 arms.** Per arm: three seasons (73–75), the ledger, c1's measures, `balls.js`.

### 4.3 The prototype (R1-9, R1-21; in `proto.js`, the patched `ev2 = A(ev, la)`)
- **Primary, a mean-preserving contraction `pA@k`:** EV' = m_g + k (EV − m_g), g = the ball's LA group (< 10, 10–25, 25–50, 50+),
  m_g = **the head's mean EV in that group on 73–75** (constants taken from the head's step-2 read, written into
  `out/protoA-means.json` before the first prototype arm); a foul (no LA) uses m_all, the head's mean over all balls in play.
  One parameter, **k ∈ [0.75, 1.0]**; grid **k = 0.80, 0.85, 0.90, 0.95** (4 arms).
- **Contrast, a top-only cap `pAcap@c`:** EV' = EV for EV ≤ c, c + 0.5 (EV − c) above. One parameter, **c ∈ [100, 115]**; grid
  **c = 100, 105, 110** (3 arms).
- **The fit:** on 73–75 only, the grid point with the smallest R_A for each form; then **one refined point** for the better form,
  by a parabola through that point and its two neighbours on the grid (clipped to the bound), run as an arm. The chosen point is the
  smallest-R_A arm of all run. "Mean-preserving or top-only" stays **open until the key sweep is read** (R1-21): written in the
  report as measured only after both forms' grids are run.
- **The runs hold (written now, for the architect's main risk):** if the chosen prototype point breaks runs (or HR) while it
  reaches its targets, **one companion arm** adds `SWING.collision` (its fitted number is runs) at the value that brings runs back
  to the head's level by the collision arms' linear per-unit effect; the companion is the part's prototype candidate from then on
  (its R_A and held numbers read as for any arm). No other companion is allowed.

### 4.4 Part A's fork (decidability line written at step 2, before the sweep)
- **A key reaches** if, at a point inside its solve range (linear in the key's two arms; read on 73–75), `ev_95_105` and `ev_110p`
  are inside their bands (or, under-powered, effect ≥ 80 %), R_A falls by at least half from the head's, and no held number breaks.
  The best reaching key (one key; R1-20) is confirmed as one arm at that point on 73–75 before the 91–93 batch.
- **The 91–93 batch for A:** the head, the best reaching key's point (if any), the chosen prototype point (with its companion if
  section 4.3 added one). **(i)** the key reaches on 91–93 (the same test) → c2 fits that key; **(ii)** else the prototype reaches on
  91–93 → c2 builds that mechanism; **(iii)** neither → a named limit. **A's chosen arm** (the base for B and C) = the arm of the
  branch's reading ((i) the key, (ii) the prototype); in (iii), the arm with the smaller R_A on 73–75 among the two, labelled
  "not reaching" (B and C still need an EV base; the joint arm leaves A out, R1-16).

## 5. Part B: grounders' spray by exit speed
### 5.1 Measures
- **The by-speed table `gbsp` (the fit's target, R1-1, R1-2):** grounders (LA < 10) in 5 mph bins (< 55, 55–60, …, 105–110, 110+:
  13 bins) pulled (> 15° toward the batter's pull side) / center / opposite (< −15°), **% of the bin's fair grounders** (|angle| ≤ 45),
  both sides; MLB's angle `hc_x`/`hc_y`, the engine's fielded angle (c1's measure: within 0.1 of `sp`); and by LA within grounders
  (< −10, −10–0, 0–10), the same three shares (read). Each (bin × share) cell's band by section 3's rule.
- **The pooled read:** c1's `gb_pull` / `gb_ctr` / `gb_opp` (% of fair balls, c1's bands): the three numbers the fork reads.
- **The residual:** R_B = Σ over the 13 bins and the pull and opposite shares ((engine − centre) / w)², w as R_A's, fixed at
  step 2 (the head's read). (Center = 100 − pull − opposite, so it adds nothing.)
- **Read beside (R1-18):** `babip_gb`, runs, double plays and GIDP (and DP by route: 6-4-3 / 4-6-3 against 5-4-3, from the log's
  fielders where the engine records them; MLB's not), the fair / foul split of grounders at the lines, pitches per PA, the foul share,
  K %, errors and ROE, infield hits (`speed.js`: level and Speed slope), the ledger's grounder groups (soft and hard grounders).

### 5.2 The prototype (the only form; 2.3a R1-1)
- **`pB@s1,s2,s3`, a target-share map:** a grounder's pull shift (degrees toward the pull side) as a function of its exit speed
  (after A, `ev2`): knots at **60, 85, 110 mph** with values s1, s2, s3, linear between, flat below 60 and above 110; applied only
  when LA < 10, before the fair test (section 2). Positive below about 90, negative above 100 is the expected shape, not imposed.
  **Bounds: each s ∈ [−30°, +30°]** (about the head's grounders' spray spread; no larger shift is physical for a bat's angle).
- **The fit (on A's chosen arm, 73–75):** the arm's recorded contacts give each grounder's EV, LA, spray and fair test; a shift by
  s(EV) is applied to them **offline** and the bin table re-counted (fair test included: a ball pushed past 45° becomes a foul and
  leaves the fair base), and (s1, s2, s3) minimise R_B over the box (a grid at 2° then a local refinement). This is the model; the
  fitted map is then **run as an arm** on 73–75 (A's chosen arm + `pB`) and its measured R_B and the pooled reads are what count
  (the offline model ignores the fouls' second pitch and the fielding; the arm doesn't). If the arm's measured R_B is above the
  model's by more than half the head's, **one refit** from the arm's own contacts and a second arm; the better arm is B's point.
- **No key is swept in B** (c1's sweep already read every spray key's reach on the grounders, `state.md` 394: none reaches without
  K %; 2.3 names the prototype only). B's branch (i) is therefore empty by design; c1's reading stands for the keys.

### 5.3 Part B's fork
- **The prototype reaches** if, on the arm, `gb_pull`, `gb_ctr`, `gb_opp` are inside their bands (under-powered: effect ≥ 80 %), R_B
  falls by at least half from A's base arm's, and no held number breaks (K % and GIDP are already outside on fresh seeds: never worse).
- **The 91–93 batch for B:** B's arm (A's chosen arm + `pB`) on 91–93, against A's chosen arm on 91–93 (from A's batch) and the
  head. **(ii)** the prototype reaches on 91–93 → c2 builds the map; **(iii)** it doesn't → a named limit. B's paired effect for
  the joint prediction = (A + B) − A.

## 6. Part C: liners' catch
### 6.1 Part 1 measures (both sides, R1-5, R1-6)
- **Liners = the LA band 10 ≤ LA < 25 on both sides** (not Statcast's `bb_type`). **Level target: c1's `babip_ld`** (hits / non-HR
  balls in play in the band; c1's band .624–.629).
- **The cell table `ldc` (the MLB-against-head target):** liners' hit rate by exit speed (< 80, 80–90, 90–95, 95–100, 100–105,
  105–110, 110+) × direction (pull / center / opposite, ±15°, the fielded angle as section 5) cell; and by `hit_distance_sc` in
  30 ft bins where it is present on both sides (MLB's column; the engine's is blank in the cache, so the runner writes the flight's
  landing distance into its side file; read only, labelled "definitions differ: Savant's projected distance against the engine's
  landing point"). **The residual R_C** = Σ over the 21 cells ((engine − centre) / w)², w as R_A's.
- **Engine-only description (not targets; labelled so):** for each engine liner, the first touch (`catch` or `field` event): the
  fielder (infield P C 1B 2B 3B SS or outfield), the touch point's distance against that fielder's start distance (**in front** if
  nearer home than the start by more than 5 ft, **behind** if farther by more than 5 ft, else at); the ball's height where its path
  crosses the mean start distance of the 2B and SS (**over the infield** if above `BALL.reach`, 8.3 ft); the hang time; out or hit.
- **Co-targets (R1-11; not held):** the ledger's hard fly balls group `lg_hard_fb` (already −0.138: too many outs) and doubles.

### 6.2 The map from part 1's pattern to the action (R1-19; written now)
**The excess:** in each `ldc` cell, excess = n_head × (rate_head − rate_MLB), on the arm part C reads first (the head; and A's chosen
arm, read beside); cells with excess ≤ 0 add nothing. Each positive cell's excess is split over **its hits** by their engine-only
category, in proportion: **(a) over the infield** (the hit's height > 8.3 ft crossing the middle infielders' depth, and not touched
by an infielder; 8.3–9.8 ft, amendment 1), **(b) infield** (first touched by an infielder), **(c) outfield in front**, **(d) outfield behind** (the
outfield touch "at" goes half to each), **(e) at 105+ mph** (the cell's EV ≥ 105, whatever its category, counted first).
**The row chosen:** if (e) holds ≥ 50 % of the total excess → **row E: A's tail, no C work** (C's sweep still runs on A's arm, as
2.3a asks, to read whether the excess is gone). Otherwise the row with the largest share among (a)–(d); **a second row** also if its
share is ≥ 30 % of the total. At most two rows.
| row | pattern | keys swept (each on the head **and** on A's chosen arm) | prototype template (only if no key reaches), parameter, bound |
|---|---|---|---|
| A over | hits over the infield above 8.3 ft | `BALL.reach` (8.3: arms 6.8 / 9.8 ft; fitted on real balls in Session 21; ±1.5 ft, a reach-and-jump range, as ±50 % of a height is not physical), `BALL.diveReach` (4: 2 / 6, free ±50 %) | `tC_reachLD@h`: an infielder's catch height on a liner (LA 10–25) = 8.3 + h, **h ∈ [0, 1.5] ft** |
| B infield | first touched by an infielder | `infReact` (c1's: the four infielders' `POS[…][0]` × f, 0.5 / 1.5), `FLD.first` (1: 0.5 / 1.5, ±50 %), `BALL.diveReach` | `tC_infLD@f`: an infielder's first step on a liner × f, **f ∈ [0.5, 1.0]** |
| C front | outfield touches in front of the start | `ofReact` (`POS[LF, CF, RF][0]` × f, 0.5 / 1.5; fitted with the doubles, Session 66: doubles read beside), `FLD.route` (0.915: 0.83 / 1.0; the cap 1.0 is physical, the low end symmetric to it), `BALL.catchAt` (0.045: 0.0225 / 0.0675, ±50 %) | `tC_ofLD@f`: an outfielder's first step on a liner × f, **f ∈ [0.6, 1.0]** (fly balls untouched, so the hard fly balls aren't caught more) |
| D behind | outfield touches behind the start | `ofDeep` (c1's: s 0.5 / 1.5 on `BALL.ofDeep` and `grassOn`), `FLD.route`, `BALL.catchSd` (0.09: 0.045 / 0.135, ±50 %) | `tC_backLD@f`: an outfielder's running speed on a liner hit behind the start × f, **f ∈ [1.0, 1.15]** |
| E tail | ≥ 50 % at 105+ mph | none (A's tail) | none |
- **The mid-packet commit** (after part 1's numbers, before part 2's first number) only **picks the row(s)** by this rule and fills in
  the arms' parameter names; its commit hash is quoted in the report before part 2's first number.
- A template is a hook in the sandbox's `B3.ball` (in `proto.js`): for the play's contact with 10 ≤ LA < 25 only, it scales the named
  fielders' value in the defense table the play builds, then restores it; it draws nothing. Its parameter is fitted on 73–75 on A's
  chosen arm (grid of three values in its bound, then the best), as one arm each.

### 6.3 Part C's fork
- **A key reaches** if, on 73–75 at a point inside its range (linear in its arms), `babip_ld` is inside its band (under-powered:
  effect ≥ 80 % of its miss) **and** `lg_hard_fb` does not move away from its band by more than 2 SE **and** doubles don't move
  away from their band by more than 2 SE, with the held numbers not broken. Read **on A's chosen arm** (C's paired effect for the
  joint = (A + C) − A); the head-base arms are read beside (they show how much of C's excess A's arm already took).
- **The 91–93 batch for C:** the best reaching key's point on A's chosen arm (if any), the fitted template (if no key reaches on
  73–75 and the row has one), A's chosen arm on 91–93 (from A's batch). **(i)** the key reaches on 91–93 → c2 fits that key;
  **(ii)** the template reaches → c2 builds it; **(iii)** neither → a named limit (row E counts here: the excess left after A's
  arm is named, and the limit says whether A's tail took it).

## 7. The joint check (R1-16)
- **The joint arm:** A's chosen key or prototype + B's map + C's key or template (each part in branch (i) or (ii)); **a part in
  branch (iii) is left out.** Run on 73–75 and on 91–93 (second use), with the ledger and the Speed job.
- **The targets (nine):** `ev_95_105`, `ev_110p`, `gb_ev_95_105`, `gb_pull`, `gb_ctr`, `gb_opp`, `babip_ld`, `lg_liners`,
  `lg_hard_fb` (a part left out drops its own from the list).
- **The prediction:** head + ΔA + ΔB|A + ΔC|A, each Δ the part's paired effect on **73–75** (A: A's arm − head; B: (A + B) − A;
  C: (A + C) − A); on 91–93 the prediction is the head on 91–93 + those 73–75 deltas.
- **The joint's SE:** the larger of the pooled paired SE (section 3) and the joint arm's own three-seed SD of (joint − head) / √3.
- **"Adds"** if at most one target in six misses its prediction by > 2 SE (nine targets: at most one; six or fewer: at most one)
  **and** the held numbers aren't worse (none broken) — read on 91–93; 73–75 reported beside. Otherwise **"does not add"**: c2 is
  planned from the joint arm, not the parts.

## 8. What else every arm reads (R1-18, 2.3's read-and-report)
c1's full set (`measure.js`): every c1 target, the held numbers, AVG, OBP, SLG, BABIP, pitches per PA, the foul share, errors,
ROE, DP, the earned share, the GB / LD / FB / PU mix and BABIPs, platoon OBP and SLG, mean LA, LA SD, pop-ups, `opp100`,
`opp_fb_hr`, `weakfb_hit`, `bloop_hit`, the HR-by-LA bands; the ledger's groups and rate parts; a season's seconds (four at once:
load noise, read not trusted). **The Speed job** (1,000 games a Speed cell, three Speeds; infield hits' level and slope) on: the
head (73–75 and 91–93), A's chosen arm, B's arm, C's chosen arm and the joint arm (each on 73–75, and on 91–93 where the arm is in a
batch). Outfield assists are read from the log (throws from LF / CF / RF that end in an out) where the engine records them; tag-ups
and steals read beside from the league line.

## 9. Order and batches
1. Step 0: this file, committed before any `out/` file.
2. The runner check (section 2); the MLB side (`balls.js` on cache v2: every new measure and band; c1's bands reused); the head on
   73–75 through the runner (every measure; the decidability lines for A, B, C; R_A's, R_B's, R_C's weights; `protoA-means.json`).
3. **Part A:** the 21 key arms and the prototype grid on 73–75; the choice (section 4.3–4.4); A's 91–93 batch; A's fork. Commit.
4. **Part B:** the offline fit on A's chosen arm; B's arm(s) on 73–75; B's 91–93 batch; B's fork. Commit.
5. **Part C:** part 1's read (the head and A's arm, 73–75); the mid-packet commit (the row); the sweep on both bases; the template if
   needed; C's 91–93 batch; C's fork. Commit.
6. **The joint check** (section 7); coupling rows for every arm (`append.js`, sweep id `c1b`, head `b92debc`, checksum 709832db);
   `coupling.md` re-rendered. Commit.
7. The gates: `git diff b92debc -- js` empty (and `tune.js` unchanged); `node tools/test.js` all tests passed; `node
   tools/gametest.js 1000 7` checksum 709832db; this file's commit before the first `out/` commit, and the row commit before part
   C's part 2's first number.

## Amendment 1 (Dec 20, before any c1b measure was read for a choice; committed before the head's reads)
The reader's smoke test on the head's seed 73 (the tool check, not a step-2 read) showed that category (a) as written in 6.1 and
6.2 ("over the infield": height > 8.3 ft where the path crosses the middle infielders' start distance, no infield touch) takes
nearly every outfield liner (20,748 of the 25,024 fair liners that season), because a 10–25° liner is far above 8.3 ft at 140–150
ft; so the outfield rows could never be chosen. **Fixed (Claude's default):** (a) is a liner that crosses the middle infielders'
depth **between 8.3 and 9.8 ft** (above today's `BALL.reach` and within the reach key's high arm, the balls a higher reach could
catch) with no infield touch; a liner higher than 9.8 ft there is classed by its first touch like any other (infield, outfield in
front / behind / at). No other rule changes; this is the only use of that test's numbers.
