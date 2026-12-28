# Step 7b2h4: the first hop, built (an engine build; levers, off by default). The 7b2h3 session, branch `claude/r24-07b2h3`

**One goal:** put 563's rule for the speed a ball loses on a hop into `js/core/ball.js` as words of `BALL.ground`, off when left out, exactly as `tools/lib/audit/r24-07b2h3/hop.py` and `arms/m11.json` have it. **A transcription: tune nothing.** Report in `state.md` **565**. Opus, medium.

**Read only:** `state.md` 563 and 563a; `js/core/ball.js` `hop()` and its caller; `tools/tests/ball.test.js` (the ground's tests).

**Build**
1. `BALL.ground.by: 95`: the loss is `loss` x (forward speed / 95 ft/s)², no cap (563 found none can be told). Left out: `loss` as now.
2. `BALL.ground.circle: [13, 0.1]`: a hop inside 13 ft of home loses .1 more. Left out: none.
3. `BALL.ground.rim: true`: after a hop the rim is never faster than the ball (a rolling ball can't spin faster than it goes). Left out: as now.
4. The scratch copy's `taper` and the cap are **not** built.
5. A comment in `tune.js` beside `ground`; two or three tests (the loss grows with the square; the circle; the rim; left out, the path is today's to the digit).
6. The arm: `tools/lib/audit/r24-07b2h4/arms/g4.json` = `r24-07b2f4/arms/g3.json` and `loss` .1125, `by` 95, `circle` [13, .1], `rim` true.
7. **The tool's fault you found** (`toss43.js` plays draw k with (i + k) % 3 out, `met.py` reads i % 3): mend it in the shared tools, and show one draw and three draws agree on double plays.

**Must hold**
- Levers off: `gametest.js 1000 7` checksum `7aa3cff8`; `test.js` all passed; boot check.
- With g3's words only, the new code replays season 104 byte for byte as the old.
- With g4, `judge.py` gives 563's m11 rows (within draws' luck; say each that differs).

**Read on fresh seeds, told not gated** (545 to 548, once; g4 beside g3, a team-game): singles, doubles, triples, runs, double plays, infield hits, balls through of 1,000, strikeouts and walks; and 560's rows for a liner. **Tell your numbers before playing them.**

**Named beforehand as not mended here, and not to be tuned:** infielders' reach 15 to 25 ft to the side (7.4 cells past 8 against a gate of 6; the infield's second pass); soft balls met 13.6 ft short; 2026's reach, place met and hits at -10 degrees; the gaps at 105 mph up on 2026; first base.

**Rules:** one try; no number changed from 563; no gate loosened; commit and push after each part; MLB's files stay outside the repository. Leave `docs/plan.md`, the map and `ARCHITECTURE.md` to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
