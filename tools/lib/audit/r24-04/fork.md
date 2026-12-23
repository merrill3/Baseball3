# R2.4 step 4, pitch choice: the trial's fork, written before any result

`docs/overhaul/r24/04-choice.md` rules; **(D)** marks a detail settled here (Claude's default). Looked at so far: the packet, `state.md` 454 to 471, step 2's tables, the put-away read, step 3's scripts and stored seasons, the code. No season, league or fit of this step has been played.

## 1. Seeds
| Use | Seeds |
|---|---|
| Today's engine read first; the fit; the sweeper's refit | 104-109, salted |
| The frozen point, head and build (seasons this build has never played) | 110-121, salted |
| Sizing the guards' noise | step 3's stored seasons 161-184 (its build is today's engine) |
| Arsenal gates 1 to 5; worth; ladders | leagues 101-130 (no games); 104-115; 58 |
| The judge (not played here) | 185-208 |
| Never | 79-90, 97-99 |

## 2. The build (a scratch copy; kept as `trial.patch`)
1. **`B3.ratings.pitchWeight`**, the one place a pitch's weight is worked out: `use` x the reliever's factor x the pitcher's own pull x the table x the put-away number x the runners' factor x the times-through factor. `manager.js` calls it with the moment; `B3.ratings.usualMix` calls it over the league's shares of side x count, for the Overall (two strikes counting 1.5 as now) and the pitch card (plain). Today's card shows an even count's mix; it becomes the pitcher's whole mix (D).
2. **`CPU.pitch.mix`**: 8 types x 2 sides x 12 counts. It replaces `behind`.
3. **`CPU.pitch.putAway`**: two numbers, before two strikes and with two.
4. **`CPU.pitch.runners`**: fastballs with a runner on second or third.
5. **`CPU.pitch.times`**: fastballs the 1st, 2nd, 3rd and later time, for the team's first pitcher of the game only (MLB's was read on start outings).
6. In the usual mix the last two count at the league's mean factor, not moment by moment (D): they would only cost time.

## 3. What is fitted, to what
| Lever | To |
|---|---|
| `mix`, 192 | the realized ratio (use in the cell / own use, owners at 3 % and 300+ pitches, part4.py's way) = 454's table: six seasons where starred, else 2024-26 |
| `use`, `relief` | today's engine's use by type and role on the same seeds |
| `putAway`, 2 | 1.13 and 0.94, read as in section 4 |
| `runners`; `times` | -4.37; -6.2 and -7.4 points |
| `TYPE.ST.reach` | only if sweepers' whiffs (today's 24-season level 31.63 plus the paired change on 104-109) end over 0.5 from MLB's 31.46; one refit |
| `CPU.pitch.liking` | not touched, unless a share by rank (step 3's gate 6) leaves its band |

**How (D):** the expected choice is worked out from the stored pitches (who faced which side, count, runners, time through) and each pitcher's own pull, so the fit runs without playing; then seasons check it. **At most five rounds of seasons on 104-109.** Then the point is frozen and 110-121 are played once.

## 4. How each gate is read
| Gate | Read |
|---|---|
| 1 | the measure 459 used (`choicefit.py`), on pooled pitches, not a mean of seasons (a season's own noise would add about a point). It sums the misses both ways, so a pitch thrown in another's place counts twice; the 27 today was read so too, so 3 % is on the same scale |
| 2 | use by side, every pitch, against 2024-26: changeup 4.36 and 15.39, sinker 21.74 and 11.52, sweeper 11.25 and 5.17 |
| 3 | `putaway.py`'s own measure. MLB's "best pitch" was picked by whiffs, which are noisy, so some picks are wrong and the 1.13 is smaller than the factor on the truly best pitch. **So the engine's best pitch is picked by whiffs too** (D), and the levers are what gives 1.13 and 0.94 on that read. The factor on the pitch rated best is printed beside it |
| 4 | `checks.py`'s: within pitcher and side x count, a runner on second or third against bases empty (-4.37) |
| 5 | `part4.py`'s contrast on start outings, side and count held |

**Whiffs of which season:** MLB's pick used last season. Here a season has no "last"; this season's whiffs are used, since the engine's choice doesn't read whiffs. Check: the same factor with the other arm's season of the same league as "last season". If the two differ by more than 0.03, the other arm's is used.

## 5. Guards from seasons
Widths are written before any season of this step (`bands.json`): **the larger of paired and unpaired noise** (the packet), 3 standard errors at six seasons, never under step 3's least width. Paired: the SD of head less build over 161-184 in step 3; unpaired: root 2 x the SD over today's engine's 24 seasons.
| Guard | Band |
|---|---|
| runs; HR; K % | 4.285-4.615; 1.0399-1.2401; 21.785-23.215 |
| BB %; whiff, all; BABIP | head +- the width, least 0.3025; 0.98483; 0.00572 |
| whiff of each type (sweeper and slider: 445's bands 30.46-32.86 and 32.05-34.12, as step 3) | head +- width, least 0.5 |
| whiff of each type, relievers | no farther from MLB than the head + width (least 0.5) |
| whiff of each type, starters (new: the packet says by role) | the same |
| use by type and role | no farther from MLB than the head + 0.5, or within 1.0 |
| share of the 1st, 2nd, 3rd pitch by role | MLB +- 2.5 points (step 3's gate 6) |
| K % between pitchers, spread; starters' innings; ten busiest relievers | head +- width, least 0.3; 0.1; 3 |

Printed, not gated: K % by role, the by-pitch card, the platoon edge by side, runs and wOBA by time through the order, the save's size, "same type again".

## 6. Guards by script, a kept copy of today's engine (commit 98ab2e0) as the first path
Arsenal gates 1 to 5 on leagues 101-130; Mastery's and Velocity's worth (fails only wholly outside 0.80 to 1.20); ladders on seed 58 against a base remade on today's engine (at most 1 % of values outside); a season's time (fastest of five in turn, at most +5 %); an old save opens, its pitchers unchanged, and plays on; `test.js`, `gametest.js 1000 7`, `seasontest.js`, `boot-check.js`.

## 7. The verdict
- **"One point passes":** every gate and season guard inside on 110-121, and every script guard passes on the build (tests that change by design are listed with the form they need).
- **The rule is ready:** `lint` with no fault; `chance` 85 % or more at 12 or 24 seasons, two-stage; today's engine and the half-way build at most 15 %.
- **Half-way (D):** each stored number the mean of the two arms', seed by seed.
- **Two bad builds, played on 110-115 (D):** both look right in the league's totals. **A: left-handed pitchers get the sides swapped** (the likeliest slip: reading the batter's hand for "same side"). **B: the put-away pitch kept at 1.8 with two strikes on top of the table** (counted twice). Each must be caught by at least one line and pass at most 15 %.
- No band moves after a result. If one looks wrong, the report says so.

## 8. What I expect (Claude)
Gate 1 between 1 and 3 %; the put-away lever near 1.25 to give 1.13 on whiffs-picked best; the sweeper needs its refit; walks down 0.2; the Overall's Arsenal numbers move by under a point; the tests that hold fastballs when behind and the put-away share fail by design.

## 9. Gate 1's reading amended, before any season of the build was played
- **Measured, by the fit on 104-109's stored pitches of today's engine (no build season):** as 459 reads it, gate 1 can't get under about 3.2 to 4 %, whatever the weights. MLB's ratios are to a season's own use over MLB's matchups, where 56.3 % of pitches go to a batter of the other side; ours are 49 %. With our matchups MLB's own ratios don't average to one (changeups 0.91, sinkers 1.06), so no choice can hold them all. The same fit with MLB's matchups gets to 0.6 % (`floor.py`).
- **So the ratio is read with each side counted as often as MLB's pitchers face it** (D). That asks the same question, does this pitcher choose as MLB's do in this side and count, without asking the lineups to be MLB's. The 3 % limit stays. The old reading is printed beside it. Why we have fewer opposite-side matchups isn't this step's (459 lists it as not looked at).
- **The put-away lever: one number.** Only the ratio of the two shows in the read, so the first is 1 and the second is fitted.

## 10. The point, frozen before any season of 110-121 (two rounds of five used)
- `point.json`, in `trial.patch`: the levers `fit.py` gave after round 1, and **`TYPE.ST.reach` 1.165** (was 1.105). Round 1 put sweepers' whiffs 1.81 over today's; at 1.165 they are 0.07 under, so about 31.56 on today's 24-season level (aim 31.46). No second refit.
- **On 104-109 every gate is inside** (`out/look-rounds.txt`), and so is every guard but one.
- **Two guards look like coin tosses, said before the unseen seasons:** BB % reads -0.41 +- 0.08 against a limit of 0.370; K % +0.68 +- 0.28, which on today's 24-season level (22.42) is about 23.1 against a ceiling of 23.215. Neither has a lever in this step, and the packet says the level is reported, not tuned away. **The bands stay as written.**
- **Beside it, not the point (D):** the packet's own put-away numbers (1.13 and 0.94, so 1 and 1.20) played on 104-109, to see what gate 3 reads there and how much of the strikeouts is the put-away pitch.
- **The two bad builds, played on 110-115:** A: the side read from left-handers the wrong way round. B: the put-away number squared (3.23 where the fit says 1.8), as if the old rule had been left in beside the new one. *Changed from section 7:* there B was "1.8 on top of the table", but 1.8 is what the fit asks for.

## 11. After 110-121 were read, by the architect's messages (sent before the build played, read after it)
- **Gate 1's sides are weighted by each hand** (MLB 51.3 % to the other side for right-handers, 69.3 for left-handers; `mlbread.py`), not one 56.3 for all. The build reads 1.16 % so, 1.01 before; the band is the same. At MLB's matchups MLB's ratios average to 0.98 to 1.01 for every type (`matchups.py`); each hand apart can't be checked, since the table isn't split by hand.
- **Gate 3 picks the best pitch by last season's whiffs** (the other arm's season of the same league), as MLB's was. Both picks give 1.15 and 0.95.
- The stored seasons were read again from their dumps (`rescore.js`); nothing was replayed, no band or lever moved.
- *Dated note to section 8 (Dec 23):* the lever is 1.80, not the 1.25 expected there. Today's engine already read as MLB's.
- **Bad build B** had been changed in section 10 before it played: the put-away boost counted twice (3.23).
