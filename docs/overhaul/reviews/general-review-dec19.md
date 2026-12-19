# General review, Dec 19, 2026 (architect session 2; parts 1–3 of the plan the owner OK'd)

## Part 1: where we are against the plan

- **Shipped to the engine since R2.3's first half:** zone intent, the hangers and Spin per type, Game Calling stored (inert), Craftiness removed (saves v4), the box-score text, the run ledger as a gate. **Nothing has shipped since k3 (Dec 18):** the engine still plays at checksum 405e6d40, `test.js` 304.
- **Wave B's progress lives in patches:**

| Patch | Base | What it fixes | How close |
|---|---|---|---|
| j3b2 closest point (`r23j3b2/out/closest/engine.patch`) | `10472aa` | K %, whiffs by type, GIDP, the mix, Lift's in-play slope, doubles, opposite-field HR | fails triples only; j3t measuring |
| r2 + r3 + r5 (`r23r5/candidate.patch`) | `d2d9b59` | ROE, advance-only errors, WP, PB, balks, pickoff errors, the earned-run rule | earned share and one seed's total errors; r6 running |
| k4b–k4f builds | various | location by type | closed (329); kept for the pitch-location pass |
| k2 second run | head | the tunnel both sides, Game Calling | running; likely fails (unmatched bins) |

- **Left in R2.3's second half** (`phase2-r23.md` 6.3): j3b's ship (via j3t, then j3b3), r6, k2, then the drift-base re-pin and the final + mid-point review (one fresh session). b1 (the bullpen) found a roster question, not a manager lever.
- **Open placed gaps (289):** team wins spread (R2.4's plan); G-SOFT (now passes split-half, true SD 0.31 [0.51]); starters' innings (fine); the busiest reliever (b1: 88 innings against MLB's 89; the 60–80 target was the owner's, proposal row 59, a default the owner marked Keep, so re-pointing it is the owner's decision: asked in 342 and again in 348; corrected after the independent review).

## Part 2: the patches pile-up

- **Files:** j3b2 touches `ball.js`, `data.js`, `pitch.js`, `tune.js`; r2 + r3 + r5 touch `ball.js`, `box.js`, `game.js`, `tune.js`, `gamecheck.js` and tests; k2 will touch `pitch.js`, `manager.js`, `ratings.js`, `overall.js`, the Library and the Reference.
- **Tried together** (a scratch worktree on the Phase 2 head): j3b2 + r5 apply with **no conflicts**; `gametest.js 300 7` all checks pass (checksum 29e89871); `test.js` 313 of 319 pass. The six failures: j3b's five known ones (tests that pin the old defaults: bridge, three in pitch, ratings) and **one new, `manager` tag-ups** ("runners tag on deep catches and hold on shallow ones"). It's most likely j3b2's outfield 15 ft deeper (deeper catches, more tag-ups), not the combination. To check when j3b3 ships.
- **Shared numbers:** both move runs (j3b2 about ±0.05 by seed; r2 + r3 + r5 about −0.01); both move the ledger's grounder parts (r2's ROE cut, j3b2's mix). Neither was judged with the other on.
- **Recommendation (Claude's default, S):** ship in this order, each judged on the head that includes the ones before: (1) r2 + r3 + r5 + r6 (scoring and events; the smallest effect on play), (2) j3b3 (the swing), (3) k2 (pitch choices). After each ship, the architect makes the pinned base kit (T3), and the next packet re-reads its before on it. Option not taken: an integration packet now (nothing has passed yet to integrate).

## Part 3: the decisions for the owner to mark (keep / change / revisit)

Of about 90 entries in `defaults.md` since Dec 18, these shape the game; the rest are calibration details.

| # | Decision (Claude's default unless marked) | Where | Why it matters |
|---|---|---|---|
| 1 | **k4 closed after five runs;** the head's pitch locations stay; the tunnel pairing shortfall (16.6 % against 19.9) logged | 329 | the tunnel and Game Calling get less to work with |
| 2 | **j3b's Lift gate is the balls-in-play slope;** the walks–Lift tie goes to R2.4's draw | 297, 298 | changes what "Lift is worth MLB's" means |
| 3 | **The outfield 15 ft deeper** (now a fitted lever, 0–15 ft) | 297, 317 | fixes bloops, costs triples |
| 4 | **Blocking is league-wide; no catcher rating for it** | 295 | no Blocking rating for catchers |
| 5 | **The earned-run rule: the strict reading** of 9.16 on the batter's-error play | 335, 336 | ER and ERA everywhere |
| 6 | **r3's wild pitches from a location grid with one scale;** the engine's low-and-wide tail logged | 295, 306 | wild pitches follow where a pitch goes, not a pitcher's wildness beyond that |
| 7 | **Game Calling's asymmetric form reads the pitcher's arsenal**, not its history | 331 | how a catcher helps which pitcher |
| 8 | **The bottom of the bullpen** (part-season call-ups) is a roster question, not a manager lever | b1 (327) | the franchise's call-ups |
| 9 | **Seeds 1–3 run cool;** gates on them read a cool sample (noted for the re-pin, no rule changed) | 323 | every verdict's level |
| 10 | **The final review and the mid-point review in one session** | 6.4 #8 | the review's independence |
| 11 | **Ship order: errors first, then the swing, then the tunnel** | this review | which patch is judged on which head |
| 12 | **Total errors aimed at MLB's 0.42–0.45**, not "about 0.5" (the owner said "use MLB's" during r2) | 290, 300 | already agreed; listed to close it |
