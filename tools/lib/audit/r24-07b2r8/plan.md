# 7b2r8 (report: state.md 614): the runner's clock on hits and the infield's choice, the one verdict. Told and set before anything of 585 to 590 is played (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2r8-runner-verdict.md`. Rulings: 620a, 622a, 628a, 629a, 641a, 642a, 648b, and the architect's of today (649b, 649c, 649d on the work branch), all before anything was played. It takes the place of `../r24-07b2r5b/v614/plan.md`.

## The arms (`arms/`), each played once on 585 to 590
| Arm | What | `gametest 1000 7`; `8` |
|---|---|---|
| **`hbfw`** | the working arm: it is judged | `8044a012`; `dc3a3d83` |
| `hbfw0` | `hbfw` with `BALL.two.pick` taken out, nothing else (`hb15` with `WP.scale` 1). **The base for three gates only** (649b, 649d) | `57eb634e`; `c458f28c` |
| `h8` | the plan's reference: no clock on hits, no choice, `WP.scale` 1.576. For the read rows "less `h8`" only | `51818263`; |
| lever off | | `7aa3cff8`; `7bb6f478` |

*All replayed here today on `js/` as it is, every rule check passed. `h8` still plays on today's `js/`.*

## How it is played and read
1. A copy of `js/` with the recorders' hooks: `sh ../r24-07b2r5/copy75.sh COPY`; `python3 -I ../r24-07b2q/build98.py COPY`; `../r24-07b2q/rec623.js`, `../r24-07b2o/rec637.js` and `rec614.js` copied into it; `python3 -I past614.py COPY` (a count of balls that get by an infielder's glove; no draw). **Proof that the copy is the game:** `hbfw` 647 to 650 gave 642's committed files again, 12 of 12 (`.run .hit .gb`), and 639 to 642 the same, 12 of 12. With `past614.py` in: `gametest` `8044a012` again, and season 647 the same file for file.
2. `sh play614.sh /root/w/r614v COPY "hbfw hbfw0 h8" 585 586 587 588 589 590`. The hashes of every file are pushed before any is read.
3. `python3 -W ignore read614.py /root/w/r614v hbfw hbfw0 h8 585 .. 590 > out/read.txt`, once. *It holds the gates' own readers (`r24-07b2q2/gates.py`, `gb.py`, `sea75.py`, `lib623.py`, `r24-07b2r5q/outs.py`), put in one file. Tested on 647 to 650: 35 of 35 rows are 642's printed ones to the tenth.*
- **Error:** the larger of the seasons' own scatter and counting's, over six seasons. "Pair": the six differences on the same seeds.
- MLB is 2024 to 2026, Denver out; ours without Montreal and New Mexico on running plays, without Montreal on grounders.
- MLB's values to a tenth, as 622a and 641a used them (649b): B2 on the ground is out above 37.5, A5 center above 51.9.
- **A miss is a miss.** No replay, no other seeds, nothing tuned, no row moved from gated to read afterwards.

## Every gate
*Told: six seasons, 5th to 95th of 100 draws, from `hbfw` on the twenty old seasons 631 to 650 (`tell614.py`, `out/tell.txt`; the three against the base from eight pairs, 643 to 650). None from 585 to 590.*

