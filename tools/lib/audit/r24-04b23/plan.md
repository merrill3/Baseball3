# 4b23: out in front, and contact refitted: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 516.*

## Part 1, the cause on MLB's own swings (349,678 balls in play with bat tracking, 2024 to 2026)
**One thing: where along the bat the ball is met.** Turn Savant's meeting point (inches to the side and out front) by the bat's own direction and it reads as inches along the bat from the body.
- Early, the bat has turned past the ball, so the ball is met nearer its end: 41 in on fastballs met farthest out front (tenth), 49 on breaking and slow ones; 30 to 37 on the deepest fifth.
- **Past about 44 in a ball loses speed, on one curve for every type and every depth** (share of the collision's speed kept: .93 at 34 to 40, .92 at 42, .88 at 45, .82 at 48, .76 at 51, .72 past 55; the handle's side .90 at 30, .85 at 26, .76 under 24).
- **Past the same place the bat passes over the ball and varies more:** the miss's middle falls .1 to 1 in, its spread grows from .85 to 1.1 in, again alike for every type. That is the low launch.
- Not the cause: bat speed (as fast or faster), two strikes (fewer out front), height. The bat's angle goes on rising (15 to 19 degrees), as ours.
- **Fastballs differ only because the pitch is nearer the body and met less far out,** as the brief asks.
- The place: 36.3 + .63 x (depth - 30) - 9.5 x feet inside - .8 x feet above 2.4, left spread 6.0 in (`curve.py`). The same within .07 an inch for each kind.
- **Our depths are already MLB's in inches, type by type** (middles within 1 in, `depths.py`). So nothing about what hitters expect is needed.
