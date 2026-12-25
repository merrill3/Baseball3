# R2.4, the joint build, packet 2c: balls hang as long as MLB's, and outfielders run as MLB's do (the brief)

*Dec 25, 2026; the architect, session 3; Claude's defaults. On the copy only; the fielders' session goes on with it after 514. Report 515.*

**The question:** can one flight match MLB's distance *and* time in the air, and do MLB's own outfielders (their spots, their legs) then give MLB's singles and doubles with no patch?
**Why:** 512's flight was fitted on distance alone. Beside MLB's own chances (Savant's outfielder range pages) our balls at 14 to 22 degrees come down about .1 s too soon, and at 35 to 60 about .1 to .2 s too late (`r24-04jb3/out/hang.txt`). 512's outfielders, 6 ft deeper and .2 s slower than MLB's, hid it.

## Do, in this order (same branch, `claude/r24-04jb-3`)
1. **The clock first.** Savant's time runs from the pitch's release. The test of that isn't clean yet (seconds more for each second of the pitch: 7.1 at 90 mph and up, .45 under it, 1.0 together). Say how sure the *level* is; the *shape by launch*, .3 s from end to end, doesn't hang on it.
2. **Refit the flight on distance and time together,** all 2024 to 2026 balls: fit on two years, test on the third. Likely place: how backspin (lift, and the drag that comes with spin) grows with launch. Whole spreads: by launch, exit speed, side, and at like balls. Few numbers; each one physical.
3. **Then MLB's spots and legs in, 512's patch out.** Refit nothing in contact unless homers or doubles told leave their gates.
4. **Doubles:** with everything in, MLB's own balls give 8.0 for 100 in the air, MLB 8.7. Find where (down the lines, gaps, the wall, or outfielders cutting balls off and throwing) before any mend.
5. Expected numbers in `plan.md`, then 901 to 904 with 514's double plays in, then 905 to 908 (seen, say so) and 104 to 106 for the whole curves.

## Gates
Time in the air within .05 s of MLB's in every 5 degrees from 14 to 60, distance within 3 ft in the same cells and 1.5 ft on the five sides at 100 mph and 28 degrees; singles, doubles and homers for 100 of MLB's own balls within 5 % by launch; then 512's totals, and the gates in `04jb-field.md`.
**Not here:** contact by type, aim, whiffs, ratings, `js/`. **The report:** as in `04jb-field.md`.
