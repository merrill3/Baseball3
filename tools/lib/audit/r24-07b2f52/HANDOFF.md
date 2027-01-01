# Hand-off from 7b2f52 (720): all parts read, 4a and 4b too. The report is `state.md` 720
1. **Copy and seasons:** the chain as `../r24-07b2f49/HANDOFF.md` to c49 (under a minute), `sh ../r24-07b2f49/play49.sh check off t16f`, `sh ../r24-07b2f49/play49.sh off t16f`.
2. **MLB:** `mkdir -p /root/w/oaa /root/w/arms`, `sh ../r24-07b2f23/fetch23.sh` (57 search files, 3 sprint pages, 90 tracked files; the slow part), `python3 -I ../r24-07b2f/join.py`, then `sh fetch52.sh` (36 positioning pages).
3. **Readers** (`python3 -I -W ignore`): `proof.py`, `grid.py`, `part1.py`, `part2.py`, `part3.py`, `more.py`, `part4.py`. Output in `out/`. Caches `/root/w/m52.pkl`, `j52.pkl`.

**Trap:** `lib24.py`'s `ours()` puts our places on squares half a square off MLB's (MLB's centres: x = 15n, z = 15n + .5). `lib52.py`'s `O()` mends it for 3 to 6; balls an outfielder had keep lib24's. Older readers that lean on it aren't re-read.
**Trap:** MLB's written depth is 7 to 10 ft short of the tracked one for second, short and third (none for first). Name which one you use.
**Not done:** which of the two depths is the true pick-up; the forms of `BALL.way.keep` against these rows; 719's part 4c (the runner's speed).
