# Hand-off from 7b2u9 (Dec 30, 2026): the rule is set, the judge proved; the arm is `arms/c4.json`. **Seeds 679 to 682 are NOT played.** Report: `state.md` 671
**The judged play (a fresh session, nothing else).** Nothing under `/root/w` survives the machine; `pip install scipy pandas`. Nothing is needed from Savant.
1. `sh ../r24-07b2u8/copy670.sh /root/w/p670 /root/w/r670c` (hashes as `out/patched.txt`); `sh ../r24-07b2u6/prove668.sh /root/w/p670 arms/c4.json` must end `76e3a75d`.
2. In the background, about 8 minutes: `sh judge670.sh play 679 680 681 682`. It stops if the copy, the arm or a season is missing, and writes `out/verdict/hashes.txt`. **Commit and push that file.**
3. `sh judge670.sh read 679 680 681 682`, once: every row and the verdict, in `out/verdict/read.txt`. It stops if the hashes aren't committed or don't match.
**The rule** (`rule670.json`): 22 judged rows, none past three errors, at most 3 past two; and 614's 37 rows by 659a as 671a eased it before any judged seed was played (at most four past two, at most one past three). Fitted rows are printed as a guard and don't count.
**Files:** `rows671.py` (both sides' rows, one code), `mlb671.py` (MLB by year; needs Savant: `../r24-07b2u6/HANDOFF.md`, step 2), `read671.py` (any arm), `null671.py` (pass rates; needs `who b2 c2 c3 c4` played), `round671.sh FROM TO` (fits, plays, reads; two rounds of two are used), `hand671.py` (part 4; also `../r24-07b2u5/fetch663.sh /root/w/x`).
## Traps
- `out/prove/` is the script's proof on 675 to 678, the seeds `c4` was fitted on. Its "PASS" is no verdict.
- The recording copy's `ball.js` differs from the plain one by its hooks: `out/patched-rec.txt` holds its hashes.
- `python3` readers keep `*.671.json` and `*.t671` beside the seasons: delete them after changing `rows671.py`.
