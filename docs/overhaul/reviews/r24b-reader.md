# R2.4b (the sweeper ships): the second reader, `phase2-r24.md` 3.7

**Verdict: not ready. The levers work (gates 2–6 pass at once), but four blockers stop the packet as written.**

*Measured* on scratch copies: `build.patch` changed to add the sweeper on top, plus `TYPE.ST.side`; salted seasons 104-109 against `out/seasons/head-*.json`; generation checks on leagues 101-130, no games (441's `gen.js` seeds).

**The trial point** (third try): `use` FF 2.38, SI 1.45, FC 1.70, SL 1.10, ST 1.06, CU 0.84, CH 1.01, FS 2.5; ST reach 1.085, SL reach 1.01, side 1.9. Six seasons: ST use 7.70 and whiff 32.07; SL 14.68 and 32.67; platoon gap 5.99 (run value −0.65; MLB −0.74); FF 32.41, SI 15.63, FC 8.77, CU 7.40, CH 10.04, FS 3.36; ST 81.71 mph, ride 0.82, side −13.17; runs 4.47, HR 1.14, K 22.34, BB 8.60. **All of gates 1–6 and runs/HR/K are inside.** So the levers don't fight each other, and the platoon factor does its job on the sweeper alone. Nothing gated is out of reach; exit speed (88.1 against 85.9) is the closed limit, rightly named.

## Blockers

**1. Gate 7 fails as built, and has no lever** (*measured*). 441's inputs were fitted on a build where a two-pitch reliever with a slider had no pitch to replace, so many adds were dropped. Added on top, none are: relievers ST **49.2 %** (MLB 37.3 [32.1, 42.9]), slider too **24.7 %** (12.8). `GEN.sweeper.RP.both` 0.39 → 0.19 gives 36.9 and 12.5, SL 63.2; starters are unchanged (42.9, 20.9).
*Add to "What is built" 2:* "441's shares are targets, not inputs: `GEN.sweeper` is refitted on the 30 leagues to gate 7 before any season."

**2. The pass rule can't reach 85 %** (*measured*: my resample of the six seasons; gates 2–6, runs, HR, K, BB, the six types' whiff, SL run value). As worded: **34–38 %** with your two-stage resample, **at most 67 %** drawing directly, at 6, 12 or 24 seasons.
- CU whiff: −0.47 from the head (−0.22 to −0.47 over my three points; 441's build −0.43) against a floor of 0.5, **no lever**: passes 56–70 % alone.
- "Within 2 SE at the judge's length" narrows as the judge gets longer, so more seasons don't help (FS: paired SD 1.39 a season).
- Gate 5's "no farther than the head, or within 0.5" leaves ±0.5 where the head sits on MLB (SI, FS), against a season SD of 0.9 (SI) that the head shares.

*Write instead:* gate 5: "|build − MLB| ≤ |head − MLB| + 0.5, both on the judge's seeds". Guard: "|build − head| whiff ≤ max(2 SE of the paired difference at **six** seasons, 0.5), held at any judge length". Levers: add "`TYPE.CU.reach` (curve whiffs)". With all three (CU centred): 90–92 % two-stage, 99.7–100 % direct, at 12–24. The first is looser than today's words; it is written before any judge number.

**3. "Mastery's and Spin's worth over the league within 20 %" has no measure, and both on hand fail in runs** (*measured*). `r24a2/worth.js` (test staffs, which hold no sweeper): Spin 0.096 → **0.073, −24 %** (paired SD .017, six seeds), whiff +5 %; Mastery +0.3 %. That is only the `use` refit moving the test staffs. 441's renamed staffs: Spin **+58 %**, Mastery +20 %.
*Fix:* name the script, the staffs and the unit (runs or whiff) before the build. My pick: generated-league staffs (*not measured*: no tool does it today).

**4. Old saves lose a quarter of their sliders** (*measured*, four seasons with no sweeper generated and the new weights): SL use **22.3 → 17.3 %**; FF +1.4, SI +1.2, CH +1.3; walks −0.22, K −0.25. "No change to any player" is true, but their play changes, which the player sees.
*Fix (the owner's, or a written default):* a league saved before ST keeps `use.SL` 1.6 (a save step sets a flag), or the drop is accepted and named.

## Fixes

5. **Gate 7's "with a slider too" has no interval by role** (`who.txt` has only the pooled one). *Write:* "both, share of all pitchers: 12.9 to 19.2" (the trial: 15.9). Also say that the engine's "has" is "in the arsenal", over all pitchers, reserves too.
6. **Write the numbers.** Gate 1: speed 81.49–83.55, ride 0.15–1.60, side −16.32 to −11.30 (the build passes speed only by the quarter-gap allowance). Gate 5: `mix.txt`'s **2025 row** (FF 32.0, SI 15.6, FC 7.5, CU 9.0, CH 10.4, FS 3.4), not its top "MLB" rows, which are 2024-26. The run-value guard: whose 2 SE (say paired).
7. **The Overall moves, ungated** (*measured*, 30 leagues). Given a sweeper: starters +0.8, relievers **+1.8** (95th percentile +7); the others −0.4 and −0.8; the average reliever 47.3 → 48.1. The Arsenal number barely moves (+0.2). *Name it* under "read and named" (R2.5c prices it).
8. **The test staffs' mix moves too** (SL 23.6 → 18.0 %), so `calibrate`, `overall.js`'s tables and the ladders shift. `ratingstats.js`'s pitch lists (426-477) lack ST. The 1 % drift guard is *not measured*; I **suspect** it is at risk. Run it in the fitting rounds, not after.

## Notes

- **Generation** (*measured*): no draw moves, but the league is not the same: 70 % of hitters and 77 % of the other pitchers have some rating changed (mean largest change 0.7 and 0.5 points), through the balance (the Overall) and `shiftOrg`'s rounding counter, which an extra pitch advances. 3.8 % of pitchers change role. Say "no draw moves", not "the league is the same".
- Ids repeat in every league, so an id-only draw puts sweepers in much the same slots (73 % repeat, base 40 %). The 30 leagues of gate 7 are not independent.
- `side`: `readOf` takes no type today; it needs one at three call sites, and `unread()`'s has none to give.
- **For 3.8** (*worked out*): MLB throws 68 % of sweepers to the same side; at a 6-point gap that adds about 1 point of whiff, past gate 2's top. 3.8 refits `TYPE.ST.reach`.
