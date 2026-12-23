# Step 2: how MLB's pitchers choose and aim, measured (part 1: MLB only)

*Measure, ships nothing; a Sonnet cloud session; branch `claude/r24-02-mix`; report `state.md` **454**. Runs beside step 1's judge, because it reads no engine number and changes no `js/`. Part 2 (the engine beside these tables, and what the mix does to the platoon edge) is written after the sweeper is merged.*

**The question.** Steps 3 (arsenals), 4 (pitch choice) and 4b (aim) need MLB's numbers in a form a generator and a manager can use. What are they, which of them hold still, and how simple may the rule be?

## Definitions (fixed)
- **Data:** releases `audit-cache-v2` (2024-26) and `audit-cache-v3` (2021-23), hashes checked against their manifests; regular season; bunts out of nothing here (a pitch is a pitch).
- **Types:** FF SI FC SL ST CU CH FS, with KC and SV in CU and FO in FS; PO UN FA EP KN CS SC left out.
- **Owns:** a pitcher-season of 300+ pitches owns a type he throws at 3 % or more (`r24b/arsenal-sizes.py`); every size and ownership number also at 5 %.
- **Role:** by outing. A starter is his team's **first pitcher of the game**, found from the data, not "pitched in the first inning". A pitcher-season's role is the one with most of his pitches.
- **Side:** same = `stand` equals `p_throws`. **Horizontal place** is turned so that + is the pitcher's arm side. **Height** is in the batter's own zone (0 the bottom, 1 the top).
- **Error:** 95 % bootstrap over pitchers, 400 draws. A cell under 500 pitches is printed and flagged, never used for a rule.

## Parts
1. **Arsenals.** Sizes by role (the whole distribution). For each type: the share of starters and of relievers, left and right, who own it. For each pair of types: how often owned together against what independence gives.
2. **Shape and choice of pitches (the owner's choice, Dec 12: pitches that suit the pitcher).** For each type, does owning it, and how much it is used, follow the pitcher's own fastball speed, arm angle, spin rate and four-seam ride for his arm angle? One logistic (owning) and one linear fit (log use among owners) a type, role held. **Fit on 2024-25, read on 2026;** state how much better than role and hand alone, out of sample. A type where it isn't better is reported so.
3. **Rank:** the mean use of a pitcher's 1st to 6th pitch by role.
4. **Choice.** For a pitcher who owns a type: log(use in the cell / his own season use), by side (2) × count (12), pooled over pitchers. **Is a simple rule enough?** Compare side + count (added) with the full side × count table: the largest and the mean cell miss, in points of use. Then, with side and count held: runners in scoring position, the time through the order, and the pitch before (same type again).
5. **Aim.** By type × side × count group (ahead, even, behind, two strikes, 3-0): the mean and spread of the place, and the shares heart / shadow / chase / waste. Again: is type + side + count group enough?
6. **What holds still.** Every number of parts 1 to 5: 2021-23 against 2024-26, and by season. Sort each into **steady** (within 2 standard errors, or a difference under 0.5 points of use or 0.5 in), **moving**, or **a rule change of 2023**. The last list is the packet's most used output.

## Checks before any new number is believed
The scripts reproduce, on 2024-26 and this repository's earlier definitions: starters 4.91 and relievers 3.88 pitches; changeups 4.4 % same side and 15.5 % opposite; sinkers 21.8 and 11.6 (`state.md` 443). **One known conflict to settle:** the fastball drop with runners in scoring position is 4.3 points in `spec.md` 52 and 2.27 in the ledger's G-STRETCH row (68). Say what each measured, and give the number with side and count held.

## Output
Tables as JSON (one file a part, each cell with its n and interval) and a text page a part in `tools/lib/audit/r24-02/out/`; scripts that run from the committed code, each in about a minute or split by season and run in parallel; raw data stays out of git. **The report opens with one page: the numbers steps 3, 4 and 4b would use, each with its seasons.**

## The fork (set now)
- **Part 2:** out of sample no better than role and hand for a type → step 3 draws that type by role and hand.
- **Part 4:** side + count misses every cell with 500+ pitches by at most 1.0 point → step 4 uses the added rule; else the table.
- **Part 5:** the same with 1.0 in and 2 points of zone share.
- Nothing is decided here about whether the engine is off: that is part 2 of this step.

## Gates
`js/` unchanged; `node tools/test.js` prints `all tests passed`; the checks above; every table re-made from the committed scripts.

## Limits to say
Ownership at 3 % depends on labels, and Statcast's labels changed over the years (the sweeper from 2021 on is relabelled backwards); correlation isn't cause: a pitcher may throw a cutter because his four-seamer is flat, or the reverse.

**Prediction (the architect):** part 2 helps for SI, FC and FS and little for CU; part 4's added rule fails on two-strike cells; part 5's holds; the sweeper, sinker and curve are moving.
