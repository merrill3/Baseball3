# The gap scan: trade-offs MLB has and our engine lacks

*The owner's rule, Dec 25, 2026: "Routinely look for gaps like these, pls" (after the uppercut, `state.md` 496b). How it's done is Claude's default.*

**The idea:** the league's totals and one rating at a time can all be right while two things MLB ties together aren't tied in ours. So the same table is made on both sides: each player trait against each result **and each other trait**, with the others held.

- **Hitters:** bat speed, squared up, misses, attack angle, chases, swings in the zone, launch spread, pull, speed; against misses by pitch and height, strikeouts, walks, homers, hits by class, runs.
- **Pitchers:** speed, movement, spots, extension, arm slot, mix; against misses, chases, homers, hits by class, walks, runs.
- **Count as a gap** when ours is outside MLB's error and off by more than a third of it, or has no link where MLB's is sure. Regulars and part-timers both, since who keeps a job bends the table (496b).
- **Each gap gets a line in `map.md`** with a step, or a reason it is left. Nothing is fixed inside a scan.

**When:** a full one on step 4b13's frozen point; again at 7c and in R's final review. A short one (only the traits a step touches) in every shipping step's last report.
