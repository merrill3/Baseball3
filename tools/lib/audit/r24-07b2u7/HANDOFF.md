# Hand-off from 7b2u7 (Dec 30, 2026): the steal's race refitted; the arm is `arms/b2.json`. Seeds 679 to 682 NOT played. Report: `state.md` 669
1. **Copies:** `sh copy669.sh /root/w/p669 /root/w/r669c` (hashes: `out/patched.txt`). Proof: `sh prove669.sh /root/w/p669 ../r24-07b2u6/arms/a1.json arms/b2.json` (`7aa3cff8 39096a04 dab3db07 2dae6f0f`, `7387b0ea`, `d7cee792`).
2. **Savant:** `../r24-07b2u6/HANDOFF.md`, step 2; `pip install scipy pandas`.
3. **Seasons:** `who` by `../r24-07b2u6/play668.sh` into `/root/w/r668`, then `read669.py /root/w/r668 who .435 675 676 677 678`; an arm by `sh round.sh ARM` (about 5 minutes, in the background). `r614` needs `who` played first.
4. **Another round:** `python3 -u -W ignore fit669.py /root/w/r668 b2 b3 675 676 677 678` (50 s; it needs b2's seasons and rows). `what669.py`, `part4.py`, `adapt669.py`: no play.
Trap: a1 is read with the whole of `adapt` before release (`lev()` in `emu669.py`); an arm of this folder with its own `at`.
