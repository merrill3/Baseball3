# Plan, 7b2y3d3 (report: `state.md` 751). Written and pushed before any count.
Nothing is fitted here. The 10 is the architect's (747a) and is fixed. No verdict. Seasons 631 to 634 (spent) only. Under `js/` comments only.

## 1. Proof first
MLB's side rebuilt as the HANDOFF files of 747 and 744 say; `rows747.py` and `steal747.py` run from a scratch mirror, so nothing is written in the older folders; `y7`, `y7n`, `y7f` must be byte for byte the committed ones. Then `overfit.py` on the same plays: 747's form -.0038 (.0036), the mix with 10 +.0103 (.0036), the mix against 747's form +.0141 (.0028). If not: stop, message the architect.

## 2. The arm (`arm751.py`)
- For each of the five kinds, two out states (under two, two), eight base states: share of a whole ending = (the state's own count of it + 10 x the chain's chance of it) / (the state's plays + 10). "The state" is the kind, the men on AND the out state; the two out states are never put together (747 did that between 30 plays and its chain).
- The chain is `Tab.chain` of `rows747.py`, imported and unchanged (its words, its 30-play line). The chain has no word for the outs, so both out states get the same chain.
- No ending is dropped. Each is checked legal (`fine`). Shares are written to 7 places, not 747's 5, so that a small ending can't become a nought; the rounding's rest goes on the largest share. If any share still rounds to 0 the script stops.
- `ERR.steal` is copied from `y7`. `y8n` = `y8` with `joined3n`'s one extra word; `y8f` = `y8` without the fumble's tables.

## 3. On MLB's own plays (`mlb751.py`)
747's test, its `cells` and its error rule: states with 30 plays (each out state, and any outs) and the five wholes, `y8` beside `y7`: cells past one error and past two; each whole's worst cell; the two wholes of the man on second. Said beforehand: these plays made the tables, so this is a check of how far ten plays pull, not a test of the form.

## 4. Tests (five today; eight at most; none loosened), and the reviewer's mutations each is meant for
- **New 6, a kind left out at each live site** (fumble, fumble at the misplay, missed catch, both drops; the wild throw stays in test 3): every OTHER kind's table sends the batter to third; with the kind left out the batter never ends there, and where the site has one kind only the log is the log with null. For 67, 68, 69.
- **New 7, the steal's mixed shares:** `who` with three fielders and the pitcher's charge, for each base; `third` with three outcomes; `alone` with two. Every outcome seen, each share within four standard errors. In it: under `STEAL.handed` a break on a pickoff gets no error though the chance is 1, and every other made steal of the lead runner gets one. For 45, 46, 54 to 57, 60, 62.
- **New 8, the checker refuses a bad steal event:** a real log, one field changed: a position outside C, P, 2B, 3B, SS; the wrong fielder charged; bases out of range (-1, 3, and 0 with nobody on third). The checker's own sentence is asked for, not just any complaint. For 70, 71, 72.
- **Test 3 gets more:** with null an outfielder's drop moves men on second and third two bases, and the batter never ends level with or past a runner. For 30, 31.
- Expected to still pass: 01 and 02 (change nothing, or only at a draw equal to a sum), 28 and 29 (the old rule's .25 and .35, levers off; the checksums hold them).
- The mutation list is run twice, on the old test file and on the new, in scratch copies.

## 5. The loader's refusals (`tweak.js`), each naming the lever and the place
`ERR.bases`: an unknown kind (as now); not two out states; not eight base states; an empty list; an ending not five long or with a share that is no number from 0 to 1; shares not summing to 1 within 1e-6; the batter not at 1 to 4; a man where nobody was on, nobody where a man was; a runner going back; a runner passed; two men on one base short of home. `ERR.steal`: `p` not three numbers from 0 to 1; `alone` not two, `third` not three shares; `who` not two maps, an empty map, a position the checker refuses; a list not summing to 1 within 1e-3. Null stays allowed for both. Shown by `loader751.js`: each refusal fired on a copy of `y8`, and every committed arm in `tools/lib/audit/*/arms/` loaded with the old loader and the new, differences named. 744's `y6` arms (the old form) don't play today and should now be refused.

## 6. Checksums
Old as the brief lists; new `y8`, `y8n`, `y8f` on seeds 7 and 8. Full tests, boot check, season test.

## 7. Our seasons
747's readers pointed at `y8` beside `y7`, `joined3`, `joined3n`; the 75 and the 30 of `y8` and of `y7` against `joined3` and against `joined3n`, the null pair beside them. New (`states751.py`): of 100 errors of a kind, how many come in each base state, ours beside MLB's, with errors of sampling; and each side's cost as the tables would give it is NOT computed unless room is left.

## My own told lines
1. Every share's list is longer than `y7`'s; the longest holds between 30 and 60 endings (full bases, three runners): 6 in 10.
2. The outfield drop's man on second home comes to 56 to 60 of 100 for MLB's 51, the infield drop's to 44 to 48 for 55: 9 in 10 (747a printed 58 and 46).
3. Cells past two errors on MLB's plays: none: 8 in 10.
4. All three old `y6` arms are refused, and no arm that plays today is: 8 in 10.
5. In our seasons the man on second scores 40 to 46 times in 100 with men on first and second: 7 in 10.
6. `y8`'s runs on the play are within 12 a season of `y7`'s 191: 7 in 10.
7. Against either null arm `y8` moves four or fewer of the 75 and two or fewer of the 30: 6 in 10.
8. The largest gap in base states is that our errors come with nobody on more often than MLB's: 6 in 10.
