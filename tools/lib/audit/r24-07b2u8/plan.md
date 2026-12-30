# 7b2u8: plan, written before any season of a new arm is played (Dec 30, 2026)
*(`who` and 669's `b2` were set replaying on 675 to 678 before this was written: old arms, already read in 668 and 669; the fit needs their seasons.)*
**Read first, whole:** `stealMargin`, `steal`, `stealOdds`, the CPU's steal, `hiddenZ`. The race is one sum: the ball's time (delivery, flight, exchange, throw, or the cover if later) less the runner's, plus tag and level. **The pitcher's hand is in no term of it.** It enters only the go table (`when.hand`) and, through his speed and extension, the flight. Read in part 3.
**Built (`patch670.py`, on 669's; off by default):**
- `STEAL.hold: { sd }`: his delivery is `sd` x his z quicker (good Hold) or slower. z is `hiddenZ(drawId(player), 'hold')`, the same draw for both hands. It moves the ball's time, the chance runners and the manager judge by (the same function), and where he stands when a ball is hit. It changes nothing on the pitch.
- `STEAL.lead: [second, third]`: a stealing runner's lead in place of `BALL.lead` ([12, 18]); where he stands otherwise stays. Set, not fitted: 12 and 15.5 (runners who try stand .1 ft beyond the middle one), to read 15.6 at third.
- `STEAL.adapt` is a lever already; nothing was needed.
**Fitted, 675 to 678 only, on the brief's rows and no others** (`fit670.py`: 669's, every aim moved by the emulator's miss on the arm last played):
| Lever | Row (MLB) |
|---|---|
| `hold.sd` | pitchers' lasting spread of gain allowed on tries, seasons of 5 tries or more: .95 ft (.94 right, 1.00 left, weighted; error about .09, from the r's) |
| `adapt` | caught, slowest third less fastest: 5.4 (1.1); with caught held at 21.7 that is the thirds' row in one number |
| `after`, `level`, `run`, `try.sd`, `seen`, `adaptAt`, tables, `green` | as 669 |
| third: `level`, `after`, `run` | caught 19.1, tenth 5.0, gain 15.65, at the lead of 15.6 |
"Lasting" in ours: the variance between pitchers' means less each mean's own chance (within a pitcher, over his tries). MLB's: the raw spread x the root of its next-year r (663). Both take chance out; MLB's also takes out what changes from year to year.
At most six rounds. I stop when every fitted row is within one of its errors, or when a round moves nothing past the seeds' noise. The first fit is worked out on `b2`'s chances with a z drawn for each pitcher.
**Read, not fitted (part 3):** 669's rows by 669a's rulings, and Hold's: the 90th pitcher run on against the 10th (MLB x2.26, error .11, by gain on held pitches; ours by Hold itself, for our runners have no gain on a held pitch); spread in tries against, hand held; a lasting foot off the base (ours: one half of his tries read by the other); gain allowed, half against half; tries and outs by hand.
**Told, mine:** (1) `hold.sd` .05 to .08 s, over the architect's middle, because runners who know it go on lesser jumps against slow deliveries (3 in 5). (2) 90th against 10th 1.6 to 2.4 (3 in 5). (3) `adapt` .5 to .65 (3 in 5). (4) `try.sd` falls, by under .01 s (7 in 10). (5) Spread in tries against .25 to .40, short of MLB's .53 (3 in 5): MLB's has more than the race in it. (6) A lasting foot 4 to 7 men of 100 (3 in 5). (7) Third's level falls by .08 to .2 s (3 in 4). (8) The 90th runner's tries stay past two errors (2 in 3).
**After round 1 (`c1`):** it was played with Hold at 0 for every pitcher (a game gets only the names listed in `tune.js`, and `hold` wasn't there). It is a round of `adapt` .57 and third's lead alone; its rows for gain and Hold in `out/c1-read.txt` are wrong, for the reader added a Hold the game never had. The patch lists the name now, the reader stops on such an arm, and round 2 (`c2`) is fitted from `c1` read as it was played.
