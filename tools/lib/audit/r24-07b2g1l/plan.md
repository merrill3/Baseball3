# 7b2g1l: door B's test on the bench, m9. Told before any reading (Dec 28, 2026)

**Known from the code, not told:** the gates already leave out swings under 50 mph on both sides (by MLB's own bat), so only 50 to 60 mph can be junk in them. m8 shifts every pitch by 1.6156 x the game's table of ms by count (`TIMING.wait`). m8's speed power, .55, was the best of five tried by what was left over (`r24-07b2g1d/slope.py`), before the turns by side and height were in.

**How each number will be got, decided before reading**
- *The count's size, by class (fastballs, cutters, breaking, offspeed):* MLB's place in front against `wait`, inside one hitter and one kind-by-pair cell, with side, height and mph under the fastball held. The same reading of m8's own swings, whose number is known, is the ruler that turns inches into the number. MLB alone sets the shift; no direction is looked at.
- *The middle:* a class whose shift shrinks keeps its own average timing (the shift is taken about the class's mean count), so only the spread between counts changes. The architect's reading is "start where two strikes has them"; keeping the mean moves nothing else. Claude's default, chosen here before tossing.
- *The speed power:* direction against place, with m8's own turns by side and height by kind, hitter and cell held; errors by people. The turn at 88 mph (1.513) stays.
- *The turn a foot inside on slow pitches:* changes only if breaking and offspeed read apart, or apart from m8's, by more than two errors.

| Told | | Sure |
|---|---|---|
| 0. MLB's side holds 50 to 60 mph swings: of 100 touched | 3; ours under 1; ours' slowest 5 of 100 at 63 mph | 7 in 10 |
| Gates on 60 up, both sides: right v left slider's 10th, left v right curve's 10th | fall by .8 each | 6 in 10 |
| 1a. The count's number (m8 1.62): fastballs, breaking, offspeed | 1.3, .3, .7 | 6 in 10 |
| 1b. The speed power (m8 .55) | .25 | 6 in 10 |
| 1c. Slow pitches' turn a foot inside; right v right against left v right curves at one place | no change; within .5 degree | 6 in 10 |
| 3. m9 on 2024-25, of 60 | 2 to 4 fail | 5 in 10 |
| Right v left slider's 10th; left v right curve's 10th; right v right curve's middle | +1.7; +1.4; -1.0 | 5 in 10 |
| m9 meets the whole rule | no: a middle fails the same way in both years | 6 in 10 |
| The halves by count | half as far apart as m8's | 7 in 10 |

## m9 as fixed before any gate was read
| | m8 | m9 | From |
|---|---|---|---|
| The count's number: fastballs, cutters, breaking, offspeed | 1.616 for all | 1.217, 1.183, .959, 1.500 (errors .05 .10 .08 .10) | MLB's place against the count table, inside hitter and cell; checked by reading m9's own place back (`out/size.txt`, `out/back.txt`) |
| ms that keep each class's own middle | none | -.126, -.271, +.287, +.055 | the table's mean over each class's swings |
| The turn's speed power | .55 | .21 (.03) | MLB reads .11 where the bench built with .55 reads .40 and with .13 reads .04 (`out/ruler.txt`); 2026 alone .25 |
| The turn a foot inside, slow pitches | .086 | .086, unchanged | MLB .090 (.004), breaking .088, offspeed .091 |

**One doubt already:** a single power is a poor form. Inside one kind MLB's power is about .3 to .5, near m8's; it is flat over all because MLB's slow kinds turn more an inch than fastballs do. A slope a kind would be a new term, so it isn't opened.
