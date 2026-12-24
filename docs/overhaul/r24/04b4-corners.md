# R2.4 step 4b4: the strike zone's round corners (the brief)

*Dec 24, 2026; the architect, session 3. The owner's OK the same day ("Okee") to: round the corners to match MLB, then the aim measured once more (4b5). Everything else here is Claude's default. Kind: ship, 0 of 2 tries. This half: MLB's targets and the trial. Then a second reader, then the build.*

**The question:** do our hitters and umpire treat a pitch just off a corner as MLB's do?

## What comes in
- `state.md` 479b part 5 and 479c. Within 0.3 ft of the zone (479b: MLB 2024-25, the aim point's seasons; read today's engine again):

| | MLB, off one edge | MLB, off two | Ours, off one | Ours, off two |
|---|---|---|---|---|
| Swings, % | 45 | 29 | 45 | 41 |
| Takes called strikes, % | 18 | 2 | 19 | 12 |

- **The straight-line distance alone isn't enough** (479b's "round": swings 40, called strikes 10 off two edges), though 479c words it so. MLB's zone is rounder than that: best radius 0.5 ft for umpires, about 0.8 for hitters.
- **Radii put in with nothing refitted overshoot** (walks 10.3, runs 4.8): hitters stop swinging at too much. So their swing level is refitted with it.
- Start from today's engine (`js/` as it is), **not** from the aim point. Scripts to look at: `tools/lib/audit/r24-04b2/reader2/` (`radius.py`, `radcopy.py`, `round.py`, `umpfit.py`).

## What may move
The umpire's corner radius and one shift of the umpire's edge; the hitters' corner radius and **one** shift of how far off they swing (and, if in-zone swings need it, one number for takes). All the same in every count. **Not** by count (the umpire's one zone and the two-strike swings are Session 18 owner's choices; step 4b3's), not aim, scatter, links, `reach` or whiff numbers. Look for every other place that reads `zoneEdge` (`pitch.js`, five more) and say for each whether it should stay a box. The zone drawn on the screen stays as it is.

## Gates (at most eight; numbers and limits written before any season)
1. Called strikes on takes just off two edges. 2. The same just off one edge. 3. Called strikes on takes just inside a corner. 4. Swings just off two edges. 5. Swings just off one edge. 6. Swings just inside a corner. 7. Chase % and in-zone swing %, no farther from MLB than today.
Compare at like places, since our pitches land elsewhere than MLB's (that is 4b5's). MLB's years by rule 7 of `map.md`; 2026's called zone moved, so test it apart.

## Guards
Every season line of step 4b's rule (`tools/lib/audit/r24-04b/rule.json`), beside today's engine, with one change ruled in 479c: **walks against MLB without intentional walks, 2021 to 2025, 8.13 %.** Hit batters 0.97 to 1.27 % of plate appearances. Runs, home runs, strikeouts. The by-pitch card is printed (map rule 9b). `worth`, the ladders, old saves and the season's time belong to the build: name the scripts and run them on today's engine.

## The trial
- Off by default, as a patch on salted copies. Fit on seeds 104 to 109, at most six rounds; freeze; read once on 110 to 121. Never play 79 to 90, 97 to 99, or any seed from 122 up. The judge will use seeds from 233 up.
- Write the way of choosing between points before the first season.
- Lint and size the rule both ways with the shared judge: a good build passes at least 85 %; today's engine fails.
- If no point passes everything: say which line stops it, what lever would move it, and stop. Move no line.

## Handed on
4b5 (the aim, on top of this) and 4b3 (umpires and swings by count).
