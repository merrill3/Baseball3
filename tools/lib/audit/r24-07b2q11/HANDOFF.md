# 7b2q11: from nothing (about 20 minutes). Report: `state.md` 738
Nothing under `/root/w` survives. Needs scipy (`pip install scipy`).
1. MLB, one request at a time: Savant's `bip` and `oaa` files and `sprint-YEAR.csv` (the addresses in `../r24-07b2f/fetch.sh` and `../r24-07b2f2b/fetch.sh`; those run six at once, so loop over them singly). The Retrosheet mirror into `/root/w/retrosheet` (sparse, seasons 2024 to 2026: `../r24-07b2q4/HANDOFF.md`).
2. `mlb738.py` (writes `r738.pkl`, `bunt639.pkl`, `g738.pkl`); copy `g738.pkl` to `g639.pkl`; `../r24-07b2f/join.py`; `../r24-07b2q4/starts639.py` (prints to the screen: send it to `/root/w`); `../r24-07b2q/low623.py` with its output changed to `/root/w/lowc640.pkl`.
3. `js`, `tools`, `index.html` copied to `/root/w/c738`; `hook738.py /root/w/c738`; `rec738.js` into the copy's `r24-07b2q11`; `play738.sh /root/w/n738 joined ../r24-07b2pt1/arms/joined.json 631 632 633 634`, then `off` with a file holding `{}`.
4. `tables738.py`, `race738.py ctl`, `tag738.py .44`, `last738.py`.
**Not done:** the joint number (part 3): the reader failed on our own plays, where J varies from play to play; MLB unread. A next reader would need J to move with the feet run and the cover, or an outside time.
**Traps:** in our rows `y` is the season, the ball's place is `px`, `py`. All-safe choices name no base. Plays with a tracked start hold no all-safe choices.
