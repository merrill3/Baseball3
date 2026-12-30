# 7b2u11: plan, written before any season or any list of tries is read (Dec 30, 2026)
Seen before writing: 671's and 672's printed rows; the emulator's code; one catcher-season's fields and their ranges (no outcome against anything). Seasons were being replayed, none read.
**Found while checking what Savant allows:** its catcher page has its own list of tries (one request a catcher-season): the runner's distance and seconds to go at the catch, the pop time, out or safe, Savant's own chance. So part 2's halves can be real halves, and "his speed at the catch" can be read, not assumed. `fetch673.sh` fetches them (names; outside the repository).
**The row** (668's `catch`): catcher-seasons of 15 tries or more, weighted by tries; caught of 100 on mean pop time, mean distance, mean runners' speed.
**Our arithmetic, by hand from `stealMargin`:** a foot at the catch is 1 over his speed *at the catch* when the foot comes from time (jump, delivery, flight), and 1 over his speed *at the end* when it comes from the lead. He is 1.2 s into his run, so about 81 of 100 of top speed: .044 s a foot, not the .036 of 672a. With a tenth of 10.8 that is 4.8 men, not 3.9.
## Part 1 (`ours673.py`)
1. The eight seasons, hashes first. The row and the tenth pooled; error: the sd of the eight seasons over root 8, and seasons drawn whole.
2. The arithmetic: each try's own slope (men of 100 a second, from the margin and `after`), his speed at the catch and at the end; the share of the spread in catchers' mean distance (pop and speed held) that is time and that is lead. Row less arithmetic. Also the row on each try's chance in place of the coin, which has far less luck.
3. The emulator: chances of all eight seasons, tries drawn by his chance to go, 100 or more drawn sets a lever; the row's mean with each part off: `seen`, `hold`, `adapt`, catchers dealt to pitchers at random, the lead's spread, every catcher-season given the same count. No arm is made or judged.
4. The same drawn sets give the row's true sampling error for four seasons, and how far an sd of four seasons strays from it by luck alone.
## Part 2 (`mlb673.py`, `both673.py`: one code for both sides)
1. The list of tries rebuilt into Savant's table (must agree in tries, outs, distance), then the row by year. Seconds a foot at the catch, two ways: from Savant's seconds and feet to go, and from 561's curve (.74 s) at his sprint speed. The tenth times that is what MLB's arithmetic asks.
2. Each catcher-season's tries split at random in two halves, 200 times: how alike the halves' mean distances are (the share that isn't luck); the foot with one half's distance standing for the other's (luck out). The foot between tries of the same catcher-season (all luck). Same code for ours.
3. The right model: MLB's own tries, each one's chance a normal curve of seconds to spare with MLB's tenth; outs drawn; the row read. How far 2.81 sits, in the errors those draws give. Also the row read on Savant's own expected chance.
**Fair, hard or can't be told:** *fair* if a right model reads within .5 of an error of 2.81; *hard* if one or more errors off; between them, or if two ways of making the right model disagree by an error or more, *can't be told*.
## Part 3 (`who673.py`)
Tries of 100 chances by runner, 10 25 50 75 90, and by thirds, both sides by 662's code; the share with `seen`, the lead's spread and Daring's size each moved, by the emulator.
## Told, mine
1. Eight seasons: 4.3 to 4.9, error .3 to .5 (7 in 10).
2. Ours is **level** with its arithmetic, within .4 (3 in 5): against the architect's told 2.
3. No single part, switched off, moves the row by more than .5 (3 in 5).
4. .8 against .44 is luck in an sd of four seasons; the true error is .5 to .7 (4 in 5).
5. MLB's own arithmetic asks 4.2 to 4.7, two errors or more over 2.81 (3 in 5).
6. Less than half of the spread in MLB's catchers' mean distance is lasting; ours less still, .1 to .4 (3 in 5). With luck out neither row can be told from the other (3 in 5).
7. A right model reads 3.8 to 4.6 on MLB's row, 1.5 to 3 errors off: a hard ruler (1 in 2).
8. Part 3: ours parts from MLB below the middle runner; `seen` moves the share most (3 in 5).
