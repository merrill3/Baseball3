# 7b2f40 (709): first base with a man on first. Written before any season of this step is read
**Seen already (so not told blind):** 708's tables on `t12b` (631 to 634), the brief, and `groundBall` whole. No row of `t13`.

## The code, read first: no conflict with the brief's table
- The play can be written inside `groundBall`. When he carries the ball to first (`carries(1)`: within 22 ft) and the batter is out, the code sets `batterTo = 0` and stops. After that, with a man forced off first and fewer than two outs made, a throw to `cover(D, 2, [1B])` and a race with the runner plus a tag makes `runners[0] = 0`; code `DP` follows from the code's own rule (batter out and a runner out). `game.js` takes it (two outs), and the checker has nothing against it.
- **One thing to add:** the force is gone, so when the tag is the THIRD out, a man on third who scored before it counts: `play.runsCount` must be set there (only with other men on; first only never uses it).
- Today: options to second pass if their margin beats `pick.at.1B` (.45 s, spread .3); otherwise the batter, even when that race is lost. The relay after his throw: the man at second's turn, then the throw, or the man covering first if he is later (`cover` without 1B: second or the pitcher).

## The lever table
| Lever (`BALL.two.own1`) | Pinned by | Where it acts |
|---|---|---|
| the play itself (on when `tag` is there) | nothing | after the out at first he made himself, a man forced off first, a third out still wanted. Leaves his hand after the turn every man has at a bag (`pivot` less his release, the same spread); thrown only if the ball is no more than .25 s late (the relay's own rule) |
| `tag`, s | second out of 100 balls he takes himself: 30.3 | added to the ball's arrival at second |
| `choose` (rule) | nothing | under two outs. If second passes his bar and he can step on first in time, he takes the one he believes likelier to make two (each play's known times, no spread, its flat chances). If only one's out passes, that one. If neither passes, the one with the larger margin |
| `bar` [at, per 10 ft], spread .3 kept | second first of 100: under 15 ft 44, 15 to 30 ft 60, 30 to 45 ft 45 | replaces .45 for a force at second |
| `late`, s | two of 100 second-first balls: 46.1 | added when the man at second lets go, after HIS throw only. Where the man covering first arrives later than the ball, part of it is hidden |

Everything else stays. No wild throw on the new throw (it would need an error on a groundout, which the checker forbids): said, not built. With men also on second or third, home and third are chosen as today.

## The paper
`t13` played with a recorder (no draw) that writes every time each play needs. Each of his balls (first only, under two outs, launch under 9.5, no catches in the air) is replayed as chances: the bar's spread and the turn's spread by a grid, the close play by the game's own curve. **Check first:** the paper at `t13`'s levers must give `t13`'s played kinds within two counting errors; if not, the replay is mended before anything is fitted.
- **Forms:** (i) flat, one number; (ii) `at` + per 10 ft of the throw; (iii) `at` + per 10 ft from his own bag. All four (three) levers fitted together to the five pinned rows, each over its own error (the larger of counting and the years' spread, both sides).
- **The choice:** the least (misfit + 2 for each number in the form). No row but the five is used. If two are within 1, the fewer numbers.
- **Round two** only if a pinned row, played, is past two errors on pooled balls. Then refitted on the paper from `t14`'s own record, whole, not by cell.

## Each reading's rule
Real = past two errors of the two sides. Pinned rows say only that the fit took; the unfitted rows of the brief are the test. Guards = past two errors of the arm less `t13`, and larger than the null pair's (`t13n`, `BALL.nil`) own shift. MLB with its years beside each. Runs read only. Proof line first in every reader.

## Told beforehand (mine)
1. The form that wins is (iii), by his own bag: 6 in 10.
2. The five pinned rows within one error each on paper: 4 in 10. The likeliest miss: 30 to 45 ft stays low.
3. The fitted tag is over .12 s (the game's tag elsewhere): 7 in 10.
4. His double plays played, unfitted, within two errors of 33.9: 6 in 10.
5. Second out of 100 taken himself by speed: the slope is there but flatter than 16, 33, 47: 6 in 10.
6. The feed to the man covering first stays above 5.6, past two errors: 6 in 10.
