# R2.4 step 4b, strikes by count: the trial's fork, written before any result

`docs/overhaul/r24/04b-strikes.md` rules; **(D)** marks a detail settled here (Claude's default). Looked at so far: the brief, `state.md` 454, 458, 472 to 475, step 4's scripts, rule and stored seasons, the code. No MLB pitch counted, no season played, no fit made.

## 0. What the brief didn't know
1. **The stored seasons don't hold zone % by count.** Step 4's stored build seasons are today's engine but only give the guards; the gates need the seasons played again. They are replayed on 104-121 and must match the stored files in every number those hold.
2. **The reader's table isn't aimed at MLB.** `reader/zone-levers.json` was fitted to hold strikes by count at the engine *before* step 4, which itself was 1.5 to 2.4 points under MLB's at 0-1, 1-1, 1-2 and 3-1 (473). So a table aimed at MLB should differ from it, and "only small changes" and "walks about 8.8" may both be wrong.
3. **The brief's `BB %` 7.79 to 9.19 is written as numbers,** not as step 4's "no farther from MLB than today's engine": today's engine now sits on MLB's walks by the double count, so that form would shrink to 8.10 to 8.88.

## 1. Seeds
| Use | Seeds |
|---|---|
| Today's engine read; the fit | 104-109, salted |
| The frozen point, both arms | 110-121, salted |
| Today's season-to-season noise | 104-121; for lines step 4 stored, 185-208 (spent) |
| Worth; ladders | 104-115; 58 |
| The judge (not played here) | 209-232 |
| Never | 79-90, 97-99 |

## 2. MLB's targets
- **The zone.** MLB: the batter's recorded top and bottom and a 17-inch plate, padded by the ball's radius on every side (`zones.js`, at most 1), which is what Savant's zone % reads. The engine: one fixed zone, 0.83 ft each way and 1.6 to 3.5 ft high, for every batter. The half-width is the same number, and the engine's height already includes the ball.
- **Pitches:** every regular-season pitch with a place, all types, both teams, 2021 to 2026; the count before the pitch. Intervals: 95 %, pitchers drawn again.
- **2026 apart first (D):** it agrees with 2024-25 if, weighted by pitches, the counts differ by at most 0.5 points on average with their signs and 0.7 without. Otherwise it is left out everywhere. With each batter's own 2021-25 zone it is printed beside it, not used.
- **Rule 7 for each count (D):** steady if 2021-23 and the later seasons are within 2 standard errors or 0.5 points of each other, and the line through the seasons doesn't climb more than 1 point over them with a slope past 2 standard errors. Steady: every season left in. Moving: 2024 on.
- Compared with the 2024-25 line in `tune.js`; "off" means more than 0.3 points.

## 3. The build and the fit
- **`CPU.pitch.zone`, 12 numbers.** Nothing else.
- **How:** each cell moves by its miss over the gain (points of zone % for each point of aim), first taken as 0.57 (473's two arms), then from the rounds played. Seasons 104-109; **at most four rounds.** The best round is frozen by the gate's own measure, rounded to four places.
- Not tuned for walks, strikeouts or runs. If a guard misses, the report says so.

## 4. Gates
| | Read |
|---|---|
| 1 | pitches of all the seasons pooled (a mean of seasons would add each season's noise): the miss without its sign in each count, weighted by MLB's share of pitches in the count |
| 2 | each count's zone %, the mean of the seasons: 1.5 points, 3-0 2.5 |

**Gate 1's band, set before any build season (D):** the smallest twentieth of a point that a build exactly on MLB's numbers stays under 99 % of the time in a judge of 12, with today's season-to-season noise and MLB's own intervals. It must also be no wider than 0.8 x half of today's miss (else the half-way build passes) and at most 0.7. If those cross, the report says so.

**The likely hole:** half of today's misses is inside 1.5 points in every count, so gate 2 can't catch the half-way build. Gate 1 has to.

## 5. Guards from seasons
- **Step 4's rule as committed, line for line,** with its widths (they are already the larger of paired and unpaired noise), its five gates as guards. The differences:
  - `BB %` 7.79 to 9.19 and `K %` 21.785 to 23.215, as the brief has them;
  - relievers' four-seamers stay under step 4's 31.80, not today's distance from MLB plus 0.5 again, so two steps can't add up;
  - gate 3 (the best pitch) reads the pitch picked by the same season's whiffs, not "last season's" (D): on 185-208 both give 1.145 and 0.951 / 0.954, and it needs no second arm.
- **New (D):** first-pitch strikes, % of 0-0 pitches that aren't balls (head ± width, least 0.5); the spread of walk rates between pitchers of 100+ batters with chance taken out (head ± width, least 0.2). Width: 3 standard errors at six seasons, unpaired.
- **Printed:** zone % by type and by side, called strikes, swings and chases by count, the spread of first-pitch strikes and of zone % between pitchers, the by-pitch card, the platoon edge.

## 6. Script guards (`$HEAD`: a kept copy of today's engine)
Run: Mastery's and Velocity's worth; ladders on seed 58 against step 4's base; a season's time; an old save; `test.js`, `gametest.js 1000 7`, `seasontest.js`, `boot-check.js`.
**Skipped, because twelve numbers in the CPU's aim can't reach them:** step 3's arsenal gates (leagues with no games; `CPU.pitch.zone` is read only when a pitch is thrown), pitcher generation, the save's size. Checked by searching the code for every use of the table.

## 7. The verdict
- **One point passes:** every gate and season guard on 110-121, every script guard on the build.
- **The rule is ready:** `lint` with no fault; `chance` 85 % or more at 12 or 24 seasons, two-stage; today's engine and the half-way build at most 15 %.
- **Half-way (D):** each stored number the mean of the two arms', seed by seed.
- **The bad build (D), played on 110-115:** *the level right, the counts wrong.* Every cell moves by one number, so zone % over all pitches is MLB's while the counts stay as far apart as today. It looks right in the league's totals, and it matters in play: too many strikes at 3-0 and too few with two strikes are what sets walks and strikeouts. At most 15 %.
- No band moves after a result.

## 8. Predictions
- **The architect's:** the reader's table needs only small changes; walks 8.7 to 8.9; runs up about 0.05; K % down 0.1 to 0.3; the tight guard is relievers' four-seamers.
- **Mine:** 0-1, 0-2, 1-1 and 1-2 go up by 0.04 to 0.05 and 3-0 down by about 0.05; walks fall a little, to 8.2 to 8.4; K % up 0 to 0.3; runs down 0 to 0.05; the tight guard is starters' innings (today 5.32, ceiling about 0.1 more) or K %.
- **The owner's:** asked for by the architect; not in the brief I have.

## 9. The point, frozen before any season of 110-121 on the build (one round of four used)
- Gate 1's band came out at **0.35** (`bands.json`: on MLB's numbers a build stays under 0.30 99 % of the time at 12 seasons; at most 0.57 was allowed). Today's engine: 1.42 on 104-121.
- **Round 1's table is the point** (`out/t1.json`, `trial.patch`): 0.07 points of mean miss on 104-109. A second round would only follow those seasons' noise.
- **Section 0.1's match, settled:** the replayed 110-121 agree with step 4's stored seasons in every number but the reads that need each pitcher's hand (`Os`, `Es`, the side shares). Step 4 read those from dumps with pitchers signed in mid-season taken as right-handers (472); the replay knows the hand.
- **The bad build:** every cell of today's table + 0.0154 (0.88 points at a gain of 57).

## 10. After 110-121 were read
- **One line misses: first-pitch strikes,** 61.98 against a floor of 61.99. **The band stays as written; the miss is reported.** Beside it, for the architect: `variants.js` reads the same guard against MLB's 62.06 (2024-25, `out/mlb.txt`, measured before any season), "no farther than today's engine plus the same width", as 472a did for walks; and relievers' four-seamers in step 4's own form.
