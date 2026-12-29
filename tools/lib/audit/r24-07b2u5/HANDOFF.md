# Hand-off from 7b2u5 (Dec 29, 2026): the steal's race in seconds, and Hold (paper). Finished; nothing pending. Report: `state.md` 663
Nothing under `/root/w` survives the machine; `pip install scipy pandas`. No Retrosheet needed.
1. **Savant** (tables hold names: outside the repository): `sh ../r24-07b2u3/fetch661.sh /root/w/sv`; `sprint-YEAR.csv` into `/root/w` (`../r24-07b2r8/HANDOFF.md`, step 3); `sh fetch663.sh /root/w/x`.
2. **Ours:** `sh ../r24-07b2u4/copy662.sh /root/w/p662 /root/w/r662c`; `python3 -I patch663.py /root/w/r662c`; copy `rec663.js` to the same folder of `/root/w/r662c`; `sh play663.sh /root/w/r663 /root/w/r662c ../r24-07b2u4/arms/r7.json 675 676 677 678` (in the background).
3. **Read:** `part1.py` to `part3.py` with `-I`, `part4.py` without it, into `out/` (each under a minute). `NAME-SEED.rc` holds every try's pieces in seconds.
## Traps
- `pitch_hand` and `release_extension`: the pitchers' custom page leaves extension empty; the search page grouped by pitcher has it.
- The recorder's "true" chance uses the arm as runners see it and an average pitch. `emu662.py` takes it as the truth, so its outs read about a point low; `part4.py` adds what they don't see.
- 661's `noise()` is unstable on small groups; don't use it for shares.
