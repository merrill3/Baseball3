# 7b2f15 (677): told before any row was read (Dec 30, 2026)
Brief: `docs/overhaul/r24/07b2f15-misplay-costs-time.md`. A part on a scratch copy; nothing in `js/` or `tools/tests`; seasons 631 to 634, spent. Seeds 687 to 690 are not played. At most three rounds. *Seen before this was written: the brief, 675 to 675b with the printed curve (`racecurve.txt`), and the code. No row of ours was read.*

## The arms
`hb3` (today's game on scatter `mlb3`), `shut` (the door shut), `t1` (shut, and `BALL.misplay`); `t1`'s rounds are `t1a`, `t1b`, `t1c`.

## The misplay (`copy15.sh`)
On a ball an infielder has reached, in place of the fumble (an error whoever runs) and of the ball knocked down (a hit whoever runs):
- **Chance** `at` x e^(`ev` x (mph - 90)/10) x the man's Hands x `ERR.hard` (2, today's) on a dive. So "how he got there" is the number the fumble already has, and the one new slope is on exit speed. The most is 90 of 100.
- **Time lost** exponential, mean `time` s, added before he is up with the ball. Everything after runs as it does now: the choice of base, the force, the relay for two, the runners who read it, the race at first.
- **The scorer:** if nobody is out, and with a clean pickup the batter would have been behind the ball, it is an error with chance `err`, else a hit. If he would have beaten a clean play, always a hit.
- A liner or low ball knocked down in the air (1.4 of 1,000, today a sure hit) keeps its own chance and always costs a time from the same shape. The balls that get by a glove stay as they are. Wild throws stay.

**Why the exponential:** MLB's hits fall steadily with no knee over .8 s of runners. An exponential loses the same share for each tenth whatever the margin was, so it has no knee either, and one number sets it. A ratio of about 1.7 between the fastest and slowest (hits and errors) over about .8 s asks a mean near 1.4 s. **What would overturn it:** a curve that is flat for slow runners (then some balls are lost whoever runs), or one that bends.

**Four numbers:** `at`, `ev`, `time`, `err`.

## The rulers
- **Batter's seconds:** MLB the season's home to first (`racecurve.py`); ours the engine's own for him without the ball's mishit loss (the engine's box time was fitted to that page). The same eight bins, in seconds. The two distributions are printed; if ours sits elsewhere, the fall per second is read beside it.
- **First touched, reading (c)** (675): MLB's table goes by the first to touch, and 9.7 hits of 1,000 low balls were knocked on into the outfield. So the balls that got by a glove of ours and ended with an outfielder count at the weight that gives 9.7. The fit uses (c); (a) (none) and (b) (all) are printed beside it for the main row. *This borrows one total of the who-ended ruler (9.7), so the judge isn't wholly blind to the fit's level.*
- **MLB's error:** the larger of the count's own and the years' (sd of the three years' values over root 3). Ours: the larger of the count's and the four seasons' the same way. MLB's low balls here are launch under 10, no bunt, Coors out, as `racecurve.py`.
- **Fitted on:** hits and errors together, of 100, hard and soft that aren't chops, first second third short, eight bins each (64 cells), weighted by both errors; `err` on errors in all of the same balls. Fit on paper from `shut`'s own plays (each play's margin, the base chosen and what a time lost does to it), then played; rounds 2 and 3 only correct what the paper missed.
- **Not fitted on:** who ended with the ball, the 55 rows, chops, the pitcher, double plays, runs.

## Told by me
1. Today and `shut`: the fall fastest to slowest (hard, not a chop, hits, reading (c)) under 1.0 of 100: 8 in 10.
2. `at` (all misplays, the small ones too) 15 to 30 of 100 hard balls, above the architect's 8 to 20 because an exponential has many short ones; `time` 1.0 to 2.0 s: 1 in 2.
3. `ev` over 0 (harder, more misplays): 7 in 10.
4. `t1`'s fall within 1.5 of MLB's: 6 in 10. Third and short within 2 errors at both ends: 1 in 2. First too high, because our margin at first is shortest there and MLB's isn't higher: 6 in 10.
5. Who ended with it: hits come to -10 to -4 of 1,000, outs to +2 to +8: 1 in 2. The pitcher and soft chops hold most of what is left.
6. Through moves under 1 of 1,000 from `shut`: 9 in 10.
7. Double plays turned fall 1 to 4 of 100 chances, since a short time lost costs the relay first: 6 in 10. *(The architect: under 2.)*
8. Errors in all within 2 of 1,000 of MLB's (fitted on part of them): 7 in 10; third stays short of errors: 6 in 10.
9. For each .1 s our clean clock is too quick, the fitted chance falls by .05 to .10 of itself and the time hardly moves (an exponential can't tell a margin from a chance): 7 in 10.
10. Runs a game fall by .05 to .25 against today (the door's hits are worth more than what comes back): 1 in 2.

## Added after part 1's rows and the paper fit, before any season of `t1` was played
- **A misplayed ball gets no hurry for the runner.** `BALL.adapt` (.7) lets the infield make up seven tenths of a runner's extra speed at first, so a second of his time was worth .3 s of margin, and on paper no time lost could give MLB's fall. After a misplay he throws as fast as he can whoever runs. It's a rule, not a number. `t1k` keeps the hurry, to show what the rule does; both are played in round 1 with their own paper fits.
- Round 1: `t1a` at .1469, ev .324, time .979, err .304; `t1k` at .1111, ev .305, time 1.324, err .310.
- **Told for `t1a`:** hard, not a chop, first to short: hits' fall 3.0 (MLB 4.1), a fifth to a half of MLB's fall still missing at third (the fastest 5 to 7 of 100 short): 7 in 10.

## Added after round 1's rows were read
- `t1a`'s levels are MLB's by man; its fall is half or less of MLB's. The four numbers can't mend that (on paper a shorter time fits worse). The paper names one more thing: `BALL.adapt` on **clean** plays. At 0 the 64 cells' misfit goes from 145 to 123, and the falls come nearer at every man.
- Round 2, `t1b`: `BALL.adapt` 0 everywhere, the four numbers refitted on paper (.110, .328, 1.325, .311). **Outside the brief's part: it moves a number the game has.** It is a reading for the architect, not the part; `t1a` stays the part.
- **Told for `t1b`:** hard, no pitcher or catcher, hits and errors fall 3.5 to 5.5 of 100 a second (`t1a` 2.4, MLB 5.9): 6 in 10. Who ended: hits within 3 of `t1a`'s: 7 in 10.
