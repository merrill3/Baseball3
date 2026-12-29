# 7b2h9, who takes a ball two can reach, and what a fast batter is worth on a grounder (paper and the bench): what I told, and when
**Written Dec 29, 2026, before any ball of this step was read.** Read so far: the brief, 648, 648a, 649c, 649d, 651, 651a; `firstStop()`, `hurry`, `groundBall()`, `safeBy()`, `boxTime()`, `arrive()`; the comment on `BALL.adapt` in `tune.js`; the bench's scripts. *Known already, so not told: chops under 70 mph (MLB 3.3, ours 1.6 to 2.2), the chops' shares and pick-up feet, 648a's four guesses.*

**From the code alone** (worked out, nothing run): a ft/s of a batter's speed takes .094 s off our 90 feet and .0345 off the box, about .128 s in all; `adapt` gives back 70 of 100, so .039 s reach the play.

**How things are read (fixed now)**
- *Ball:* launch under 10 degrees as written, bunts by the play's text out, Denver out, direction inside the lines. *Batter's speed:* Savant's sprint speed that season; batters without one are left out and counted.
- *Hits, two counts, both sides alike:* **all hits** (whoever had it), and **the infield's** = the ball ended with an infielder, pitcher or catcher and the batter was given a hit. MLB's infield hit by `hit_location` holds balls that went off a glove to an outfielder (8.5 of 1,000, 649d): these are taken out by the play's text where it can tell, and the count with them is printed beside. Errors are not hits on either side; a fielder's choice with an error is an error on both sides.
- *Slope:* hits of 100 for each ft/s, straight line. **Raw**, and **within one kind of ball:** the hit's chance taken out by a fit on exit speed, launch, direction, batter's side, men on first and outs, made on other batters' balls (folds by batter). Error by dealing batters again (batters, not balls, are the unit), 200 times.
- *A group sorted by an outcome is never read on that outcome;* the sorting here is by sprint speed, which isn't one.
- *Place:* the join by batter (651), square's corner +7, -6.5; the pitcher's and catcher's by the written mark, said each time.
- *Ours:* the bench (MLB's own balls, each with its own batter's speed, through our field), working arm `hbfw`; and the seasons already counted if the batter's speed is in their rows (seeds 631 to 634, played again to the digit if the files are gone: no new seeds).
- 2024, 2025, 2026 each alone; percentiles 10 25 50 75 90.

## Part 1, told
| | I expect |
|---|---|
| MLB, all hits, every ball under 10 degrees, raw; within one kind | .7 to 1.1; .9 to 1.3 |
| Ours on the same balls | .4 to .6: under two thirds of MLB's |
| It is the infield's: the slope on hits an outfielder has | within .2 of nothing, both sides |
| Steepest by fielder; shallowest | short and third (2 to 2.5); first and pitcher (under .8) |
| By exit speed | steepest under 80 mph; near nothing from 95 up |
| Left-handed against right-handed batters | the same within .3 once the kind of ball is taken out |
| Hits, slowest tenth to fastest tenth of batters, MLB; ours | 5 to 6 of 100 apart; 2 to 3 |
| Our seasons against our bench | the same within .2 |
| MLB's seconds to first for each ft/s, by the 90-foot splits | .11 to .13, near ours |

## Part 2, told
| | I expect |
|---|---|
| `adapt` at .35; at 0, all grounders | near MLB's; 1.4 to 1.8: past it |
| At 0, chops under 70 mph | 3.5 to 4.5 |
| The hits' level when `adapt` goes | hardly moves (within .5 of 100): it's a lean about the average batter |
| Is one number right for every fielder? | no: right at short, too much elsewhere |
| What .7 was sized on | infield hits of all balls in play by batter: a rate that holds fly balls and whose rise was read without the kind of ball; the engine under it has changed since. I expect it doesn't stand |
| A sign in MLB that infielders hurry for fast batters | can't be read from throws; by the outs alone, a share under .35 made up |

## Part 3, told
| | I expect |
|---|---|
| Pitcher against third, MLB: where shares cross half | 55 to 65 ft from home at the 10 to 25 degrees between them |
| "Who gets there first" | gives MLB's split within 5 of 100 from 70 mph up, not on slow balls, where third takes balls the pitcher reaches as soon |
| "The better play at first" | nearer than the fixed list on slow balls, and the hits with it |
| What the fixed list really does | the code asks for the least time and the order only breaks ties: so it is already "who gets there first", and the brief's words for it are wrong. *Read in `firstStop()`: `q[0] < best.t`* |

## Part 4, told
| | I expect |
|---|---|
| Third's depth, fastest fifth less slowest fifth, right- and left-handed batters | 4 to 7 ft nearer |
| Is it the batter's speed or how he hits the ball | mostly speed; a third is weaker hitting |
| What MLB's pick-up feet at third on soft chops ask for | an earlier break and a run straight in, more than a nearer start |

## Part 5, told
| | I expect |
|---|---|
| Hidden bunts among slow chops by fast batters | under 3 of 100 |
| Batters left out for having no speed | under 2 of 100 balls, slower than the rest |

