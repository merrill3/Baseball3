# Step 7b2g1: the bat at contact, where it points and how it climbs (paper, then one build behind levers, off by default)

**One goal:** when a ball is hit, our bat points and climbs as MLB's does: by the pitch's kind, speed and place, by the batter's side, and from hitter to hitter, as whole spreads. What the ball then does is not this step's. Report in `state.md` section 546. Branch `claude/r24-07b2g1`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2f-reach/arms/r2.json` (the base, 543a).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 543a (its plan review), 545 (part 3 and "Faults that cancel"), 545a, 542 (part 5, "Our bats on low balls"), 538 (parts on late bats) and 538a, 536 (what the collision takes from a bat early or late), 534 (the direction rule); `tools/lib/audit/r24-07b2a2/` (`hand.py`, `inputs.py`, `out/hand.txt`, `out/inputs.txt`, `rows.py`, `low.py`, `play.sh`, `judge.sh`); `tools/lib/audit/r24-07b2h/` (`tied.py`, `told.py`, `map.py`, `lib7h.py`); `tools/lib/audit/r24-07b2e/` (`rec.sh`: the bat as played; never 7b2c's recorder; its `bid` numbers balls, not hitters, so take hitters from the season's own files); in `js/core/pitch.js` the swing's timing (the *when* error), `SWING.dir`, `SWING.along`, the bat's climb (`aa`) and what it is drawn from; `SWING` in `js/core/tune.js`. Copy scripts, don't rewrite.

**Not yours:** exit speed and the collision (7b2g2); the direction's maps and which balls stay fair (arm i); the flight (`k54`); strikeouts' and walks' fits. If the goal can't be met without one of them, stop and say which.

**What is known**
- **Timing by pitch, on low balls** (542): right-handers' bats point .3 degrees to the pull side on off-speed pitches, MLB's 3.2; left-handers -.8 and 1.8. Fastballs come out 1.7 to 2.4 degrees late; sinkers to right-handers 1.2 early. Over all, right-handers' bats on low balls point .4 to the opposite side, MLB's .6 to the pull side.
- **Late bats** (538): a bat late by a step loses 3.0 and 1.2 mph in MLB, 2.7 and .7 in ours. *Read, for 7b2g2.*
- **The climb** (545): at 88 mph up and 10 to 14 degrees of launch its 10th to 90th percentile spans 16.0 degrees (MLB 19.5), its middle sits about 1 degree flat, and from balls landing by the opposite line to the pull line it rises 12 degrees (MLB 15: about -4 to 15 at 12 degrees of launch, 3 to 17 at 28).
- **Hitters differ too little** in where they hit low balls (spread 4.5 points; MLB about 6.9 on true places).
- MLB reads the bat from 2024 (`attack_direction`, `attack_angle`, `swing_path_tilt`, bat speed, where it was met). *Its readings carry noise; ours carry none: say how much of a difference in spread could be noise.*

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; never a mean alone: 10th, 25th, 50th, 75th, 90th percentile in every table)
1. **Where the bat points at contact:** by pitch kind (four-seam, sinker, cutter, slider and sweeper, curve, change and split), by pitch speed, by the pitch's place (in, middle, away; up, down), by count (ahead, even, behind, two strikes), by side and same or opposite hand. Fair balls and fouls apart, and all contact. MLB beside ours.
2. **How it climbs:** the same tables; and by the ball's launch and where it landed.
3. **How the two go together:** in MLB, a ball met later is met by a bat that points more to the opposite field *and* climbs less. Is that tie in ours, at MLB's slope and with MLB's scatter about it? Is our climb a draw of its own?
4. **Hitter to hitter and swing to swing:** how much of each spread is between hitters and how much within one hitter (split halves), MLB beside ours. Regulars against hitters with few swings (a chosen few?): do hitters who time fastballs late keep their jobs less?
5. **The cause:** what in our swing sets the timing by pitch (the *when* error and what it hangs on), and what would have to change for the tables to meet. Show it on MLB's swings before building. *If the timing's error is one with the strikeouts' and fouls' fits and can't move without them, stop.*
6. **Faults that cancel:** the flight counts the climb too much while our climbs are too alike (545); late bats against the direction's maps fitted through them (534, 542); timing against which balls stay fair. What does a mend bare?
7. Write the told numbers for **every** row of Part 3 before you build, and name the rows you expect to fail.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`).

**Part 3, seasons.** Tries on 104 to 107, two at most. Judge once on **441 to 444**, beside the base and today's game on the same seeds.

| Row | Base | Passes at |
|---|---|---|
| The bat's direction at contact by pitch kind, each side: the middle | up to 2.9 off | each within 1.0 |
| ... its 10th and 90th percentile, by pitch kind | read | each within 2.0 |
| The climb: 10th to 90th percentile span by launch band; its middle | 16.0 against 19.5; 1 flat | span within 1.5 (less what noise explains); middle within .7 |
| The climb from the opposite line to the pull line | 12 (MLB 15) | within 1.5 |
| The tie of direction and climb: slope and scatter | read | slope within a fifth; scatter within a fifth |
| Hitters' spread in pulled low balls | 4.5 (MLB 6.9) | nearer MLB, and not past it |
| Low balls in the wrong place (`rows.py`), right; left | 4.0; 3.4 | no worse; told |
| Balls above 10 degrees by direction; hard flies past 30 degrees opposite | 2.4; 8.7 (MLB 5.0) | no worse; told |
| Fouls, strikeouts, walks; misses by pitch kind | 51.4, 22.4, 8.3 | 50 to 51.5; 21.8 to 22.9; 7.9 to 8.6; no kind's misses worse by more than its error |
| Exit speed in the wrong place; launch | 1.0; 2.6 | 1.8 or under; 3.0 or under |
| Carry's shape by landing direction and its spread by launch (`r24-07b2h/told.py`'s reading) | 4.9; 67 57 47 35 32 34 36 | *told, then read:* `k54` follows |
| `whole.py`; `hitspread.py` | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* homers; hits on low balls; doubles; runs | 1.18; 28.8; 1.53; 4.61 | *read; nothing is tuned to them* |

**Stop and ask** if exit speed, the direction's maps or the strikeouts' fits must change to meet the bat's tables; if MLB's readings' noise can't be told from real spread; or if anything is off and you can't show why. Then write the puzzle with its full tables.

**Report** (section 546, in 543's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
