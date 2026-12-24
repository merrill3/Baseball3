# What a player is: the shared rules for the engine and the art

*Dec 23, 2026. The owner: "It does need discussing instead of just defaults and guesswork", and a worry that the art "will drift or not follow concrete rules that are needed but we havent built yet". One page both architects follow. The ratings architect keeps it; either may ask for a change; nobody fills an open line below with a guess.*

## 1. Rules that hold now
1. **The engine decides what happens; the art shows it.** The ball leaves where the engine releases it and is hit where, how hard and in the direction the engine says. When a pose can't fit, looks give way, never the result.
2. **No number in the game comes from a drawing.** Joint limits keep pictures possible. They say nothing about injuries, speed or skill (`state.md` 468b).
3. **A trait the engine has is read from the engine,** never drawn again on the art side.
4. **A trait only the art has** (stance, habits, looks) comes from the player's id, so it's the same every time. It is marked "art only" in the table until the owner decides more.
5. **MLB's spread for every dial,** with its source and seasons; a dial with no source says "by eye".
6. **A new trait, or a link between a trait and results, is the owner's to decide,** after a talk. Until then it isn't built on either side.
7. **The web is no reason to simplify** the engine or the art (owner's choice, Dec 23). Size and speed are measured on a phone; when something good doesn't fit, the owner hears it before anything is cut.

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
| How hard this swing is (its bat speed against the batter's own average) | engine, swing by swing (`SWING.batSd` 3.8 mph) | in the game; the art follows it, never draws its own (the owner's question, Dec 23) |
| How hard this pitch is thrown (its speed against the pitcher's usual) | engine | **not built:** pitches vary by 0.7 mph at random (`speedSd`), no effort behind it; comes with the injury pass, after R (`state.md` 468a). The art shows nothing until then |
| Arm stress | neither | **not decided** (open question 4); if ever built, an engine estimate from the pitcher's usual speed and how far above it a pitch is, never read off the drawing, never a simulation (468b) |
| Injury proneness | engine, hidden | in the game; tied to nothing seen |

## 3. Open, for the talks with the owner (in this order)
1. ~~Does how a player moves change results, or only show them?~~ **Answered (owner's choice, Dec 23): "I wanna do C"**: it only shows who they are, unless real data proves an effect; and only "if it was [not] destructive to game mechanics and realism". See section 4.
2. **May a player change how they move** (a new stance, a lower arm slot), and what does it cost? With the talk on adjusting, before R's step 8.
3. **Do height and build become real traits** that a player page shows and other things follow (release height, reach)?
4. **What hints of injury does the player see** beyond a drop in speed? With the bullpen and injury pass, after R. The owner (Dec 23): "im curious if we can make the batter and pitcher animations relate with engine stuff like how hard the bat is swung and how much torque is applied to the elbow when throwing". Between pitchers, speed says little about elbow torque (R2 0.08) and within one pitcher nearly everything (0.96; Slowik 2019, from a search summary, paper not opened): so it could only ever be told against a pitcher's own usual.

*For each talk the architect brings what MLB's data can and can't say first.* Known so far: arm angle, extension, release point, bat speed, attack angle, swing length, tilt, contact depth and stance are measured in public data; arm path, leg lift, tempo and joint load are not. **Stance and results, MLB 2026** (the graphics architect's read, 209 batter-sides, not re-run here): width and openness are close to unrelated to bat speed (r 0.05), attack angle and tilt (0.08 or less). That is between hitters; it doesn't say what one hitter gains by changing a stance.

## 4. How a way of moving earns an effect (the owner chose C, Dec 23; the bar is Claude's default)
All of these, in order; until then it is for show:
1. **It is measured** for real players in public data, over several seasons.
2. **The same player changed it and the results moved with it.** Comparing different players isn't enough. The rules are written before the result.
3. **It clears three standard errors, and shows again** in seasons that weren't used to find it.
4. **It has a price.** A change that is only good would be made by everyone.
5. **A trial in a scratch copy leaves the league as MLB's.**
6. **The owner says yes** to it as a feature.

**Can be tested:** stance (width, openness, place in the box; 2023 on), arm angle, extension, release height, attack angle, tilt, swing length. **Can't be, with public data:** leg kick, tempo, arm path, the finish. Those stay for show.

**First test: the stance** (*measured*, MLB 2023-26, `tools/lib/audit/r24arch/stance/`; 491 pairs of seasons, 224 hitters with 150+ swings in both):
| For a typical change | Bat speed, mph | Whiffs, points | Exit speed | Expected wOBA, points |
|---|---|---|---|---|
| 2.7 in wider | -0.17 +- 0.12 | -0.38 +- 0.29 | -0.05 +- 0.14 | -0.7 +- 3.0 |
| 5.3 degrees (openness) | +0.14 +- 0.11 | -0.25 +- 0.31 | 0.00 +- 0.16 | -0.6 +- 2.5 |
| 1.7 in, place in the box | +0.07 +- 0.11 | -0.02 +- 0.27 | -0.03 +- 0.15 | +0.5 +- 2.4 |
| 1.1 in, distance off the plate | +0.01 +- 0.09 | -0.05 +- 0.27 | +0.13 +- 0.14 | +1.8 +- 2.3 |

**Nothing clears the bar, so the stance is for show.** The nearest is width (2.8 and 2.6 standard errors): a wider stance goes with a little less bat speed and a few fewer whiffs, a trade that makes baseball sense and has a price. Worth asking again when 2027 is in. Results as a whole (expected wOBA) don't move. *Limits:* hitters change for reasons, often after a bad year; the site lists about 240 hitter-sides a season.

**Second test: does it help some hitters and hurt others?** (Dec 24; the owner's question: "Stance changes may help or worsen the player, although that'll prolly even out across the entire mlb". The first test read the average only, within each hitter, so it couldn't see this.) The same 491 pairs; `stance/spread.py`, rules written before the result. If a stance matters player by player, results must jump about more for those who changed more:
| | A typical change helps or hurts one hitter by about | Standard errors | Could be as large as |
|---|---|---|---|
| Bat speed, mph | 0.44 | 2.4 | 0.60 |
| Whiffs, points | 1.0 | 2.6 | 1.4 |
| Attack angle, degrees | 0.6 | 2.3 | 0.9 |
| Exit speed, mph | 0.4 | 1.7 | 0.6 |
| Expected wOBA, points | nothing seen | -0.5 | 6 |

**So the owner's idea has some support, short of the bar** (3 standard errors, and shown again in other seasons): four of five lean the same way, at a small size. *Limits:* those who move their feet may be changing other things too, or be hurt, which would look the same.
