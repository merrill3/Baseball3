# 7b2q9, the man on second on a grounder: the build sheet
**For a session that has read nothing else.** You add one lever to `js/`, `BALL.second`, off by default (`null`), and one hidden runner trait, Daring. *You aren't asked to choose a number.* (Dec 29, 2026. Report: `state.md` 646. It builds only when the architect says so.)

## In plain words
Today a man on second who isn't forced runs a sum on every grounder: can he beat a throw to third? So he holds behind the ball, where MLB's man always goes, and is hardly ever put out. With the lever:
- **He goes by where the ball is hit:** seldom toward third, nearly always up the middle and behind him. His legs and his Baserunning count a little; **his own Daring counts most.**
- **At short he also reads the ball:** less often when it will be there well ahead of him.
- **The infielder looks at him sometimes,** and then asks for a margin that varies from play to play.

## 🚩 The known miss, and what stays wrong inside totals that come right
1. **The infielder's throw to third that fails: ours 13.7 a league-season (error 2.5), MLB's 7.2 by the scorer's count (error 1.8), true value 7 to about 17** (643). Read, not gated (the owner's "Yup", as the architect read it; 644b). **Nobody tunes at it.**
2. **And it comes from the wrong hands:** short 10.4 a season (MLB 2.7), the pitcher .8 (MLB 3.4).
3. **The pitcher's balls:** to his right side of second base he goes on 61 of 100 (MLB 73), on the other 78 (MLB 74). They cancel in the pitcher's total (70, MLB 73).
4. **Second and third, one out:** he holds on 52 of 100, MLB's on 32. That's the man on third, not this rule.

## The patch: `sheetpatch.py` holds every old and new line
It was made against `js/` at docs version 598. It stops with an assert if a line has moved. Try it on a copy first: `python3 -I sheetpatch.py COPY`.

| File | What |
|---|---|
| `tune.js`, `BALL` | `second: null`, with its words explained |
| `tune.js`, `RUN` | **`daring: undefined`, the same shape as `PIT.usual`. 🚩 Without this line Daring is silently nothing:** `B3.tune.inputs` hands a game only the names listed there. *I fell in: the game ran, passed its checks, and every runner had none.* |
| `ratings.js`, `hooks` | `if (T.BALL.second) run.daring = hiddenZ(drawId(player), 'daring')`. **Only with the lever on:** always there, two tests fail (`anchor`, `ratings`), because a player's inputs change with the lever off |
| `ball.js`, `groundBall`, the runners' plan | with the lever, the man on second goes at `goThird`'s chance (if third is open or the man there is going home) |
| `ball.js`, `askAt` | with the lever, whether this fielder looks at him, and the margin he asks |
| `ball.js`, before `runTime` | `goThird`, `knots` |

**The values** (`arms/second3-js.json` is the whole arm; `BALL.second` in it):
```
KI -40 -32.5 -26 -19 -11 -3 5 20 36 | I -1.456 -1.498 -.692 -.129 1.262 3.735 3.76 4.416 4.603 | turn -2.68 -.46 .15 .34 .01 -.03 -.25 -3.09 .06
KP -35 -11 0 11 20 35 | P 1.399 1.567 .445 .166 1.316 3.449
v .132  br .106  own .856  clock -1.15 | look P .135 C .135 1B .02 2B .022 3B .317 SS .242  hole .513  cut -15  ask .12  sd .551
```
*All read from MLB's plays (642), but `turn`: it keeps short's share by direction where it was when the clock came in (643). Short has hardly a ball at `turn`'s first and eighth knots, so those two are loose.*

## Daring: how it's drawn and where it lives
- **One draw a player, a normal z** (cut at 3), from his id and his league's tag, as his other hidden ways are (`steady`, `loft`, `highLow`). It never changes with age, season or club.
- **Nothing new is saved:** the id and the tag already are. An old save gets it too.
- **It lives in his running inputs (`run.daring`), not among his ratings.** No screen, no Reference entry and no price shows it.
- **Over two leagues of 600 hitters** (`out/daring.txt`): sd 1.02 and .94; correlation with Speed, Baserunning and two other hidden draws .06 or less; the same id in two leagues, .00.
- **Not in here:** the 1 to 99 figure, the Reference entry and the price it needs if ratings are ever shown (owner's choice, DESIGN.md section 10). *Left for the build or for 7b2z, which reads whether one Daring serves other plays.*
- **The played arms drew it another way** (from id, speed and Baserunning): fine for a season, wrong for a franchise, where it would change as he ages.

## Checks: `node tools/gametest.js`, 1000 games
| | seed 7 | seed 8 |
|---|---|---|
| Lever off, no levers at all | `7aa3cff8` | `7bb6f478` |
| Lever off, the working arm (`hbfw`) | `8044a012` | `dc3a3d83` |
| **Lever on (`arms/second3-js.json`)** | **`39096a04`** | **`5010a477`** |
| *Lever on, Daring 0 (`second3s-js.json`)* | `6b00f59a` | `61f7385b` |
| *Proof only: `scratchdraw`, the played arm's own checksums* | `c770531a` | `ef268d36` |
- **If the lever-on numbers don't match, look at `RUN.daring` first** (nobody had any: `622eca19` on seed 7, and Daring 0's `61f7385b` on seed 8). A test should ask that with the lever on `inputs(p).run.daring` is a number and not 0, and with it off isn't there.
- `gametest`'s teams all carry the same ids, so all have the same nine Darings: it can't show the spread. Seasons do.
- **`node tools/test.js` on the patched copy, lever off: all 412 pass.**
- After the build: one season on build seed 651 to see that short's slope is near -1.15 and nothing else moved. **Not a new judgment.**

## What it leaves out
- Rundowns: none in our game (MLB 51 outs in three seasons with second alone).
- Third base stands empty when the third baseman has the ball.
- The man on third (outside question 19).
- One out against none, the score and the inning: MLB's man goes 5.5 of 100 more with one out.
