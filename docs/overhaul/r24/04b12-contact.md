# R2.4 step 4b12: how hard each pitch type is hit (the measuring brief)

*Dec 25, 2026 (Korean time); the architect, session 3. Kind: measure and plan; nothing ships. Branch `claude/r24-04b12-measure`, report `state.md` **494**. The owner's choice (488b): measured first, built only if the numbers say it can work.*

**The question:** MLB's hitters hit four-seamers hardest and changeups softly; ours do the reverse. **Is there a true cause we can put in the engine that gives MLB's order, together with the bat's path (493), without breaking homers, 110+ mph balls or runs?**

## What we know
- MLB, mph on balls in play (488b): four-seamers 90.6, sinkers 89.1, cutters 87.8, curves 87.5, sliders 87.3, splitters 86.6, changeups 85.9, sweepers 85.7. Ours: about 86 for four-seamers, 87 to 88 for the rest.
- Exit speed falls 0.17 mph for each mph of pitch speed; MLB +0.21. The depth, bar and timing losses grow with pitch speed (403). Taking that out alone closes 28 % of the gap (405); moving each type to MLB's efficiency with a cap got +3.0 of +5.3, on transforms only.
- **493:** the path change (arm 2 or 1) doesn't mend exit speed by type (average gap 3.6 before and after). Scaling it by type (arm 3) made run values run away: four-seamers +0.46 a 100, sweepers -0.73. **A cause is wanted, not a scale by type.**

## Do
1. **Check 493 first,** in an hour or less, by your own code: MLB's misses by height for four-seamers and changeups, the straight line of the bat's middle with height, and that ours has none. Say if you'd trust it.
2. **MLB: where the order comes from,** 2024 to 2026 where steady, on tracked swings. For each type: bat speed, the most the swing could give, squared-up share, launch angle and exit speed together, by height, place, count and pitch speed. **At one type, is a faster pitch hit harder, by how much, and is it the pitch's speed or cleaner contact?** Compare the same hitter against himself. How do timing (contact point in front of the plate) and the bat's plane against the ball's differ by type?
3. **Ours, the same table,** today's engine and with 493's path change. Follow the losses through `js/core/pitch.js` one by one: how much each takes from each type.
4. **The levers:** one to three, each a cause; by arithmetic, then on seasons. For each: the order by type, the slope on pitch speed, homers, 110+ mph and 95+ mph shares, best-hit balls by type, BABIP, run value by type, what velocity is worth to a pitcher (it must stay worth having), Raw Power, Barrel and Timing. **Homers must be mended for the right reason:** four-seamers hit harder and lower.
5. **Answer yes, partly or no,** with a chance. If yes or partly: one step with 4b9b or two; gates sized to noise, guards, starting numbers. A partial answer is fine: say how much of the order it gets.

Up to **16 trial seasons** on copies, seeds 104 to 127, as arithmetic checks, not fits. 4b9's second trial runs beside you: use at most 2 jobs at a time and leave its branch alone. `js/` stays unchanged.

**Goal A was closed as one big goal** (95 to 105 mph share, tails and order together; 407). Don't reopen the share or the tails: only the order and the slope. They are guards here.

**Report:** the answer first, the case against it, your defaults, what isn't verified. Plain, short words.
