# 7b2r5b, part B's paper: the runner's choice on hits (B2, B5, B6) (Dec 28, 2026)
**No `state.md` number was given for this; it waits for the architect's.** Paper and a scratch copy; nothing in `js/`. Rules and what I told: `plan.md` (pushed before measuring; the candidate's part before it was played).

**In short.** One cause sits behind the three misses: **MLB's runners see how cleanly the outfielder picks the ball up, and choose by it.** Our game has no such thing, and part B stood in for it with a big runner's error (.5 s). Put in as one draw a ball (.72 s) with the error back at .2, **B2, B5 and B6 all pass. But second to home then misses: B3 (none out 65 tries of 100, MLB 2026 47; one out 70, 61) and B4 (79, 70.5).** So the candidate as played can't be built. The big error had been hiding a start that is too early and an ask that is too low on that play. A mend is sized on paper, not played.

## 1. What MLB shows (measured)
Error held at .23 (the flies'), 2024-25, less than two out unless said. "Seen" = seconds of scatter the runner knows before he goes; "put in" = our b9, played with .72 and read back the same way.

| | MLB, seen | b9 (.72 put in), read back |
|---|---|---|
| first to third, on the ground | .81 | .77 |
| first to third, in the air | 1.22 | 1.33 |
| first to third, two out | .73 | .89 |
| second to home, on the ground | .68 | .83 |
| second to home, in the air | 1.14 | 1.05 |
| second to home, two out | .78 to 1.0 | .70 |

- **The control:** b8, with none put in, reads .04 to .30 on the singles with the error free (doubles from first aside); b9 reads near its .72 on grounders and two-out plays, too high in the air.
- **The reader finds what was put in there, and the kinds differ in MLB about as they do in b9.** One size is taken for all the singles. My own rule (all kinds within two errors) isn't fully met: second to home with two out wants more (.9 or so; .75 is 6 points under its best on 2024-25, level on 2026), the others are within 2 points; the high reading in the air is the reader's own. Fitted together: .75 on 2024-25, .75 on 2026; less the reader's own .2, **.72**.
- **Unseen luck is badly read** (.06 to .41 where .34 was put in). The flies' .34 is within 2 points of the best: used as it is, no new number.
- **Doubles can't size it** (1.2 to 2.0 read where .72 was put in; MLB at the search's limit).
- **One error only, part B's way, fits MLB worse by 100 to 470 points.**
- **It is the outfielder's, not the runner's (inferred):** the batter going to second shows it too (.63 on the ground, .86 in all; nobody on). It doesn't grow with the time the ball is out (I had guessed so).
- 🚩 **"How cleanly he picks it up" is a name, not a measurement.** MLB's file has no time of pick-up. The .72 is an upper limit: any fault of MLB's data that ours doesn't have is inside it.

## 2. The candidate, played once (`b9`, seeds 104 to 107, against `a8`)
`hits.unsure` out, `hits.clean: 0.72` in, `clock.luck` on his throw. One word for one word.

| gate (MLB) | b8, part B as it was | b9 | told |
|---|---|---|---|
| B1 first to third by field | pass | 17.9 38.3 49.1 (16.5 37.3 44.7), pass | |
| B2 first to third, air, ground (26.8 32.5; 5) | 18.4 30.2, miss | **23.9 35.5, pass** | 24 to 27, 31 to 34 |
| B3 second to home by outs, 2026 (47.5 60.7 93.2; 6) | 46.4 65.9 98.8, pass | **64.8 70.0 93.2, MISS** | two out 95, 96 |
| B4 tries, first to third, second to home (33.8 70.5; 5) | 32.1 75.8, miss by .2 | **35.6 79.1, MISS** | 71 to 74: **wrong** |
| B5 outs of those tries (2.0 3.1; 2) | 4.3 1.5, miss | **2.1 2.9, pass** | 2 to 3, 2.5 to 3 |
| B6 outs, first to home on a double (7.1; 3) | 10.5, miss | **8.5, pass** | 7 to 9 |
| B7 extra bases, 10 to 20 degrees, gaps, center (19 15; 5) | 20 13 | 21 15, pass | |
| B8 under 10 degrees (3 2; 3) | 2 2 | 4 4, pass | |
| A1 to A5 | pass | pass | |

