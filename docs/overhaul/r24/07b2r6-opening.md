# Step 7b2r6, the opening: the runner's clock sized again, and the outs in the air (paper and scratch copy; nothing in `js/`)

**For:** a fresh session, branch `claude/r24-07b2r6` from the work branch (`claude/optimistic-rubin-5osy34`). **Report:** `state.md` section 632 (two hashes). **Based on:** docs version 581.

## Read first (only these)
`CLAUDE.md` (hard rules); `tools/lib/audit/r24-07b2q/HANDOFF.md` (the rebuild, the readers and their controls, the traps); in `state.md`: 600a, 608a, 613a, 618c, 620a, 622, 622a, 626a, 628a, 629a (`node tools/docs-index.js --grep=622` finds line numbers). The clock's code: `js/core/ball.js` (`clockRun`, `clockAsk`, `hit`, the tag-up), `js/core/tune.js` (`BALL.clock`).

## Where things stand
The runner's clock is in `js/` behind levers, off by default: caught flies (passed its verdict, 600a), the score habit (608a), hits (613a) with three words for the runner on first (626a), and the infield's choice on a forced grounder (629a). The working arm with all of it is one file: `tools/lib/audit/r24-07b2q2/arms/hbf.json` (`gametest.js 1000 7`: `d6d13505`; seed 8 `b2d7bfc8`; lever off `7aa3cff8`). **The clock on hits has had no verdict:** one row would miss it, and a verdict known beforehand to miss isn't played (622a). This step is about that row and about the clock's base.

## Tell first
Before each part is read, write what you expect in `tools/lib/audit/r24-07b2r6/plan.md` and push it. Hashes of played seasons pushed before they are opened.

## Parts
0. **Rebuild** by the hand-off (it was read from the scripts, not run from nothing: say what it lacked). Proofs: the checksums above; the readers' controls (zero, and a known difference read back) on your own rebuild before any MLB row is read.
1. **The clock sized again with MLB's catches at the glove.** Our reader put MLB's catches about 4 ft too deep (603's added part, 608a). Size the clock's numbers again, all together, with catches where the glove was; say what moves and by how many errors; 608's proof 3 both ways (as read; at the glove). Each year alone.
2. **The row: outs in the air under two out.** First to third on a hit in the air, outs of 100 tries: ours 1.7 to 1.8, MLB 3.0 (error .5). MLB's extra outs come where the play looks worst for the runner (7.3 of 100 at .4 s short or more; ours 2.4). Read `sure` (how sure he must be) and `luck` (the throw's) on hits in the air and on the ground apart, on MLB's own plays through the built rule: tries **and** outs, by seconds to spare, whole shapes (not the two totals). What MLB's runner and MLB's throw each do there; which word is missing or mis-sized. **Tries and outs are a pair: never mend one by the other.**
3. **The named faults, each measured or priced, then sorted** (mend in this step / too small / another step's): the runner's speed (ours climb 10.7 of 100 from slow to fast, MLB's 2.0); by field (right -2.0, center +1.9 on MLB's flies; A5 center 49.1 against a gate at 51.9, B1 right 49.3 against 50.7); depth 260 to 300 ft; MLB's outs with more than .8 s to spare; second to third with one out 32.7 (MLB 26.6); third's outs of tries 1.1 (3.7); across 66.9 (74.3); ahead by 3 or more; the runner on second at that score; first to home on a double 46 (42.9); `quick` cut short for 639 of 3,623 runners (626a); only the lead runner tags up (a gap in `game.js`); an infielder's catch (too small: say so again or not).
4. **One candidate, on scratch seeds 623 to 626 to build and 627 to 630 to read once** (hashes first), `hbf` beside it on the same seeds. Every A gate (A1 to A7), every B gate (B1 to B8), the choice's gates (628a) and the row in the air, each with its room in errors at six seasons. **A sheet only if all are reached at once.** Four seasons lie: three rows in 23 pass two errors by luck; pool with the sixteen seasons the hand-off names where the arm allows.
5. **Not in this step:** the verdict (seeds 585 to 590 stay unplayed); the infield coming in; double plays; anything in `js/`.

## What could cancel
Tries against outs; the air against the ground; two out against under two; fast against slow runners; right field against center; the reader's blur against a real spread; the three words against a re-sized clock (they were sized on the old one: say whether they still hold).

## Rules
Scratch copies only; nothing in `js/`; never play 449 to 452, 541 to 548, 561 to 566, 573 to 578, 585 to 590, 607 to 618. Denver and Montreal out. Don't choose a size by the rows that judge it. A reader's size isn't used before its controls are in. A mend to a reader must be a named thing it lacked. Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request. `statsapi.mlb.com` is refused by the network: don't route round it.

## Report (section 632)
The answer first; told and got; the tables (whole shapes, each year); decisions (Claude's defaults); what isn't verified; what a sheet would hold or why there is none. Then message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
