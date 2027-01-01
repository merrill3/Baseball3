# Hand-off from 7b2f34 (703): the report is `state.md` 703; one round played, all four items of part 3 read
1. **Copy, from nothing:** `mkdir -p /root/w/oaa /root/w/arms; sh ../r24-07b2f33/chain33.sh`, `sh ../r24-07b2f33/copy33.sh /root/w/c31 /root/w/c33`, `sh copy34.sh /root/w/c33 /root/w/c34` (touches `ball.js` only); `../r24-07b2f33/arms/*.json` and `arms/*.json` to `/root/w/arms`. `t9n` is `t9` with `BALL.nil` true.
2. **MLB:** `../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`; `pip install scipy pandas`.
3. **Seasons:** `sh play34.sh check ARM ..`, `sh play34.sh ARM ..` (631 to 634; files in `/root/w/s31`).
4. **Readers** (`python3 -I -W ignore`, seconds): `part0.py`, `part0b.py` (MLB only), `fit34.py 90.5` (writes `arms/t10.json`; with arms named it only replays, at the last arm's numbers), `read34.py 1|2|3|4` (run 1 first, it fills the caches), `wild34.py ARM ..`. Output in `out/`.

**Trap:** MLB's event "fielder's choice" with nobody out is an error nine times of ten; the event column doesn't show it, the words do.
**Trap:** in first only the pitcher's double plays are went x out x turned: no test once the three are pinned.
**Trap:** "went" outside first only isn't like for like (MLB: any base ahead; ours: second only). 699's 26.3 and 63.2 are every state with first taken.
**Trap:** in `out/pooled.txt` the "played" figures mix arms with different numbers; read the "replayed" ones.
**Left:** the error and the extra base at second for all men; the pitcher at 90 up; the bases full; his bar again after "who has the ball".
