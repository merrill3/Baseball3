# 7b2f36 (705): plan, written before any season row is read
**Count:** first only taken, under two outs, launch under 10, no bunts, no fouls, high parks out; balls caught in the air out of both sides at every speed (704's flag). MLB 2024 to 2026, ours 631 to 634. An error is the larger of the binomial one and the years' (seasons') spread. "Past two errors" joins both sides' errors.

## Part 0: each reading's rule
- **Place:** ours is put on MLB's 15 ft squares with the same even scatter inside the square as MLB's has (`d2` in `lib31.py`; the same seed). Bands: under 30 ft, 30 to 45 ft from second. A ball is the man's who had it (`end`).
- **Gone:** an out at second, or a fielder's choice; a throwing error isn't gone on either side (as 700 to 704).
- **Himself:** MLB: the out at second with one man named (force) or two (double play), by a count of position words; ours: the ball carried. A gone ball with no out there counts as a feed for MLB (the words can't say): so MLB's "himself" is a floor.
- **Out at second of 100 gone each way:** MLB's by himself is 100 by that rule, so only the feed's is read.
- **Third at his own bag** (first and second taken, under two outs, ball under 30 ft from third): MLB "out at 3rd" in the words with an out made, and how many of those alone; ours: chose third, carried. Read only.

## Part 1: the levers, where each acts (read whole: `groundBall`, `copy36.sh`)
| Lever | The one measure that pins it | Where it acts |
|---|---|---|
| `two.near` {} (the rule, no number): the quicker of the carry and the feed (the feed waits for the cover man) | nothing | second and short, ball exactly inside 22 ft of second, the man on first forced; the ball's arrival there; then his choice (sooner = gone more), the race, who pivots, and the fed ball's own failure (`fail`, 4.5 of 100) and wild throw, which a carry doesn't have |
| (a) `near.flip`: least seconds from having it to letting go | the four rows: gone of 100 under 30 ft, second and short, under 75 and 75 up | the feed's time only; not the carry's. It moves him from feed to carry, and both the choice and the race |
| (b) `near.floor`: least seconds he asks over the runner | the same | the choice only; fed or carried alike |
| (c) `near.keep`: share of his speed toward second kept at the start of a carry | the same | the carry's time only. **It can only make the ball sooner, so gone can only go up**: if the rule alone overshoots, (c) can't win |
- The code agrees with 704: under 22 ft always the carry, standing start, no hand-over time; the feed from 22 ft up asks .3 s at least. Nothing here conflicts with the brief's table. Scope I chose: second only (third at third, and the pitcher, first and third near second, stay as they are); with two outs too (choice there by the larger margin), read only.
- A carried ball starts from his feet and the 22 ft from the ball's place; `recorder S36` gives both times for every such ball, lever or not.

## Forms and the choice
Each ball of `t10` and its null twin `t10n` (one more draw a ground ball) is replayed: new arrival, new "seen" margin, gone if over his bar. One number for each form by the least sum of squared misses, in errors, over the four rows. The form with the least misfit wins; within 1.0 of each other, (a) wins (its floor is already in the code). If the winner's number sits at the end of its range, I say so. The share he takes himself is not looked at in the choice; it's printed after it.
Range: flip .3 to 2.0 s; floor 0 to 1.5 s; keep 0 to 1.
Then `t11` is played once. A second round only if a pinned row is past two errors on `t11`.

## Told beforehand (mine)
1. The rule alone overshoots short under 75 (gone over 78 near) and (c) is last: 4 in 5.
2. (a) wins over (b): 1 in 2.
3. Its number is between .6 and 1.1 s: 1 in 2.
4. All four pinned rows within two errors after one round: 1 in 2.
5. Second's share taken himself on `t10` near the bag is already too high (ours 100 inside 22 ft): 9 in 10; on `t11` within 10 of MLB: 2 in 5.
6. Out at second of 100 gone under 30 ft falls by 1 to 3 (more feeds, which can fail) and nears MLB's: 3 in 5.
7. The runner's slopes stay inside the null pair's shift: 4 in 5.
