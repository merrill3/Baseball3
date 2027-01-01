# 7b2f47 (716): plan, written and pushed before any season's rows are read
Base `t14` (`6b9d2de7`) on c40; new copy c47; new arm `t15`. Seasons 631 to 634, spent. At most two rounds.

## The levers (read from `inPlay`'s ground ball in the copy's `js/core/ball.js`, whole)
| Lever | Pinned by | Where it acts |
|---|---|---|
| `BALL.misplay.four.err` as `{1B, 2B, 3B, SS}` in place of one number | that man's errors with HIS OWN GLOVE in count (a), of 100 low balls he had, all speeds | the last line that names the play: only when nobody is out, he lost time, and with a clean pick-up he had the batter at first (`lost > 0 && clean > 0`) |
| `BALL.misplay.P.err` | the pitcher's, the same | the same line |
| not levers | misplay levels and slopes; `fail`, `failP`, `BALL.two.err`; the throwing error's rate `E.throw` | |

**A conflict with the brief's table, told to the architect before any row is read:** the brief pins the share on all of count (a). Count (a) has two kinds: the misplay scored an error (the share acts here) and the wild throw (`E.throw` by feet and hands; its own line, earlier; the share never touches it). Pinned on all of (a), a miss in throws would be mended by the glove, and fielding against throwing would be broken on purpose. So both fits are made on paper; the one on his own glove is played unless the architect says otherwise.

**What a share moves besides the count:** in `ball.js`, nothing on the field. Where the batter and runners end is settled before the line that draws the share, and the same one draw is made at any share. It moves the scoring: a hit becomes an error, one for one; so hits, earned runs and RBI.

## Readings and their rules
- Low balls: launch under 10 (ours 9.5, as the older readers), no bunts, no fouls, high parks out. Proof first: balls in play a game beside MLB's.
- "Had": MLB the man of 692's ruler (`end`), ours the man who had it. One error: the larger of the binomial's and the seasons' spread over the root of the seasons. \* = past two errors of the difference.
- Counts: (a) the event column's error; (b) with the words' errors on the way to second and on the relay (kinds ours makes); (c) all the words' errors. As 707b.
- Glove or throw in (a): MLB by the words: his own glove; his own throw; the rest (another man charged, or no words). Ours: a misplay scored an error; the rest is his throw.
- Speed bands: under 75, 75 to 95, 95 up.
- Hits by the bat alone: of 1,000 low balls, weights `wb` of 706's reader and 693's fair weights where the older library has them.
- The paper: share = MLB's rate / (ours' balls where the share is drawn, of 100 he had), four seasons of `t14`; at most 1. No correction from played arms.

## Told beforehand (mine)
1. The pinned glove rows, all five within two errors in one round: 9 in 10.
2. The same balls: `t15`'s low balls equal `t14`'s ball by ball in every season (nothing on the field reads the scoring): 1 in 2.
3. Throwing errors miss MLB's by more than two errors at two men or more: 3 in 5.
4. Second's share lands under .25 and third's over .35: 3 in 5.
5. The four's fitted bands: at least one man past two errors at 95 up: 3 in 5.
6. First base with first only stays over two errors high: 3 in 5.

## Added after part 0's rows were seen
- The architect agreed to the glove pin and asked one more read: hits before and after on the fair ruler.
- The architect then asked for a multiplier on each man's wild throw, if room allowed. It didn't: not built, left in `HANDOFF.md`.
- `after47.py` (throws with nobody on) was chosen after the rows.
