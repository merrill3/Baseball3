# Hand-off from 7b2u3 (Dec 29, 2026): the steal, the lead and the jump (paper). Finished; nothing pending. Report: `state.md` 661
No new seeds (667 to 670 replayed). Nothing under `/root/w` survives the machine; `pip install scipy pandas`.
1. **Savant** (they hold names: outside the repository): `sh fetch661.sh /root/w/sv` (one request at a time, 2.5 minutes, 72 files); `sprint-YEAR.csv` into `/root/w` (`../r24-07b2r8/HANDOFF.md`, step 3).
2. **Retrosheet:** the sparse clone (`../r24-07b2u/HANDOFF.md`, step 1); `../r24-07b2z/who.py FOLDER/seasons`; `ids661.py` (codes to Savant's numbers by name, in memory; it takes the place of the 1.3 GB of balls in play); `../r24-07b2u/mlb658.py`.
3. **Ours:** `../r24-07b2u2/copy659.sh /root/w/p659 /root/w/r659c`, `play659.sh /root/w/r661 /root/w/r659c arms/when.json 667 668 669 670` (3 minutes, in the background), `ours661.py`.
4. **Read:** `part1.py` to `part4.py` into `out/` (seconds each; parts 3 and 4 about half a minute, run them side by side).
## Traps
- The runners' page is `leaderboard/basestealing-run-value`; `type=Pit` or `Cat` on it is ignored and gives the runners again. Pitchers are at `leaderboard/pitcher-running-game`, catchers at `leaderboard/catcher-throwing`. Without `n=1` only runners of about 162 opportunities or more come.
- `n_init` is pitches **plus throws to the base**, with a man on first and nobody else on. It isn't chances.
- `runner_moved=Hold` gives the leads on pitches he stayed on: no try is in them. With a pitcher's hand it answers 404.
- A man caught going on a throw over (`POCS`, 134 a season) is in none of the columns.
- Our lead and gain aren't recorded: `part4.py` works them out from the jump, since one rating sets both.
