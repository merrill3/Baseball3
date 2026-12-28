# Step 7b2g1h: the bat's last paper pass: the ball's angle in place of the hand, and the turn by height (paper; nothing in `js/`). The bat-papers session, branch `claude/r24-07b2g1b`

**One goal:** 564 measured two ties the bat lacks (the place by side against the hitter's own hand; the bat turning more on inside balls) and found a third untried (the same turn by height). The architect's check (`state.md` 564a; `tools/lib/audit/r24arch/haa568.py`, `haa568b.py`) says the first may not be the hand's at all: **the ball's sideways angle at the plate, and how slow the pitch is, tell MLB's 23 slopes about as well with no hand in it.** Settle which form is MLB's, add the turn by height, and judge one point. **This is the last paper pass on the door** (564a): after it the bat is built or the owner is asked. Report in `state.md` **568**. Opus, medium.

**Read only:** `state.md` 564 (parts 2, 5, 6, 9) and 564a; the architect's two tools and their outputs (`r24arch/out/haa568.txt`, `haa568b.txt`). **Make the architect's tables again before using them: check, don't trust.**

**Tell first** (sizes; in `out/expected.txt`, pushed before measuring).

**Do**
1. **The place by side: the hand, or the angle?** In MLB alone (2024 and 2025; 2026 apart), cell by cell (kind x pair) and swing by swing with the hitter held: (a) 564's own hand x side, one number; (b) split by fastball and slow; (c) the ball's sideways angle at the plate x side (from `vx0`, `vy0`, `ax`, `ay`); (d) the angle x side with the release's line x how slow x side. **Judge by what each leaves over in the 24 slopes, in 2026 with 2024-25's numbers held, and by the cells it gets wrong** (the architect's (c) misses four-seamers one way and changeups the other, which cancel in a pooled number: don't pool). Is there a reason in the swing for the winner (say it as a guess if it is one)? **Does the engine's bench know the ball's angle at the plate?** If not, say what it would take.
2. **(2)'s size settled** (564 part 9: 1.17 or 1.49 degrees an inch for MLB's bat). One reading, with why the other is off.
3. **The turn by height,** measured in MLB alone as (2) was (+.16 degrees an inch a foot higher; 2026): is it height, or the ball's angle downward at the plate? The same test as step 1.
4. **Hold the place's `inside` at 5.13.**
5. **One point, m7, written and pushed before scoring:** m6's form with step 1's winner in place of (1), (2) at its settled size, the turn by height, `inside` held. Every number from MLB alone with its error by people. **The door: the 63 pair gates and the old 72 as they stand; beside them the cuts by side (564's) and by height in three, told as counts past luck by people. 2026 apart.** m6 beside it. No second point.
6. **The left v left sinker after m7,** by height and side: what is left, how sure (pitchers redrawn), **and why 2026 passes it** (other pitchers, or other swings?). If it stands with no cause, lay out its tables so they can go into an outside question: every number the bench really uses, the whole spread, 2026 beside.
7. **What each new term moves elsewhere** (misses, fouls, exit speed 10 50 90, fair balls by field), and **faults that cancel** still inside a gate.

**Not in this pass** (logged in 564a for 7b2g2, hard contact, as one pair): bat speed's tie to depth, and the 1 mph too much exit speed at the same bat speed. Read them beside m7; don't mend one alone.

**Then say:** open or shut; the list the bat's last try can be held to (would mend, would not mend), and for each cell still shut whether it is past luck in both 2024-25 and 2026 or in one only.

**Rules:** percentiles beside every middle; measured or guess on every claim; no gate loosened or changed; never fit a number on the rows that judge it; 2026 apart; MLB's files stay outside the repository; nothing in `js/` (checksum `7aa3cff8`). Tools under `tools/lib/audit/r24-07b2g1h/`. Leave `docs/plan.md` and the map to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
