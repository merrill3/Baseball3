# 7b2q (state.md 623): the infield's choice on a grounder with a force. Paper and scratch (Dec 28, 2026)
**Brief:** `docs/overhaul/r24/07b2q-infield-choice.md`; 618b, 618c, 620, 622. **Kept here:** 1 the reader and its controls; 2 MLB's choice as whole shapes (men on base, outs, who and where, how hard, time in hand, speed, score); 3 ours beside (`h8`, `hb15`); what isn't the choice; 4 the cause and MLB's rule in one sentence, its spread; 5 one candidate, each number measured on the choice and never on the double plays' total, fitted on seeds 599 to 602, read on 603 to 606, told first; 6 no sheet, but what one would hold. Not 449-452, 561-566, 573-578, 585-590. Bunts out; Denver and Montreal out; ours under 9.5 degrees; directions Savant's way.

## How (Claude's default)
- **What's read:** low balls an infielder, the pitcher or the catcher fielded, a man on first, under two out, that made an out or were a fielder's choice. MLB from the play's words: who was out, at which base, in what order; **the first out's base** (home, third, second, first) and **two or one**. Ours from a recorder in `groundBall` (scratch), and also written as MLB's words would have it.
- **Time in hand:** MLB's own balls (speed, launch, direction, distance) thrown to our infield in the scratch copy (`tossq.js`, from `toss43.js`), the real outs and men on, draws where the same man has it: the seconds to spare at each base, and for two. So our choice is read on MLB's balls too, like for like.
- **Controls:** (a) our own season's plays, thrown again the same way: the reader gives back our rule's choice within 3 of 100 a state; (b) the rule changed in the copy (nearest-for-two) reads as itself.

## Told, before any reading
1. MLB's first out, men on first and second, under two out: second 70 to 80 of 100, third 8 to 14, first 12 to 18, home 0. Ours: third 45 to 60.
2. Bases full: home 25 to 35, second 45 to 55 in MLB; ours home 60 to 75.
3. First alone: MLB second 75 to 80; ours 82 to 88.
4. MLB goes to third mostly from the third baseman within 15 ft of the bag (8 of 10 of those), and home mostly from in front, with the infield in.
5. MLB's choice follows time in hand for two: the chance of trying for two passes half where the relay would beat the batter by about -.1 s, spread .3 s.
6. MLB's rule: *two if two are there, else the surest out.* It mends 8 in 10 of the gap in states with a man on second.
7. The pivot isn't the fault (first alone: two of tries for two within 4 of 100 of MLB's).

## The candidate, `hbq` = `hb15` + `BALL.two.pick` (scratch, `build99.py`), and what's told before seeds 603 to 606 are played
**MLB's rule, as read:** *the lead runner is only for the man who steps on third himself; otherwise second for two, unless the pitcher or the first baseman hasn't the time to turn; home when the run matters.* Under two out, forced runners:

| | the game | MLB, read (error) | candidate |
|---|---|---|---|
| third | anyone, .12 s to spare | thrown there 0 to 5 of 100 whatever the time; the third baseman near the bag 73, the game's own "he can step on it" 72 to 90 | only who steps on it, .12 |
| second: second base, third base, short | .12 | .05 to .10 (.05) | as it was |
| second: first baseman | .12 | .45 (.05), spread .3 | .45, .3 |
| second: pitcher | .12 | 1.00 (.05), spread .4 | 1.0, .4 |
| home, bases full | .12 | .60 (.05), spread .6; 7th on within a run .05 | .60, .6; .55 less |

Every number is measured on the choice (24-25, or all years where there are few plays); the double plays' total was never looked at for a size. The spreads hold the reader's own blur on MLB, so they are at most that.
**Controls passed:** our rule reads back .15, .00, .10, .15 (true .12); the candidate's numbers put in by hand read 1.00, .45, .15, .45 (true 1.0, .45, .12, .5).

**Told, four seasons, `hbq` (less `hb15`)**
| | MLB | told |
|---|---|---|
| choice, first and second: third, second, first (as MLB's words have it) | 6 69 21 | 6 to 9, 76 to 81, 11 to 15 |
| choice, bases full: home, third, second, first | 22 4 53 16 | 25 to 30, 4 to 7, 54 to 60, 7 to 11 |
| first alone at second | 75 | 85 to 88 |
| double plays of 100 chances, all; first and second; full; first alone | 31.7; 32.3; 27.2; 32.6 | 31 to 34; 33 to 37; 24 to 30; 30 to 33 |
| runner only, all; first and second | 23.7; 24.9 | 24 to 29; 22 to 29 |
| batter only, all | 15.5 | 9.5 to 12 |
| double plays a team-game | | +.04 to +.07 |
| infield hits of 1,000 | 69 | within 1.5 of `hb15` |
| runs a team-game | | -.06 to +.01 |
| errors a team-game | | within .01 |
| A and B gates | | none moves by two errors of the pair |
