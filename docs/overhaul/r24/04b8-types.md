# R2.4 step 4b8: swings by pitch type (the brief)

*Dec 24, 2026; the architect, session 3. It starts from 4b5's engine (`gametest` checksum 40dc179d). Claude's defaults; the owner's rule is "match MLB". Kind: ship. Try 1. This half: the rule, the fit and the trial, on copies. Then a second reader, then the build.*

**The question:** do hitters swing at each type, off the zone and in it, as often as MLB's hitters do **at like places and counts**, with the league's totals still right?

**Where it stands** (482b, off the zone, like places, ours less MLB): four-seamers +3.6, sinkers +6.4, cutters +1.0, sliders -3.6, sweepers -1.5, curves -3.8, changeups -5.8, splitters -6.6. **With two strikes sinkers are +14.1:** the whole shortfall in strikeouts looking (21.7 %, MLB 23.4).

**Strikeouts are too low, and we know why** (483a): 21.97 % of batters, MLB 22.5. Split in two: **swinging 17.2, MLB 17.3; looking 4.8, MLB 5.3.** So nearly all of the gap is strikes hitters should take and don't, mostly sinkers. **Don't lower `reach` to win strikeouts back;** mend the looking ones.

## What may move
1. **The hitters' lean by type,** one number a type where the noise allows, else a small family. **Sinkers stand alone.** First find out what in the engine makes the gap (the movement hitters read, the drop they expect, the noise in their eye; `TYPE.chase` is about missing the ball off the plate, not about swinging) and say which lever is the cause and which only covers it. Prefer the cause.
2. **Two strikes:** a second number only if one a type leaves the sinker's two-strike gap past its limit.
3. **`reach` by type,** so each type's whiffs stay where they are.
4. The levels by count (`CPU.swing.line`, `.take`) may move together, to hold 4b5's gates.

Nothing else: not the aim, corners, umpire, whiffs by place (4b9), scatter or contact.

## Gates (limits written before any season; noise sized from saved seasons)
1. Swings off the zone by type, like places and counts, 8 types: MLB 2024-25 (check 2021-25 first; the wider window only if it is steady).
2. The same in the zone.
3. Two-strike swings off the zone by type; **strikeouts looking and swinging, each a share of batters** (MLB 2024-25: about 5.3 and 17.3; work them out exactly, without bunts). Strikeouts in all end no farther from MLB than today.
4. **4b5's gates, all of them, as they stand.**

For 1 and 2 the average miss is at most half of today's, and no type ends farther than today beyond noise. **Use the reader's model** (`tools/lib/audit/r24-04b5/reader/like.py`) beside 4b4's grid: they disagreed in 482b. Say which one judges, and why, before any season.

## Guards
4b5's season lines, plus: whiffs by type (MLB, not our own number), runs by type (the by-pitch card: changeups must come back toward MLB), the spread of chase and strikeouts among hitters, what Discipline and Command are worth (482b's `reader/worth.py`; Discipline fell from 7.9 to 6.2 in 4b5 and should not fall further). **Rehearse the build's guards on the frozen point** (tests, ladders, worth, old save, season time): 482c found one that would have failed for the wrong reason.

## The trial
As 4b5's: plan, rule and predictions pushed before the first season; the way of choosing a point first; fit on 104 to 109, at most six rounds; one frozen point, read once on **269 to 280**; the judge's seeds are **281 to 304**. If nothing passes, name the line and the lever, and stop.

---

# The second trial (Dec 24, 2026; report 485)

**What changes from the first trial, all of it written here before a season is played** (`state.md` 484c). Everything not named here stands as above and as in `tools/lib/audit/r24-04b8/plan.md`.

## The mechanism
The first trial's, unchanged: a lean and a take by type, a third number for two-strike sinkers. **One addition: hitters' accuracy by strikes.** At like places ours miss 1.9 points too seldom with no strikes, 1.1 too often with one, 0.9 too often with two (484b; the same pattern by a second method, `architect/strk.py`). `SWING.twoStrike[0]` (0.80) may move, and one number for one strike comes in beside it (today that is 1). No strikes stays at 1; `reach` by type holds the level.

**Start from** the first trial's point with sliders' `reach` 1.0085 and `twoStrike` 0.77 (484b played it). Fit on **104 to 115**, at most five rounds.

