# The sheet's proof 2 on the built game: **right field passes the line by .02. Stopped; seeds 555 to 560 are unplayed** (Dec 28, 2026; paper, nothing in `js/`)
MLB's 4,508 flies through the game's own parts, tries home of 100 less MLB's. The line is 2 in every row (589, proof 2). The builder's branch at `df1ecf32`. Runs: `proof2.py`, `clean.js`, `out/proof2.txt`. Each figure is the mean of 16 runs of 60 passes; in brackets its error, then the lowest and highest run.

| | none out | one out | left | center | **right** | outs of tries (MLB 2.3) |
|---|---|---|---|---|---|---|
| (a) the sheet's table: part A's parts | -.65 | +.23 | -.01 | +1.59 | **-2.03** (.03; -2.27 to -1.86) | 2.4 |
| (b) the built game's own parts (`a8`, 104 to 107) | -.40 | +.43 | +.36 | +1.88 | **-2.02** (.01; -2.15 to -1.93) | 2.3 |
| MLB's own luck on the row | 1.1 | .7 | 1.1 | .8 | 1.1 | |

- 🚩 **A slip of mine in the sheet:** its "-1.9" was one run. Run 16 times it is -2.03. The line was already touched when I wrote "all within 2", and I should have run it more than once. The sheet also said what to do: say so and ask, don't tune.
- 🚩 **(a) can't see the build:** `fit.py` reads part A's old seasons and puts the new numbers on by hand. So (b) was added: the built game's seconds, its runners' own errors, its arms and legs. *(b) was written before either had been run here.*
- **A blind spot in the recorders, found on the way:** they write a fly's row at the catch, before the game draws how cleanly it was caught. So the recorded seconds (`true`, `est`) lack that draw. The first run of (b) therefore showed center +2.9 and right -1.8, and was wrong. The draw was then taken from the built game itself (6,142 draws, mean +.003, sd .326). *Nothing told so far used those columns with the new clock on: `told.py`'s seconds are the reader's own.*
- **The built game is the scratch one:** `a8` 104 to 107 from the builder's `js/`, all 32 files by hash, and the recorders' tag-up rows too.
- **What it is and isn't (mine, for the ruling):** center high and right low is 589's named pattern; seasons say the same (right 74.7 against 77.4, 3.5 errors inside gate A2). The excess over the line is .02 to .03, and more runs won't move it: what is loose is MLB's own row, 1.1. **The line is the architect's to rule on. I haven't moved it, and nothing was tuned.**
