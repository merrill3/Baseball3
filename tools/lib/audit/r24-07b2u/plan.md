# 7b2u, told first (Dec 29, 2026). The steal, MLB's and ours, by state. Paper; `js/` untouched; no new seeds
Seen before writing: 637's league counts, 649's and 653's tables, the whole of `CPU.steal` and `stealMargin` (`js/core`), a count of nothing else. The architect's own told line (654b) isn't changed by this.

## What a count holds
- **Chance (by plate appearance):** a runner who stands on a base when the plate appearance begins, the next base open. Of home: any runner on third. *A runner who gets to a base in the middle of one (a steal, a wild pitch) starts no chance there; his tries from that base are counted apart.*
- **Chance (by pitch):** each pitch thrown to the plate with a runner so placed at that pitch, wherever he began. Automatic balls and strikes and the intentional walk's aren't pitches.
- **A try (completed):** the scorer's stolen base or caught stealing, from that base. MLB: Retrosheet's `SB`, `CS`, `POCS` (picked off and then put out going on; or safe on the error). Ours: the log's `sb` and `cs`, and `adv` (the man behind who goes up when the lead man is out) as a man in a try of two at once. **Not a try:** nobody tries to stop him (`DI`), told apart; a man going on a ball that is fouled, put in play, or ball four that forces him (MLB's `>` and our own `going`, set side by side apart).
- **Out of 100 tries:** put out on that try. Safe on an error counts as safe.
- **Began as a pickoff:** `POCS`, or a string whose last mark is a throw to a base and not a pitch. **On a ball in the dirt:** the string's block mark (`*`) on that pitch; a wild pitch or a passed ball in the same code apart.
- **Count:** the count before the pitch he went on. **Score:** 653's bands (behind by 4 or more, 2 to 3, 1; level; ahead 1, 2 to 3, 4 or more). **Innings:** 1 to 3, 4 to 6, 7 to 9, extra.
- **Speed:** Savant's sprint speed that year, ours the runner's own Speed in ft/s; fifths each cut on its own side's chances of second (by plate appearance), and bands in ft/s that are the same on both sides.
- **Spread:** runners' and clubs' tries of 100 chances at the 10th, 50th, 90th (runners of 60 chances of second or more); beside it the same runners with their tries drawn at the league's rate for their states; and with speed too.
- **A year on:** the tie of a runner's tries (seen over expected from states, and from states and speed) in one year with the next, and the same freed of the count's noise.
- Errors: counting's, by season on ours (four seasons, the larger of the two).

## Told
| | Guess | Range |
|---|---|---|
| MLB tries of second, of 100 chances (plate appearances) | 7.5 | 6.5 to 8.5 |
| ... third; home | 2.2; .25 | 1.6 to 3; .1 to .4 |
| ... of second by outs, 0 1 2 | 6 7.5 9 | two out most, 3 in 4 |
| MLB, full count under two out: tries by pitch against other counts | 2 times | 1.2 to 3.5 (most of his going there ends in a ball met, a walk or a strikeout) |
| MLB tries of second by speed, slowest and fastest fifth | 1.5; 17 | |
| Safe of 100, slowest and fastest fifth | 72; 81 | under 12 apart |
| Behind by 4 or more against level | a quarter | under half (the architect's 4 in 5: I say 9 in 10) |
| Against a left-hander, of a right-hander's rate | .8 | .65 to .95 |
| Began as a pickoff, of 100 tries of second | 7 | 4 to 11 |
| Runners' 10th 50th 90th; chance alone | 1 5 18; 4 7 11 | |
| Lasts a year on beyond speed | .65 | .5 to .8 |
| Ours: tries of second by two out | far too few | .6 of our own rate; MLB more: the largest cell apart |
| Ours: slowest fifth | far too few | under a third of MLB's |
| Ours: fastest fifth | too many | 1.0 to 1.6 of MLB's |
| Ours: safe rate, fast less slow | 2 to 8 | |
| Our caught at third | both: too many tries by plate appearance and a worse safe rate | even odds on which is larger (MLB about 84 safe, ours 77 by the census) |
| Ours: runners' habit beyond speed | near 0 | the jump alone |
| A habit the steal would want (sd, log odds) | .7 | .5 to .9 |
| A runner already stealing third is looked at by `BALL.second` | under 15 times a season | |
| Ours, runners' rates 10th to 90th, first to third, second to home | 12 to 48; 40 to 80 | |
| 628a's rows on `hbfw2` | as 646 read `second3`: 7.9, 4.9, 19.7; a runner only 26.8 | within 2 |

## Told for the runners' part and what cancels (written after `out/cells.txt` was read, so not told from nothing)
- Beyond states and speed a runner's own lean on tries of second is .65 in log odds (.5 to .8) in MLB, .15 or less in ours; .7 of it is there the next year (.55 to .85); a club's part is a fifth of it.
- Our chances put through MLB's own rates (a fit) give about 3,800 tries a season, so the gap is choice and not chances. Two out is the largest cell (-800), none out runs the other way (+100), behind by four or more +240.
- Of 100 goes from first, MLB's end in a steal try about 55, ours 55; ours lose some to wild pitches, MLB's don't.
- After one throw over MLB's runner goes more by pitch, after two much more (the limit), 3 in 5.
