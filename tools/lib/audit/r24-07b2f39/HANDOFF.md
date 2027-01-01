# Hand-off from 7b2f39 (708): the report is `state.md` 708; all four parts read, nothing played or built
1. Copy, MLB and seasons: as `../r24-07b2f37/HANDOFF.md` (chain33, copy33, 34, 36, 37; the fetch took under half an hour). The checksum with the levers off is arm `none`.
2. `python3 -I -W ignore read39.py 1|2|3|4` (1 first: it fills the caches `/root/w/m39.pkl`, `o37-t12b.pkl`). Output in `out/`.

**Trap:** merge markers (`<<<<<<<`) were committed in `../r24-07b2f37/` `dp37.py`, `read37.py`, `gone37.py`, `plan.md`, `HANDOFF.md`: those three readers don't run until they are cleaned. Left as found.
**Trap:** our runner doubled off on a catch keeps a lineout's code, so `turn` (code DP) never sees it. Leave catches out of both sides, or read the runners.
**Trap:** MLB's "went" for first base holds step-on-first-then-second; take double plays with two men named out of it.
**Left:** first and second taken; our doubled-off runners; the relay after his throw.
