# Hand-off from 7b2u12 (Dec 30, 2026): parts 1 to 3 done, one round of four. Report: `state.md` 674. Seeds 683 to 686 NOT played
Nothing under `/root/w` survives the machine; `pip install scipy pandas`.
1. **Copies:** `sh ../r24-07b2u8/copy670.sh /root/w/p670 /root/w/r670c` (hashes `out/patched.txt`; no new code in this step).
2. **Savant** (names: outside the repository; about 4 minutes): `../r24-07b2u3/fetch661.sh /root/w/sv`, `../r24-07b2u5/fetch663.sh /root/w/x`, `../r24-07b2u11/fetch673.sh /root/w/svc`, then `sprint-YEAR.csv` into `/root/w` (`../r24-07b2r8/HANDOFF.md`, step 3). One after another.
3. **Seasons** (about 12 minutes for two arms): `../r24-07b2u8/play670.sh /root/w/r668 /root/w/r670c "ARM.json ARM.json" 675 .. 682` with `../r24-07b2u9/arms/c4.json` and `../r24-07b2u4/arms/who.json`.
4. `rel674.py` (part 1; writes `out/mlb674.json`, the fit's aims), `shape674.py`, `why674.py`: `python3 -W ignore NAME.py > out/NAME.txt`, under half a minute each.
5. **A round:** `sh round674.sh FROM TO` in the background (fit, play, read); `sh round674.sh ARM` alone prints an arm's misses.
**Next, if ruled:** a shape for the jump from `c4`, not `d1`. The emulator's side is `shape()` in `why674.py`; the game's side needs a lever where `g.stealJump` and the pitch's jump are drawn.
**Traps:** the lists' `r_primary_lead` is feet off the base AT RELEASE, not the lead. The readers keep `/root/w/ot-*.pk`, `mt.pk`, `ch673.pk` and `*.t671`, `*.671.json` beside the seasons.
