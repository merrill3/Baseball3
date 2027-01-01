# Hand-off from 7b2f49 (718): `t16f` (`d367397a`) and `t16` (`d2ed68ee`) played once on 631 to 634. The report is `state.md` 718
1. **Copy, from nothing:** the chain as `../r24-07b2f47/HANDOFF.md` to c47, then `sh copy49.sh /root/w/c47 /root/w/c49` (`ball.js` only). `arms/*.json` to `/root/w/arms`; `off.json` is `{}`; `t15n` is `t15` with `"BALL.nil": true`; `echo 20 > /root/w/acc36.json`.
2. **MLB:** `mkdir -p /root/w/oaa /root/w/arms`, `../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`; needs scipy and pandas.
3. **Play:** `sh play49.sh check ARM ..`, `sh play49.sh ARM ..` (two minutes an arm).
4. **Readers** (`python3 -I -W ignore`, seconds each; output in `out/`): `part0.py t15 t15n` (bands, same length, pitcher, both forms), `fit49.py ii .30282 .00394` (the paper, writes both arms), `check49.py ARM ..` (expected against played throws: the draw is as designed), `read49.py ARM ..`, `../r24-07b2f47/read47.py ARM ..`, `after49.py ARM ..`.

**Trap:** `/root/w/o3*-ARM.pkl`, `m49.pkl` are caches. **Trap:** rec28's column once named `arm` is the base chosen (`cho` here).
**One round is left. Not done:** third picks the ball up too shallow (135 ft and up from first: 18.9 of 100 throws for MLB's 41.3); the pitcher's throws from 45 ft and up; errors MLB's kinds have and ours can't make.
