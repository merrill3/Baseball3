# 7b2f2, doubles by the lines: the plan, with what I expect written before each measurement

# Part 1. The fork (written before anything was measured, Dec 27, 2026)
*Low balls: launch -25 to 14 degrees, no bunts, bases empty, hits an outfielder picks up. "By the line": picked up 38 degrees or more from center. How each place is recorded: a hit is written where the outfielder picked it up; outs aren't read. MLB 2024 and 2025 to fit, 2026 to read. Ours: MLB's own balls through the base's field (`r24-07b2f/toss.js`). Montreal and Denver out.*

**The question:** a batter stops at first when the ball can be back at second before he is. In our game: the second the outfielder has it + .5 to gather + his catch-to-throw (.95) + the throw + the tag, less the batter's time to second, against `dare` (.08). Which of those is too short by the line?

**MLB's clock.** Nothing public says when an outfielder has the ball. But the runners are a clock: at one pick-up place, the batter's speed at which half of them reach second says when the ball is back there. Ours is read the same way, so the gap comes out in seconds. How often batters are thrown out at second says whether they go early (the choice) or really have the time.

| | What must be true | How it is read |
|---|---|---|
| **A, the ball** | after the infield ours runs too fast or too slow by the line, so it is had sooner | the pick-up distance, whole spread, by exit speed and launch, by the line and away; the share that reaches the wall; the same balls from ours |
| **B, the outfielder** | he starts nearer the line than MLB's, or gets to the ball sooner | Savant's starting places (by batter's side); the seconds he needs in ours; for MLB only the runner's clock, less the throw |
| **C, the choice** | at the same margin MLB's go and ours don't | outs at second trying (the play's text) of all who tried, by the line and away; the slope of doubles against the runner's speed |
| **D, the throw** | from the corner ours is back too soon | the clock at the same distance from second, by the line and away from it: a throw's fault shows at every place that far from second |
| **E, how the band is cut** (mine) | the same ball is written in another band in ours | the same balls by MLB's band and by ours |

**What I expect** (guesses): A 20 %, B 50 %, C 10 %, D 20 %, E small. Our outfielder runs the best line from the first instant to a ball on the ground; MLB's has to cut it off, turn toward the line and pick up a ball that is moving away. That costs time only where he runs sideways, so by the lines and not on balls hit at him.

**Faults it may uncover:** doubles on flies in the gaps are at MLB's or over. The same outfielder, throw and choice serve flies, so a mend in B, C or D reaches them unless it is tied to a ball on the ground by the line.

# Part 1. What was measured (Dec 27, 2026)
Everything is in `state.md` 541; the tables are in `out/`. Against the guesses above:
1. A, guessed at 20 %: nothing shown. Faster grass mends a fifth and spoils the gaps; slower grass makes the lines worse.
2. B, guessed at 50 %: right that the ball comes back later, and only by the lines; **why, and whether he reaches it late or handles it slowly, isn't shown.** My reason (he has to cut off a ball that crosses him) is refuted: soft balls, which hardly move by then, are short by as much.
3. C, guessed at 10 %: none. D, guessed at 20 %: none. E: small.
4. Not in the fork: a hit isn't always written where it was picked up; outfielders' spots scatter too much in ours.

No told numbers for Part 3's rows were written, because nothing is built: the only thing that meets most rows is a delay with no cause behind it (`late.sh`).
