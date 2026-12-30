# 7b2u12: plan, written before any season is played or any spread at release is read (Dec 30, 2026)
**Seen before writing:** 673's printed rows (gain's sd 3.61 without delayed steals, ours 3.88; feet at the catch 4.00 within a catcher, ours 4.53); 671's rule. Not seen: anything of MLB's lead and gain added, or either side's spread at release.
Seeds 675 to 682 only. No new code in the game: every lever of `d1` is one `c4` has, so the copies are 670's (hashes `../r24-07b2u8/out/patched.txt`), and the eight checksums are the proof.
## Part 1 (`rel674.py`; one code for both sides; no play but `c4` and `who` replayed)
Delayed steals: Savant's own flag on each try (`is_sba_delayed`), left out; every row also printed with them in. A side is a table of tries with the lead, the gain, the feet off the base at release (both added), the feet to go at the catch and the feet covered between.
1. Sd and 5 10 25 50 75 90 95 of each; r of lead and gain, of feet at release and feet covered. 2. Sd at the catch over sd at release; the slope of feet to go on feet at release; the same with top speed held.
3. **The answer, by the numbers.** Let R be ours less MLB's sd at release, W our growth less MLB's (ratio of sds). **(a)** if R is .4 ft or more and MLB's growth is within .1 of ours. **(b)** if R is .2 or less and MLB's growth is lower by .08 or more. **Both** may hold (R over .2 and growth lower by .1): then the larger part, by what each would give alone at the catch, names it, and the share is told. **(c)** if Savant's three numbers don't add up (feet at release is only the gain said again, or the catch's feet can't be tied to it), or neither rule holds. Errors: tries drawn by catcher-season.
## Part 2 (`fit674.py`: 670's fit, the aims changed; at most four rounds on eight seasons)
| Lever | Fitted on (MLB) |
|---|---|
| `STEAL.try.sd` | feet to go at the catch: sd, and the 10th and 90th **as feet from the mean** (the mean itself is a judged row and isn't fitted). Delayed steals out |
| `STEAL.after` | the catcher's tenth, 10.2 |
| `STEAL.level` | men caught, 21.4 (rule670's own row; `c4` used 21.7) |
| `STEAL.run` | the mean gain, 10.9 |
| `STEAL.hold` | pitchers' lasting spread in gain by `lasting()` on MLB's list and on ours, five tries or more |
| `try.seen`, `adaptAt`, `adapt` | as `c4`: slow less fast gain, distance on the catcher's time, slow less fast outs |
| `when`, `green` | the tries' totals only, as `c4` |
**Stop** when every fitted row is within one of its errors, or at four rounds. If (b): what part 1 names is written here first. If (c): stop.
## Part 3 (`new674.py`, 671's `read671.py`, `r614.py`)
The new rows by one code for both sides. The question of one number: an error of e feet added to our gain (not to his place at release) gives sd root(s² + e²), and flattens the foot at release if MLB's foot is read on lead and gain; e by the spread against e by the foot; "one number serves both" if the two agree within .5 ft.
## Told, mine
1. MLB's feet at release spread 3.2 to 3.5 ft (3 in 5); lead and gain r -.15 to -.35 (3 in 5). It is (a) (3 in 5).
2. MLB's growth from release to the catch is 1.1 to 1.25 (1 in 2).
3. `try.sd` .15 to .17 s, `after` .21 to .25 s (3 in 5). Two or three rounds.
4. The foot between tries 3.6 to 4.0, so still past two of its errors (3 in 5): 673's drawn sets gave 3.8 with MLB's distances at a tenth of 11.3.
5. The far-behind share comes to 4 to 6 of 100, MLB 3.0: a normal curve's far end (3 in 5).
6. One number does not serve both: the foot asks for more (3 in 5).
7. Runners' spread in men caught 4.5 to 5.4 (1 in 2).
## Added after part 1's rows were seen, before any round (Dec 30, 2026)
- **My own rule fell in a gap.** By sd ours is .28 ft wider at release (my (a) asked .4, my (b) .2 or less). The brief's words decide it: MLB's tries *are* narrower at release, by 3.6 errors, and by the 10th to 90th far narrower (2.80 for 3.88 as a normal curve's sd), with the same growth to the catch (1.185, 1.186). **(a).** `shape674.py` was added to see why the two rulers differ: MLB's sd is made by the 2 tries of 100 that are ten feet or more ahead.
- **The three aims for `try.sd` can't all be met by a normal jump** (sd 4.12 asks more than the 10th and 90th, -4.30 and +4.21, do). Their weights stay as written in `fit674.py` before any row was seen: sd to .05 ft, each end to .1.
- **Hold:** MLB's lists give feet at release and not the gain, so `lasting()` can't be used on MLB's gain. Both sides are read by season means less their luck (`noise()`): MLB .94, `c4` 1.05.
