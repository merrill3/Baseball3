# R2.4 step 4b15e: how far over or under the ball the bat passes, from MLB's own measure (the brief)

*Dec 25, 2026; the architect, session 3; Claude's default. It measures and plans; nothing goes into `js/`. Report 511. The last contact step before the joint build.*

**The question:** with the miss drawn as MLB's hitters miss, and fouls falling where MLB's fall, do homers, doubles, strikeouts and grounders come back, with direction left on `rule8`?
**Starts from:** `tools/lib/audit/r24-04b15d/arms/e3.json`, `lever15c.py` and `lever15d.py` on a copy of `g7`. **Read:** 510a, 510, 509a, 509e part 2. **MLB:** `r24arch/out/missz.json` (read by `misszmlb.py`; ours beside it by `missz.py DIR ARM-SEED`; its by-type part needs our pitch types matched first, it finds none now).

## Do (branch `claude/r24-04b15e-1`)
1. **Check the ruler, by arithmetic.** Send MLB's misses, type by type, through the collision with MLB's own bat angles: does the launch of every ball hit come out as MLB's, and at what blur in Savant's inches? If the ruler and launch disagree by more than blur can explain, say so and stop.
2. **The miss of a ball hit:** a bell with one spread (1.4 in; four-seamers 1.18) and a middle for each type, cut at the edge of the ball and bat. MLB's numbers, not fitted ones. It takes the place of `c0`, `c1`, `s`, `skew`, `near.aim`, and of `near.loss` if exit speeds allow. What the engine's own swing says (`mean`: height, timing, the hitter) must still move the middle: keep its *size* so a hitter's ratings and a pitch's height and rise act as now. The arc (509e part 2) comes in only if depth needs it.
3. **Fouls by place:** the share kept in play is one curve for all types (2, 11, 58, 82, 66, 17, 2 % at -3 to 3 in). Take from it what the lines already do. It takes the place of `mu`, `fu`, `w`.
4. **Told first:** homers for 100 fair balls 4.35 or more (MLB 4.56), balls at 20 to 40 degrees 25 % or more, every launch band of all balls hit within 2 points. **If homers told stay under 4.35, stop and report.** Then expected numbers, then play 901 to 904.
5. Only if the contact holds: the level of fouls, the infield, drag, one refit each, in that order; then 905 to 908.

**Gates:** 510's table, none looser, with the 50+ gate as two (510a point 3). **New:** the miss of all balls hit, each inch from -3 to 3 within 2 points of MLB's, and by type the mean within .15 in and the spread within .1. Show, not a gate: homers at 20 to 35 degrees by side (510a point 4).
**Strikeouts** move with fouls: read them in pairs with `r11`, and don't hide a miss in `swing` numbers.
**Not here:** how far balls carry (510a point 4, the joint build), swings by height (4b20b), jams (4b20), whiffs' own misses (note what it would take to draw one miss for every swing, hit or not).
**Seasons:** loose leagues 901 up. 353 to 400, 425 to 472 and 505 up stay unplayed. Never Montreal's park.
**Count numbers** before and after: fewer is part of the aim.
**The report** as before: verdict first, what failed, defaults, what isn't verified, the next prompt. No model names. Commit often; write to me early if a stop fires.

## Added on day one (Dec 25, 2026; the architect; Claude's default): from 510's part 1a
1. **Fouls by exit speed are a gate.** At 20 to 35 degrees MLB's go foul 79 % at 60 to 75 mph, 64 at 75 to 85, 31 at 85 to 92, 19 at 92 to 98, 13 at 98 and up (`e3` 49 at 98 and up). Ours within 6 points in each band, a foul's speed recorded like a fair ball's. If the miss is right, glancing balls are soft by themselves, so the chance should be small or gone. Prefer no chance at all.
2. **Direction starts from the tilt version** (510 part 1a: tilt by height, turn tan(tilt), 6 fitted numbers), not `rule8`. It hasn't been played: check the direction gates on it first.
3. If this step stops, `g7`'s contact keeps `g7`'s own directions.
