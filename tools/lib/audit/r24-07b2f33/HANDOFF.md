# Hand-off from 7b2f33 (702): the report is `state.md` 702; one round played, all four items of part 3 read
1. **Copy, from nothing:** `mkdir -p /root/w/oaa /root/w/arms; sh chain33.sh` (the whole chain, a minute), `sh copy33.sh /root/w/c31 /root/w/c33` (touches `ball.js` only); `arms/*.json` to `/root/w/arms`. `t8n` is `t8` with `BALL.nil` true.
2. **MLB:** `../r24-07b2f23/fetch23.sh` (about ten minutes this time), `python3 -I ../r24-07b2f/join.py`; `pip install scipy pandas`.
3. **Seasons:** `sh play33.sh check ARM ..`, `sh play33.sh ARM ..` (631 to 634, two minutes an arm; files in `/root/w/s31`).
4. **Readers** (`python3 -I -W ignore`, seconds): `fit33.py` (writes `arms/t9.json`), `read33.py 1|2|3`, `../r24-07b2f15/runs15.py`, `after33.py` (after rows were seen). Output in `out/`.

**Trap:** the recorder's `f31` means "the runner is forced", not "second, third or short": a replay must pick the man itself (`lib33.py`'s `go33` does; my first try didn't).
**Trap:** in the `s651` rows column 5 is the park (-1 and -3 are the high ones), not a result: fouls were never in them. The proof line reads the season files' `inplay`.
**Trap:** ours has no race for balls caught in the air (7 of 100 at 90 mph up), so they fall out of the runner's thirds: read those rows' slopes, not their levels, at 90 up.
**Trap:** a lost race scored a fielder's choice has code FC with no out: take it out of outs at second by `lostfc` (`lib33.py` does). `/root/w/o26-ARM.pkl` and `proof33.json` are caches: delete them after replaying an arm.
**Left:** the batter's row; short under 75 mph; 90 mph up (no race, misplays, first base); second's surplus and third's shortage with a second man on.
