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

## Checkpoints: the whole curve inside the work, not after it (Dec 25, 2026)
*The owner: "we really need to proactively combat working only with averages ... installing at least a few checkpoints across the distribution may help us get it done well in a few goes instead of multiple edits." How is Claude's default.*

`tools/lib/audit/r24arch/checkpoints.py`: 114 fixed places on both sides: both tails and the middle of exit speed, launch, bat speed and pitch speed; share and hits by launch and by exit speed; which way balls go; misses by pitch kind, height and speed; swings by who is ahead; big and small games; the 10th, 50th and 90th player. The allowance comes from MLB's own seasons and chance. **It costs no extra seasons:** it reads those a step plays anyway, in about 15 seconds. An MLB season read against the other two has 2 to 9 out; the engine of Dec 25 has 59.

1. **In the brief:** the step names the places it owns (three or more for each lever: low, middle, high), and what each is today.
2. **In the fit:** a lever is fitted to its places, never to an average alone.
3. **Before the seasons:** the expected number at each owned place is written down.
4. **After:** the whole list, before and after. **A place that was in, or under 2 allowances, and ends 2 or more out is a new break:** it is fixed, or the architect rules why it may stay, before the point is frozen.
5. **Not pass or fail for each of the 114:** chance alone puts some out, and a step can't own them all. Gates stay few. Places out that no step owns get a line in `map.md`.
6. **The end:** R2.5's levels are done when no more are out than for an MLB season (9), or each one left has a named reason.

Limits: the edges of the strike zone are fixed (1.5 to 3.5 ft, 0.83 ft), so its swings and chases by count are not the rules' own; fits between players are spot the fake's job, not this one's. It starts with step 4b13's second setting, as a reading for its first.

## Two habits for every brief (the plan review, Dec 25, 2026; Claude's default; `state.md` 496v)
1. **Three columns beside every gate:** MLB's number (never "today's"); what MLB trades for it, or the parts it is made of; the later step that moves it (if there is one, record it, don't gate it).
2. **The debt list** (in `map.md`, made by report 501): any lever set away from MLB's measured value to save another number. Read it before writing a brief.
- **A rating's worth** is recorded with its parts (homers, strikeouts, the rest) beside MLB's. Outside MLB's bracket by more than two errors: name the cause, never tune it at a step (496t, 496v).
- **Before the checkpoints run on a new machine:** `python3 -I tools/lib/audit/r24-rule2/ruler.py /root/b3-audit/cache /root/b3-audit/ruled` (15 s): Savant's 2026 places pitches at the middle of the plate (501, 501a).
