# Hand-off from 7b2f43 (712): parts 0 to 3 done on paper; nothing built or played as a new arm. The report is `state.md` 712
1. **Copy, from nothing:** the chain to c40 (`../r24-07b2f40/HANDOFF.md`), then `sh copy43.sh /root/w/c40 /root/w/c43`; `sh play43.sh check none t13 t14`, `sh play43.sh t14` (7.5 minutes, 4 processes; rows `/root/w/s43`).
2. **MLB:** only `bip` is needed (`../r24-07b2f23/fetch23.sh`, about 20 minutes; its tracked plays aren't read here).
3. **Readers** (`python3 -I -W ignore`, seconds): `part0.py`, `fit43.py`, `after43.py`; output in `out/`. Needs scipy and pandas.

**Not done:** the lever table's "form" for steep hard balls (the cut grows with speed to 85 mph and is too strong there); a catcher's pin by steepness; who had balls split by steepness under the fit.
**Trap:** the recorder must load `../r24arch/tweak.js`, or the arm's levers are silently left off (the checksum shows it).
**Trap:** MLB's strips are written places drawn toward the man who had the ball.
