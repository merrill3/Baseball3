# Hand-off from 7b2f53 (721): all parts read; paper only. The report is `state.md` 721
1. **Copy, from nothing:** the chain as `../r24-07b2f49/HANDOFF.md` to c49, then `sh copy53.sh /root/w/c49 /root/w/c53` (two recorders, no lever used). `ln -s /root/w/c53 /root/w/c44` (713's `mlb44` looks there). `t16f.json`, `t14.json`, `off.json` (`{}`) to `/root/w/arms`.
2. **MLB:** `sh ../r24-07b2f46/fetch46.sh` (slow this time; run it in the background), `sh ../r24-07b2f44/splits.sh`, Savant's sprint pages 2024 to 2026 to `/root/w/sprint-YEAR.csv`, `python3 -I ../r24-07b2f44/splits44.py`, `python3 -I -W ignore ../r24-07b2f41/mlb41.py`. Needs scipy and pandas.
3. **Seasons:** `sh play53.sh check off t16f t14`, `sh play53.sh t16f`, `sh play53.sh t14` (the exact check of paper B needs `t14`).
4. **Readers** (`python3 -I -W ignore`, seconds; output in `out/`): `part1.py t16f`; `part2.py check`, `fit`, `second`; `after53.py` (written after the fit was seen).

**Trap:** `/root/w/m44.pkl`, `m53.pkl`, `proof46.json` are caches; `proof46.json` is one file for every arm, so delete it before naming another arm (`out/part*.txt` were read under `t14`'s 51.4; `t16f`'s own is 51.3).
**Trap:** the fit has two exact answers; a start near one never finds the other.
**Left:** a start back with a spread or tied to the catch; whether the throw is made; both are new forms, for the architect.
