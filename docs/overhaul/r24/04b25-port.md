# R2.4 step 4b25, the port: arm E2 into the game (the brief)

*Dec 26, 2026; the architect, session 3; Claude's defaults. Report 522, 40 lines at most. Branch `claude/r24-04b25-port`. You are the only session changing `js/`. **The owner's usage is nearly spent: read only what is named here, keep outputs short, change no numbers, look into nothing else.***

**Read:** `CLAUDE.md` (hard rules, tests), `state.md` 521a and 521's parts 5 and 6.

1. **Apply** `tools/lib/audit/r24arch/4b25-e2.diff` from the repo's root (`patch -p0`). It touches `js/core/ball.js` and `js/core/tune.js` only.
2. **Prove it:** play season 104 (`node tools/audit.js engine-cache --seasons=1 --seed=104 --out=FOLDER`, outside the repo). `python3 -I tools/lib/audit/r24-04b25/doubleskind25.py` needs MLB's files, which you don't have; instead print homers, doubles and triples a team-game. The architect compares the season with their own, pitch for pitch.
3. **Tests:** the flight test compares 400 recorded balls, and only where balls stop or reach the wall may differ (521, part 5). Check that no landing, homer or fair call moved, then record the stops again, with the reason in the test's comment. Add one small test: no fielder catches a ball after it touched the wall. If any other test fails, look for why; never skip or loosen one. If the cause isn't plain in 15 minutes, or a fix has failed three times, stop and write to the architect (charter 5.11, "Stop and ask outside").
4. **All four checks:** `node tools/test.js --jobs`, `node tools/gametest.js 1000 7` (give the new checksum), `node tools/e2e/boot-check.js`, `node tools/seasontest.js` alone on the machine. Its 90 s cap may fail on a slow machine: say so with the time, and leave the cap.
5. **Parks' run effects:** `node tools/parks.js` as `state.md` last ran it (search "run effects"). Update `B3.stats.PARK_RUNS` if the tool says so, and run the tests that read it.
6. Two lines in `ARCHITECTURE.md` if it describes what changed (the grass, catches at the wall). Not the Docs version: the architect does that.

Commit and push after each point. Then write the report and message the architect with the checksum, the four checks and anything that differs from 521.

**Not here:** the ratings' worth (once, at R2.5, 496t), 4b10, anything the parks tool shows beyond its numbers.
