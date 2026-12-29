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

@@TABLE@@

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

@@READ@@

## How the verdict is judged (649c)
The clock's rows (A1 to A5, B1 to B8, the two rows of outs) and the choice's rows are judged apart. A miss on one takes nothing from the other. No row moves after the read.
