# Hand-off from the runner session (Dec 28, 2026): for 7b2r6's opening
Branch `claude/r24-07b2r4`, merged through 623a; reports 618, 620, 622, 623, 628. **Nothing below `/root` survives the machine.** I haven't run this rebuild from nothing: the order is read from the scripts' own headers.

## Rebuild
1. **Savant, about 1.5 GB:** `r24-07b2f/fetch.sh bip oaa` (balls in play, infield points); `r24-07b2f2b/fetch.sh` (sprint speeds, `/root/w/lb` arm, jump, splits); `r24-07b2r/fetcharm.sh` (every throw) if arms are read.
2. **`/root/w/outparks`:** `node r24-07b2f2-turn/parks.js COPY > /root/w/outparks` (`both.py` needs it).
3. **MLB's plays from their words:** `r24-07b2r/mlb.py` → `m.pkl` (gates, choice); `r24-07b2r4/prep61.py` → `k.pkl`, `hits.*` (clock).
4. **MLB's hits tossed to our outfield:** `r24-07b2r4/toss61.sh g4x ../r24-07b2h4/arms/g4.json 12`, then `TOSS=g4x t1.py` → `q.pkl`; keep it as `q-g4x.pkl` (600 MB). *12 draws: counted in the file I have; the command itself wasn't written down, so the arm is read from the name. Check: `g4x.f32` was 89,907,840 bytes.* `COPY` is `/root/w/copy61`.
5. **Small ones:** `r84.pkl` = `{b2: [.4167, .8523], b3: [3.0811, 3.0000]}` (or `frames.py`); `bat.pkl` by `r24-07b2r5p/bat.py` (24-25 all: .144, .4375; 2026: .125, .399).
6. **Our seasons:** `r24-07b2r5/copy75.sh COPY` (from `js/` as it is), then only the patches not built yet: `r24-07b2r5q/build97.py` (three words), `r24-07b2q/build98.py` (recorder hook), `r24-07b2q2/build100.py` (choice). Play with `r24-07b2q/play623.sh` or `r24-07b2r2/play50.sh`, `COPY=` set, `</dev/null`. Four seasons take about 2.5 minutes. Same seed, same files: check hashes in each `out/hashes.txt`.
7. **The choice:** `r24-07b2q/low623.py`, `mlbq.py`, `hand1.py`, `fit.py`, `ctl.py`.

## The readers and their controls
| Reader | Reads | Controls |
|---|---|---|
| `r24-07b2r5p/reader.py` (`D3`) | first to third: his start and his ask, outs too | air passed (620); ground and two out passed (622): zero -.02 to -.04, .09 read .07 to .095 |
| `r24-07b2q/hand.py`, `fit.py` | the infielder's ask at second and home | .12 read .10 to .15 (first baseman .00); 1.00, .45, .50 read 1.00, .45, .45 |
| `r24-07b2r/both.py`, `gates.py` | A and B gates, MLB and ours in one shape | 549 |

## Traps
- **Four seasons lie.** Four-season errors have three degrees of freedom: 3 rows in 23 pass "two errors" by luck. 620's failed control was that.
- Compare like for like: the reader expects 4.0 outs of 100 with two out where ours have 3.0 to 3.5.
- MLB's launch is whole degrees: "under 10" is under 9.5 in ours. Directions Savant's way (615a). Denver and Montreal out.
- Our pitch files have no `hc_x` or `hit_location`: use the recorder's files.
- The runner's pick-up draw is shared with the batter; no throw is made at .4 s or more to spare.
- No `scipy` or `sklearn` here. `statsapi.mlb.com` is refused; don't route round it.
- `git merge` with a squashed branch gives false conflicts in my own files: look before taking a side.

## What 7b2r6's opening needs (622a)
1. **The clock sized again with catches at the glove** (608a), then `sure` and `luck` on hits **in the air against on the ground**.
2. **The row that lives there:** outs in the air under two out, 1.7 to 1.8 of 100 tries (MLB 3.0, error .5), gated at two errors. MLB's extra outs come where it looks worst (7.3 of 100 at .4 s short or more; ours 2.4).
3. **Thin rows** (sixteen seasons, 628; errors of room at six): B1 right 49.3 (44.7; 2.1), A5 center 49.1 (45.9; 2.6), B2 on the ground 35.9 (32.5; 2.9). Neither the three words nor the choice moves them.
4. First to home on a double 46 (MLB 42.9): `jump` and `quick` act on doubles too.

**Seeds.** Untouched: 585 to 590, the verdict's. Never: 449 to 452, 541 to 548, 561 to 566, 573 to 578. Spent: 104 to 107, 112 to 115, 120 to 127, 549 to 560, 579 to 584, 591 to 606, 619 to 622. *Other sessions hold others: ask the architect.*
