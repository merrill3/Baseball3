# The gap scan: trade-offs MLB has and our engine lacks

*The owner's rule, Dec 25, 2026: "Routinely look for gaps like these, pls" (after the uppercut, `state.md` 496b). How it's done is Claude's default.*

**The idea:** the league's totals and one rating at a time can all be right while two things MLB ties together aren't tied in ours. So the same table is made on both sides: each player trait against each result **and each other trait**, with the others held.

- **Hitters:** bat speed, squared up, misses, attack angle, chases, swings in the zone, launch spread, pull, speed; against misses by pitch and height, strikeouts, walks, homers, hits by class, runs.
- **Pitchers:** speed, movement, spots, extension, arm slot, mix; against misses, chases, homers, hits by class, walks, runs.
- **Count as a gap** when ours is outside MLB's error and off by more than a third of it, or has no link where MLB's is sure. Regulars and part-timers both, since who keeps a job bends the table (496b).
- **Each gap gets a line in `map.md`** with a step, or a reason it is left. Nothing is fixed inside a scan.

**When:** a full one on step 4b13's frozen point; again at 7c and in R's final review. A short one (only the traits a step touches) in every shipping step's last report.

## Spot the fake (added Dec 25, 2026, after the owner: "we look only at averages, which tend to even out ... hiding the pros and cons, good fits and bad fits. We need a better way to look for tradeoffs")
`tools/lib/audit/r24arch/spotfake.py`: each trait is turned into a player's rank inside the season, so **averages, spreads and shapes are gone and only the ties between traits are left.** A program then tries to tell our player-seasons from MLB's. 0.5: it can't. Whatever gives us away is a missing or extra trade-off, also one nobody thought to look for.

**The scan has four layers:**
1. **Spot the fake,** hitters and pitchers: the score, and the pairs of traits farthest from MLB's.
2. **Prices:** what a trait goes with, the others held (the table above).
3. **Fits:** the same player split by pitch, place, count and runners; and pitchers against hitters by kind. Is a weakness as narrow as MLB's?
4. **Twins:** a handful of MLB kinds of player (the slap hitter, the all-or-nothing slugger, the sinkerballer), built by their traits in ours: do they win and lose the way MLB's do?

A scan needs 3 or more seasons a side and takes about 2 minutes to play and half a minute to read.

**Fifth layer: whole shapes** (Dec 25, 2026, the owner: "the full story(distribution)"). `shapes.py`: the full curve, ours beside MLB's, for a ball, a swing, a pitch, a plate appearance, a half-inning, a team-game and a player-season: mean, spread, both tails, and the gap in shape beside how much MLB's own seasons differ. About 15 seconds. **Every shipping step's report prints it before and after.**
