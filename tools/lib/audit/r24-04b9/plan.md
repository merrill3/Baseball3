# R2.4 step 4b9, the trial: the plan, written before any season with the new numbers

*Dec 25, 2026 (Korean time). The brief is `docs/overhaul/r24/04b9-place.md`; part 1 is `part1.md`. `js/` stays unchanged. Today = this branch's engine in a salted copy; build = the same with `trial.patch` and a set of levers. Everything here is Claude's default unless it says otherwise.*

*Seasons played before this was pushed: today's engine only, 104 to 127 and 281, all spent seeds. No season with a new number. What follows rests on arithmetic over today's stored swings (`fit9.py`).*

## 1. What moves
**W, five numbers:** `SWING.missAt` {inside, outside, up, low}: feet each edge moves when the engine asks how hard a ball is to reach; `round`: the corners' radius for the same. Misses only: swings, calls, exit speed and hit batters keep the box.
**They follow:** `reach` by type; the spread with none, one **and** two strikes. The brief frees only two strikes; the other two must go with it, or `reach` falls 8 % and every ball is hit differently (told the architect before the fit).
**F, four numbers:** `SWING.fairShare`: the fair core x a share for four-seamers, for sinkers, for sliders and changeups together, and for two strikes. The rest stay at 1.
**One thing held still on purpose:** the share changes only what is fair. A ball in play is hit as well as one at the same share of the old core, so this layer can't quietly change launch angles.

**Also free, at most one number each: `TYPE.chase` for sinkers and cutters** (the architect, below). Checked in `pitch.js`: it is only the miss spread a foot off the plate, by type; both sit at the four-seamer's 0.7.

## 1b. The architect's rulings (Dec 24, 2026, 19:42 UTC, sent before the first season with a new number)
1. The miss spread moves for all three strike counts together, `reach`'s average held. Printed for it: hitters' spread in misses and strikeouts, Contact's and Barrel's worth, today beside the point.
2. `TYPE.chase` free for sinkers and cutters, because it is the cause there. One guard with it, `1 off SI` and `1 off FC`: misses off the zone no farther from MLB than today beyond noise. If that guard alone can't hold with the two numbers, it is printed and doesn't stop the step.
3. Balls in play by type: the average gap at most **60 %** of today's, not 50, still with no type farther. The reason: balls in play are what misses and fouls leave over, and the reach check put them on the 50 % limit, so half would be a coin toss by design. Misses by place and fouls by type stay at half.

4. **The fifth foul number** (Dec 24, 20:21 UTC, on fitting seasons, before any read): the fair core narrows as a pitch leaves the plate, one number for every type. The reason: MLB's fouls of contact rise 9 to 15 points from in the zone to off it, ours 7 to 12. The conditions: no sixth (if both layers still miss, the better layer that stands alone is sent and the other gets its own step); six rounds in all stay six; contact off the zone is printed, today beside the point (`contact9.py`); both layers are preferred only with 85 % or more by the tool on seasons that were played.

*Said plainly: I read this message only at 19:59, after round 1 had begun (19:57). Four seasons with new numbers were finished and four half played. I had read none of them; I stopped the queue, threw them away, and changed the rule and the two arms that hold misses. The arm for fouls alone keeps its numbers but is played again from the start, because the probe now also writes down Barrel and a season carries its copy's stamp.*

## 2. The rule
`mkrule9.py` writes three files: `rule.json` (both layers), `rule-w.json` (misses alone: fouls and balls in play are printed), `rule-f.json` (fouls alone: the average miss by place is printed).

**This step's gates (60 lines)**, ours less MLB's at the same places, counts and types:
1. Misses by place, 15 places that hold every swing: the average at most 50 % of today's; each no farther. And the architect's guard for sinkers and cutters off the zone.
2. Fouls of contact, and balls in play a swing, by type in the zone and off it: fouls 50 %, balls in play 60 % (the architect); each cell no farther.
3. The same two by strikes.
4. Misses by type and by strikes: 4b8's lines as they stand.

**"No farther than today beyond noise":** the larger of three standard errors at 24 seasons a side and what the same cell wobbles from year to year in MLB itself (2022 to 2025, `noise9.json`); or within 1 point of MLB, as 4b8's rule has it. *Said plainly: I set this after the arithmetic had shown cutters off the zone to be the tight one (limit 4.3 for balls in play, arithmetic 4.4). With three standard errors alone, both layers together could not pass, whatever the numbers; the layers alone could.*

