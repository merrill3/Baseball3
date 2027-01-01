# 7b2y3c (736): the missed catch of a throw, and drops in the air by how hard the chance was. Written before `js/` is touched and before any row of ours is read
Base shown first: off `7aa3cff8`, `joined2` `954ebf17`, all checks passed each.

## The code as it is (`js/core/ball.js`)
- **A ball in the air** (`playOut`): `bestCatch` picks the fielder and the seconds to spare (`margin`). The chance of the catch is 1 from .35 s up, under that a logistic round .045 s; an outfielder's is also x (1 - `unsure`), a share missed with time to spare, more at the wall. A ball not caught falls for a hit or is played on. A ball caught goes to `caughtBall`, and there `ERR.fly` x Hands drops it, **only with .35 s or more to spare**. Over foul ground a drop is a foul and an error; over fair ground `droppedBall`: code E, every runner a base (two from second or third if an outfielder dropped it), the batter first, or second 35 of 100 in the outfield.
- **A thrown ball** (`groundBall`): the fielder picks a base; `wildAt` draws the wild throw first (`errorPlay`: code E, charged to the thrower, everyone a base, the batter to second 25 of 100). Then `safeBy` settles the race. **A throw in time is an out: nobody ever fails to hold it, with one exception below.**
- 🚩 **The exception, and a conflict with the brief (told to the architect before building):** in `joined2` a feed to second that should have got the force fails on `BALL.two.fail` / `failP`, and `two.err` charges a share of those to the covering man: .0418 x .922 x .121 = 4.7 of 1,000 good feeds by an infielder, .0933 x .894 x .095 = 7.9 by the pitcher. MLB's catch missed at second is 4.2 (second) and 5.3 (short) of 1,000. That piece of the 87 is in the game already, under 729's word "feed".
- The relay to first has its own chance (`ERR.adv` x `advIn`): 59 lost a season for MLB's 51, with 7 missed catches inside MLB's. Level; not touched. A fielder who carries the ball to the bag throws nothing.

## The form
1. **`ERR.catch`**, null off: `{ 1: { P, '1B', '2B' }, 2: { '2B', SS }, 3: chance, 4: chance }`, x the covering fielder's Hands. Drawn once, after the race is won, on the play's first throw (never a ball carried). Not drawn on a feed `two.err` rules. Missed: the out is lost, `errorPlay` as a wild throw gives it today, charged to the fielder covering. The script's `error` event carries `miss: 1`.
   Numbers: 645's table F (`r24-07b2y/out/part2a.txt`), of outs by a throw and misses: first P 76 of 6,603, first baseman 79 of 74,148, second baseman 4 of 423; second 2B 40 of 9,535, SS 33 of 6,228; home 12 of 323. Third: 650's `ends650.txt`, 5 missed beside 262 outs. The same denominator as the draw's: throws that got the out or would have.
   Told weak: third on 5 plays, second baseman at first on 4; kept as they are because "by who covers" is the brief's form, not a condition of mine.
2. **`ERR.drop`**, null off, in place of `ERR.fly` and its .35 s gate on **fair** balls: a chance by how hard the catch was, x Hands, drawn on every ball the engine has as caught. A hard chance that isn't caught stays a hit, as today (MLB's rate is of balls caught or dropped, so it goes on the caught ones).
   Foul ground keeps today's rule: MLB's foul drops are a count (30 a season) with no chance behind it.
   🚩 729's rates are fair drops over all catches, foul ones in. A chance drawn on fair balls needs fair catches only, so the same tables are counted again with fair balls only (`shares736.py`, the event code's own foul mark) and those digits are used; 729's rows are printed beside.

## Which measure of ours stands for "how hard"
**First choice: the engine's own chance of the catch**, the same formula `playOut` uses, against Savant's catch chance: both are the share of fielders who would have it from there. **The rule, set now:** it stands for a side (outfield, infield) only if on fair balls caught or dropped (a) the share under .95 is between 2/3 and 3/2 of MLB's, and (b) no band holding 5 of 100 or more of MLB's chances is outside 1/2 to 2 times.
**If it fails:** the outfield goes by the distance run, two bands, 80 ft the edge (under 80 MLB's four bands are .8 to 1.7, errors .3 to .5: no step among them is past two errors). The infield, which shows no rise with the run, goes by the kind of ball (line, fly, pop: 7.6 (1.4), 4.7, 2.6 (.5): liners and pops are 3.4 errors apart). Nothing else is tried.
I expect the infield to fail it: ours jumps from .97 to 1 at .35 s, so the .95 to .99 band, a third of MLB's, must be nearly empty.

## Reading
Copy of the game by 645's `build645.py` plus the catch chance in the note; seasons 631 to 634; 729's `rec729.js` and `lib729.py`, its paths pointed at my own folders. Mirror of 727 for the 75 rows and the 30; `words733.py` for errors. Every reader prints balls in play a game first.

## Told beforehand (mine)
1. Off and `joined2` unchanged at the first full try: 9 in 10.
2. The catch chance fails for the infield: 9 in 10; for the outfield: 1 in 2.
3. Missed catches from the new word alone 55 to 75 a season (second's feeds not in it); the pitcher covering over MLB's 26 by a quarter or more: 2 in 3.
4. Outfield drops 70 to 100 a season, over MLB's 72, because ours has more catches there: 3 in 5.
5. The infield's total drops within two errors of MLB's 3.8 of 1,000: 7 in 10.
6. Outs lost to errors up by 80 to 120: 3 in 5.
7. At most 2 of the 75 rows move past two errors: 2 in 3.

## Added after the architect's answer (🚩 after a first read of ours; decided on MLB's counts alone)
- **Second base: agreed.** Feeds `two.err` rules stay as they are; both counts are read together against the 87.
- **Thin groups** (733's rule: about 30 MLB errors to stand alone). The second baseman covering first (4 of 423) joins the pitcher covering first (76 of 6,603), the other one who runs there for the throw: 80 of 7,026 = 11.4 of 1,000. Third (5 of 267) and home (12 of 323) join each other: 17 of 590 = 28.8. *Claude's default.* That pool is still under 30; joining it to second's 4.6 would put it at a sixth of what MLB shows. It is worth 4 a season.
- **Home is what it says** (`thin736.py`): of 13 catches missed on throws home, Savant's own words call 11 "missed catch", 1 "fielding", 1 other; the 30 throws thrown away are counted apart, all "throwing".
- The first arm, with each thin group on its own, was `d5324dd2` (seed 7), `eea00dc8` (seed 8).
