# Hand-off from 7b2s (Dec 29, 2026): the runner going with the pitch. Report: `state.md` 653. Finished; nothing pending
Paper only; no seeds. Nothing under `/root/w` survives the machine. Python with `-I -W ignore`; numpy and pandas.
1. `sh ../r24-07b2f/fetch.sh bip` (59 files); `sprint-YEAR.csv` (the curl line in `../r24-07b2r8/HANDOFF.md`, step 3); lead pages: `../r24-07b2q6/fetch641.sh`'s address with `target_base=2B`, saved as `/root/w/lead/lead-YEAR-2B-Hold.html`.
2. Codes: clone `chadwickbureau/retrosheet` as `../r24-07b2z/HANDOFF.md` says.
3. `mkdir -p /root/w9 /root/w/s`; `../r24-07b2r/mlb.py`; `../r24-07b2z/who.py FOLDER/seasons`; from the audit folder `../r24-07b2z/chances.py` (the runners' numbers).
4. `pitches.py`, `going.py`, `behind.py` (must say 29,301 chances, 6 not joined), `left.py`, `hole.py`: under a minute each. Outputs in `out/`.
## Traps
- `left.py`'s "ours" comes from `../r24-07b2q/out/beside2.txt` (arm `hbq`), scaled by a sum, not counted.
- `>` names no runner, and the plays' codes hold no names; Savant's `des` does: never print it.
## Found on the way, not touched
Earlier committed files hold play text with players' names: `r24-07b2q/out/left.txt`, `r24-07b2r5e/v608/out/infield.txt`, `r24-04b18b/out/deflect.txt`, `r24-07b2r6/out/extra.txt` and `shapes.txt`, `r24-07b2r7/out/behind.txt`, `r24arch/out/plays-2025.txt`, `r24-07b2r5q/out/tail.txt`. Found by a pattern, only the first one read; the list may not be whole.
