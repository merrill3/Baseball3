# 7b2f6, the infield to the side, and soft balls met short (paper): what I told, and when
**Before any toss, table or fit of this step** (Dec 28, 2026). I have read 563, 563a, 565, 565a, 557, 543 with their tables, and the infielder's code in `js/core/ball.js`. Everything below is a guess until its table stands. Ball: `../r24-07b2h4/arms/g4.json`.

**First, from the code alone (true of the code, no data needed)**
- `chargeGain` is an outfielder's (`hit()`); no infielder has a charge of any kind. He runs flat out from his first step and has the ball at the **first point** his legs allow.
- Our infielder has **two pairs of legs on one ball.** Whether he stops it goes by `BALL.after` (a foot to the side counts as 1.7 or 1.2). When and where he has it goes by his own legs (a foot counts one). And a ball he does *not* stop is then given to the first fielder there past 125 ft (`firstToBall`), **infielders among them, on their own legs again**.

**A, balls to the side.** What I think is wrong:
1. *Ground covered for the seconds he has:* `after` was fitted on a ball that came .1 to .2 s sooner. I expect our third, short and second to cover 2 to 5 ft more than MLB's at the same seconds, from 1.1 s up; the size that fits is about 1.9 at third and 1.35 at short and second (563's read-only arm).
2. *Start:* not the cause. An exponential start (.74 s) covers **more** ground than ours in the first second (at 1 s 12 ft against 10), so by itself it would make A worse by 3 to 6 cells; it needs a first step about .1 s later to stand still.
3. *Dive:* at most a third of the surplus. *Throw:* outs of 100 balls he has, to the side, within 2 of MLB's.
4. *What becomes of a ball he doesn't reach (563's +20 infield hits):* the same infielder picks it up past 125 ft on his own legs. I expect 60 to 90 of 100 of the new infield hits to be had at 125 ft or more by the man who was just ruled short of it. With one pair of legs they turn into balls through.

**B, soft balls met short.** What I think is wrong:
1. *He takes the first point his legs allow; MLB's infielder has time to spare where he meets it.* On our clock MLB's infielder has .2 to .4 s more than he needs at the place he meets a ball under 80 mph, near 0 on balls to the side at 90 up.
2. *Part of it is a choice:* against slow runners he meets it deeper than against fast ones, by 2 to 4 ft from the slowest fifth to the fastest.
3. *Where he starts:* not it (within 2 ft). *Ball's speed after the hop:* at most 3 of the 13.6 ft. *A chop over his reach:* at most 3 ft, only at -30 and below. *Who takes it:* 1 to 2 ft in the softest cells (our pitcher and first baseman).
4. *Hits on chops 3 to 9 of 100 too few:* one cause with the place met: had .2 s later, about half to all of them come back.

**The read on our own batters' balls:** the 14 of 1,000 between MLB's balls and ours in seasons: exit speed 4 to 8 of it, direction 4 to 8, launch within 3.

**Rules I set now.** A number is fitted only on who had the ball by seconds and feet (as 543) or on seconds to spare at the place met; reach cells, through, place met, hits and double plays only judge. Fit on 2024 and 2025, read 2026 apart. Each part alone before any two together. Two candidates at most go to every gate.

# 7b2f6b (report 573): what I told, and when
**Before any measuring of this step** (Dec 28, 2026). Read: 567b, 567c, the outside answer's short form, 498's bounce part, `hop()`. Already seen while writing the fact sheet, so not a guess: the file's distance field comes in single feet, and our cells' distance less it is -7.8 -4 +1 +6 +9.5 (10 25 50 75 90).
1. **Cells.** The distance field is worked from the unbinned points. Our centering is right within 2 ft in x and in y; so it does not explain the +7 ft, and table B stays within 2 ft and .1 s. The spots agree with the positioning pages within 2 ft.
2. **Slow rollers by the batter's fifth.** Against the fastest fifth met 2 to 5 ft nearer home than against the slowest, with .05 to .15 s less to spare.
3. **Hands by the way he moved.** On a charge .05 to .2 s less left for hands on the quick outs (10th percentile) than to the side; to the third-base side the most.
4. **Chops.** From the sums of one hop (paper): a 70 mph chop at -40 bounces up at about 22 ft/s today and 37 with the dirt's .56, so it hangs about 1 s longer on its first hop but goes farther on it too: **+.1 to +.4 s to 105 ft, not +.5 to 1.0.** It then peaks at about 20 ft, over the infield. So the published numbers together overshoot: hits on chops past MLB's at 80 mph up, the steep hard gate broken. Dirt alone does nearly all of it (the first bounce is by the plate). A number near .40 to .45 on the dirt would be the most the plays can bear. MLB's hits begin to fall with the seconds left, but don't match ours. Place met on chops moves under 6 ft.
5. **The join.** The speed is rounded, not cut; the lost 35 of 100 are mostly plays that share their key with another, under 5 of them from the speed.

**Rules set now.** A bounce number may be sized only on something other than the hits on chops by speed, by launch or by seconds left (they judge it): the tries are who has the chop, and where it's met, by speed and launch. Published numbers go in as published. Each part alone first; two arms at most to every gate. 2026 apart.
