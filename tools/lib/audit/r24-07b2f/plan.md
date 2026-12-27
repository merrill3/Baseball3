# 7b2f, the infield's reach, with doubles on low balls: the plan, with what I expect written before each measurement

# Part 1. The fork (written before anything was measured, Dec 27, 2026)
*A low ball: launch -25 to 13 degrees, no bunts. Direction: degrees from center toward right field as Savant records it where the ball was picked up; for a side's own reading the third-base line is -45. MLB 2024 and 2025 to fit, 2026 to read. Ours: the base arm g, seasons 104 to 107; and MLB's own balls through g's field (`toss.js`), so that the same balls are compared.*

**The question:** who turns a low ball into an out is spread more evenly over the field in our game than in MLB. Our infielders already stand on MLB's average spots by the batter's side and the runners (506b, `BALL.spots`), lean a fifth of a hitter's pull (`own`), and start each ball up to 7.5 ft (one SD, each way) from there (`spot.inf`).

| | What must be true in MLB and not in ours | How it is read |
|---|---|---|
| **A, where they stand** | the average is MLB's already, so only the *spread* around it can differ: ours scatters by chance, MLB's by the hitter | Savant's position of every fielder for 500 hitters' seasons, plate appearance by plate appearance: the spread within a hitter, between hitters, sideways and in depth |
| **B, how far they reach** | at the same distance and speed MLB's make fewer outs far away and more near | Savant's infield plays, one by one (`oaa-data`: where he started, the feet he had to go, the way, the speed, the result), beside our fielders' on the same distances; toward the line, toward the middle, in, back |
| **C, how fast the ball gets there** | at the same distance outs fall with speed at MLB's pace and not at ours | B's table by exit speed |
| **D, after the pick-up** | MLB's reach it and the batter is safe | hits an infielder picks up, by zone and distance |
| **E, what gets through becomes** | the same ball past the same infielder is a double in MLB, a single in ours | extra-base hits of 100 hits, by direction, speed and launch; where the ball is picked up |
| **F, how the direction is written down** (my own addition) | MLB's outs are marked where the *fielder* stood, hits where the ball went; ours are marked by the ball in both | the bat's direction, which doesn't know the outcome: at the same marked direction, do MLB's outs and hits come off the same bats? |

**How the shares are taken.** MLB's balls go through our field with one part at a time set to MLB's: the spread of the spots, then the reach curve, then the throw. The third-base line's gap is read again after each, in both orders.

**What I expect** (guesses)
1. A: the average is right. Our 7.5 ft each way is too wide sideways for MLB's third baseman; worth 5 of the 23 at the line and most of the "too few straight at them".
2. B: our curve against distance is too flat: about 10 of the 23. The dive (glove 4.4 + dive 4 ft, no loss of chance) is generous.
3. C: small.
4. D: small at the line, since the throw is long there and we already slow it with the run.
5. E: about 2 of the 6.2 missing doubles; most of them come back by themselves once the balls get through.
6. F: some of the 23, perhaps 5, isn't a fault at all: an out by the line is written down at the fielder's glove, inside the line.

**Which hidden faults this could uncover:** our too many outs by the line and in the holes pay for too few elsewhere, so hits at 6 and 8 degrees (already 2.5 and 3.4 over) could rise further; runs rise; homers a little over and double plays too few would show in the total.

**Chosen few.** Savant shades by the batter, and hitters differ 1 to 2 degrees in where fielders stand (506c), which the engine leans on already at .2. If the map's peaks come from more than that, I stop.

## Part 1. What was measured (Dec 27, 2026)
Everything is in `state.md` 539; the tables are in `out/`. Against the guesses above:
1. A: wrong about the spread (7.5 ft each way is close to MLB's sideways 4 to 8 ft), and wrong that every average is right: the second baseman's against right-handers isn't (10 degrees, Savant 6.4 to 6.6).
2. B: right in shape (too many outs far away, too few close by); its share of the line's gap is what is left of it, +7.
3. C: no fault of its own shows.
4. E: larger than guessed: 8.7 of 14.6 for right-handers' doubles, 3.2 of 6.4 for left-handers'.
5. 🚩 F, my own addition, guessed at 5 of the 23: it is most of it.

No told numbers for Part 3's rows were written and nothing was built: the rows read written directions, and a right mend makes them worse (`out/gates.txt`).
