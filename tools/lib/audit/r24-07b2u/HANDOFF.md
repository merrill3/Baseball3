# Hand-off from 7b2u (Dec 29, 2026): the steal, MLB's and ours. Report: `state.md` 658. Finished; nothing pending
Paper only; seeds 651 to 654 replayed. Nothing under `/root/w` survives the machine. Python with `-I -W ignore`; numpy and pandas.
1. **Codes:** `git clone --depth 1 --filter=blob:none --no-checkout` of `chadwickbureau/retrosheet` to `/home/user/chadwickbureau/retrosheet`, `git sparse-checkout set --no-cone seasons/2024 seasons/2025 seasons/2026`, `git checkout` (13 seconds; a full clone stalls).
2. **Savant:** `mkdir -p /root/w /root/w9; sh ../r24-07b2f/fetch.sh bip` (59 files, under a minute); `sprint-YEAR.csv` (the curl line in `../r24-07b2r8/HANDOFF.md`, step 3).
3. **MLB:** `../r24-07b2z/who.py FOLDER/seasons`, `../r24-07b2r/mlb.py`, `../r24-07b2z/chances.py`, then `mlb658.py`.
4. **Ours:** `sh ours658.sh` (copy, checksum `39096a04`, four seasons at once, about 5 minutes: run it in the background), then `ours658.py`.
5. **Read:** `cells.py`, `runner.py` (40 s), `owed.py`, `habit.py`, `outs.py`: outputs in `out/`.
6. **628a's rows:** `ln -sfn /root/w/c658 /root/w/copy623; node ../r24-07b2f2-turn/parks.js /root/w/c658 > /root/w/outparks`; in `../r24-07b2r8`: `python3 -W ignore read614.py /root/w/r658 hbfw2 - - 651 652 653 654`.
## Traps
- The count of a try is worked out from the pitch string (the count before the pitch); the event file's own count field isn't it.
- `>` names no runner: goes are read with a man on first alone.
- A caught lead man with the other moving up is a `CS` alone in the codes; `mlb658.py` counts it as two at once.
- `habit.py` and `outs.py` run the first lines of `runner.py`; keep its line `B={}`.
