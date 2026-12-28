# Build sheet: the infield's choice on a grounder with a force, `BALL.two.pick` (state.md 623, 623a, 628)
**In plain words:** with fewer than two out, an infielder goes for two at second. He goes to third only when he can step on the bag himself. The pitcher and the first baseman throw to second only with time to spare. Home, with the bases full, is for when the run matters, and never without a real chance of the out.
**Off by default (`pick: null`): the game as it is, and no draw.** Built after the three words' build; it touches `groundBall` only, they touch `hit` only.

## `tune.js`: one key more in `BALL.two`
```
two: { feed: 0.253, run: 0.55, pivot: 0.717, wide: 0.0091, sd: 0.3035, pick: null },
```
The value it is judged with (`arms/hbf.json`):
```
{ home: 0.6, late: 0.55, homeSd: 0.6, at: { P: [1.0, 0.4], '1B': [0.45, 0.3] } }
```
| Number | What it is | Measured (MLB 24-25; 2026) |
|---|---|---|
| `at.P` | seconds to spare the pitcher asks at second, and his spread | 1.00, .40; .90, .40 |
| `at['1B']` | the first baseman's | .45, .30; .45, .30 |
| `home`, `homeSd` | asked at home, bases full, and the spread | .60, .60 (all years; few plays) |
| `late` | less asked at home from the 7th on, within a run | .05 against .60 (all years, 198 plays) |
| everyone else at second | stays `leadMargin`'s .12 | .05; .10 |

*Spreads are at most that: they hold the reader's blur. Why the pitcher and first baseman ask more is a guess (they have to turn).*

## `ball.js`, `groundBall`: one line becomes these (`build100.py` holds both)
Old:
```
for (const o of options) if (o.margin > (B.leadMargin !== undefined ? B.leadMargin : 0.12) && (choice === first || o.b > choice.b)) choice = o;
```
New:
```
const PK = W.pick, base0 = B.leadMargin !== undefined ? B.leadMargin : 0.12;
const close = PK && g.inning >= 7 && Math.abs(g.score[0] - g.score[1]) <= 1;
const askAt = (o) => {
  if (!PK || !o.force) return base0;
  if (o.b === 3) return carries(3) ? base0 : Infinity;
  if (o.b === 4) return Math.max(base0, PK.home - (close ? PK.late : 0) + PK.homeSd * g.rng.normal(0, 1));
  const x = PK.at[fd.pos];
  return x ? x[0] + x[1] * g.rng.normal(0, 1) : base0;
};
for (const o of options) if (o.margin > askAt(o) && (choice === first || o.b > choice.b)) choice = o;
```
- **The order of draws matters for the checksums:** one draw an option, in the options' order (home, third, second), taken even when home is already chosen; none at third, none for the other infielders at second.
- Two out, and a runner who isn't forced: untouched. `carries` is the code's own 22 ft.

## Proofs: `gametest.js 1000 SEED`, every rule check passed, on a clean copy without a recorder
| | seed 7 | seed 8 |
|---|---|---|
| lever off | `7aa3cff8` | |
| `hb10`; `hb15` (no `pick`) | `929c1c8b`; `e53d1a7f` | ; `6e11bc86` |
| **`hbf`** | **`d6d13505`** | **`b2d7bfc8`** |

Seasons 619 to 622, file for file: `out/hashes.txt` (`.run`, `.hit`; `.gb` needs `../r24-07b2q/rec623.js` and `build98.py`).

**Where it acts** (four seasons, a team-game; 1.38 such plays): third refused .115 (short half of them), home refused .016, second refused by the pitcher .026, by the first baseman .024; 13 plays in 26,850 otherwise. In all .182.
**Unit tests:** short with time at third and second goes to second; the third baseman within 22 ft of the bag goes to third; the pitcher with .5 s at second takes first (spread 0); home never under .12 (spread 5, many draws); two out unchanged; `pick: null` draws nothing.

## Gates (623a), four scratch seasons
All pass but one. 🚩 **First and third, the first out at home: MLB 12.2, ours .6 (within 6): it can't pass.** The runner on third isn't forced, so `pick` never acts there. Needs the architect's ruling before the verdict.
**Thin:** hits with the bases full, 26.9 against 29.8 (within 3): .1 of room; `hb15` without the choice reads 26.6 and 28.4.

## What the builder must not do
Move a number. Let anyone throw to third. Drop the floor at home. Make the infield come in.
