# Step 4b10b: the arm's miss and the pitcher's aim, sized to MLB (build behind levers, off by default)

**One goal:** pitches land where MLB's land, because the parts are MLB's: a small aim, and a long slanted miss. Report in `state.md` section 524. Branch `claude/r24-04b10b`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 523 to 523c; `js/core/pitch.js` `throwPitch`; `js/core/manager.js` the aim part of `pitch` (about lines 120 to 185) and its tables in `js/core/tune.js` (`CPU.pitch`: zone, spots, inset, chase, bury, inside, aimZone and so on). Copy scripts, don't rewrite: `tools/lib/audit/r24arch/slant.py`, `tools/lib/audit/r24-04b10a/`.

**The rule**
1. **Miss:** two normals on an axis of the pitcher's arm angle + 15 degrees (high toward the arm side; mirrored for left-handers), sizes by type at average Command from 523c. Start from the miss row less about .02 to .04 ft (a hidden target counts as miss there). Command scales both, tiredness hardly (check today's fade against 523c). Pitchers' spread as 523c: log .09 to .13 along, .09 to .10 across, the two only partly tied: a small fixed own draw from the id may carry what Command doesn't. The `wild` rule: MLB's tails are normal, so drop it if the spread of pitchers covers it.
2. **Aim:** one center for each type, batter's side and count, MLB's mean place of the ball (fit it on 2024 and 2025, test on 2026), plus a normal scatter on the same axes so that each type's whole spread is MLB's.
3. **Pitchers differ in center too.** Measure on MLB how far their own means spread for one type, side and count (luck out), and give it to Zone Intent, Command and a fixed own draw, whichever MLB shows.
4. **Owner's choices live in the old code and stay unless MLB says otherwise:** a nibbler aims farther off, and it pays with good Command; a sharp pitcher throws more first-pitch strikes; the buried two-strike pitch follows Command; pitching inside a share of the time (hit batters). Carry each over as a shift of the center or a small second place. Check each on MLB (does it hold for pitchers with a small miss?) and **report what MLB says; don't drop one silently**.
5. Player-called or chosen targets (if any code sets `a.x`, `a.z` another way) must still work.

**How to work, cheapest first**
- **On paper first:** throw 300,000 pitches through the real aim and `throwPitch` with our league's pitchers and MLB's own mix of type, count and side. No games. Fit there until the location measures pass. Write the expected season numbers down before any season.
- Then seasons: fitting on seeds 104 to 107, judging on **357 to 360**, never played before. Compare with today's game on the same seeds. Seasons at most 4 at a time.
- Arms: **A** the miss and aim as above; **B** (only if A's strikeouts, walks or runs go far off) the same with the miss at the low end (FF .76 / .46, Kawamura's bullpen; slow types cut in step).

**What it must show (whole curves, not averages)**
| Measure | Today | MLB |
|---|---|---|
| Tie of side and height, FF / SL / CU / CH | 0 / -.03 / -.02 / .04 | .27 / .47 / .54 / .46, within .05 |
| Spread along and across, each type | 523 | 523c, within .03 |
| Nine boxes, points in the wrong box | 20.9 | under 10 (two MLB years: 7.7) |
| Mean place by count, cells off by over .1 ft | 32 side, 50 height of 151 | under 10 each |
| Pitches under 1 ft, all / two strikes | 5.7 / 8.3 % | 8.3 / 12.7 % |
| Zone share by count | 523 | within 1.5 points each |
| Hit batters: total; same against other side | .55 | 1.42 (above 1.1 passes) |
| Pitchers' spread of walk rate and zone share; walks against the miss | - | read beside MLB |

Also read, not judged: strikeouts, walks, walks with the bases full, chases and whiffs by type and place, runs, homers, Command's worth in runs (it will rise; R2.5 calibrates it), `whole.py --where` beside today's game. **Don't tune hitters to repair a rate.** If runs leave 4.1 to 4.8 or walks leave 7.2 to 9.2 %, say which count and place it comes from.

**Stop rules:** two tries at most. If the paper measures pass and seasons go wrong for a reason you can't show, stop and report the puzzle with full tables. Run the tests in `CLAUDE.md` with the levers off (checksum `8f71bea7` must hold) and with them on (no crash). Commit and push after each part. Merge nothing. Then message the architect session in ten lines or fewer.
