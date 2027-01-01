# Hand-off from 7b2f55 (724): all parts read. The report is `state.md` 724
1. **Copy and seasons:** as `../r24-07b2f54/HANDOFF.md` to c49; `SEEDS="631 632 633 634" sh ../r24-07b2f50/play50.sh t16f k75` (the proof needs these), then `sh play55.sh` (rows of `rec55.js` in `/root/w/s55`, a few minutes).
2. **Roll table:** in the copy, `LEVERS="$(cat /root/w/arms/k75.json)" B3_TWEAK=tools/lib/audit/r24arch/tweak.js node roll55.js /root/w/roll-k75.json` (the two arms' tables are identical).
3. **MLB:** as 7b2f54, plus into `/root/w/pg`: `arm-YEAR.csv` (Savant's arm-strength page, csv) and `split-YEAR.csv` (running splits, raw, csv).
4. **Readers** (`python3 -I -W ignore`, under 30 s each, in this order): `part1ab.py`, `split55.py`, `part1cd.py`, `why1d.py`, `latent.py`, `part2.py`, `fair.py`. Caches `m55.pkl`, `s55.pkl`.

**Trap:** `part1cd.py`'s plain even points are nonsense on MLB's side (blur). Use `latent.py`, and only the gap between the sides (`fair.py`).
**Trap:** the sprint page's HTML holds names beside the numbers: never grep it raw.
**Not done:** first base's even point; why the split counts no knocked-down balls; why Savant's two home-to-first numbers differ by .44 s.
