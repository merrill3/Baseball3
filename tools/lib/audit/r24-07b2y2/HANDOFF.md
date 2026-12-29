# Hand-off from 7b2y2 (Dec 29, 2026): the arm is built and proved; seeds 663 to 666 are not played
The session stopped before the verdict because its context was at 313,000 tokens (the brief's line: 200,000). Report so far: `state.md` 650. **Read the architect's ruling on it first: G10 and G11 are asked about there.** The told table is the end of `plan.md`: closed, change nothing in it, in `arms/err.json` or in the scripts.

## From nothing to the read
```
A=$(git rev-parse --show-toplevel)/tools/lib/audit; mkdir -p /root/w /root/w9; pip install scipy statsmodels
# 1. MLB's rows: r24-07b2y/HANDOFF.md whole (its `build645`, `play645.sh`, `mlb645`, `join645`, `part2a`; compare with its out/), then
cd $A; python3 -I -W ignore r24-07b2r/mlb.py                          # /root/w9/m.pkl
cd $A/r24-07b2y2; mkdir -p /root/w/r650; python3 -I -W ignore fit650.py | cmp - out/fit650.txt; python3 -I -W ignore ends650.py | cmp - out/ends650.txt; python3 -I arm650.py > /dev/null; git diff --stat arms     # no change
# 2. The recording copy (prints [14,29])
sh copy650.sh /root/w/c650
#    in it, gametest 1000 7 with B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js: no levers 7aa3cff8; hbfw2 39096a04; arms/err.json 7d8e28f9 (seed 8: 601fbb64); all checks passed
# 3. Proof on a build seed: 659 of both arms must hash as out/hashes-build.txt
sh play650.sh /root/w/s650 /root/w/c650 "arms/err.json ../r24-07b2w/arms/hbfw2.json" 659; cd /root/w/s650; sha256sum *-659.* | cut -c1-16,65-
# 4. THE VERDICT, once (8 seasons, four at once, about 5 minutes: in the background)
cd $A/r24-07b2y2; sh judge650.sh play out /root/w/v650 /root/w/c650 663 664 665 666        # then commit and push out/hashes.txt
sh judge650.sh read out /root/w/v650 /root/w/c650 663 664 665 666                          # half a minute: out/read.txt, read-614.txt, read-g11.txt
```
`judge650.sh read` was run whole on the build seeds and gave `out/build*.txt` to the letter.

## Traps
- `patch650.py` alone, on a plain copy of `js/`: `ball.js` c02f797e11f4f988, `tune.js` 1a3a268addd89625, `game.js` c48255f31c820bf5 (sha256, first 16).
- `wild.hit` is 0 in the arm. At .0431 `gametest` fails: its rules don't allow an infielder's error on a hit.
- An error written a choice keeps the code `E` and carries `fc`: 614's reader counts it as `field_error`, so its "error" row holds both. `read650.py` parts them.
- `read614.py`'s own error gate ("less the base, .01") must miss: errors are what the lever moves. `g11.py` prints that row and doesn't judge it.
- Going rates (`going650.py`) are `hbfw2`'s own.
