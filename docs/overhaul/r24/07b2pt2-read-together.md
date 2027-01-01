# Step 7b2pt2: the working ground ball and the working steal read once together (the port's part 6; measuring only; no lever, no fit, no unplayed seed; NO VERDICT; report 727)
**Base: the repository's own `js/` after the port (726), arms in `tools/lib/audit/r24-07b2pt1/arms/`: `t16f` (`d367397a`), `e4` (`d86d3bda`), `joined` (`6f906e00`), `joinedn` (joined's null copy). Seasons 631 to 634 only (spent). Your branch: `claude/r24-07b2pt2`. Nothing in `js/` or `tools/tests`.**
**Read first, and only these:** `CLAUDE.md`; this brief; `tools/lib/audit/r24-07b2pt1/HANDOFF.md` (whole: the recorder copy, the players, the readers and their traps); `state.md` 726 and 726a. Report as `state.md` section **727**, 50 lines at most.

## The question
Each arm alone plays as judged. **Together, does either move the other by more than the noise?** Two things could: a steal changes who is on base when a ground ball is hit; and the joined arm holds the ground ball's pitcher (`BALL.two.pick.at.P[0]` .823, where the steal was judged with 1.0).

## Do
1. `sh tools/lib/audit/r24-07b2pt1/reccopy.sh /root/w/rpt`, then the four checksums on it and in the repository (`sum.sh off t16f e4 joined`): `7aa3cff8`, `d367397a`, `d86d3bda`, `6f906e00`, all checks passed. Show `joinedn`'s too.
2. `plan.md` in `tools/lib/audit/r24-07b2pt2/`, pushed before any row is read: how each reader is run from a copy of its script with ITS OUTPUT IN YOUR OWN `out/` (both readers write into their own step's folder by default, and `read684.sh` has seasons 675 to 682 written in it); your own told lines.
3. Play 631 to 634 on `/root/w/rpt` for `t16f`, `e4`, `joined`, `joinedn` (and `t16f`'s and `e4`'s own null copies if the null pair needs them), with the ground ball's recorder and the steal's. Every reader prints its balls in play a game beside MLB's first.
4. **(a) The ground ball's 75 rows** (`r24-07b2f50/read50.py`'s rows), `joined` beside `t16f`: how many rows move by more than two errors, which, and toward or away from MLB; the same count for `joined` beside `joinedn` (the noise). **(b) The steal's rows** (step 7b2u17's reader; 684a's 30 rows), `joined` beside `e4`: the same, with the noise pair. **(c) Three plain counts a game,** each arm: steal tries and the share safe, by base; double plays; men on first with second empty when a low ball is hit.
5. If a row moves by more than two errors and the null pair doesn't: say which of the two ways above could do it (who is on base; the pitcher's .823), by one more read if a season already played can tell them apart (for instance `e4` with only `.823` added is NOT to be played: it would be a new arm; say so instead). Name no other cause.

## Told beforehand (the architect)
1. **Joined beside `t16f`: five or fewer of the 75 rows move past two errors, and the null pair moves within two of that count:** 3 in 5. 2. **Joined beside `e4`: no steal row moves past two errors:** 3 in 5. 3. **Steal tries a game in `joined` are within 3 of 100 of `e4`'s:** 4 in 5. 4. **Double plays a game in `joined` are below `t16f`'s** (caught stealing and steals empty first): 3 in 5.

## Rules
Own branch only; never `main`; no pull request. No new arm, no number fitted. Counts only from MLB's side: no play text, no names, no raw rows printed or saved, to a file or to your own screen (never print the head of a downloaded file). A generic User-Agent, one request at a time; stop if a site refuses. Long jobs in the background. Before each commit `git status --short` shows nothing outside `tools/lib/audit/r24-07b2pt2/` and `state.md`. Print only totals and the rows named here. Stop at 70,000 tokens by your own estimate; start the report at 50,000. Order if room runs short: 1, 2, 3, 4a, 4c, 4b, 5; a `HANDOFF.md` names what isn't done.