| Gate | MLB | within | told | miss, of 100 | written in |
|---|---|---|---|---|---|
| A1 third to home, tries, none out | 79.3 | 5 | 76.4 to 79.3 | 0 | gates.md; to a tenth, 649b |
| ... one out | 83.5 | 5 | 82.7 to 84.3 | 0 | gates.md; to a tenth, 649b |
| A2 the same, left | 79.6 | 6 | 79.3 to 82.1 | 0 | gates.md; to a tenth, 649b |
| ... center | 88.3 | 6 | 87.0 to 90.3 | 0 | gates.md; to a tenth, 649b |
| ... right | 77.4 | 6 | 74.0 to 77.1 | 0 | gates.md; to a tenth, 649b |
| A3 outs of 100 tries | 2.3 | 2 | 2.1 to 2.8 | 0 | gates.md; to a tenth, 649b |
| A4 second to third, tries, none out | 39.2 | 5 | 37.7 to 40.2 | 0 | gates.md; to a tenth, 649b |
| A5 the same, left | 13.7 | 6 | 11.9 to 15.0 | 0 | gates.md; to a tenth, 649b |
| ... **center** | 45.9 | 6 | 47.6 to 52.5 | 10.7 | gates.md; to a tenth, 649b |
| ... right | 53.4 | 6 | 49.6 to 54.7 | 0.2 | gates.md; to a tenth, 649b |
| B1 first to third, tries, left | 16.5 | 6 | 18.0 to 19.4 | 0 | gates.md; to a tenth, 649b |
| ... center | 37.3 | 6 | 38.2 to 40.3 | 0 | gates.md; to a tenth, 649b |
| ... right | 44.7 | 6 | 48.6 to 50.2 | 0.6 | gates.md; to a tenth, 649b |
| B2 the same, under two out, in the air | 26.8 | 5 | 26.1 to 27.7 | 0 | gates.md; to a tenth, 649b |
| ... on the ground | 32.5 | 5 | 34.9 to 36.9 | 0.4 | gates.md; to a tenth, 649b |
| B3 second to home, tries, none out (2026) | 47.5 | 6 | 49.5 to 51.9 | 0 | gates.md; to a tenth, 649b |
| ... one out | 60.7 | 6 | 56.5 to 59.5 | 0 | gates.md; to a tenth, 649b |
| ... two out | 93.2 | 6 | 92.9 to 93.8 | 0 | gates.md; to a tenth, 649b |
| B4 all tries, first to third | 33.8 | 5 | 35.7 to 37.0 | 0 | gates.md; to a tenth, 649b |
| ... second to home | 70.5 | 5 | 71.1 to 72.6 | 0 | gates.md; to a tenth, 649b |
| B5 outs of 100 tries, first to third | 2.0 | 2 | 1.3 to 1.8 | 0 | gates.md; to a tenth, 649b |
| ... second to home | 3.1 | 2 | 2.5 to 3.0 | 0 | gates.md; to a tenth, 649b |
| B6 outs of 100 tries, first to home on a double | 7.1 | 3 | 6.6 to 8.1 | 0 | gates.md; to a tenth, 649b |
| B7 extra bases, 10 to 20 degrees, gaps | 19.0 | 5 | 21.2 to 22.0 | 0 | gates.md; to a tenth, 649b |
| ... center | 15.0 | 5 | 14.8 to 15.7 | 0 | gates.md; to a tenth, 649b |
| B8 under 10 degrees, gaps | 3.0 | 3 | 3.3 to 3.8 | 0 | gates.md; to a tenth, 649b |
| ... center | 2.0 | 3 | 4.2 to 4.8 | 0.1 | gates.md; to a tenth, 649b |
| Outs of 100 tries, first to third, on the ground under two out | 2.2 (.4) | two errors | 1.3 to 2.2 | 3.7 | 620a |
| ... with two out | 1.2 (.2) | two errors | 1.0 to 1.4 | 0 | 620a |
| **The choice.** First out at third, first and second | 6.5 | 6 | 7.3 to 8.3 | 0 | 628a; 649d |
| ... full | 3.7 | 6 | 5.1 to 6.3 | 0 | 628a; 649d |
| First out at home, full | 23.3 | 6 | 18.5 to 20.7 | 0 | 628a; 649d |
| Double plays of 100 chances, first and second | 32.3 | 5 | 32.2 to 34.4 | 0 | 628a |
| ... full | 27.2 | 5 | 26.2 to 29.6 | 0 | 628a |
| ... first alone | 32.6 | 3 | 30.4 to 31.5 | 0 | 628a |
| 🚩 **A runner only, of 100 chances, like for like** | 21.3 | 5 | 26.7 to 27.8 | 99.8 | 628a; 649c |
| Throws home, bases full, with .12 s or less to spare | | none | 0 (0 of 1,707 on the old seasons) | 0 | 628a |
| Hits, bases full, less `hbfw0` | 0.0 | not above by two errors of the pair | -1.7 to 0.6 | 3.5 | 628a; 649b |
| Infield hits of 1,000, less `hbfw0` | 0.0 | 3 | 0.2 to 2.3 | 0.3 | 649d |
| Errors a team-game, less `hbfw0` | | .01 | -.005 to +.011 | 9 | 628a; 649b |

🚩 **Told: "a runner only" misses, near certain (about 27.3 against a line at 26.3), and it is said beforehand.** Without it every other gate passes about 3 times in 4; the likeliest others are A5 center (11 of 100), errors (9), outs on the ground (4) and hits with the bases full (3 or 4). **The clock's rows alone: about 85 of 100 that all pass.**
*Odds from twenty seasons, drawn again and again: they hold those seasons' luck.*

