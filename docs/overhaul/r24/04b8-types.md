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
