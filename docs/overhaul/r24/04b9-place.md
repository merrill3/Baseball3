# R2.4 step 4b9: misses and fouls by place (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. It starts from 4b8's engine (`gametest` checksum 2f46565d). Claude's defaults; the owner's rule is "match MLB". Kind: ship. Try 1. This half: the rule, the fit and the trial, on copies. Then a second reader, then the build. Branch `claude/r24-04b9-trial`, report `state.md` **490**.*

**The question:** when hitters swing, do they miss, foul off and put in play each pitch as often as MLB's **at the same place**, with the league's totals still right?

## Where it stands
- **Misses by place, ours less MLB, points a swing** (486): inside edge +12, outside +3, low -4, high -3. Just off the inside edge ours miss 35 %, MLB 18 (481). Off two edges ours 40, MLB 56; just inside a corner ours 22, MLB 31 (480b).
- **The cause for the inside edge is known:** `pitch.js` uses one distance off the zone for misses and doesn't know which side the pitch is on (481b; counting it in other ways gave 15.8 to 19.0, never 35).
- **Fouls:** before two strikes ours foul 52 % of contact, MLB 50 to 51. By type in the zone it is wrong both ways, shares of swings put in play (488, `reader2/out/ffin.txt`): four-seamers 40.1 (MLB 36.5), sinkers 48.1 (50.9), cutters 40.6 (42.8), sliders 38.8 (43.6), changeups 43.8 (45.1).
- **Two older faults hide under 4b8's two-strike number:** misses by place, and the worst contact hitters taking too many two-strike swings (40 % of theirs, MLB 37). Misses by strikes are right only on average, by type 2.2 to 3.0 points off.
- **Sliders' `reach` (1.01) covers a fault of place** (484b): at like places ours miss them more than MLB's, but they are swung at in easier places. Put back what this step makes unneeded.

## Part 1: MLB first, no seasons
On cache v2, a swing's three outcomes (miss, foul, in play) by side of the plate, height, distance off the edge, type and strikes, 2024-25; 2021-25 where it is steady (say which, and why, before you see ours). Then the same table for ours from saved seasons. **Say what in the engine makes each gap, and which lever is the cause and which only covers it.** Push this before any fit.

**A reach check in the same part:** with each lever at its ends, can the engine get to MLB's table at all? If not, stop and report; don't fit.

## Part 2: what may move, in two layers
- **Layer W, misses:** the distance used for a miss learns the side (inside, outside) and the height (up, down); corners as their own if needed. At most five numbers. `reach` by type and `twoStrike` follow, to hold misses by type and by strikes.
- **Layer F, fouls:** the fair core by type, or by the pitch's speed and height if that explains the types (prefer the cause); one number for strikes. At most four numbers.

Fit W alone, F alone, then both. **Each layer must stand by itself:** if F can't pass, W may go on alone, and the other way round. Say which you send to the read before the read.

Nothing else: not the aim, swings, corners, umpire, scatter, exit speed (that is 4b12: don't mend four-seamers' run value by how hard they are hit). Keep the box a pitch is swung at as it is.

## The rule (written and pushed before the first season)
**Gates:**
1. Misses a swing by place (at least: inside, outside, low, high, off two edges, just inside an edge, just inside a corner, the middle), at like types and counts: the average gap at most half of today's, no place farther than today beyond noise.
2. Fouls as a share of contact and swings put in play, by type, in the zone and off it: the same two limits.
3. The same two by strikes.
4. Misses by type and by strikes: inside 4b8's limits.

**Lines:** every line of 4b8's build rule (`tools/lib/audit/r24-04b8/build/rule.json`; it carries 4b5's gates, which the map asks to read again). A line this step means to move is judged against MLB, not against our own number; name each before the fit. Printed, not judged: run values by type; exit speed by type; who takes two-strike swings; sliders' misses at like places; hit batters.

**The noise check** (charter 5.6): today's engine against itself passes at least 90 % on every line this step isn't meant to move. **Size the noise by season from saved seasons before setting a limit;** a limit narrower than its noise is the planning mistake that cost 4b8 three trials. If two lines can't both hold, say so before the fit, and name the lever that would free them; don't hold a number still because this brief forgot it: write to the architect.

## The seasons
Fit on **104 to 115**, at most six rounds in all. Freeze a point only if the tool gives it 85 % or more at 24 seasons. Read it once on **329 to 352**, 24 seasons a side. The build's judge keeps **353 to 376**. Mark them in the seeds file.

**If it passes:** rehearse the build's guards on the point: all tests, both ladders (seed 58), worth, old save, season time on seeds 1 to 3 beside today's engine on the same machine (the 90 s cap counts only where today's engine meets it). Name each moved ladder value and whether it moved toward MLB.

**If nothing passes:** say which line, by how much, and which lever would free it. Refit nothing after the read.

---

# The second trial (Dec 25, 2026, Korean time; branch `claude/r24-04b9-trial2`, report 492)

**What changes from the first, all of it written before a season is played** (`state.md` 490a, 491, 491a). Everything not named stands: the gates, every limit, the guards.

## Start from
The first trial's point, with the reader's mend c (`tools/lib/audit/r24-04b9/reader/mend-c.json`, `one.patch` on top of `trial.patch`): `SWING.fairShare.one` 0.989, `SWING.oneStrike` 1.0581; and `TYPE.FF.lift` 6.2 (at most 6.3; it only holds today's ground balls).

## The order
1. **Refit nothing.** Write and push your predictions.
2. **The check:** the try on **329 to 352** (spent, never fitted on; today's side is stored). It goes on if all four hold: no line missed; strikeouts 21.95 or more; looking at most 0.08 under today; at least **75 %** by the tool from these 24 seasons alone.
3. **If the check fails:** one mend, with the numbers already named here or in the first trial, nothing new. Fit it on 104 to 127 and 329 to 352; then check it once on **401 to 424**, both engines, same four conditions. If only strikeouts looking stops it, or that check fails too, stop and report.
4. **The read,** once, on **377 to 400**, both engines, 24 seasons a side. Nothing is refitted after it.
5. **If it passes:** rehearse the build's guards (all tests, both ladders on seed 58, worth, old save, season time on seeds 1 to 3 beside today's engine). Name each moved value and whether it moved toward MLB.

**353 to 376 stay unplayed** for the build's judge. Mark the seeds used in `rule/seeds.json`.

**Print, don't judge:** misses by height and type (4b9b starts from it), run value and hits a ball in play for changeups, contact by type (4b12).

**A failed check is not a failed try;** a failed read is, and then the third-try rule decides (charter 5.11 R2).
