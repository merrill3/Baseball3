# What a player is: the shared rules for the engine and the art

*Dec 23, 2026. The owner: "It does need discussing instead of just defaults and guesswork", and a worry that the art "will drift or not follow concrete rules that are needed but we havent built yet". One page both architects follow. The ratings architect keeps it; either may ask for a change; nobody fills an open line below with a guess.*

## 1. Rules that hold now
1. **The engine decides what happens; the art shows it.** The ball leaves where the engine releases it and is hit where, how hard and in the direction the engine says. When a pose can't fit, looks give way, never the result.
2. **No number in the game comes from a drawing.** Joint limits keep pictures possible. They say nothing about injuries, speed or skill (`state.md` 468b).
3. **A trait the engine has is read from the engine,** never drawn again on the art side.
4. **A trait only the art has** (stance, habits, looks) comes from the player's id, so it's the same every time. It is marked "art only" in the table until the owner decides more.
5. **MLB's spread for every dial,** with its source and seasons; a dial with no source says "by eye".
6. **A new trait, or a link between a trait and results, is the owner's to decide,** after a talk. Until then it isn't built on either side.

## 2. Who holds what
| Trait | Held by | State |
|---|---|---|
| Throwing hand, batting side | engine | in the game |
| Fastball speed, pitch speeds, spin | engine | in the game |
| Arm angle, release height and side, Extension | engine (`B3.tune.releaseOf`) | in the game; the art doesn't use Extension or release height yet |
| Bat speed; Swing Path (shown as attack angle) | engine | in the game, used by the art |
| Where and when the bat meets this ball (depth, direction) | engine, ball by ball | in the game; the art still has one spot for all |
| Stance: width, open or closed, place in the box, crouch, hands | art only | MLB's spread being fitted (card 2c) |
| Leg kick, stride, bat wrap | art only | by eye or small studies |
| One or two hands at the finish | art only | 70 % one-handed (owner's choice, Dec 23; size from a small 2019 study, 12 of 17) |
| Tempo of the swing, habits between pitches | art only | no source yet |
| Swing tilt and swing length | neither | measured by MLB; tilt goes with attack angle only at r 0.32, so Swing Path doesn't stand for it |
| Delivery: leg lift, tempo, arm path, how low, the finish | art only | not built; needs references (card 5) |
| Height, build, looks | art only | the engine has none |
| Injury proneness | engine, hidden | in the game; tied to nothing seen |

## 3. Open, for the talks with the owner (in this order)
1. **Does how a player moves change results, or only show them?** Asked Dec 23. Needed before the deliveries (card 5).
2. **May a player change how they move** (a new stance, a lower arm slot), and what does it cost? With the talk on adjusting, before R's step 8.
3. **Do height and build become real traits** that a player page shows and other things follow (release height, reach)?
4. **What hints of injury does the player see** beyond a drop in speed? With the bullpen and injury pass, after R.

*For each talk the architect brings what MLB's data can and can't say first.* Known so far: arm angle, extension, release point, bat speed, attack angle, swing length, tilt, contact depth and stance are measured in public data; arm path, leg lift, tempo and joint load are not. **Stance and results, MLB 2026** (the graphics architect's read, 209 batter-sides, not re-run here): width and openness are close to unrelated to bat speed (r 0.05), attack angle and tilt (0.08 or less). That is between hitters; it doesn't say what one hitter gains by changing a stance.
