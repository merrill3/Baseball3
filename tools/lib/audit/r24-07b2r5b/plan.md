# 7b2r5b, part B's paper: the runner's choice on hits (gates B2, B5, B6). Written and pushed before anything was measured (Dec 28, 2026)
**The brief (570k, 600a):** three gates miss, all three the runner's choice: B2 first to third under two out on a ball in the air (19 tries of 100; MLB 27), B5 outs on first to third (4.1 of 100 tries; 2.0), B6 outs, first to home on a double (11.0; 7.1). Paper and a scratch copy; nothing in `js/`.

**What I think is wrong.** The build gives him one error of .50 s (`unsure`) under two out and from first to home. On flies the same width turned out to be mostly things he **sees** (.33 s), a small error (.23) and luck he **can't see** (.34) (589, 600). An error sends him on hopeless tries, luck he sees doesn't. 561's own fit had .65 s of luck he sees and an error of .33 or .17; the build folded it into one word because the game had no place for luck. **So: the same three parts on hits, `unsure` gone.**

## How it's done, and the rules (set now)
1. **The base:** part B's patch on today's `js/` (`a8.json` and the old `hits` words): arm `b8`, seeds 104 to 107. Its gates are the "before".
2. **The fit:** MLB's plays with our outfield's pick-up on that ball (`q-g4x.pkl`). Kinds: first to third, second to home on a single, first to home on a double. His error held at .23 (one runner, one error), free beside it: seen, unseen, seconds missing, what he asks more. 2024-25 sizes, 2026 is looked at only.
3. **The control:** `b8`'s own hits read the same way (its balls sent through our outfield again). What it reads as "seen" there is the reader's own error, and comes off MLB's in squares. If the reader can't give back a luck of known size within two errors, I stop.
4. **The smallest form:** one seen and one unseen size for every hit if the kinds agree within two errors; `care`, `wait`, `front`, `see` stay unless the fit moves one past two errors.
5. **A candidate is one arm, sized once on the fit, played once on 104 to 107.** Not re-sized on its gates. If it misses, the miss is the report.
6. **Gates:** B1 to B8 and A1 to A5 as written (`../r24-07b2r5/gates.md`). Widths unchanged.

## Told
- Seen .5 to .7 as read, .35 to .55 after the reader's own; unseen .2 to .4; `unsure`'s single .5 fits worse by 20 points or more.
- **B5 mends** (4 to 2 or 2.5), **B6 half** (11 to 8 or 9). **B2 doesn't mend by this alone:** it's a start or a pick-up (he leaves too late on a ball in the air, or our outfielder has it too soon). 19 to 21 or so.
- Second to home's outs (1.7; MLB 3.1) rise toward MLB's by the unseen part.
- **What could cancel:** fewer mistaken tries lower the count of tries (B4, B1), and a smaller ask would hide it. Slow runners' outs (25.6 of 100 on doubles against 12.2) are the place where the error shows most: a read beside the gates.
**Wrong if:** the control reads as much "seen" in our own hits as in MLB's; the error free comes out over .4.

## Added after the fits, before the candidate was played (Dec 28, 2026)
- **Read:** MLB's runners under two out show an error of about .25 and .75 s they see; our own (error .5 put in) reads .6 and .1. The batter going to second sees the same (.63 on the ground, .86 all), so it is the outfielder's pick-up. It doesn't grow with the time the ball is out (my guess, wrong). One size for the singles: .75 on 2024-25, .75 on 2026; less the reader's own .2: **.72**. Unseen: .15 to .25 best, **.34 (the flies' own) within 2 points: no new number.**
- **The candidate, `b9`:** `hits.unsure` gone (his error is `sure`, .2, everywhere), **`hits.clean: 0.72`**: one draw a ball an outfielder picks up, on when he throws, never before he has it; every runner and the batter see it. `clock.luck` (.34) on the arrival of the throw he makes. `pick`, `round`, `care`, `wait`, `front`, `see`, `home` as they were.
- **Told for `b9`:** B2 in the air 18 to 24 or 27 (passes, 6 in 10); on the ground 31 to 34. B5 first to third 2 to 3 outs of 100 tries; second to home's outs up from 1.5 to 2.5 or 3. B6 10.5 to 7 to 9. B4 passes again (second to home 71 to 74); two out 98.8 to 95 or 96. Doubles .03 to .06 up, triples up a little. *I had told that B2 wouldn't mend by this; the fit says it should: a wide scatter lifts the plays he seldom goes on.*
- **What could cancel:** the draw also moves the batter (B7, B8): more doubles hit softly, fewer hit well.
- Played once, whatever it says.
