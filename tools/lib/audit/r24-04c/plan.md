# 4c: paper first (Dec 27, 2026). MLB 2024 and 2025 for the fit, 2026 read apart; ours 104 to 107
**Part 1: where the edge sits** (`split.py`: the hitters held, one part after another taken from the opposite hand; wOBA points)
| | Types, counts | Place | Swings, called | Misses, fouls | Exit speed | Launch, direction | Rest of contact | All (as counted) |
|---|---|---|---|---|---|---|---|---|
| Left-handed hitters, 2024-25 | +13.4 | +8.5 | -1.2 | +5.3 | **+10.8** | +3.6 | -4.3 | +36 (+44) |
| ... 2026 | +10.9 | +6.0 | -2.0 | +2.6 | **+8.6** | +5.3 | -.5 | +31 (+42) |
| ... ours | -2.1 | +.4 | +1.9 | +5.3 | +.6 | -1.1 | +1.1 | +6 (+7) |
| Right-handed, 2024-25 | +4.7 | +4.3 | +1.8 | +.9 | +.1 | +4.2 | -1.4 | +15 (+18) |
| ... 2026 | +4.1 | +4.0 | +2.8 | +1.3 | +3.4 | +3.3 | -2.7 | +16 (+25) |
| ... ours | -2.8 | +2.2 | +1.0 | +3.6 | +.1 | +.8 | -.8 | +4 (+5) |
1. **"Types" is contact in disguise:** ours has the same mix, but a same-handed sinker or sweeper isn't worth less when hit. So nearly all that is missing is contact and place.
2. **Contact, same type, place and strikes** (`contact.py`): against the same hand the *swing is slower* (1.27 mph left, .35 right), at every direction of the bat (`more.txt`), so it isn't timing; sinkers leave 12 and 7 degrees lower. `why.py`: of a left-handed hitter's 2.4 mph of exit speed, pitch speed is .2, bat speed 1.0, launch .3; **about 1.0 is left** (squared up less, nothing Savant records says why). Right-handed hitters: .5, all explained.
3. **Not one thing.** If it were where the ball comes from (`path.py`: the angle it crosses at), pitchers of one hand would show it too: they do for misses (+1.8 points a degree, same hand, left and right alike) and a little for bat speed (-.28, -.14), but sinkers cross least and differ most.
4. **Left less right is one offset on everything:** half the sum of the two edges is the hand (bat speed .8 mph, misses 2.4 points), half the difference is *left-handed pitchers*: hitters of both hands swing .46 mph slower at them and miss 1.0 more, though they throw 1.7 mph slower. Likely because hitters see few of them (*a reading*).
5. **Walks are place** (`zone.py`): types and counts alike, balls by place 34.2 (left on left), 35.9, 35.6 against the opposite hand, 35.5 (right on right); ours 35.1, 34.6, 34.7, 34.8. Ours put too many cutters, sliders and four-seamers to the opposite hand in the zone.
6. **Misses:** ours are right in all, wrong by type: sweepers 9.6 and 6.1 points (MLB 3.6, -.5), four-seamers .7 and .5 (2.6, 1.9), changeups 3.2 and 3.6 (12.0, 5.1).
7. **Survivors** (`survive4c.py`): left-handed hitters who face left-handers least +66 ± 7, middle +45, most +36; right-handed +35, +13, +17. So MLB's +43.5 and +19.3 are if anything small. Exit speed in Triple-A +3.2 ± .7 and +1.2 ± .6 (MLB +3.5, +1.0). Target: MLB's own numbers.

**Part 2: the levers** (`PLATOON.hand`, null: off; `PLATOON.recognition` and `contactSd` go to 0 with it). `shadow.js` throws every swing of seasons 104 to 107 again with one lever moved; `fit.py` solves MLB's gaps in bat speed, exit speed, launch and misses by type (2024-25). No wOBA, homer or strikeout is fitted. Walks: one number for the pitcher's scatter (5 % wider to the opposite hand), read off balls by place and walks.
**What fell out:** with the bat's speed and where it passes over the ball right, a mishit's price needs only one small number, and that one only for left-handed hitters (their 1.0 mph nothing explains).
**Told for H1 on 104 to 107** (left / right, opposite less same): wOBA +36 / +15; on contact +38 / +13; strikeouts -2.4 / -1.2; walks +1.9 / +1.5; homers +.9 / +.2; exit speed by type within 1.2 mph of MLB's; runs 4.45, homers 1.13, strikeouts 22.4, walks 8.2.
**H1 played (104 to 107):** wOBA +38.5 / **+8.2**, on contact **+31.9 / +2.9**, strikeouts -2.9 / -.4, walks +2.3 / +1.6, homers +1.0 / +.3; walks 8.44 a hundred. *Why contact fell short* (`conval.py`): in MLB the opposite hand brings more balls at 8 to 32 degrees (+3.3 and +1.8 points) without more pop-ups; H1 only lifted them, four-seamers most of all (a sinker's lift leaked onto them, for a pitch is read by its movement), and right-handed hitters lost 16 points on four-seamers.
**Second and last try, H2** (`arms/h2.json`): the price of a mishit goes; in its place a ball is met nearer the bat's center (`meet`, 13 % less spread). Fitted to ground balls and 8 to 32 degrees too, corrected once on paper; the pitcher's scatter 4.5 %. (`arms/h1.json` runs on the commit before.)
**Told for 104 to 107:** wOBA +40 / +14; on contact +38 / +11; strikeouts -2.7 / -.8; walks +2.0 / +1.4; homers +1.0 / +.3; ground balls and 8 to 32 degrees within a point of MLB's; walks 8.4, strikeouts 22.4, homers 1.12.
