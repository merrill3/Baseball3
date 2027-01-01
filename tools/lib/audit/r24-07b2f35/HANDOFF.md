# Hand-off from 7b2f35 (704): the report is `state.md` 704; all three parts read, nothing left half done
1. **Copy and MLB:** as `../r24-07b2f33/HANDOFF.md` (the fetch took under ten minutes).
2. **Seasons:** `sh play35.sh check t8 t9 t8n`, `sh play35.sh t8 t9 t8n` (rec33's recorders and `.b`: the batter's sprint, the mishit's lateness, side, slot).
3. **Readers** (`python3 -I -W ignore`): `read35.py` (part 1), `more35.py 3|2`, and after rows were seen `after35.py`, `cover35.py`. Output in `out/`.

**Trap:** `BALL.mishitBox` is off in these arms, so the batter's clock holds no mishit: read a lever's value, not only its rule.
**Trap:** MLB's `went` holds line-drive double plays; take `air` out of both sides at 90 up.
**Trap:** for balls he carries (`car2`), `rdy` and `fl` are not a throw: no waiting time can be read from them. The "cover" figure in `out/read2.txt` is wrong for that reason.
**Left:** the feed inside 22 ft (second and third not read); first base's catches in the air at 90 up; 75 to 90 mph too often.
