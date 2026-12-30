# Hand-off from 7b2f19 (685): the report is `state.md` 685; both parts read, nothing left open in the brief
1. **Copy:** as `../r24-07b2f18/HANDOFF.md` to `/root/w/c18`, then `sh copy19.sh /root/w/c18 /root/w/c19`. `sh play19.sh t3e` plays `gametest` first (checksum `d967b5d0`), then 631 to 634 (4 minutes); rows `/root/w/s15/t3e-*.f32.q`, 40 floats told at the top of `rec19.js`.
2. **MLB:** `../r24-07b2f16/fetch16.sh` (10 minutes), `sh fetchoaa.sh` (90 files, one at a time), `python3 -I ../r24-07b2f/join.py`.
3. **Readers** (`python3 -I -W ignore`, seconds): `part1.py`, `part2.py`; chosen after rows were seen: `after1.py`, `after2.py`. Output in `out/`.

**Trap:** over all launches our slow balls are had at MLB's median distance (95 ft for 95). It's a coincidence of two misses; always split by launch.
**Trap:** the corner men's written feet are 10 to 20 ft too near home (631a); use the tracked ones.