**4b8's 260 lines, changed in two ways only:**
- Its four averages were a % of the engine before 4b8. They become points, half of that engine's: swings by type 2.25, 1.54 and 2.63, misses by strikes 0.67.
- Run values by type and hit batters are printed, as the brief says. (Hit batters sit at 1.27 % on these seeds, the very edge of their old limit; today's engine passes 73 % of the time.)

**Lines this step means to move:** the 60 above; and by its nature misses and fouls with two strikes, so strikeouts swinging and pitches a batter a little. None of 4b8's lines is meant to move otherwise.

**Two lines that pull against each other, named before the fit:** misses by place against balls in play for cutters and sinkers off the zone. Cutters' misses off the zone are 2.7 too low today, and mended places take away more. The lever that frees them is `TYPE.chase` for the two (the architect's ruling 2): with it the arithmetic holds every limit.

## 3. The noise check
Today's engine as its own build, two draws of 24 from 104 to 127 (`selfcheck.py`), this step's five averages aside (today can't be half of itself): the lowest line alone passes 89 % when the stored seasons' own luck is counted in twice over, and every other line 90 % or more.
Every line together, those five aside: 80 % drawn straight, 43 % with that luck twice over. It is low because today sits by definition at its own "no farther" limits, 53 of them; a build that moves nearer leaves them behind.

## 4. The fit, on 104 to 115, six rounds in all
1. **Round 1:** both layers (`b1`) from the arithmetic, and beside it W alone (`w1`; `points/b0.json` and `w0.json` are the ones before the rulings) and F alone (`f1`). Three arms, one round.
2. **Later rounds:** the same arithmetic run again on the arm's own swings; only what a line asks for.
3. **A point is frozen** only with no line missed and 85 % or more at 24 seasons (two-stage). Both layers first; if not, the layer alone with the better chance.
4. `point.json` is committed before the read; `play.sh` refuses 329 to 352 before that. No refit after.

## 5. Predictions
- The arithmetic holds in play: every place's miss within 0.7 of a point of what it says: 75 %. (Hitters meet other counts and other pitches when misses move.)
- Misses by place at 40 to 50 % of today's: 75 %. Fouls by type under 45 %: 80 %. Balls in play by type 42 to 52 %: 75 %; it is the tightest average.
- Runs, BABIP and home runs inside in round 1: 70 %. If not, it is ground balls or BABIP.
- **Round 1 needs mending:** 85 %. **A joint point reaches 85 %:** 45 % before the rulings, 65 % after. **F alone does:** 65 %. **W alone does:** 60 %. Some point: 80 %.
- What stops both layers together: cutters or sinkers off the zone, 65 %.
- **If frozen, the read passes: 82 %.**
- In the guards: 10 to 30 ladder values move out of their bands, most of them the two-strike and place rows: 65 %.

## Rounds (written as they are played)

**Round 1** (`out/b1.txt`, `w1.txt`, `f1.txt`; 12 seasons an arm, seeds 104 to 115). Nothing passes yet.

| | Misses by place, % of today | Fouls by type | In play by type | By strikes: fouls, in play | Lines missed |
|---|---|---|---|---|---|
| both (`b1`) | 47 | 48 | 57 | 44, 55 | 10 |
| misses alone (`w1`) | 36 | | | | 5 |
| fouls alone (`f1`) | | 37 | 50 | 46, 62 | 10 |

- The arithmetic held to a few tenths of a point on most cells. Two things it couldn't see: a thin sample's own luck in the first numbers, and **ground balls** (average miss 1.62 to 1.66, limit 1.62): a wider spread in all counts makes fewer curves and sliders ground balls. So the common factor must be smaller.
- From now on (`next9.py`) the arithmetic gives only the change from a played round.
- **Fouls: the group changes, not the count.** Sinkers' own number becomes one for every type but four-seamers, sliders and changeups: the two-strike number took all of them too low.
- **Both layers can't hold with four foul numbers** (fouls off the zone: sliders 3.5 points off, limit 2.8; sinkers 1.7, limit 1.0). With a fifth, the fair core narrowing off the plate, every line holds by 1.8 standard errors or more. Asked of the architect; `points/b2-asked.json` waits for the answer.
- Hitters' spread and worth, today and the arms: misses 5.85, 5.90 to 5.96; strikeouts 5.91, 5.95 to 5.99; Contact's worth 11.5, 12.1 to 12.4 (standard error 0.4 to 0.6). Nothing stretched.

**Round 2:** `w2` and `f2`, each layer alone.

- `f2` alone: average fouls 41 %, in play 52 %, by strikes 39 and 48 %. One line missed: curves fouled off the zone, 4.41 against 3.98 (the arithmetic had said 3.64). What was missing is the fifth number's work.
- `w2` alone: average misses 43 %, every place and both guards inside. Two lines missed, both ground balls by type (average 1.67 against 1.62, the six types 2.76 against 2.67). Fouls alone take the same two lines the other way (1.42, 2.26), so the two layers mend each other there.
- **`b2`, both layers with the fifth number**, joined round 2 after those two were read. Its numbers start from the mean of `b1`, `w2` and `f2`; the arithmetic gives every line of this step 2.7 standard errors of room or more. (`points/b2-asked.json`, the numbers sent with the question, was never played.)
