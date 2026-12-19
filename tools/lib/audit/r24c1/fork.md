# R2.4c1: the levers, the measures, the noise rule and the fork, written before any sweep number

The packet: `docs/overhaul/phase2-r24.md` 2.2, with 2.2a's fixes (they override 2.1–2.2 where they differ). Measuring only: every
arm is set in its own sandbox (`arms.js`, through `engine.js`'s `exportSeasons` hook in `run.js`, and in `speed.js`'s own
`loadCore()`); `js/` and `tune.js` end unchanged. Every choice below is **Claude's default** unless it quotes the packet.
Written after the runner checks (the head through `run.js` on seed 73 reproduces `seasontest.js --seed=73`'s league line, all 100
values, and the cache's runs, PA, K and BB equal the season's: 21,622 / 185,194 / 42,166 / 15,824) and after the carry bound's
flight check (below), and before any arm other than the head was run.

## 1. Seeds and seed strings (charter 5.13; R1-18, R1-22)
- **Sweep (fit) seeds: 73, 74, 75.** A season cache is one season of a league made from the plain seed (`exportSeasons` seed 73 is
  `seasontest.js --seed=73`'s season; it has to be, for the parity check), year 2027.
- **Fresh confirm seeds: 91, 92, 93** (the head is run on them too, for paired differences). Checked unused: no seed 73–93 in any
  earlier fit or report (`state.md` and `tools/`, grep), apart from 73–78 named as an option not taken (383) and 79–90 reserved
  for c2.
- **Never read here: 79–90** (c2's noise 79–84, judge 85–90). Seeds 64–69 (noise) feed nothing here.
- **`speed.js` game strings (new prefix):** `c1-s<seed>-L<Speed>:<n>`, n = 0 … 999, Speed 30 / 50 / 70, seed 73–75 (91–93 for the
  confirm arms). No earlier packet used the `c1-` prefix (grep).

## 2. The measures, by id (2.1 as fixed by 2.2a; definitions in `measure.js`'s header and `speed.js`)
One reader for both sides (`measure.js`, R1-3): MLB's cache v2 by year; the engine's one-season caches by seed. Ball in play =
type X, not a bunt, with an exit speed and a launch angle. Angles: MLB's `hc_x`/`hc_y` angle (fielded or landed); the engine's
launch direction `sp` (column `spray`) and its **fielded angle** `fa` (the replay's first touch: the ball's place at the play's
first `field` or `catch` event; a home run or untouched ball: its last point). Pull side by the resolved `stand`.

**Targets (the solve's rows; band = MLB unless said):**
| id | definition |
|---|---|
| `gb_pull`, `gb_ctr`, `gb_opp` | grounders (LA < 10) pulled (> 15°) / center / opposite, % of fair balls (fair: \|angle\| ≤ 45); **judged on `fa`** (R1-2), `sp` read beside (`*_sp`) |
| `gb_ev_95_105` | grounders 95–105 mph, % of fair balls (the 2.1 row's target bin); `< 80`, `80–95`, `105+` read beside |
| `ifh_level`, `ifh_slope` | `speed.js` only (R1-1): infield hits (1B fielded by P C 1B 2B 3B SS) % of balls in play (speed.js's yardstick: K, BB, HR, HBP, CI out; SF in) at Speed 50, and (Speed 70 − Speed 30) / (their ft/s difference) |
| `hr_la_lt20`, `hr_la_20_25`, `hr_la_25_30`, `hr_la_30_35`, `hr_la_35p` | home runs a team-game by launch angle band, label-free (R1-4) |
| `hardfb_pull` | 95+ mph fly balls (25 ≤ LA < 50) pulled, % (on `sp`: j3b2's `measure.js` definition; `fa` beside) |
| `opp_fb_hr` | fly balls (25 ≤ LA < 50) to the opposite field: HR % (on `sp`; `fa` beside) |
| `weakfb_hit`, `bloop_hit` | the low power tercile's weak fly balls (25–50°, < 80 mph) and bloops (60–80 mph, 15–35°) hit rate; the tercile cut **fixed at the head's EV-p90 cut** (pooled 73–75 hitter-seasons, 150+ bip, 300+ PA) for every arm (R1-5); MLB's at its own cut |
| `lg_soft_gb`, `lg_hard_gb`, `lg_liners`, `lg_hard_fb` | the run ledger's label-free conversion part (runs a team-game) of soft grounders, hard grounders, liners, fly balls 95+ (`runledger.js` on R2.4t's fixed exporter, against cache v2 2024–26); MLB's is 0 by construction |

**Read-only lines (not targets):** LD HR and FB HR a team-game (Statcast labels against the engine's LA bands, R1-4); the ledger's
GB 1B, LD HR, FB HR, LD out rate parts.

**Held (watched, with the hold rule in the solve, R1-14):** runs, HR, K %, BB %, doubles, triples, GIDP a team-game. Held = the
prediction at the head's value or moved toward its MLB band, never farther from it (a number inside its band stays inside).

**Read beside (R1-20), each named in c2:** AVG, OBP, SLG, BABIP; pitches per PA, the foul share; errors (the league line), ROE,
double plays, the earned share; the GB / LD / FB / PU mix (LA bands) and each one's BABIP; platoon (same / opposite hand) OBP and
SLG; mean LA, the LA SD, pop-ups; `opp100`; the `ball` Speed test's ratio is not re-run (its sandbox is `ball.test.js`'s): read
as `ifh_slope`'s arms; a season's seconds (the league line's).

## 3. The bands (step 1; Claude's defaults, 385)
- **Cache v2 targets:** MLB's three-season range (2024, 2025, 2026), widened to the pooled value ± its bootstrap SE where narrower
  (band = range ∪ [pooled − SE, pooled + SE]). Bootstrap: batter-seasons resampled within each season, 200 draws (R1-6).
- **`ifh` (R1-1; labelled "two seasons, 2024–25, not cache v2"; 2026 has no table):** `runningdefense.js`'s table (infield hits %
  of balls in play 2.10 / 2.28 / 2.51 / 3.07 / 3.58 over sprint-speed bins 24.86–29.84 ft/s). Level at Speed 50 (27.50 ft/s): the
  table's fitted line (slope 0.34 through the bins' centres and mean) at 27.50 = **2.74**, band ± the table's largest residual from
  that line (0.22): **2.52–2.96**. Slope: **0.30 (end to end) – 0.34 (fitted)**, centre 0.32.
- **Ledger groups:** each MLB season scored as the "engine" against the pooled 2024–26 weights (`runledger.js` on a one-season
  manifest of cache v2): band = the range of the three seasons' conversion parts joined with 0.
- **Held numbers:** the same rule as the cache targets (HR, K %, BB %, doubles, triples, GIDP from cache v2). Runs: cache v2 has no
  score columns, so the band is DESIGN.md section 7's run target, 4.3–4.6 a team-game (the engine's runs from its score columns).

## 4. Decidability (R1-17, step 2)
A target's engine SE at this N = the larger of the head's three-seed SD / √3 and the head's pooled bootstrap SE (for `ifh`: the
three-seed SD / √3 and the binomial SE of the pooled rate; the slope's by propagation). **Under-powered** if the band's half-width
< 2 SE: the fork then reads its effect size (below), not its band.

## 5. The levers, their bounds and reasons (the bound rule R1-12, before data)
Rule: **free key** → ±50 % of the head's value; **table** (`depthPull`, `depthLoss` + `depthDeep`, `depthLA`) → factor *s* on the
table's deviation from neutral (1 for `mul`, 0 for `deg`), s = 0.5 and 1.5 (R1-7); **fitted key** → the arms run at the free rule's
two points, and **the solve's bound** is narrowed to where the key's fitted number (named below) stays inside its MLB band,
found by linear interpolation between the head and that side's arm (the fitted number's own per-unit effect); if the head's fitted
number already sits outside its band, the side that moves it toward the band keeps the arm's bound and the other side closes at the
head (never worse). Arms at both bounds on 73–75.

| lever | key(s) | head | low / high arm | kind and reason |
|---|---|---|---|---|
| `attack` | `SWING.attack` | 10.35 | 5.175 / 15.525 | fitted: j3a's mean-LA fit (tune.js) → `mean_la` |
| `depthPull` | `SWING.depthPull.deg` × s | s 1 | 0.5 / 1.5 | table (R1-7) |
| `sprayLA` | `SWING.sprayLA` | 0.66 | 0.33 / 0.99 | free (set with the depth link, j3b; no own fitted number) |
| `sprayTop` | `SWING.sprayTop` | 0.41 | 0.205 / 0.615 | free (Session 21's hook; no current fitted number) |
| `pullAt0` | `SWING.pullAt0` | −17 | −8.5 / −25.5 | free (step 1.5; no current fitted number) |
| `pathPull` | `SWING.pathPull` | 1.938 | 0.969 / 2.907 | free (K1's value; its fitted number is not one this reader measures, so treated as free) |
| `sprayAng` | `SWING.sprayAng` | 0 | −0.25 / +0.25 | free at 0, so ±50 % is no range: ±0.25 °/° makes its largest term (±7.5° at the ±30° clamp) about half of `pullAt0`'s 17°, the size of `pullAt0`'s own ±50 % move |
| `reach` | `TYPE[t].reach`: 1 + s (r − 1), all types | s 1 | 0.5 / 1.5 | per-type multipliers with neutral 1 (the head code before j3b): scaled as a table; ±50 % of the bat's radius itself is outside any fitted range |
| `depthLoss` | `SWING.depthLoss.mul` and `depthDeep`: 1 + s (m − 1) | s 1 | 0.5 / 1.5 | table; `depthDeep` is fitted (j3b2) to `opp100` (MLB 8.0 %) → the fitted rule on `opp100` |
| `depthLA` | `SWING.depthLA.deg` × s | s 1 | 0.5 / 1.5 | table |
| `launchCurve` | `SWING.launchCurve` | 0.1756 | 0.0878 / 0.2634 | fitted: R2.2d2/R2.3d2's pop-up share (LA 50+) → `mix_pu` |
| `launchCurveUnder` | `SWING.launchCurveUnder` | 0.166 | 0.083 / 0.249 | fitted: j3c's C3, fewer pop-ups → `mix_pu` |
| `launchSd` | `BAT.launchSd` | 11.235 | 5.6175 / 16.8525 | fitted: R2.3d1/d2's launch spread → `la_sd` (the LA SD of balls in play) |
| `liftFull` | `BALL.liftFull` | 43.3 | 40.0 / 48.5 | flight-fit bound (R1-8), below |
| `infReact` | the four infielders' first step, `POS[1B,2B,3B,SS][0]` × f | f 1 | 0.5 / 1.5 | fitted (step 1.5, Session 20: grounders' hits by exit speed) → `babip_gb` |
| `infXfer` | their catch-to-throw, `POS[…][2]` × f | f 1 | 0.5 / 1.5 | fitted (as `infReact`) → `babip_gb` |
| `wallBack` | `BALL.wallBack` | 0.1 | 0.05 / 0.15 | free (chosen after j3t's data, 381: no fitted number) |
| `ofDeep` | `BALL.ofDeep` = 15 s, `BALL.grassOn` = 0.72 + s (1.0 − 0.72), capped at 1 | s 1 | 0.5 / 1.5 | j3b2's offset (R1-13), table-scaled on both keys' deviation from neutral (ofDeep 0, grassOn absent = `bounceOn` 0.72); the cap: a bounce never adds speed, so the high arm's grassOn stays 1.0 |

**The carry lever (R1-8): `BALL.liftFull`, bounded by the flight fit.** `liftbound.js`: R2.3c's real air balls (186,255 balls,
`flightfit.js`'s `readBalls` on cache v2) through `B3.ball.flight`, no carry draws; residual = the cell rms (EV × LA × spray cells
with 30+ balls). Its own noise = |held-out fifth − train| cell rms at the head. The bound = the liftFull values (0.5° grid, 30–60)
whose cell rms stays within that noise of the head's. **Result (run before any arm; `out/liftbound.json`): the head's cell rms 7.381 ft over its cells (held fifth 7.018, train 7.505: noise 0.486 ft); cell rms within 7.867 ft for liftFull 40.0–48.5 (its minimum, 7.366, at 44.0). Bound: 40.0 / 48.5.** The arms sit at that bound's two
ends. `BALL.lift` is not swept on its own: below `liftFull` a ball's lift is `lift × la / liftFull`, so only their ratio matters
under 43°, and a `lift` arm would repeat `liftFull`'s for every ball the targets read (named, R1-8). `dragPow` dropped (2.2a). A
*shape* change (line drives carry less, fly balls kept) has no key: a mechanism, named in branch (ii) if needed, not built.

**Named, not swept (2.2a R1-10):** `pathLA`, `insidePull`, `sprayBase` (covered by `pathPull`, `pullAt0`, `sprayTop`); `foulLine`
(the field's geometry). The packet's "fielding key(s)": two singles, `infReact` and `infXfer` (the first step decides balls
through the holes and infield hits; catch-to-throw only infield hits and double plays): **18 singles, 36 arms**.

## 6. What each arm runs (cost, R1-11, R1-25)
- **Every arm:** three seasons (73, 74, 75) through `run.js`, read by `measure.js`; the ledger (`runledger.js` against cache v2):
  the head's ledger read costs 19 s (under the 2-minute rule), so **every arm gets a ledger**, one per seed.
- **`speed.js` (1,000 games a Speed cell, Speeds 30 / 50 / 70, seeds 73–75):** the head, `attack`, `reach`, `depthPull`, `infReact`,
  `infXfer` arms, the pair arms if they hold one of these, and the confirm arms. In the solve, a lever with no `speed.js` arm is
  taken to move `ifh` by 0 (an assumption, read at the confirm arm).
- **Pair arms (two) and the confirm arm:** as the singles, everything above.

## 7. Noise (R1-15)
Per arm and seed, the paired difference d = arm − head (common random numbers: the same league and game seeds). For each measure,
the variance of d about its arm's mean is **pooled over all single arms** (df = Σ (3 − 1) = 72; `speed.js` reads over its arms);
the SE of an arm's three-seed mean difference = √(pooled variance / 3). Per-unit effect of a lever = (high − low arm's mean
difference) / (high − low value), SE = √2 × SE / range. Curvature read beside: (high + low)/2 − head. The reshuffle seeds 64–69
feed nothing.

## 8. The pair arms (R1-21, a formula, before the singles are read)
- Standardised miss of a target t: m_t = (head − band centre) / band half-width (under-powered targets included; `ifh` from its
  speed arms).
- A lever's effect on t: e_{l,t} = per-unit effect × (the lever's high − low arm values) / half-width_t.
- For a target, its **top lever** L(t) = argmax_l |e_{l,t}| (levers with an arm on that measure only).
- Consider every pair of targets (t1, t2), in order of |m_t1| + |m_t2| (largest first). The pair **pulls in different directions**
  if L(t1) ≠ L(t2) and moving L(t1) toward t1's centre moves t2 away from its centre, or moving L(t2) toward t2's centre moves t1
  away (sign test on e_{l,t} and m_t). The first such pair gets **pair arm 1**: L(t1) and L(t2) together, each at the bound that
  moves its own target toward its centre. **Pair arm 2:** the next such pair with both targets new; ties (equal summed |m|) by the
  larger |e_{L(t1),t1}| + |e_{L(t2),t2}|. Ledger targets count like the others.

## 9. The solve (R1-19, step 5)
- The linear model: prediction_t(Δ) = head_t + Σ_l per-unit_{l,t} × Δ_l (Δ_l = the lever's move from its head value).
- Minimise Σ_t ((prediction_t − centre_t) / half-width_t)² + λ Σ_l (Δ_l / r_l)², r_l = half the lever's solve range, **λ = 0.1**;
  subject to each lever inside its solve bounds (section 5, fitted keys narrowed) and the held numbers held (section 2, each a
  linear constraint), by projected gradient on the box with the held constraints as exact penalties (checked: none violated at
  the end, or said).
- **The smallest lever set (5.7):** from the full solve, drop the lever with the smallest |Δ_l| / r_l and re-solve while the
  objective rises by no more than 5 %; the last set kept is the point. Each target's **named lever** = the lever with the largest
  |per-unit × Δ| moving it toward its centre.
- **Reachable** = the prediction inside the band at the point.

## 10. The confirm arm and the fork (R1-16, R1-17, R1-18)
The confirm arm is the solve's point (rounded to 4 significant figures), run on 73–75 **and on 91–93** (with the head on 91–93),
with `speed.js` and ledgers on both. **The fork reads 91–93**, in order:
- **(a)** if any powered target is not reachable at the solve's point (section 9), → **(ii)**; the confirm arm still runs there.
- **(b)** otherwise, at the confirm arm on 91–93: **(iii)** first, if two or more targets miss their linear prediction (the head on
  91–93 + the model's Δ) by more than 2 pooled SE (section 7's SE of a three-seed mean difference); then **(i)** if every powered
  target's measured value is inside its band; else **(ii)**.
- **Under-powered targets** don't block (i); each is read by its effect size: (confirm − head) / (centre − head), "moved at least
  half way" if ≥ 0.5.
- Branch (ii) lists each unreachable target as a named limit (what would reach it: a mechanism, named, not built).

## 11. Gates (2.2)
`js/` and `tune.js` unchanged at the end (`git diff 1418ecd -- js` empty); `node tools/test.js` all tests passed; `node
tools/gametest.js 1000 7` checksum 709832db; this file's commit before the first `out/` commit.
