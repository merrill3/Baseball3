# R1 second reader: j3b3 (phase2-r23.md 6.3 item 1q; reads 1l, 1h, section 2, charter 5, state 302/316/323/324/339/341)

Verdict: **it will fail as written, on two findings that need no new data (A, B), plus three smaller ones.** Nothing here changes a file but this one.

**A. Doubles are out of reach once `grassOn` goes back to 0.60 (Q2, Q5). The packet's claim "`rollDecel` now carries the doubles" is a hypothesis, not measured.**
- j3b2 (316): `grassOn` 1.0 was the doubles lever. Its fit points A→E: grassOn .80 → 1.442, .99 → 1.597, 1.00 → 1.610. That is about +0.8 doubles per 1.0 of `grassOn`. j3b at 0.60 read 1.29–1.33. So 1.0 → 0.60 costs about −0.3 to −0.4 doubles.
- j3t (324) measured `rollDecel`: whole-ball 6 gives **+0.068** doubles (OF-only 12/6/4.5/3: 0 to +.06). `dareBat3` −0.4 then takes **−0.055** (one-for-one into triples). Net from `rollDecel` is about +0.01.
- j3t's passing set (doubles 1.57–1.61) was run with `grassOn` at **1.0** (the closest point). The packet changes that input and still leans on the set's numbers. The doubles land near 1.25–1.3 (floor 1.54), and `rollDecel` would need several times its tested move. `grassOn` also carries part of the triples (0.057→0.068 for 0.6→1.0), so `dareBat3` has to cover more than j3t's −0.4.
- Fix: keep `grassOn` at 1.0 (j3t's tested input), or run the reach check (charter 5.9) at `grassOn` 0.60 first. "n1's named 0.60" is a preference, not a measured need.

**B. Two gates pull against their own levers (Q1).**
1. **The ledger list.** j3b2's point already read four off-list parts over 0.05: `class.GB_out` −0.084, **`class.FB_HR` −0.074**, `class.GB_1B` +0.056, `class.LD_out` +0.051. It passed only under the ×2.05 widening (0.1025), which 323 ruled absorbed a level. The rule is "as written" (0.05) and the re-centred noise check measures spread only, so it won't widen. `class.FB_HR` falling is `depthDeep`'s whole job (opposite-field HR 17→6 %), so a lever and a gate conflict. `GB_1B` goes up with a lower `rollDecel` (more grounders get through). The list adds only the doubles and triples classes, not `FB_HR`, `GB_out`, `GB_1B` or `LD_out`. Expect the ledger to fail on seeds 19–21 whatever else passes.
2. **Whiffs ±1.0 and bloops ±.03 as written.** At j3b2's point FS whiffs read 32.87 against MLB 34.4 (gap 1.54), and 316 step 0 found CU at 32.6–32.9 against 31.6 (gap above 1.0) on the unchanged engine. Bloops .633 sit below .639. Nothing in this packet moves whiffs, so they are an inherited level that the written band can't absorb (charter 5.6 "Level, not noise"). Name them as levels judged as drift, or the rule fails on parts unrelated to the work.

**C. Ungated numbers the levers will move (Q3, R6).**
- **GIDP 0.62–0.70.** j3b2 read .622 / .642 / .646, so seed 1 was already 0.002 above the floor. A lower whole-ball `rollDecel` sends more grounders through for singles and fewer DPs. Gated, with no lever and no named hold. Likely a fail.
- **Runs 4.3–4.6 on fresh seeds.** The named set read 4.43 / 4.52 / **4.58** on seeds 4–6, with 0.02 of room; `rollDecel` alone is +0.06 runs. Seeds 4–9 run hot (323: runs 4.63 against 4.38 on 1–3). No run lever exists. The packet says "runs have room"; the data says 0.02 on the hot sets.
- **Not gated, not named:** BABIP and singles from rolling grounders, batters out at third from `dareBat3`, outfield assists and runners taking the extra base (the packet's report reads them, but no band), errors (r6 gates total errors and the earned share on the same engine), steals (should stay put; say so).
- The tag-up test already fails (338). A 15→25 ft offset can only add to that.

**D. Definitions (Q4).**
- Doubles target 1.61 (j3t) against 1.579 by j3b2's own cache v2 measure: a 0.03 gap, harmless inside 1.54–1.69, but fit to one number.
- Bloops: j3b2 cut terciles on the pooled three seeds. Judged per seed on a single season, the cut moves. j3t's own rule was pooled with "no seed under .608".
- **`dareBat3` is a scratch key in j3t's read-only hook** (BALL.dare, third only, plus a spray clamp). The packet makes it a new `RUN.dareBat3`. Before fitting, reproduce j3t's −0.4 numbers (triples .142 / .143 / .151) with the ported key. If they differ, every j3t shift is void.
- The offset range 0–25 ft is not needed for the bloops. j3t's set read .649 at 15 ft, inside the band. Going deeper only costs triples (0.095→0.068 for 7.5→15 ft), so the widening works against `dareBat3`.

**E. Hypotheses used as inputs (Q5, R3).**
- The post-hoc passing set is labelled and judged on fresh seeds: fine.
- "`dareBat3` → triples" is measured as a count, but j3t found it puts them on the wrong balls: right gap 63 per 1,000 against MLB 35, right line and center near zero, fast batters 9.6 against 6.0. A count pass is not a pass on where triples land. The zone table is in the report, which is right; just don't read it as a gate pass.
- "`rollDecel` carries the doubles" is the A hypothesis.

**F. HR on fresh seeds (Q6).** Sound as a band, and it is the lesser risk than the architect fears.
- j3b2's point read 1.10–1.11 on seeds 1–3 and 1.133 / 1.186 / 1.161 on 4–6 after `depthDeep` (1.236 before it). The named set added HR 1.12 / 1.16 / 1.18 on 4–6. Per-seed SD is about 0.03–0.04, so the chance that one of seeds 19–21 passes 1.21 is about 15–25 %.
- One check: seeds 7–9 were never read after `depthDeep`. Run the before on 19–21 first, and read HR as drift against it as well (as r6's reader got fixed for fresh seeds), so a hot seed set isn't charged to the mechanism. Keep the band as the gate.

**Prediction:** doubles (A) and the ledger (B1) fail, so the packet misses even if triples land. The fix is cheap: keep `grassOn` 1.0, name `FB_HR`, `GB_out`, `LD_out` and `GB_1B` on the ledger list or judge them as drift, name the whiff gaps as levels, and add GIDP and runs as read-with-a-hold parts. Without that it is a third wasted run, which R2 doesn't allow without another OK.
