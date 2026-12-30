# Hand-off from 7b2f22 (691): held at a question to the architect; `t6` not fitted, not played, report 691 not written
1. **Copy:** as `../r24-07b2f20/HANDOFF.md` to `/root/w/c20`, then `sh copy22.sh /root/w/c20 /root/w/c22`. Arms to `/root/w/arms` (`t5n.json`: the null pair, `85c919db`). Proof: `out/checksums.txt`. MLB: `../r24-07b2f16/fetch16.sh`.
2. **Paper:** `PAPER22="$(cat sets.json)" sh play22.sh t5` (sets: a JSON list of `BALL.reach.P`, null first), then `fit22.py sets.json reach [indexes]`, `fit22.py sets.json misplay INDEX` (written, not yet run), `why22.py sets.json`. Link `/root/w/s22/*` into `/root/w/s15` for the readers.
3. **Read:** `read22.py ARM ..`, `../r24-07b2f20/read20.py ARM ..`. Done for `t5 t5n` (`out/read-null.txt`, `out/read20-null.txt`).

**Found:** at -65 to -51 and 60 mph the pitcher can't get there: 30 of 100 with full priority, MLB 51, today 25; not direction (29 on MLB's mix). A sooner start on every ball gives 43 at .3 s, but 3.6 times his hard balls. The null pair moves a steep cell by up to 6 of 100.
**Open:** a third kind of number (his acceleration or speed), a start by ball type, or no reach lever; then the misplay's fit, one play, report 691.
