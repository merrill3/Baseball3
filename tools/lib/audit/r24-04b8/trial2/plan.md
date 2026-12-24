# R2.4 step 4b8, the second trial: the plan, written before any fitting season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b8-types.md`, its last part. `js/` stays unchanged. Today = this branch's engine in a salted copy (41a7cf741c53); build = the same with `trial.patch` and a set of levers. Everything here is Claude's default unless it says otherwise. What isn't named stands as in the first trial's `../plan.md`.*

*Seasons used before this was pushed: today's engine only, on 104 to 115 (the baseline) and on 122 to 127 and 269 to 280 (the noise check). They are the stored seasons to the last value where stored ones exist. **No season of any build.***

## 1. The mechanism (`trial.patch`)
The first trial's patch, and one line in `pitch.js`: the share of a hitter's *where* spread is `SWING.twoStrike[0]` with two strikes, **`SWING.oneStrike` with one** (new; 1 is today), 1 with none. At 1 and 0.80 the patch changes nothing.

**Levers:** the first trial's 24 count numbers and 17 type numbers, `reach` by type, and these two shares.

## 2. The target, read from the raw pitches again
MLB 2024-25, misses a swing at like places, types and counts (`surfw.py`: the first trial's trees, on swings).

| Misses, points | No strikes | One | Two |
|---|---|---|---|
| Today's engine less MLB, 104 to 115 | -2.42 | +0.97 | +0.83 |
| 484b, by the reader's model, 6 seasons | -1.7 | +1.3 | +1.0 |

- **MLB holds still:** each season 2021 to 2026, less its own average, is within 0.2 points of the 2024-25 pattern. (2026's level is 2.6 points lower everywhere: its zone is another zone.) So 2024-25, as the swings.
- The pitcher's hand makes no difference to it (0.01 points).

**The reach check** (`fit2.py`): every swing now leaves its own mean, spread and reach, so its chance of a miss under other numbers is exact arithmetic, not an elasticity. With the first trial's swings, **all eight types' whiffs and all three strike counts land on MLB's at once:** `oneStrike` about 0.91, `twoStrike` about 0.72, `reach` 1 to 8 % lower than today. The brief's 0.77 mends only the two-strike part.

## 3. Where the brief needed a reading
| The brief | What I found | Reading |
|---|---|---|
| "MLB's lowest season less two standard errors" gives 1.75 for walks | MLB's lowest is 1.83 and one season's standard error 0.12, so that would be 1.60. 1.75 is 0.09 under | 1.75 as written. **For strikeouts the same step, 0.09, not 2 x 0.20: 4.53 less 0.09 is 4.44.** The tighter of the two |
| Strikeouts looking against 2025's 5.15 | the charter says never one season alone; the architect ruled this one | 5.15. The rule file gives no "MLB value" field for it, since the shared tool stops on one season |
| "85 % or more at 24 seasons on 104 to 115" | the tool prints a two-stage and a direct chance. From 12 seasons the two-stage one also counts their own luck; 484b's 85 % came from 24 seasons, and from 12 the same point read 62 % | **two-stage, the one the tool calls "decides".** It is the harder one |
| "Today's engine passes 90 % on every line" | each line alone; the charter asks it of the whole rule | each line alone judges; the whole is printed |
| The two-strike number moves | R2.2b set 0.80 so that whiffs fall 6.0 points with two strikes, MLB's number by another reading | the brief wins; the ladder's own line for it is read in the guards |

## 4. The rule: 260 lines (`rule.json`, written by `mkrule2.py` from the first trial's)
| Line | Was | Now | Why |
|---|---|---|---|
| `m mean` (new gate) | | at most 50 % of today's | the brief, change 1 |
| `m 0`, `m 1`, `m 2` (new gates) | | no farther than today by more than 0.36, 0.38, 0.39 points | two standard errors at 12 seasons a side with MLB's own, as the types' |
| `g walk spread` | today's ± 0.21 | 1.75 to 2.76 | change 2 |
| `g K% spread` | today's ± 0.38 | 4.44 to 5.88 | change 3: MLB's six seasons 5.00, 5.07, 4.89, 4.74, 4.53, 4.65; the top is today's 5.50 and its old room |
| `6 ground mean six` | no farther than today by 0.10 | by 0.12 | change 4 |
| `k looking` | MLB 5.24, no farther than today by 0.10 | MLB 5.15, the same room | change 5 |

**Nothing else moved:** `diff` of the two rule files shows these lines, the seeds, the folder and the printed lines (misses by strikes in points, and at 0-2, 1-2, 2-2, 3-2). Printed beside the judge, by script: called strikes by side of the plate, sinkers by the reader's method, whiffs by place.

## 5. The rule tested both ways (`check2.js`, `out/check-*.txt`)
**The noise check,** today's engine against itself on other seeds; none of this step's seasons are a build's:

| Line by line | 24 against 24 (66 seasons, 4b5's lines) | 12 against 12 (30 seasons, every line) |
|---|---|---|
| Changeups' run value | 50 % | 51 % |
| Splitters' run value | 82 % | 79 % |
| Ground balls, six types | **92 %** | 85 % |
| Relievers' four-seamers | 93 % | 90 % |
| Ground balls, eight types | 98 % | 87 % |
| Whiffs on sweepers | 98 % | 91 % |
| Every other line, the four new ones too | 99 % or more | 95 % or more |

- **At the judge's 24 seasons every line passes 90 % but two, and those are left out:** the run values of changeups and splitters. Both have next to no room on purpose (the first trial's brief: changeups must come back toward MLB), and this step moves both the right way by four times the noise or more.
- **Left out as well:** the five gates today's engine is meant to miss (`t1 mean`, `t2 mean`, `t3 mean`, `t3 sinkers`, `m mean`).
- This is the hard version: other seeds on each side. The judge plays the same seeds on both sides, which is quieter for some lines.
- All lines at once: 31 % at 24. Two lines make most of that.

**A bad build fails** (a stand-in for a good build: today's seasons with this step's own lines put where the first trial had them; the chance at 24 seasons):

| | Passes |
|---|---|
| A good build | 99 % |
| Today's engine | 0 % |
| Swings mended, misses by strikes not | 0 % |
| Misses by strikes a third mended | 0 % |
| Misses by strikes mended, swings by type not | 0 % |
| Overdone: two-strike misses 2.5 points under MLB; no-strike ones 3.3 over | 0 %, 0 % |
| Pitchers nearly alike in walks (1.6); 0.3 wider | 0 %, 0 % |
| The same in strikeouts (4.2); 0.5 wider | 1 %, 8 % |
| Ground balls worse, six types by 0.3; eight by 0.25 | 0 %, 0 % |
| Strikeouts looking 0.2 fewer; swinging 0.6 more; swinging 1 fewer | 0 %, 0 %, 0 % |
| Whiffs on sliders 1 point fewer; runs 0.25 more | 0 %, 0 % |

The shared tool's `lint` stops only on 4b5's old lines that rest on 2025's umpires alone, as it did for the first trial's rule.

## 6. Fitting: seeds 104 to 115, at most five rounds
1. **Round 1:** the first trial's swing numbers as they are; `reach` and the two shares by `fit2.py` on today's own swings, aimed at MLB's whiffs by type and by strikes.
2. **Each next round:** `fit2.py` on the seasons just played: swings by count and type as in the first trial (0-2 at MLB's, 1-2, 2-2 and 3-2 in the zone 0.2 to 0.3 points under it), then the ten whiff numbers. Rounds that hardly differ are pooled.
3. If a season line misses, or holds the chance down, the aims for whiffs move, inside their own lines. No other lever.

## 7. How a point is chosen
1. Only a point with **no line missed** and **85 % or more, two-stage, at 24 seasons** on 104 to 115.
2. The first round that has both is frozen, unless the same round shows a gate past 80 % of its limit. Between two that have both: the higher chance; within 3 points, the earlier.
3. If none has both after five rounds: no read. I say what holds it down.
4. `point.json` is pushed before the read. 305 to 328 once, both engines. No refit after.

## 8. Predictions, before any fitting season
- Misses by strikes: the average miss falls to under 30 % of today's: 85 %.
- `oneStrike` ends 0.88 to 0.93, `twoStrike` 0.70 to 0.75: 80 %.
- Strikeouts swinging 17.0 to 17.5 % of batters: 75 %. Looking 4.8 to 5.0: 80 %. **Together 21.95 to 22.4: 75 %.**
- Runs up 0 to 0.08: 70 %. Walks within 0.15 of today's: 80 %.
- Walk spread 2.35 to 2.5, strikeout spread 5.2 to 5.6: 80 % each.
- Swings by type stay as the first trial left them, t1 to t3 under a quarter of today's: 85 %.
- The tightest lines: whiffs on splitters, whiffs on sinkers, zone % behind for cutters, swings at 1-2 in the zone.
- Some round reaches 85 %: **55 %.** If frozen, the read passes: **80 %.**
- In the guards, the ladder's two-strike whiff line moves out of its band: 70 %.

## Rounds (written as they were played)
**Round 1** (`out/r1.txt`). **Misses by strikes are at MLB's:** -0.2, 0.0 and +0.2 points, 11 % of today's miss. Swings by type 14, 12 and 11 %. Strikeouts 4.86 looking, 17.34 swinging, 22.20 together. **But five lines missed,** and all but one are contact: runs 4.63 (limit 4.62), BABIP 0.2988 (0.2960), run value of four-seamers 0.43 (0.33) and cutters 0.10 (0.07); whiffs on splitters 35.35 (35.31).

🚩 **Why: the brief's two rules pull against each other.** "No strikes stays at 1; `reach` holds the level" and "nothing else may move: not contact" can't both hold for a full mend. A miss depends on a hitter's spread *over* the bat's reach, so the same misses can be had with a longer or a shorter reach. With no strikes fixed at 1, only a shorter one is left (6 % on average), and **a shorter reach makes every mishit smaller:** pop-ups 11.2 to 9.5 % of balls in play, liners 21.1 to 22.3, BABIP up at every strike count alike, with no strikes too (`out/contact.txt`; MLB 0.291, 0.291, 0.287, today 0.292, 0.290, 0.289). Over seven rounds, both trials (`slopes.py`): **1 % less reach is +0.0012 of BABIP, +0.026 runs, and +0.03 of four-seamers' run value.**

**What the brief's levers can reach** (`search2.py`, all ten whiff numbers at once): 57 % on the lines it knows, held between whiffs on four-seamers (floor), the run values of four-seamers and cutters (ceiling) and misses by strikes (43 % of today's, limit 50). **With a share for no strikes too (about 1.06) it finds 87 %,** and misses by strikes at MLB's. The brief says that number stays at 1, so **I don't take it: no point with it can be frozen.** It goes to the architect.

**Round 2:** the best point of the brief's own levers. The one trade they still have: four-seamers' and cutters' chases mended by about two thirds, not all (their lean 0.035 and 0.025 ft less), which gives their run value back; t1 stays far inside its gate. Expected: misses by strikes 42 %, BABIP +0.004, four-seamers' run value 0.25 to 0.30, chance 40 to 65 %.

**Round 2.** The arithmetic held: misses by strikes 42.2 % of today's (expected 42.3), BABIP +0.0040, four-seamers' run value 0.29. **Three lines missed:** strikeouts looking 4.60 (floor 4.69), swings off the zone at 3-2 1.41 (limit 1.00), whiffs on splitters 35.95 (35.31). Chance 0 %. The first two come from my own trade: leaving four-seamers' and cutters' chases partly unmended took called strikes away, and gave back almost no run value (what `slopes.py` has for no change of reach stays +0.146). **The trade is dropped.** The splitters came from working on two seasons only.

**The brief's levers again,** on all 12 seasons, chases fully mended (`out/search-brief.txt`): **39 % at best** on the lines the search knows. It has to pay for every line with another:
- four-seamers' run value (ceiling 0.33) wants a longer reach;
- four-seamers' whiffs (floor 21.17) want a shorter one, or larger shares with one and two strikes;
- misses by strikes (half of today's) want smaller shares and a shorter reach.

**Round 3** plays that point. I expect it to miss 0 to 2 lines and to read 20 to 50 %.

**Round 4 is a diagnostic, not a candidate** (`diagnostic.patch`, arm `d4`): the same with a share for no strikes, 1.05. The brief fixes that number at 1, so **this point can't be frozen or read on 305 to 328, whatever it says.** It counts as one of the five rounds. It is there so that "the lever that would move it" is played and not only worked out. I expect no line missed, and 70 to 90 %.

**Round 3** (`out/r3.txt`): **two lines missed,** four-seamers' run value 0.350 (0.331) and cutters' 0.087 (0.074). Misses by strikes 47.8 % of today's, 2 points inside the gate. Chance at 24 seasons **9 %**. I expected 20 to 50 %.

**The search from round 3's own seasons** (`out/search-brief-r3.txt`): 35 % at best on the lines it knows. With the contact lines' starting points moved either way inside what the rounds showed, 26 and 62 %. The real chance is lower, since the other lines count too. **So no point of the brief's levers gets to 85 %, and the fifth round isn't played.**

**Round 4, the diagnostic** (`out/d4.txt`): **no line missed,** misses by strikes 28.9 % of today's, BABIP 0.2921, runs 4.46. Chance at 24 seasons **83.6 %**, held by the run value of sliders (86 % alone). Not frozen, not read.

**Stopped here, as the brief says: no frozen point, no read, no guards. Seeds 305 to 328 are unplayed.**
