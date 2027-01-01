# Hand-off from 7b2f48 (717): all three parts done; no lever, no arm, no verdict. The report is `state.md` 717
1. **Copy:** the chain in `../r24-07b2f40/HANDOFF.md` to c40, all `arms/*.json` to `/root/w/arms`. Null copies: `t14n` is `t14` with `"BALL.nil": true`, `nonen` is `{"BALL.nil": true}`.
2. **MLB:** `mkdir -p /root/w/oaa`, `sh ../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`; `echo 20 > /root/w/acc36.json`; `pip install scipy pandas`.
3. **Seasons:** `sh play48.sh check none t14`, `sh play48.sh none t14 nonen t14n` (`rec48.js` adds the batter's speed, OUT.z).
4. **Readers** (`python3 -I -W ignore`): `proof48.py ARM ..` first, `read48.py` (part 1, `out/rows.txt`), `sim48.py` (part 2, a minute), `near48.py near|other` (part 3; group G). For a new arm put its name where `t14` stands in `read48.py`, `sim48.py`, `near48.py`.

**Trap:** `/root/w/f48-ARM.pkl`, `t48-ARM.pkl`, `o3*-ARM.pkl`, `proof33.json` are caches: delete them after replaying an arm.
**Trap:** the links in `/root/w/s26, s651, s28` are made only when `play48.sh` ends; a reader run before fails.
**Trap:** in the levers-off game rec666's "kind 3" is a fumble or a wild throw; only rec28's "batter to first" tells them apart.