## What each count is made of, and who scored it (642a)
- **First to third, second to home (B1 to B5, and outs of tries):** singles by the club's scorer that an outfielder had; no bunt, error or ground-rule double. First to third needs second base empty. **A try** = he made the base (or past it), or was put out anywhere; put out at home counts as having made third. MLB's end is read from the play's own words (Savant's text of the scorer's call); ours from the engine's record of the runner. *MLB's outs hold a few by a cutoff man or a rundown (5 or 6 of 91 in 622) and ours none; 7 of 539 are runners who never tried (635b).*
- **"In the air", "on the ground":** launch at 10 degrees. MLB's launch is whole degrees, ours isn't: ours at 9.5 to 10 counts as ground.
- **B6:** the same on doubles, the man on first.
- **B7, B8:** doubles and triples by the scorer, of 100 hits in play without homers, by launch and direction. MLB's direction is where Savant writes the hit; ours is the ball's own.
- **A1 to A5:** a caught fly an outfielder has, under two out. Third to home; second to third with third empty. *MLB's second to third counts a man doubled off second as a try and an out (40 in three years, 635b); ours writes no row for him. A4 on 635b's better count is 38.9, not 39.2: the gates stay as written.*
- **First out at third, at home:** grounders (under 9.5 degrees) the infield, pitcher or catcher had, man on first, under two out. MLB's first out is read from the play's words (623), ours from the choice. **Gated like for like (649d):** MLB's 702 choices with an error and nobody out leave the bottom of the count, as ours leaves its errors out: 6.5, 3.7 and 23.3 (628a had 6.2, 3.6, 22.3). Bunts out by the words; by Retrosheet's codes 10 of 4,762 remain on first and second, none with the bases full (639a).
- **Double plays, a runner only, hits, of 100 chances:** Savant's event, which copies the scorer. Chances are every low ball in play with a man on first under two out. Double plays: `grounded_into_double_play`, `double_play`, `triple_play`.
- 🚩 **"A runner only", gated like for like (649c): 21.3, not 23.7.** Ours: a play that got a runner and not the batter (`fielders_choice_out`). MLB's: `force_out`, `fielders_choice_out`, and `fielders_choice` where the words name no error. 628a's 23.7 also held 698 choices with an error and nobody out, 2.4 of 100 chances, which our game writes as errors. Both bottoms hold every chance, errors in. **628's and 642's passes on this row were by unlike counts.**
- 🚩 **Infield hits of 1,000 low balls: gated only as the choice's own move** (`hbfw` less `hbfw0` within 3; 649d), our count on both sides. The level is read: an infielder ended with it, MLB 60.5 by the play's words, ours by the engine's record. 628a's 69.0 was "an infielder touched it first" and held 8.5 of 1,000 that an outfielder picked up; **628's and 642's level on this row passed by unlike counts.** It is a miss of the infield's, about 7 of 1,000 too many, known before.
- **Throws home:** the engine's own seconds to spare at home, on every throw home with the bases full. No MLB count in it.
- **Errors a team-game:** our `field_error` events, `hbfw` less `hbfw0`: no MLB count in it (649b).
- **Hits with the bases full:** our own hits of 100 chances, `hbfw` less `hbfw0`: no MLB count in it.

## Read, not gated
The row in the air under two out (owner's choice, 648b), by field, and by depth in left; first out at home on first and third (known miss, 628a); hits with the bases full against MLB (628a); a runner only against 23.7 as 628a wrote it, and what every chance came to on both sides (double play, a runner only, the batter only, hit, error, choice with an error); the level of infield hits, by who had it and by speed; our balls by an infielder's glove beside MLB's 8.5; everything by men on base; runs, singles, doubles, triples; first to home on a double; wild pitches and passed balls (.343); tries by the runner's speed; A and B rows less the other arms. Lined up against MLB in `out/read.txt`.

### Told for the read rows (six seasons)
| Row | MLB | told |
|---|---|---|
| Outs of 100 tries, in the air under two out | 3.0 (.5) | 1.7 to 2.5; two errors off or more 25 of 100 |
| ... in left; center; right | 9.2; 2.3; 1.3 | 2 to 4 in left; the others level within two errors |
| First to home on a double, tries | 42.9 | 45.1 to 47.3 |
| Tries first to third in the air by speed fifth, slowest to fastest | 22.5 to 33.6 | 11 to 15, up to 37 to 42 |
| Double plays, all; first and third | 31.7; 26.6 | 30.7 to 31.9; 30.9 to 32.9 |
| First out at home, first and third | 9.8 without bunts | 0 to 1 |
| Hits, bases full | 29.8 | 25.3 to 28.2 |
| Infield hits of 1,000, an infielder ended with it | 60.5 | 67.7 to 69.2: a miss of the infield's |
| ... off a glove, a single an outfielder had | 8.5 | 13 to 17 (one old season, 14.9) |
| Runs; singles; doubles; triples a team-game | not judged | 4.21 to 4.31; 5.10 to 5.17; 1.39 to 1.43; .112 to .121 |
| Wild pitches and passed balls | .343 | .326 to .342 |
| Less `h8`: runs; double plays | | -.10 to -.25 (its wild pitches are in it: `WP.scale`); +.045 to +.075 |
| Less `hbfw0`: double plays | | +.05 to +.08 |

## How the verdict is judged (649c)
The clock's rows (A1 to A5, B1 to B8, the two rows of outs) and the choice's rows are judged apart. A miss on one takes nothing from the other. No row moves after the read.
