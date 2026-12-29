# Hand-off from 7b2q4 (Dec 29, 2026): the runner who isn't forced. Report: `state.md` 639
Nothing under `/root/w` survives the machine. From nothing about 40 minutes, most of it seasons and downloads.
1. **MLB:** `sh ../r24-07b2f/fetch.sh bip oaa`; `mlb639.py` (`m639.pkl`); `../r24-07b2f/join.py` (`j.pkl`); `starts639.py` (`s639.pkl`).
2. **Codes:** clone `chadwickbureau/retrosheet` with `--depth 1 --filter=blob:none --no-checkout`, then `git sparse-checkout set --no-cone seasons/2024 seasons/2025 seasons/2026` and `git checkout` (a full clone stalled). `../r24-07b2o/retro.py FOLDER/seasons`; `bunts.py` (`bunt639.pkl`: **needed by `lib639.py` and `starts639.py`, so run it before `starts639.py`**); `witness.py`; `forced639.py`.
3. **Ours, counts only:** `sh play639.sh DIR hbfw ARM.json SEEDS`; `ours639.py hbfw FILES.ev`; `tables.py`, `bydepth.py`, `rule.py`, `choice.py`, `last.py`.
4. **Scratch copy:** `sh ../r24-07b2r5/copy75.sh /root/w/c639`; `../r24-07b2q/build98.py`; `build639.py`; copy `rec623.js`, `rec637.js`, `rec639.js` into its audit folders; link `/root/w/copy623` to it; `node ../r24-07b2f2-turn/parks.js COPY > /root/w/outparks`. Proof: off `7aa3cff8`, `hbfw` `8044a012`, `near` `3b52b6bd`.
5. `arms.py`; `sh play639c.sh /root/w/r640 ARM FILE SEEDS` (four seasons about 3 minutes); `ours639.py` for each arm; `beside639.py`, `gates639.py`, `tries.py`.

## Traps
- **The words don't say a fielder's choice was bunted.** Drop bunts by the codes (`bunts.py`), or outs at home on first and third come out a third too high.
- **A double play with one out ends the inning:** the words don't name the man on third and he isn't "held". `lib639.shape` calls him "over"; leave those out.
- **Retrosheet's bare `FC/`** names no fielder: read it from the brackets, or every out on him is lost.
- **`join.py` keeps outs, hits and errors only:** an all-safe choice has no start.
- **Our log calls an all-safe throw a single;** the recorder's first throw says where it went.
- `nearOf` draws from a hash of the state, so it doesn't move the game's stream; a steal in the at bat draws again.
- **A recorder doesn't put the levers in by itself:** chain it to `rec50.js` (as `rec639.js`, `rec640.js` do) and check that the arms differ.

## 7b2q5 (`state.md` 640): the reader failed its controls; MLB unread
1. After step 4 above: `build640.py COPY` (the hook), `rec640.js` into the copy's `r24-07b2q4`. `sh play640.sh /root/w/n640 ARM FILE 631 632 633 634` for `hbfw`, `near`, `nearD`, `nearR` (12 minutes in all). Proof: `.run` files the same as 639's; off `7aa3cff8`.
2. `sprint-YEAR.csv` (Savant's sprint speeds, `../r24-07b2f2b/fetch.sh`'s first line); `../r24-07b2q/low623.py` writing `/root/w/lowc640.pkl` instead of `w9`.
3. `ctl640.py` (75 seconds), then `info640.py` (it reads `H640.pkl`, which `ctl640.py` writes).
4. `lib640.mlbn()` builds MLB's rows; **never run**. Don't read them by this reader until a control passes.

**Seeds:** 631 to 634 opened. No other; 635 to 642 are held for the candidate and unopened.
