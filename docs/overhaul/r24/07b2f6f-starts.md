# Step 7b2f6f: the other half of the pair: do our balls lie too far from our men, or our men from the balls? (paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 583. **Based on:** docs version 536; 579, 579a, 582, 582a.

## Why
582: with reach mended, 37 more balls of 1,000 get through than in MLB, because our balls lie 2 to 3 ft farther from our men (feet aside at third 4 8 14 20 in MLB, 6 11 16 23 in ours). That is the fault the too-long reach has been cancelling. Before anything is proposed to the owner it needs a cause, sized on MLB alone.

## Savant's columns you may use
As listed in 579 (starts and points on 15 ft cells, Savant's own distance and side, estimate, exit speed, batter's side, flags, year, role), joined to the pitch files for the batter, the pitcher's hand, the count, outs and bases, `hc_x`/`hc_y`, launch speed and angle. Say how many plays join and weight as in 567.

## Do (tell your numbers first in `plan.md`, pushed)
1. **The balls alone.** Direction of low balls (85 mph up, and all), by batter's side and pitcher's hand: MLB's from the pitch files against ours, 5 10 25 50 75 90 95 and the share in 5-degree bands. *No Savant point in this.* If these differ, the fault is in the bat, not the field: say so and size it.
2. **The men.** Of the variation in an MLB infielder's start (angle and depth, the cells' blur taken out as in 579): how much goes with **the batter** (his own share of pulled grounders, from other seasons or other games so it isn't the same balls), the pitcher's hand, the count (two strikes), outs and bases, the fielder himself, and what is left. Slopes with errors by people; 2026 apart. *Survivors: a batter with few grounders has a noisy spray; shrink or cut and say which.*
3. **How ours are placed today** (read the code: the side, the tilt, `BALL.spot`, the runner's speed) and the same table for ours.
4. **Close it on the bench.** Ours placed by MLB's rule from part 2 (sized on MLB alone, nothing fitted to an outcome): feet aside 25 50 75 90 by position against MLB's; what is left of the 2 to 3 ft; what part Savant's point (.8 to 1.3 ft) and the missing 98 mph hits could be.
5. **All together, a read** (no arm kept): the door shut, reach mended (both readings: later step; shorter glove), third's start narrowed, starts by batter. Through of 1,000; feet aside; stops by feet at equal seconds; close to him; outs of 100; **infield hits** (and what MLB's infield hits are made of: knock-downs, late throws, slow rollers, by Savant's flags and exit speed, so the 24 short have a name). 2026 beside.

## Rules
- Measured or guess on every claim; percentiles beside middles; the charging both ways where it matters; nothing fitted to the rows that judge it.
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. If your context is near its limit, say so and stop at a pushed commit.

## Report (section 583)
The measure first (the balls; the men's slopes); what closes and what is left; the read with all together; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
