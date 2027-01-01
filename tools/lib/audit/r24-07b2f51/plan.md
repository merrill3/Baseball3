# 7b2f51 (719): told first. Written and pushed before any row was read (only the code, 714's printed tables and columns' names had been looked at)
**Copy** c47 (`../r24-07b2f47/copy47.sh`), arm `t15`, seasons 631 to 634 (spent), `../r24-07b2f47/play47.sh`. With `rec40.js` loaded: levers off `7aa3cff8`, `t15` `76d687ef`, all checks passed. No hook of our own, no arm. MLB 2024, 2025, 2026.

## Counting rules
- First only, under two outs, ground balls (caught balls out, both sides), had by second or short. 714's own flags (`M_()`, `O_()` of `lib45.py`): a **chance** is such a ball; **gone** he went to second; **out** the out was made there; **two** the double play through second. Feet: the ball's written place from second; ours put on MLB's grid. An error is the larger of the count's and the seasons' spread; "both" joins the two sides'.
- Bands: under 8, 8 to 15, 15 to 22, 22 to 30, 30 to 45 ft; second, short, both; all speeds, under 75, 75 up. Judged: two of 100 chances, gone of 100 had, out of 100 gone. **Read only** (sorted by what he did): himself of 100 gone; two of 100 outs at second, himself and fed.
- Ours: 10th, 50th, 90th of (ball at second less pick-up) and (release less ball at second), carried and fed, each band, on balls with a relay.

## What the code does (read whole)
| lever | the one measure | where it acts |
|---|---|---|
| carrier's seconds after the bag, second; short | two of 100 chances at under 8 and 8 to 15 ft, that man | the relay's release when he carries (inside 22 ft), AND inside the rule that chooses for two (`rC`). Least .2 s, after .30 s of luck is drawn and his Hands' seconds are taken off: under about .2 the number stops acting |
| the flip `g` | two of 100 chances at 15 to 22 ft, both men | the feed's release after pick-up, inside 22 ft: `g` x (1 - d/22) + (his own ordinary feed's seconds) x d/22. Moves the ball's time at second, so the first out, his choice, going, and the relay. Its weight on its own pin is .32 to 0 |
| belief, second; short | himself of 100 gone, inside 30 ft, that man (as 714) | the comparison `rF < rC` only, and only when both ways pass the bar. When one passes, he takes that one; when neither, the sooner ball stands |
| `bar.at` | gone of 100 had, inside 30 ft | his going, every feed and carry by second, short AND third (on paper moved for the near balls only, and said so) |

Today `own` is .66 and .46, the flip a floor of 1.07, belief 0.

## The order of the fit
0. The replay at today's numbers must give `t15`'s played rows within two counting errors, every row used below.
1. Race: three numbers on six rows (each man under 8 and 8 to 15; each man 15 to 22), least squares in errors, belief 0. Bar only if either man's "gone" inside 30 ft is past two errors and wasn't today.
2. Choice: the two beliefs on the two shares, race held. 3. Race again, choice held. If any race number moves more than .03 s: said, and not trusted. Then once more round only to see whether it settles (read only).
- Errors and trades: from the rows' slopes at the fit (full matrix). `g` is called not pinned if its error is over .15 s. A paper fit isn't corrected from played rows.
- **Stop values:** a turn under .10 or over .70; `g` under .30 or over 1.10: reported, not mended. Search limits: turns -.3 to 1.2, `g` -.5 to 2, belief -1.5 to 1.5. Beside a turn: the real mean seconds the code would give.

## Part 3
Rows as the brief. **Told now: part 3.1's rows hold the pinned balls (inside 22 ft) in them, so only their split by speed, and 22 to 30 ft, is unfitted;** the overlap is printed. Chance for a right model: the paper's chances taken as the truth for both sides, balls drawn at MLB's and our counts by year and season, errors worked out by the same rule, how often all four are within two; 4,000 times.

## Part 4
a. By the batter's side: two of 100 chances by fielder (1B, 2B, SS, 3B, P), each one's share of the five's chances, feet from second (10th, 50th, 90th) of second's and short's. b. 30 to 45 ft, 75 up: the ball's bearing from home against the man's mean standing bearing with first only, by batter's side (MLB: the tracked plays' starting places; ours: our own places); farther from second than that is the hole side. c. Of 100 outs at second, the double play, by the runner's speed in each side's own thirds, inside 30 and 30 to 45 ft, second and short; the batter's speed held by weighting each side's thirds of the batter's seconds (or sprint) alike.

## Told by me
1. Second's turn fits under .35 s, short's under .30: 3 in 5. 2. At least one turn comes out where the .2 s floor does the work (number under .20): 1 in 2. 3. `g`'s error is over .15 s: 3 in 4. 4. With the turns quicker and belief 0, he takes it himself too often, and belief comes out below 0 (the feed thought quicker) for both men: 7 in 10. 5. At least one of the two soft rows stays past two errors low: 3 in 5. 6. The four's total goes further over MLB's than today (45.1 for 43.4): 4 in 5. 7. Lefties' surplus is mostly on second's balls, not first's: 1 in 2.

## The architect's change (arrived after the first fit had been run and reported; written here before the amended fit is run)
1. Turns: form and floor as the code; the real mean seconds beside them; "on the floor" if a number is about 0 or under. 2. **The flip is ONE level: a feed from under 22 ft lets go `g` s after pick-up at any distance (no line, no 1.07 floor; the code's general least of .3 s stays).** Pin, error rule and order as above; the step at 22 ft is read from the 15 to 22 and 22 to 30 rows. 3. The choice as written; beside it how much of "himself" the belief can move (from belief -1.5 to 1.5) and how many of the near balls gone have both ways open. Same rows, search, stop values. *The rows had been read by then: this is a second form on seen rows.*
