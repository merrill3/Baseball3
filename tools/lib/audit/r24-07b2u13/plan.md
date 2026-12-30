# 7b2u13: plan, written before any of part 1's numbers or any season is read (Dec 30, 2026)
**Seen before writing:** the brief, 673a, 674 to 674b and their printed rows; `who673.txt` (who goes, `c4`). Not seen: rates by the pitcher's hand per chance, the table of feet, any season with a handed start.
Seeds 675 to 682 only. 683 to 686 not played. At most three rounds, all fitted from `c4`'s or an earlier round's own chances.
## Part 1 (`mlb676.py`; paper; counts only)
Delayed steals out by Savant's flag. Ordinary: under 6 ft past the mean at release (MLB's own mean); big jump: 6 to 12; early break: 12 or more. A chance is one of Savant's (`n_init`: a pitch with first alone occupied). Errors: the larger of sampling (Poisson) and the years' spread over root 3. By hand, by five speed bands, by both; the curve by runner (162 chances or more); the feet table; the ball held by feet.
## Part 2: the patch (`patch676.py`, on 670's copies) and the fit (`fit676.py`)
**Two levers.** `STEAL.handed` (a chance's rates: big jump and early break, by the pitcher's hand; every runner the same) and `STEAL.handedFeet` (MLB's feet off the base at release, quantiles of each part). Off: nothing drawn, nothing changed.
- Drawn when the game draws the pitch's jump, only with the runner on first in front of an empty second (first alone, or first and third: MLB's lists hold the first only; Claude's default). The steal of third is left as it is: not measured.
- He is off the base by the drawn feet at release whatever his lead, his speed or the battery's answer; from there he runs `c4`'s own race. An early break: the catcher holds the ball, he is safe, no throw to get away. A big jump: raced as any other.
- He goes: the CPU's choice is passed over. If the pitch is hit he is that far along.
- **A try only counts in MLB's lists when the pitch isn't fouled or put in play; so in ours.** MLB's rate per chance is of tries listed, so the rate drawn is MLB's over the share of `c4`'s goes that become tries. That share is read once on `c4`, before any season with the lever on, and isn't touched again: a change of unit, not a fit.
**Refitted** (`STEAL.try.sd`, `seen`, `green`, `adapt`, `adaptAt`, `feet` (the lead's weight), `level`, `after`, `run`, `hold`; `when` for the tries' totals; `habit` stays .62):
| Aim (MLB, handed starts in it) | |
|---|---|
| tries per chance, five speed bands | part 1 |
| the curve by runner: 10 25 50 75 90, never tries | part 1 |
| feet to go at the catch: 90th less 10th; six feet or more behind | 674: about 8.5; 2.99 |
| the tenth, caught, the gain, pitchers' lasting gain | 10.9, 21.4, 10.9, .94 |
| slow less fast gain, slow less fast outs, distance on the catcher's time | as `c4`: 1.6, 5.4, .52 |
Each aim is moved by what `c4`'s seasons read less what the emulator reads on them (as 674's fit). **Not in the fit, they judge:** the three foot rows; men caught by feet.
**Stop** when a round's rows are within about two errors on the fitted rows, or when the emulator says another round can only move luck, or at three.
## Part 3 (`read676.sh`)
671's 22 rows and guards; 674's new rows with the share of early breaks beside the foot; tries by band and hand; 614's rows against `who`; runs. What cancels.
## Told, mine
1. Off right-handers early breaks run 5 to 8 times a left-hander's per chance, big jumps 2 to 3.5 times (3 in 5).
2. `try.sd` .15 to .175 (1 in 2); `after` .20 to .24 (1 in 2); `feet` goes up, .55 to .8 (3 in 5); `seen` over .5 (1 in 2).
3. The foot between tries 3.1 to 3.9 (3 in 5). By catcher-season 3.0 to 4.0 (1 in 2).
4. Six feet or more behind 4.5 to 6 of 100, so still past two errors (3 in 5): a normal curve's far end.
5. The slowest band comes up to MLB by the handed starts alone; the band that misses is the fastest or 26 to 27 (1 in 2).
6. Runners who never try: ours still too few, 9 to 12 of 100 for 14 (3 in 5): handed starts give the never-goers a try.
7. Men caught by feet: one or two of six past two (1 in 2).
8. Runs within .03 of `who` (7 in 10).
## The unit, read on `c4` before any season with the lever on (Dec 30, 2026)
28,900 tries thrown on of 48,014 goes for second: **.602** (by season .585 to .622). The rates drawn are part 1's over .602. Bands' MLB aims are fitted on their shape; the total is the `when` cells' (which hold delayed steals, 2 of 100).
**Seen on `c4` as the fit was set up (no season with the lever on yet):** two MLB rulers disagree on the total. By plate appearance (659's cells, every base state) ours goes as often as MLB (8.21 for 8.14 of 100); by Savant's chances (first alone) ours goes 22.5 times of 1,000 for MLB's 20.3. I keep the total and fit bands **and the curve's 25 50 75 90** on their shape (one factor for both); `never` as it stands. The reader prints both.
