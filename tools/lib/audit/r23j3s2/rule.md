# R2.3j3s2: the re-check's rule (phase2-r23.md 6.3 item 1x with "j3s2's fixes from the second reader" (1)-(5)), written before any judged seed (22-30) was run

The engine: j3s's closest point (`r23j3s/out/closest/engine.patch` + `tests.patch`) on the head `329711b`, as committed in step 1
(`gametest.js 1000 7` 709832db). No lever moves; nothing is fitted; no tweak (`B3_TWEAK` unset).

**Order (fixes (3), (1), (2)):** runs on 25-30 first, read once; then the earned share and total errors on 22-27; then j3b3's parts on
22-24; then `gametest.js`, `test.js` and the browser checks. Every part is judged; the packet ships only if every gated part passes.

1. **Runs (gate):** the mean of seeds 25-30 (one season each; `r23j3b2/measure.js` on one-season engine caches, as j3b3's run gate)
   inside **4.3-4.6** (absolute). HR beside it, read. One read, no re-run.
2. **Level parts (gate), the mean of the six seeds 22-27** (`r23r6/measure.js`, one season each): the team-level earned share inside
   **.9035-.9265**; total errors (ROE + advance-only + pickoff + CI + steal throw) inside **0.4063-0.4637**. "The mean" is the mean
   of the six seeds' values (Claude's default, C; the pooled count is printed beside, not judged). A miss: nothing ships.
3. **j3b3's season parts (gate), each of seeds 22-24, the bands named in fix (1):** HR 1.049-1.231; mean LA 12.49-14.31; the opposite
   fly balls' HR 1.75-8.25 %; K % 21.85-23.15; GIDP 0.608-0.712; pop-ups 2.14-3.18; 95+ mph fly balls 1.93-2.97; doubles
   1.518-1.712; Lift's in-play slope (the triple's hitter-seasons pooled) -1.41 to +1.20. `r23j3b2/measure.js`, as j3b3.
   **The whiffs by type as drift against the combined engine's start:** the triple's mean against the before's on 22-24, each within
   j3b3's step-0 drift band (`r23j3b3/out/noise/noise.json` levels: 3.5 x SD x sqrt(2/3)). **The before (scope default, S):** j3b3's
   own point, its closest patch on its own base (`claude/r23j3b3-ship` @ c931fd9 + `r23j3b3/out/closest/engine.patch`,
   `gametest.js` c13087da): the j3b3 half the combined engine starts from, without r6 (which touches no pitch or swing). Option not
   taken: the head (r6 without j3b3), against which j3b's mechanisms move the whiffs on purpose; its values are printed beside, read.
4. **Read, not blocking (the owner's accepted caveats):** triples (j3b3's widened band 0.101-0.179 printed), the low tercile's
   bloops (.630-.708 printed), the ledger's fix (e) (the four named classes, head -> point, toward or away from MLB; and anything
   else past the 0.065 bar), each on 22-24 against the head on the same seeds.
5. **`gametest.js 1000 7`** all checks, checksum **709832db** (fix (5)); **`test.js`** all pass (with the restated Speed line, fix
   (4), and `tests.patch`'s accepted *when* error restatement); **the browser checks** `boot-check`, `sim-check`, `manage-check`,
   `player-page-check`, run here if this session has a browser, else named as the architect's.
6. **Caveats read and logged (item 1x):** infield hits (level and Speed's slope, against the head and MLB's table, from j3s / j3m);
   grounders by direction and exit speed (j3m's (a)); the three ledger classes; triples' zones; double plays.
