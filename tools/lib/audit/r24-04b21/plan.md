# Each pitch type at the bat, first half: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b21-types.md`. Known to me when I wrote this: 493 to 501b, `rule2-read.md`, `gap-scan.md`, 4b19's brief, the stored outputs `r24-rule2/out/p2c.txt` and `r24-04b14/out/checkpoints-u1.txt`, and the code of `expect()` and `resolve()` in `u1`'s copy. No MLB pitch counted, no game played by me.*

## 1. Method
1. **MLB,** 2024 to 2026 on the older ruler. For every ball in play and foul: type, place, count, hitter, bat speed, exit speed, launch, depth. Exit speed by type, then the same with one thing after another held (place and count; bat speed; the pitch's own speed; launch; depth; how clean). What a step takes away belongs to that cause.
2. **Ours, `u1`,** read the same way. No season is played: loose games between the clubs of a generated league of my own (seeds `t21:..`, no season's seed), checked first against `u1`'s stored season sums. Each swing keeps the engine's own parts (`B3.s9`, `B3.s12`).
3. **Whole shapes:** exit speed and launch at the 10th, 50th and 90th by type, both sides.
4. **Levers in pairs:** in the same games every swing is resolved again under each setting with the same random numbers, so a lever's effect is read swing by swing, with the pitches and the choice to swing held still. A setting that changes no swing is a dead lever and stops the run. What it does to hits and runs is priced from `u1`'s own balls by speed, launch and direction (*arithmetic*), then the best sets are played as loose games.
5. **The plan:** which levers belong together, one step or two, gates.

## 2. The causes, and the lever for each
| | Cause | Test on MLB | Lever in ours |
|---|---|---|---|
| a | How much of the pitch's speed comes back | exit speed on pitch speed among the cleanest balls, bat speed held | `SWING.collision`, `plateShare` |
| b | How cleanly the ball is met | share of the swing's most, by type; fouls counted in | off-centre loss counted in shares of each type's own fair core, so every type loses alike by construction: `offInches` |
| c | Early or late | exit speed by depth, against the type's own usual | `timeLoss`, `early`, `bar.perMs`, `TIMING.readShare` |
| d | Where the bat's middle is | which side fouls are hit from; misses by height | `SWING.meet` (one slope for every type), `surprise` |
| e | How wide the bat's error is, by height | misses by height once d is held | `missAt.up`, `.low`, and by kind of pitch |
| f | What squaring up pays | results of a hitter's squared-up share, bat speed held, whole curve | `bat.square` on `offLoss`, `bar.loss`, `timeLoss` |
| g | Slow, fooled swings (4b19's) | the same table with and without swings 8+ mph under the hitter's own usual | not mine: read only |

## 3. Predictions
| | Odds |
|---|---|
| Loose games give `u1`'s stored exit speeds by type back within .3 mph for the six common types | 85 % |
| MLB: at the same place, count and bat speed, four-seamers still leave 3 mph or more harder than changeups | 85 % |
| The pitch's own speed gives a third to a half of that | 60 % |
| Slow, fooled swings give a quarter or more of MLB's changeup gap (all swings counted) | 45 % |
| In `u1` off centre still takes the same share from every type (within 1 point) | 70 % |
| MLB's changeups lose at the bottom (10th) more than at the top (90th) against four-seamers | 65 % |
| Launch by type: ours is too wide at both ends for all three fastballs | 75 % |
| One slope of the bat's middle for all types is what keeps four-seamers missed low; a second slope for fast pitches brings 17.4 % under 13 | 65 % |
| The same lever also brings off-speed pitches up high under 30 % (37.1, MLB 18.9) | 35 % |
| It needs the width by height as well | 70 % |
| Exit speed and misses by place can be moved apart (neither lever set moves the other's lines by more than a quarter of its gap) | 60 % |
| Exit speed by type reaches a mean gap under .6 mph with levers that aren't a table by type | 45 % |
| Curves' run value and changeups' exit speed can both hold | 60 % |
| Homers by type (changeups, splitters low) and their softer exit speed can't both hold without launch moving | 65 % |
| A point of squared-up balls pays half because our mishits lose too little at the bottom and Barrel moves only the middle of the curve | 45 % |
| A Barrel lever reaches +.17 to +.25 without moving the league's exit speed | 55 % |
| My verdict is two steps, not one | 60 % |
| Something in the brief is wrong or was measured differently on the two sides | 40 % |

## 4. What 4b19 could move under me
Exit speed's level and its 10th by type (slow swings come on fooled and off-plate pitches, so slow pitches lose most), changeups' and splitters' launch, their pop-ups. It shouldn't move misses by height or the bat's middle. Each table says which.
