# R2.4m: the fork and definitions, copied before any number (phase2-r24.md 3.3 as changed by 3.3a; 3.3a wins where they differ)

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

## Claude's defaults, fixed before any number (details the plan leaves open)
- **Data:** board `n_pitches` >= 50 and >= 50 cache pitches with `ivb`, `hb`, velocity. Cache season means (per pitcher-season-type) give `ivb`, `hb`, velocity, arm angle, VAA, whiffs a swing; the board gives active spin, spin rate, its speed and the two axes. Board `CU` joins cache `CU` + `KC` pooled; other board codes (SV, FO, KN, SC) are dropped. A unit without an arm angle is left out of reads that hold it.
- **Sign:** seam angle = wrap(movement_inferred − hawkeye_measured) to ±180°, times +1 for a right-hander, −1 for a left-hander. Across / along inches = hypot(mean ivb, mean hb) × sin / cos of it.
- **Season terms:** each variable (squares and products computed first, from raw values) minus its type × season mean over the units used in that read. Raw means / SDs / p10 / p90 in part 1 pool 2021-26 with no season term. Part 2 (the curve) has none.
- **Bootstrap:** 1,000 draws of pitchers (seeded), percentile 2.5-97.5; regressions are refitted inside each draw (season means are not).
- **Part 1:** one regression a type over 2021-26 pooled (across on active spin, arm angle, arm angle², velocity). Year-to-year: all adjacent season pairs pooled (and three-apart pairs); the same also for 2024-26 alone, which reproduces 410. Fork line 1 is read on 2021-26 adjacent pairs of the residual.
- **Part 2:** least squares, each unit weight 1, s0 by a 1-D search with the K(s) in closed form. Per-type factor = K_type / K with s0 shared and refitted. R² = 1 − SSres / SStot over all units read. Fork line 2 reads the 2026 point values (intervals printed).
- **Part 3:** v2 = 2024-26, v3 = 2021-23, each type's regression pooling its seasons. Half-width = the larger of the two hold sets' v3 half-widths. A type passes only if on both sets v3's interval excludes 0 and its sign is v2's (same set).
- **Part 4:** MLB = cache v2 2024-26, four-seamers with >= 250 pitches and >= 80 swings, as 388 (holds: ivb with velocity and arm angle, linear; VAA with velocity). Slopes: whiff percentage points per inch / degree from the same regression. Engine pitchers are clustered as season + id (each season is its own league). Engine whiffs have no foul tips (the engine has no tip result; MLB's count them), and catcher's-interference swings are missed (they skip `pitch.resolve`). "Wholly below" = the engine interval's high end is under MLB's low end.
- **Part 2 residual repeat** (3.3a item 7): from the shared curve and from the per-type factors, both printed.
