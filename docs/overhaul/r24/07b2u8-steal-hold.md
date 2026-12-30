# Step 7b2u8: Hold, the battery's answer, third's lead, and the verdict's rule (scratch copy; no verdict)
*The architect's brief, Dec 30, 2026. Opus, medium. Report as `state.md` section 670. **Scratch copies only: nothing in `js/` or `tools/tests`. Build seeds 675 to 678 only; seeds 679 to 682 are NOT played.** Four parts; commit and push after each. Write `plan.md` (what is built, what is fitted on which row, your own told lines) before any season is played.*

## Read only this
`CLAUDE.md`; this brief; `state.md` sections 663, 669 and 669a only (grep; 663 holds MLB's rows for pitchers); `DESIGN.md` section 10.2's two bullets on Daring and Hold (grep "Hold, a hidden pitcher rating"); `tools/lib/audit/r24-07b2u7/HANDOFF.md` and `plan.md`, with `patch669.py`, `fit669.py`, `read669.py`, `what669.py`, `round.sh`; `r24-07b2u4/rule662.json` and `judge662.sh` (the shape of a verdict's files); in the scratch copy: `stealMargin`, `steal`, `stealOdds` in `ball.js`, the CPU's steal in `manager.js`, and in `ratings.js` how Daring is drawn (`hiddenZ`) (**each whole before saying what it does**). Savant as the hand-offs fetch it, one request at a time, a plain generic User-Agent. Tables with names stay outside the repository; **counts only in anything committed or printed.**

## Part 1. Build (`patch670.py`, on top of 669's; all off by default; with all off, and with `b2` alone, the old checksums: `7aa3cff8`, `39096a04`, `dab3db07`, `2dae6f0f`, `7387b0ea`, `d7cee792`)
1. **Hold** (🚩 the owner's rating, Dec 29, 2026: hidden, one of the ratings). Each pitcher gets his own, drawn as Daring is (`hiddenZ(drawId(player), 'hold')`), inside his hand, tied to no other rating (663: speed, mix, extension, role, strikeouts and walks explain 4 to 8 of 100 of it). It is seconds off or on the time the runner has before release: `STEAL.hold: { sd }`. **The runner knows it** (it enters the chance the CPU and the manager's light judge by), as he knows the catcher's arm.
2. `STEAL.adapt`'s size as a lever (it is one already; say so if it needs none).
3. Third's lead on tries: 15.6 ft (MLB), in place of our 18.1.
**The pitcher's hand moves nothing in the race** (663: both hands allow 11.0 ft on tries). Read whether it does in ours today, and say.

## Part 2. Fit on the build seeds, on these rows and no others (at most six rounds; work sets out on played seasons first)
| Lever | Fitted on (MLB) |
|---|---|
| `STEAL.hold.sd` | pitchers' lasting spread of gain allowed on tries: .94 ft (right), 1.00 (left) (663; lasting = between pitchers, less what chance gives) |
| `STEAL.adapt` | caught by thirds of runners' speed: 24.3 21.2 18.9 (.8 .8 .7) |
| third's level | caught at third 19.1, with the lead at 15.6 |
| the rest as 669 | the tenth 10.7; caught 21.7; `seen` on +.52 ft a tenth; gain 10.90 and 3.77 ft; tables and `green` |

## Part 3. Read on the build seeds: the rows NOT fitted
As 669's part 3 with 669a's rulings (thirds of gain read not judged; the distance at the catch with an error of .2 ft; thirds of speed now fitted), and **Hold's own rows:** how often the 90th pitcher is run on against the 10th (MLB 2.3 times); pitchers' spread in tries against (MLB .55, ours was .20; 661); a pitcher who lastingly allows a foot more on tries: men safe of 100 (MLB 4.0 (.9)); the same pitcher's gain allowed, one half of his tries against the other (MLB's next year r .75); tries against and caught by the pitcher's hand (MLB's from 663's tables). Each with its error; which are past two and past three.

## Part 4. The verdict's rule, and the judged play proved (no judged seed played)
1. **The rows of the verdict** (the judged rows of part 3, named in `rule670.json` with MLB's value and error). **How often would a right model pass?** Draw it: the arm's own four build seasons against each other and by resampling games, with the rows' own ties, under "none past three errors and at most K past two", K = 1 to 5. **Name the K that passes a right model 9 times in 10 or more; if none does, say what does** (as 667 did for the infield).
2. `judge670.sh play` and `read`, as 662's: plays the arm and `who` on the seeds given, commits the seasons' hashes before reading, prints the rows and the verdict by the rule. **Prove it end to end on the build seeds** and say so. The fresh session that reads the judged seeds runs only this.

## Told by the architect (each with what would overturn it)
1. `STEAL.hold.sd` comes out .03 to .07 s: 7 in 10.
2. With Hold known to runners, the 90th pitcher is run on 1.6 to 3.0 times as often as the 10th: 3 in 5. *If under 1.3, knowing isn't enough and runners must weigh the pitcher more than our chance says.*
3. `adapt` comes out .5 to .7 and the thirds of speed are all within 1.5 of 100: 7 in 10.
4. The 90th runner's tries stay past two errors (5.5 or more for 4.9): 3 in 5.
5. What lead and gain explain of the habit stays under 12 of 100 (MLB 17): 7 in 10.

## Report (section 670)
Lead with part 3's judged rows (ours, MLB, errors), Hold's first; then the fitted levers; then the rule and its pass rate. Spreads with 10th, 50th, 90th. What cancels. Told and got. What was chosen after rows were seen. Checksums and the patched files' hashes. Your context at the end (**count generously; at 150,000 close the part you are on and write HANDOFF.md; parts 1 to 3 first**). Branch `claude/r24-07b2u8` from `claude/optimistic-rubin-5osy34`; never `main`; no pull request; leave `docs/plan.md` and `DESIGN.md` alone. Message the architect in eight lines or fewer.