## The rule: five changes
1. **New gates: whiffs a swing with no, one and two strikes,** at like places and types, MLB 2024-25: the average miss at most half of today's, none farther than today beyond noise.
2. **The walk spread: 1.75 to 2.76** (MLB's lowest season less two standard errors; today's room above).
3. **The spread of strikeouts between pitchers,** drawn around our own engine the same way: the same form, worked out from MLB's seasons before the fit.
4. **The six-type ground-ball average: 0.12.** The eight-type one stays 0.10.
5. **Strikeouts looking against MLB 2025's 5.15,** the year the umpire is set to.

**Every other line stands, sliders' whiffs too.** Printed, not judged: called strikes by side of the plate; sinkers off the zone with two strikes by the reader's own method (they may be 3.4 low); whiffs by place.

**The noise check** (charter 5.6): today's engine against itself passes at least 90 % on every line this step isn't meant to move. Name the lines left out and why.

**Known before the start:** strikeouts in all may land near 22.1 (MLB 22.4). If the swinging half is right (17.16) and the looking half is no worse than today, that is the umpire's step (4b11), not this one's.

## The read
**24 seasons a side, seeds 305 to 328, once.** The build's judge keeps 281 to 304. Freeze a point only if the tool gives it 85 % or more at 24 seasons on 104 to 115; if none does, say what holds it down and stop without the read.

**If it passes:** rehearse the build's guards on the point (tests, both ladders, worth, old save, season time), naming each moved value and whether it moved toward MLB.

---

# The third trial, the last (Dec 24, 2026; report 486)

**Why there is one, and which door** (`part1-charter.md` 5.11 R2; `state.md` 485a): Door A, *keep going, it's attainable*. The second trial stopped because this brief held one number still. With that number free, a played point missed no line of 252 (84 %).

## What changes from the second trial
1. **`SWING.noStrike` may move** (1 today, about 1.05): hitters' inaccuracy with no strikes, beside the ones for one and two. MLB's hitters miss more early at like places (+4.2 points against their own average, +1.5 with one strike, -4.5 with two).
2. **Start from round 4** (`trial2/out`, arm d4). At most five rounds on **104 to 115**.
3. **Sliders' run value is the weak line** (86 % alone; today -0.16, round 4 -0.34, MLB -0.14). Aim it well inside, with sliders' own lean, take and `reach`; if that takes something from their whiffs or swings, say what.
4. **A second look before the read,** since a point chosen on its own seasons flatters itself: play the frozen point and today's engine on **116 to 127**, which no point of this step was ever chosen on. Go on to the read only if no line misses there **and** the chance at 24 seasons is 85 % or more on those twelve. **If it isn't, stop:** no refit after 116 to 127 are seen.
5. **The read: 305 to 328, once.** The build's judge keeps 281 to 304.

**The rule is the second trial's, line for line** (`trial2/rule.json`). Nothing is loosened, no line added or dropped. Everything else stands as above, the rehearsal of the build's guards too.

**If it misses:** step 4b8 closes with its limit named. A fourth trial needs the owner.

# The fourth trial (Dec 24, 2026; report 487)

**Why there is one:** the owner's OK (Dec 24: "Ok." to "a fourth try at swings by pitch type, with that one cutter aim change added"). The third trial's point missed none of 252 lines twice, but cutters' zone % behind in the count left too little room (60.61, limit 60.65). `state.md` 486, 486a.

## What changes from the third trial
1. **One thing more may move: `CPU.pitch.zoneType.FC`,** cutters' lean toward the zone (0.0394 today). Aim cutters' zone % behind at **about 60.1 to 60.2** over 24 seasons (MLB 59.65), not just inside the limit. It acts in every count, so print cutters' zone % ahead and even against MLB too, and their use, run value, whiffs and hit batters.
2. **Start from the third trial's `point.json`.** Everything in it stays, except cutters' own `lean`, `take` and `reach`, and those only if the new aim pushes a cutter line out of the middle. No other type and no share moves: this try adds one repair, it doesn't refit the step.
3. **Fit on all 24 spent seasons, 104 to 127** (the point and today are already played there). At most three rounds. First measure the slope on a few of those seasons, then set it once.
4. **There is no second look.** It guarded against choosing a lucky point on 12 seasons; here the fit rests on 24, and almost nothing is chosen. Instead the bar before the read is higher: **no line missed and 92 % or more** at 24 seasons on 104 to 127. If three rounds don't get there: stop.
5. **The read: 305 to 328, once,** both engines. Then the guards, with the rehearsal of the build's ladders. The build's judge keeps 281 to 304.

**The rule is the second trial's, line for line.** Nothing is loosened, added or dropped.

**If it misses:** the step closes and keeps today's swings; the architect goes on to 4b9. No fifth.