## Parts 1 and 2, seen so far (`out/one.txt`, `out/two.txt`), and what I tell before the next toss
**Seen:** within one kind of ball MLB 1.23 (.09) hits of 100 a ft/s, ours .30 (.07); at `adapt` .35 .63, at 0 .97. So `adapt` is most of it and not all. At 0 ours is past MLB on slow balls (under 60 mph 4.0 against 2.7) and short of it on hard ones (90 up .2 to .4 against .5 to .8). Of our 6.7 infield hits in 100 low balls only 2.8 come from a throw that raced the batter; 1.0 are balls knocked down (always a hit) and 2.7 were picked up past the infield (nobody throws): neither asks how fast the batter is.
**So there are two faults, and one can hide behind the other.** Next, as levers only: the luck at first made wider (`BALL.playSd` .07 today; .15 and .25) at `adapt` .35 and 0, to see whether a softer edge puts the slope right by speed off the bat.
| | I expect |
|---|---|
| Wider luck, slow balls | the slope falls toward MLB's (from 4.0 to about 3 at .25, `adapt` 0) |
| Hard balls | up a little (.1 to .2), not enough: the hits that ask nobody how fast he is stay |
| The hits' level | up .5 to 1.5 of 100: so it can't be mended alone |
| Session 20's yardstick read today (infield hits of balls in play) | MLB .4 to .5 a ft/s, not .34; ours at `adapt` 0 about .4, not the 1.2 it was |
| MLB's infield hits picked up past 125 ft | under 25 of 100, and they rise with the batter's speed too |
| Throwing errors against fielding errors, slope on speed | both rise; throwing more: the nearest thing to a sign of hurrying |
**Seen after that** (`out/yard.txt`, `out/two.txt`): Session 20's yardstick reads .54 (.03) a ft/s in MLB today, ours .18; at .35 .32, at 0 .46. MLB's infielders have their outs at 135 ft from home in the middle, ours at 122: ours takes a ball at the first point his legs allow. **Added lever, told now:** `BALL.way.keep` (he takes it where he has .2 s or half his most to spare, 567's word), at `adapt` 0 and .7: I expect the pick-up middle to go to about 130 ft, the slope on balls at 80 mph up to rise by .1 to .2, and hits to rise by about .5 of 100.

## Part 3, seen first (`out/gap.txt`; today's bench only), and what I tell before the rules are tossed
**Seen:** at the places slow balls are picked up, MLB's third baseman takes half of them where our legs would have him there 1.24 s after the pitcher (each year 1.21 to 1.31); our own bench, where the rule is "who gets there first", reads .30 by the same reader, so the reader leans .3 and MLB's true wait is near .95 s. First base .14 to .27 against our .16 to .20: no wait. A catcher takes a ball from the pitcher only where he is .7 to .9 s sooner.
**`cut`:** today's rule, but pitcher and catcher leave it to third if he'd have it within .95 s after, to first within .1. **It is read off MLB's places, then judged on shares by the ball and on hits, which it wasn't read from.**
| | I expect |
|---|---|
| `fine` (the same moment goes to the one with more to spare) | moves under 3 of 100 slow balls: the fixed list isn't the fault |
| `play` (who has the better play at first) | gives third a few more, first more; nearer MLB on slow balls by 2 to 4 of 100, not all the way |
| `back` .4 and .6 | third's share right, first's far too high |
| `cut` | third's share on chops at 30 to 50 mph from 8 to 14-18 under no push; hits up 2 to 4 of 100 there |
| Third's pick-up feet with `cut` | 10th percentile from 72 to about 60, still short of 50: the rest is start and break |

## Part 4, seen, and one more reading told
**Seen:** MLB's third baseman stands 1.4 ft nearer for each ft/s against right-handers and 3.3 against left-handers, how the batter hits taken out; short, second and first move 0 to .6. Nobody in ours moves. In seconds: on a slow roller 1.4 ft is about .055 s of running and .01 of throw, about half of what a ft/s is worth to the batter (.11 to .13); on a hard grounder a fifth.
**Seen of the wider luck:** `playSd` .25 with `adapt` .35 gives MLB's slope in every speed band under 90 mph within .2 and is 2.4 hits of 100 too high.
**Told:** the third baseman moved as MLB's (`per`), `adapt` 0: his slope falls from 2.1 to 1.5 or 1.6 (MLB 1.46), short's and second's don't change; hits to left between short and third rise a little against fast left-handers.

## Part 3 and 4, seen on chops (`out/who-chops.txt`, `out/who-third.txt`), and the last reading told
**Seen:** with `cut` third has 16.9 of 100 chops at 30 to 50 mph (MLB 17.4), the feet's middle is right (76, MLB 79) and both ends short; but his balls are hits 78 of 100 against 48. No start, break or legs mends that at every speed. **Told:** third quicker to let go by .2 and .4 s: 78 falls to about 70 and 60, and at 60 to 70 mph goes too low (under 28; MLB 33).
