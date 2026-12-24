# R2.4 step 4b5: aim, corners, swings and umpires by count, together (the brief)

*Dec 24, 2026; the architect, session 3. The owner's OKs, the same day: corners, then the aim measured once more and built only if it passes everything; "match mlb on umpires and swings by count". The rest is Claude's default. Kind: ship. **The aim has this one measured try and, if one point meets every target, one build; if it misses, the aim closes for R.** This half: the rule, the fit and the trial. Then a second reader, then the build.*

**The question:** in each of the 12 counts, do pitches land where MLB's do, and do hitters and the umpire treat them as MLB's do, **with the league's totals still right?**

**Why one step, against the map's size rule:** alone, each part fails on walks, strikeouts or first-pitch strikes, because today's faults cancel (479, 480, 481; every layer played in 481b part 3). So it is built and written down **in layers**, to give a miss a name.

## What comes in
- **Start: the reader's point `tools/lib/audit/r24-04b3/reader/points/MJr.json`** (all 81 season lines on seeds 104 to 109; crude fits). Its mechanisms: `tools/lib/audit/r24-04b2/aim.patch`, `r24-04b4/trial.patch` and `r24-04b3/reader/mech.py`; how they go together: `r24-04b4/reader/play.sh`. Measuring tools: `r24-04b3/reader/` (`arms.py`, `fit.py`, `lib5.py`).
- Rulings: `state.md` 479c, 480c, 481c.

## What may move, in this order
1. **Aim:** 4b2's 97 numbers are **frozen** in MJr. Not refitted.
2. **Corners:** five numbers (`callRound`, `callOut`, `eyeRound`, `eyeOut`, `takeAll`; `takeAll` at most 1.05).
3. **Zone % by count:** the 12 there now, to MLB **2025**.
4. **Swings by count:** the hitters' 24 there now (`CPU.swing.line`, `.take`).
5. **The umpire by count:** two numbers, a step a ball and a step a strike.
6. **`reach`:** one factor on all types, 0.96 to 1.00.

Nothing else: not swings or `reach` by pitch type (4b8), not whiffs by place (4b9), not the hook, scatter, links or contact. `war.js` compares catchers' framing at like places: it must know the count and the round distance too.

## Gates (write each limit before any season)
Places compared at like places, as in 4b4. "Off" is within 0.3 ft.
1. Called strikes on takes just off two edges and just off one: MLB 2025-26. Just inside a corner: 2025. 4b4's limits.
2. Swings on the same three places: MLB 2024-25. 4b4's limits. **481b's point sits at -2.3 off two edges, limit 2: look here first.**
3. Called strikes by count at like places, 12 counts: MLB 2025.
4. Swings by count, in the zone and off it, 24 cells: MLB 2024-25.
5. Zone % by count, 12: MLB 2025.
6. Where pitches end up by type (4b2's aim lines), as they stand.

For 3 and 4: the average miss is **at most half of today's**, and no count ends farther from MLB than today beyond noise. Size the noise from saved seasons.

## Guards
- 4b4's season lines (`tools/lib/audit/r24-04b4/rule.json`), with **every MLB number's years written down**. Walks stay at 8.13 without intentional walks.
- **Starters' innings:** no farther from MLB (5.10, 2025-26) than today's engine, plus 0.1. The old line was drawn around our own number.
- **New:** wild pitches and passed balls a team-game (MLB 0.34), no farther than today plus 0.03; first-pitch swings (MLB 31.8 %), no farther than today plus 1; strikeouts looking, printed.
- **MLB's numbers leave out what the game hasn't got** (owner, Dec 24): intentional walks, bunts, pinch hitters.
- `worth`, the ladders, old saves, season time and save size belong to the build: name the scripts and run them on today's engine now.

## The trial
- Off by default, on salted copies; `js/` unchanged. Push the plan, the rule and predictions **before the first season.**
- Fit on seeds 104 to 109, at most six rounds. **Write the way of choosing a point first.** Freeze one point.
- **Read it once on fresh seeds 257 to 268,** both engines. Never 79 to 90, 97 to 99, 122 to 127 (the reader's), 233 to 256 (the judge's).
- Lint and size the rule both ways: a good build passes at least 85 %; today's engine fails.
- **The one fallback, named now:** if no point with the umpire passes on 104 to 109, fit layers 1 to 4 and 6 without layer 5 and freeze that. It is chosen on 104 to 109 only, never after 257 to 268 are read.
- If nothing passes everything: say which line stops it and what lever would move it, and stop. Move no line.

## Handed on
4b8 swings by pitch type · 4b9 whiffs by place · the hook · the umpire's lean to one side (4c).
