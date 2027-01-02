# 7b2q12 (report `state.md` 756): the candidate does NOT reach, so there is no `sheet.md`
**Not done, on purpose:** the sheet (part 4), and any second candidate.
## From nothing (about two hours, most of it seasons)
1. MLB: Savant's `bip`, `oaa` (`../r24-07b2f/fetch.sh` with `-P 1`; **keep the name `fetch.sh`, it calls itself**), `sprint-YEAR.csv`; Retrosheet's sparse clone (`../r24-07b2q4/HANDOFF.md` 2) into `/root/w/retrosheet`. `pip install scipy pandas`.
2. `../r24-07b2q11/mlb738.py`; copy `/root/w/g738.pkl` to `g639.pkl`; `../r24-07b2f/join.py`; `../r24-07b2q4/starts639.py` (both printed to `/root/w`).
3. `inputs756.py`, `corner756.py`, `fit756.py` (writes `out/numbers.json`, the lever's numbers; its PAPER CHECK is the table on MLB's own plays).
4. `sh ../r24-07b2pt2/mirror.sh`; `sh ../r24-07b2y3d4/setup753.sh`; `sh setup756.sh` (the lever into `/root/w/c738` and `/root/w/rpt`); `sh proof756.sh off:7 joined4:7 joined4:8 joined4n:7 home:7 home:8`: `7aa3cff8`, `3465cbbb`, `5ace56cc`, `8dd628a9`, `2be7de05`, `6d459895`.
5. `sh play756.sh joined4 joined4n`, then `sh chain756.sh` (the candidate, then the guards' 24 seasons). Four seasons take about five minutes.
6. `read756.py joined4 joined4n home`, `game756.py` with the same words, `why756.py`. Guards: the mirror's `r24-07b2f` `prep.py`, `oaaprep.py`, `join.py`, then `rows756.py gb`, then `st`.
## Traps
- The tracked squares put the first baseman who holds a runner 3 degrees nearer the line than `BALL.spots.first` does (43.5 for 40.8, runner on first only): a build must take that off, or hits on first and third come out too high.
- The ball's direction is `contact.pull` with `contact.L`; there is no `spray` inside `inPlay`.
- `homePlan` draws from a hash of the state, so the fielders can be placed more than once a play; it never moves the game's stream.
- 738's reader called an all-safe choice one out; `read756.py`'s `fix` mends it for throws home only.
- `joined4` and `joined4n` were recorded before the direction was mended in `rec756.js`, so "by the plan" is blank for them (they have no plan).
