# 7b2r6b: left field (state.md 634). Paper and scratch. Told before each part is read (Dec 28, 2026)
**Brief:** `docs/overhaul/r24/07b2r6b-left-field.md`. Known before I start (632): left, in the air, under two out: outs of 100 tries MLB 9.2, ours 2.3; by depth 220 to 260 ft 15.6 (1.4), 260 to 300 10.2 (3.4), 300 up 2.8 (1.4); second to home to left 3.9 (2.7).

## Part 1, by counts
Cells: depth (under 220, 220 to 260, 260 to 300, 300 up), side (line, straight, gap: a third of his balls each, the same degrees for both sides), liners (launch 10 to 20) and flies, speed in fifths, each field, each year; tries and outs apart. A cell's miss counts at two errors; with some 40 cells, two are over by luck.
**Told:** in left the outs are over in every depth but 300 up, on both sides, liners and flies (6 in 10), and most toward the line, where the throw is shortest (5 in 10). Tries match by depth within 4 of 100, but not by speed (slow go more in MLB, as in 632). Center and right: no cell over two errors on outs but one or two by luck (6 in 10). On most of MLB's outs in left the batter is on second after it (5 in 10).

## Part 2, the throw
**What Savant shows:** each throw's mph with a play id (`fetcharm.sh`), and first to third with its own estimate of the chance, joined by play id (`r24-07b2f2b/fetch.sh`). **It shows no time of a throw.** So "seconds from had to third" can't be read off; mph can, and the flight's seconds from mph and feet. Pick-up, turn and release stay together as one unknown.
**Control:** our own throws through the same steps (feet from the recorder's place, the arm as listed) give our own flight seconds back within .05 s, by depth.
**Told:** MLB's throws at a runner going to third from left are at 90 to 97 of 100 of the arm figure, as at home, so the flight is not quicker than ours (7 in 10). So if it is the throw it's the part before release.

## Part 3, the runner
Savant's own estimate on tries: **if the runner errs, MLB's tries in left come at low chances and the outs come where Savant expected them; if it's the throw, they come at good chances.** Its estimate knows the fielder's arm, the runner's speed and the ball's place. **Told:** outs in left come at a middle chance of .6 to .8, lower than in right (6 in 10): the runner.

## Part 4
**Told:** the runner more than the throw (55 in 100); not told apart cleanly (5 in 10). Part 5 only if a size comes with its control met (3 in 10).

## Part 3, two tests that part the runner from the throw (written after `savant.txt`, before they are read)
Seen so far: outs in left come at a middle chance of .13, and half of MLB's tries to left are at under .3 (center 23, right 19 of 100). On outs he throws at .98 of his arm figure in left, 1.02 and 1.00 elsewhere: the flight isn't it.
1. **Same chance, same outs?** Left's tries at center's and right's outs for each of Savant's chances. All of left's extra outs told by where he goes: the runner. Few of them: the throw (or what Savant can't see).
2. **Hard throws.** A try that draws a throw at .92 of his arm or more is one the fielder meant to win. **The runner:** more of the tries in left are contested, and each is won as often as elsewhere. **The throw:** as many contested, more won. Ours beside it: throws at him (under .4 s to spare) and how many are won.
**Told:** contested tries about 45 of 100 in left, 25 to 35 elsewhere; won about 20 of 100 in left, 8 to 12 elsewhere, so both, the runner somewhat more (5 in 10).
**Came:** both. Same chance: 7.5 (1.9) of 22 outs in the air, 22 (4) of 33 on every ball, 85 (7) of 107 on second to home. Contested 56 of 100 in left, 35 elsewhere; won 16 and 5. *But a runner who goes with less to spare also loses more of the contested ones, so test 2 doesn't part them alone.*

## Part 3, last reading: where do ours go, by Savant's chance? (told before it is read)
**A stand-in for Savant's chance** (his place, speed, arm, launch, exit speed, outs: a smooth curve fitted to MLB's plays), so ours can be put on the same scale. **Control, before ours is read:** fitted on 2024 and 2025, read on 2026: correlation .93 or more, mean by field within .02, and the share of tries at under .3 and the outs there in left within two errors of what Savant's own chance gives. If it fails, stop.
**Told:** control passes (7 in 10). Ours in left: 30 of 100 tries at under .3 (MLB 50), and few outs there. So ours choose too well in left, by what anybody can see.
**Came:** the stand-in's control failed (.62, asked .93): what makes Savant's chance isn't in his place, speed, arm and the ball's launch. Stopped; ours is not put on Savant's scale. `lasta.py` was written after `part3.txt` and had nothing told first: read it as a look, not a test.