- Slow runners' outs on doubles: 25.6 of 100 tries to 15.3 (MLB 12.2).
- A team-game, less `a8`: runs -.141 (.030), doubles -.060 (.010), triples +.020 (.001), singles 0. Less `b8` (by subtraction): doubles +.05, triples +.07, more than the "a little" I told for triples.
- **Passing averages that still hide something:** first to third with two out is put out 2.8 of 100 tries, MLB 1.2; with less than two out 1.5, MLB 2.3 to 3.0. B5 passes on their sum.
- Checksums, `gametest.js 1000 7`: off `7aa3cff8` and b8 `074cdeac` unchanged; b9 `edadf0b6`; all rules pass.
- b9's numbers on MLB's own balls give the same miss (60 and 68 tries), so it's the choice, not our hits.

## 3. Why second to home breaks
He asks for his price struck at his error. At .5 that made him ask .41 s more (none out) and .19 (one out) than at .2. **MLB's runner does ask that much more there: +.31 (.03) and +.23 (.02); 2026 +.34 and +.19.** So b8 passed B3 by the wrong cause: a cancelling pair. With two out nothing is missing (-.01).
It is mostly on balls in the air (+.46 +.33) and grounders in front of him (+.34 +.28); other grounders +.11 +.03. That looks like his start (`wait`, `front`) more than his price.

**Mends, on paper** (sized on 2024-25 and only tried on 2026; tries and outs of tries on MLB's balls, 2024-25):

| | new numbers | points, 24-25 / 2026 | none out | one out | in the air |
|---|---|---|---|---|---|
| MLB | | | 47 2.2 | 59 3.2 | 47 3.6 |
| b9 as played | 0 | 0 / 0 | 61 3.0 | 68 5.2 | 63 4.4 |
| the flies' `plate` (.25) here too | 0 | +132 / +57 | 51 1.2 | 59 2.4 | 54 1.9 |
| `wait` .4 to .82, `front` .65 to .35 | 0, two sized again | +176 / +87 | 51 3.6 | 59 6.4 | 48 6.0 |
| asks more by outs, +.32 +.23 | 2 | +136 / +61 | 49 .9 | 60 2.6 | 54 2.0 |
| **`wait` .72, `front` .44, and asks +.11** | 1, two sized again | **+190 / +91** | 49 2.3 | 57 4.4 | 48 4.0 |

- **What I'd do (Claude's default; yours to rule): the last row.** The starts alone make too many outs (6.0 of 100 in the air, MLB 3.6), the price alone too few tries on the right balls. On 2026 the extra number is worth only 5 points; the outs are the reason for it.
- **A caution:** the reader is off by -.11 to -.15 s on this play's ask in b9, where none was put in. So the true ask could be nearer +.25 than +.11. One played try has to settle it.
- My plan said the candidate isn't sized again, so none of this was played.

## 4. What I got wrong
"B2 doesn't mend by this" (it does); "it grows with the time the ball is out" (no); "B4 passes again" (it got worse).

## 5. For your ruling
1. **7b2r5b's sheet:** `clean` .72 for `unsure` .5, `luck` on the throw, and the last row's mend; one scratch try on 104 to 107 before the sheet is final. If B3 or B4 still misses, it stops there.
2. To 7b2r6's list: two-out outs at third (2.8 against 1.2; he asks +.16 (.01) more there, 2026 +.14).
3. **Savant's distance:** the short part you asked for is in my branch's `state.md`, at the end of 603.
4. Section 608 waits for the builder's report (607).

**Run it:** `grow.py`, `whose.py`, `known.py`, `why.py`, `mend.py`, each to `out/`; the copy: `hits84.py` then `hits85.py`; arm `arms/b9.json`; seasons `out/season-b9.txt`, `out/sea-b9.txt`.
