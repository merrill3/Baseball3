# Step 7b2u4: the steal, WHO tries: the runner's side (a candidate on a scratch copy)
*The architect's brief, Dec 29, 2026. Opus, medium. Report as `state.md` section 662. Seeds: build 675 to 678 (may be replayed), judged 679 to 682 (played once, read once). Nothing in `js/` or `tools/tests` changes: the patch lives in `tools/lib/audit/r24-07b2u4/` and goes on a copy outside the repository, on top of 7b2u2's patch.*

## Why (661, 661a; all measured)
Beyond speed our runners differ by 1.90 ft in where they are at release (MLB .93), and a lasting foot is worth 6.2 men caught of 100 tries (MLB 2.5, error 1.0). Men caught differ between runners by 13.9 points beyond speed (MLB 5.6, error .9); by thirds of gain on the same tries 32.6, 19.1, 10.3 (MLB 24.8, 20.6, 15.5). MLB's runners differ in how often they go by .67 (.02) in log odds beyond speed, and lead and gain explain 17 of 100 of that; ours by .49, of which one rating explains 91. By speed thirds ours try 1.02, 1.94, 3.84 of 100 opportunities (MLB .67, 1.81, 3.78). Third borrowed second's score table and it doesn't fit (659).

## Read only this
`CLAUDE.md`; this brief; `tools/lib/audit/r24-07b2u2/HANDOFF.md` with its `patch659.py`, `fit659.py`, `judge659.py`, `null614.py`, `sd614.json` (the pattern, the arm `arms/when.json`, and the error for 614's rows); `tools/lib/audit/r24-07b2u3/part2.py`, `part4.py` and `out/part2.txt`, `out/part4.txt` (MLB's rows with their errors, and the reader that reads ours the same way); in `js/core/`: `steal` in `manager.js`, `stealMargin`, `steal`, `stealOdds` in `ball.js`, `STEAL` and `CPU.steal` in `tune.js`, and `hiddenZ` with `daring` in `ratings.js` (how a hidden trait is drawn from a player's id). **Don't read `state.md` or other papers whole.** Counts and ids only in any output: no player's name, no play's words.

## Part 1. The patch: three levers, each off as `null` (off: the code runs exactly as with 7b2u2's patch)
1. **`STEAL.feet`:** on a steal, a runner's lead and jump away from the average runner's are multiplied by this. **Set, not fitted: .49** (.93 over 1.90). Check that our spread at release then reads .93 by 661's reader; if it doesn't, say why and set it so.
2. **`STEAL.luck`:** the luck of one try (today `STEAL.sd` .12), fitted in part 2.
3. **`CPU.steal.habit`:** a hidden draw of the runner's own, lasting, drawn from the id as `daring` is but its own; it multiplies `go` by e^(habit x z). Fitted in part 2. *(A shared Daring gives the steal almost nothing, 649 and 658: the tie is .14.)*
Also inside `CPU.steal.when`: a score table of third's own (seven groups, not split by inning).
**Proof:** levers off, `gametest 1000 7` gives `dab3db07` on the arm `when` and `39096a04` on `hbfw2`, `7aa3cff8` with none; on, all checks passed; hash the patched files.

## Part 2. The fit, on seeds 675 to 678 only (rounds; keep each round's numbers in `out/`)
In this order each round, then again until every fitted row is within one error or six rounds are done (then pool, as 659 did, by a rule written before the next round is read):
- `STEAL.luck` so that men caught by thirds of gain on the same tries read MLB's 24.8, 20.6, 15.5;
- `CPU.steal.habit` so that tries beyond speed read .67 in log odds by 661's reader;
- `steal.green` (and `min` only if green can't) so that tries by speed thirds read .67, 1.81, 3.78;
- the tables of `when` (outs, score, hand; third's score) as in 659.
**All of these are inputs read back; say so wherever they pass.**

## Part 3. The verdict's rule, pushed before the judged seeds
**Not fitted, the real test** (MLB, its error from 661; ours with the four seasons' error): a lasting foot at release, men caught (-2.5); men caught, spread between runners beyond speed and chance (5.6); the share of the habit that lead and gain explain (17 of 100); out of 100 tries by speed thirds (24.3, 21.2, 18.9); tries of second in all and outs of 100 tries in all, like for like with 659; runners' tries of 100 opportunities, 10th, 50th, 90th (0, 1.4, 4.9); outs by score (21 cells, counted); 614's 37 rows with `sd614.json`, the choice's own at three errors.
**Fitted:** the rows of part 2 and 659's 24 cells with third's seven.
**A sheet needs:** of the rows not fitted, no more than one past two errors and none past three; of the fitted, none past three and no more than one in ten past two; 614's rows as 659a set them. **Before the play, measure on the build seasons how often a lever that does nothing, and a model that is right, would pass this rule (as `null614.py` did). If a right model passes less than 9 times in 10, widen the misses allowed until it does, say what you changed, and push it.** Push the arm, the judge and your told range for every row.

## Part 4. The read
**Check your context first. Over 150,000 by your own estimate: write `HANDOFF.md` and stop; a fresh session plays the read.** Else play 679 to 682 once, push the hashes of every output before any is opened, read once. No second candidate.
**Read, not judged:** third (tries by outs, score, hand; outs of 100 tries; with two out); first and third; tries by speed fifths; men caught by thirds of gain; clubs' spread; steals and men caught a season at each base; runs a team-game.

## Told by the architect (each with what would overturn it)
1. Men caught, spread between runners beyond speed, falls from 13.9 to between 4.5 and 8: 3 in 5. *Overturned if more luck on a try can't flatten the thirds without moving the total.*
2. Outs of 100 tries in all within two errors of MLB: 3 in 5. *More luck pulls every chance toward even, and the runner goes only above `min`: tries may thin out where the tables can't bring them back.*
3. A lasting foot reads -1.5 to -3.5: 3 in 5. *Not fitted; it follows from 1.*
4. Lead and gain explain under 35 of 100 of our habit: 7 in 10. *Overturned if `min` and `judge` still pass the jump through into who goes.*
5. 614's rows pass: 4 in 5. Runs move by less than .03 a team-game: 4 in 5.
6. A sheet: 2 in 5.

## Not in this step
The pitcher's own delivery (a new hidden trait: the owner's to say); `BALL.lead`'s level and its tie to speed; the full count under two out; first and third and whether the defense throws; the lone go from second; steals of home; anything in `js/`.

## Report (section 662)
Every row with MLB, ours, the error, the told range, the four seasons' lowest and highest, pass or miss; the fitted numbers; what cancels; told and got; what isn't verified; your context at the end. Branch `claude/r24-07b2u4`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
