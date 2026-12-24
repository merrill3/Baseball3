# R2.4 step 4b9b: misses and fouls by height and pitch type (the measuring brief)

*Dec 25, 2026 (Korean time); the architect, session 3. Kind: measure and plan; nothing ships. Branch `claude/r24-04b9b-measure`, report `state.md` **493**. It runs beside 4b9's second trial and doesn't touch it.*

**The question:** MLB's hitters miss fastballs up and hit them down, and miss slow pitches down. **Why don't ours, and what is the smallest true change that would make them?**

## What we know (491, part 4)
| % of swings missed | High, just off | High, just in | Low, just in | Low, just off |
|---|---|---|---|---|
| Four-seamers: MLB 2025 | 41 | 29 | **9** | **16** |
| Ours (4b9's point) | 35 | 24 | **26** | **38** |
| Changeups, splitters: MLB 2025 | 26 | 19 | 32 | 46 |
| Ours | 38 | 25 | 25 | 41 |

One number (edges moved by how much a type rises) helped the high edge but left four-seamers down almost alone: +15 to +12.

## Do
1. **MLB's table,** cache v2, 2024-25 (2021-25 where steady; decide before you see ours): misses, fouls and in play a swing by height (at least six bands from well under to well over the zone), by type, inside the plate's width and off it apart. With noise. Is it the type, its rise, its speed, its approach angle, or where in the height a hitter's bat path lies? **Test it within a type:** do four-seamers with more rise get more misses up and fewer down?
2. **Ours, the same table,** from stored seasons, today's engine and 4b9's point (`tools/lib/audit/r24-04b9/point.json`).
3. **The cause in the engine.** Follow a swing through `js/core/pitch.js`: what a hitter expects of a pitch's drop, how the vertical miss is made, where the bat aims. Which part lacks height, or type? Say what is *measured* and what is a *hypothesis*.
4. **Levers,** one to three, each a cause if possible: what each would change by arithmetic, what follows it (ground balls and launch angle by height, homers on high fastballs, strikeouts, chase, runs by type, what high-rise fastballs are worth), and whether it helps the high edge that 4b9 can't reach. **Look at launch angle and exit speed by height and type too:** if the same fault makes both, one step should mend both, or 4b12 should know.
5. **The plan for the step:** gates sized to noise, guards, starting numbers, a chance. Say if it should be split, or if it isn't worth doing.

Up to 12 trial seasons on copies, seeds 104 to 115 only, as arithmetic checks, not fits. `js/` stays unchanged. **At most 2 jobs at a time.**

**Report:** the answer first, the case against your plan, your defaults, what isn't verified. Plain, short words.
