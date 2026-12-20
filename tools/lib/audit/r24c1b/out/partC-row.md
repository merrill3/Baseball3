# R2.4c1b part C: the row (fork.md 6.2), chosen from part 1's numbers before part 2's first number

**Part 1 (73–75; `partC1-head.json`, `partC1-pAcap@102.5.json`):** the head's liners (10–25°) make about 1,635 more hits a season
than MLB's rate in the same exit-speed × direction cells would give (BABIP .662 against .624–.629). The positive cells are 80–100 mph
to center and the opposite field (80–90 center +229, opposite +253; 90–95 center +321, opposite +257; 95–100 center +264, opposite
+155 a season); pulled liners at 95–110 mph convert **less** than MLB's (100–105 pulled −102). Split by the engine-only category:
**outfield in front 63.2 %, outfield behind 33.7 %, over the infield (8.3–9.8 ft) 3.0 %, infield 0.0 %, 105+ mph 0.1 %.** On A's arm
(`pAcap@102.5`) the excess is the same (about 1,662; front 63.5 %, behind 33.2 %, 105+ 0.4 %): A's cap takes none of it.

**The rule's reading:** the 105+ share is under 50 %, so not row E; the largest share is (c) outfield in front → **row C**; the second,
(d) outfield behind, holds 33.7 % ≥ 30 % → **row D** too. Two rows (the cap).

**Part 2's arms (each on the head and on A's chosen arm `pAcap@102.5`, seeds 73–75, with the ledger):**
| key | arms | row |
|---|---|---|
| `ofReact` (`POS[LF, CF, RF][0]` × f) | f 0.5 / 1.5 | C |
| `route` (`FLD.route`) | 0.83 / 1.0 | C, D |
| `catchAt` (`BALL.catchAt`) | 0.0225 / 0.0675 | C |
| `ofDeep` (c1's: s on `BALL.ofDeep` and `grassOn`) | s 0.5 / 1.5 | D |
| `catchSd` (`BALL.catchSd`) | 0.045 / 0.135 | D |
**Templates (only if no key reaches on A's arm, fork.md 6.3):** row C `tC_ofLD@f`, f ∈ [0.6, 1.0] (grid 0.6 / 0.8 / 0.9 on A's arm);
row D `tC_backLD@f`, f ∈ [1.0, 1.15] (grid 1.05 / 1.10 / 1.15). The C reach is read on A's arm (C's paired effect = (A + C) − A),
the head-base arms read beside.
