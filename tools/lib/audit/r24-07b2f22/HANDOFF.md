# Hand-off from 7b2f22 (691): the report is `state.md` 691; closed on paper by the architect's answer, no `t6`
1. **Copy:** as `../r24-07b2f20/HANDOFF.md` to `/root/w/c20`, then `sh copy22.sh /root/w/c20 /root/w/c22`; arms to `/root/w/arms` (`t5n.json`: the null pair). Proof: `out/checksums.txt`. MLB: `../r24-07b2f16/fetch16.sh`.
2. **Rerun the paper replay:** `PAPER22="$(cat sets.json)" sh play22.sh t5` (about 5 minutes; 35 sets; rows `/root/w/s22/t5-*.f32.r`), link `/root/w/s22/*` into `/root/w/s15`, then `python3 -I -W ignore fit22.py sets.json reach [indexes]` and `why22.py sets.json`. `sets2.json` is the slowed first bounce (`{"keep":1}`, its line in `rec22.js`): then `fit22.py sets2.json reach 0,1` and `down22.py`. MLB tables are made on the first run.
3. **As played:** `read22.py t5 t5n`, `../r24-07b2f20/read20.py t5 t5n`.

**Left:** the bounce's kept share at -65 to -51 fitted on who and feet together; `fit22.py sets.json misplay INDEX` (written, never run; `misplay.P.fall` never played).
**Trap:** each paper run overwrites the `.r` rows; keep the sets file that made them beside them.
**Trap:** `fit22.py`'s "his feet" lines are all men's feet, not only the pitcher's.
**Trap:** the feet match under `keep` is by construction (690 asked for it).
