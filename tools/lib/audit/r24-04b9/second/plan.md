# R2.4 step 4b9, the second trial: the plan and my predictions, written before any season with the new numbers

*Dec 24, 2026 (UTC). The brief is the last part of `docs/overhaul/r24/04b9-place.md`. `js/` stays unchanged. I had read 490 to 491a and the reader's files; I had played nothing. Everything here is Claude's default unless it says otherwise.*

## The try
`try.json`: the reader's mend c with four-seamers' `lift` 6.2 (was 6). Against the first trial's point: `fairShare.one` 0.989, `oneStrike` 1.0534 to 1.0581, `FF.lift` +0.2. The copy is today's engine with `trial.patch` and `reader/one.patch`.

## How I read the four conditions (before a season)
All from the 24 seasons 329 to 352, `try` against the stored `jhead`, with `rule2.json` (the first trial's rule; only the seeds changed, `mkrule2.py`).
1. **No line missed:** `rule.js judge --trial`.
2. **Strikeouts 21.95 or more:** the line `k together`, not rounded up (21.949 fails).
3. **Looking at most 0.08 under today:** the line `k looking`, today's less the try's on the same seeds, not rounded (0.081 fails).
4. **At least 75 %:** `rule.js chance`, "judge of 24, two-stage (decides)", 30,000 draws, seed 1. Not rounded (74.9 fails).

I wrote this reading down because 0.01 decided the first read.

## What I'd do if the check fails
- Only looking stops it: stop, by the brief.
- Otherwise one mend, with the numbers already named, fitted on 104 to 127 and 329 to 352, then 401 to 424 once.

## Predictions
| | |
|---|---|
| Strikeouts on 329 to 352 | 21.91 (21.83 to 22.00): the point's 21.79 and the 0.12 the reader saw |
| Looking, less today | -0.07 (the point -0.075) |
| No line missed | 75 % |
| Strikeouts at 21.95 or more | 35 % |
| Looking at most 0.08 under | 60 % |
| The tool at 75 % or more | 30 % |
| **All four hold** | **20 %** |
| Four-seamers' ground balls, less today | -0.1 to +0.1 (the point +0.18); average miss of all types 1.45 to 1.50 |
| Runs | 4.52 |
| If it fails: strikeouts among the reasons | 80 % |
| The mend's check passes, if one is played | 40 % |
| **The read is reached; it passes if reached** | **45 %; 75 %** |

*Why so low:* the reader set its bar on new seeds at 21.95 where its own try had 21.96 on twelve of them, and these 24 seeds were 0.05 lower for today's engine already (22.16 against 22.20).

# Rounds (written as they are played)

**The check, 329 to 352 (`check1*.txt`): fails.** No line missed. Strikeouts 21.910 (needs 21.95): fails. Looking 0.030 under today: holds. The tool 70.2 % (needs 75): fails; `g K%` 86 and `6 ground mean six` 87 hold it down. Strikeouts are not stopped by looking alone, so the brief allows one mend.

**The mend, written before it is played.** Where the try still sits off MLB at like places, 329 to 352, points (misses a swing; fouls of contact; in play a swing): no strikes -0.30, +0.38, -0.41; one strike -0.04, -0.34, -0.04; **two strikes +0.41, -0.41, -0.14**. So with one and two strikes the try's hitters still foul off too little. That is worth strikeouts and moves toward MLB. Misses with two strikes are already too many, so the two-strike spread (the reader's way b) isn't touched.
- `fairShare.two` 0.9455 to **0.9324**, `fairShare.one` 0.989 to **0.9831**. Nothing else moves. Both numbers were already named.
- *By the reader's slopes:* fouls with two strikes +0.47, with one +0.22; swings put in play -0.35 and -0.15; strikeouts +0.14 on the try, so 22.05 on 329 to 352; looking up 0.03.
- *How it is fitted:* played on 104 to 127 and 329 to 352 (`m1`, 48 seasons). If one of the four conditions fails there, the same two numbers (and `lift`, which may only bring back today's ground balls) are set once more and played again; then `mend.json` is committed and checked once on 401 to 424, whatever it says.
- *Expected:* no line missed on the 48: 85 %; swings put in play by strikes at 30 to 42 % of today's (18 in the check); the tool on 329 to 352 alone 76 to 84 %. **The check on 401 to 424 passes: 50 %.**

**`m1`, played on the 48 fitting seasons (`m1-new`, `m1-old`, `m1-gaps.txt`): too much.** No line missed. Strikeouts 22.08 on 329 to 352 and 22.19 on 104 to 127 (today 22.16, 22.23); looking +0.02 and -0.01. But the tool gives only 66 and 49 %: swings put in play by strikes sit at 39 and 49 % of today's (limit 50). Fouls with two strikes landed on MLB's (+0.03; +0.19 on the older seeds) and went a little past, and too few swings are put in play with two strikes (-0.47; -0.59) and with one (-0.27; -0.36). *A miss of mine:* I looked at the try's gaps on 329 to 352 only; on 104 to 127 swings in play were already lower.

**The second and last setting, written before it is played (`m2.json`).** Two strikes give more strikeouts for each swing taken out of play than one strike does (0.9 against 0.6), so `fairShare.one` goes back to the try's 0.989 and only `fairShare.two` stays moved, by three quarters: **0.9356**. `lift` doesn't move: the six types' ground balls are today's to 0.03.
- *Expected:* strikeouts 22.00 on 329 to 352 and 22.11 on 104 to 127; swings in play by strikes at 28 and 37 % of today's; the tool on 329 to 352 alone 77 % (72 to 81). The two ground-ball averages hold it down, and nothing I may move helps those.
- **The check on 401 to 424 passes: 50 %.** Whatever the 48 seasons say, this is the mend that is checked, unless a line is missed or strikeouts or looking fail on them; then I stop.

**`m2`, played on the 48 fitting seasons: all four conditions hold on both blocks.** 329 to 352: strikeouts 21.9516 (today 22.1594), looking -0.010, the tool 77.9 %. 104 to 127: 22.087 (22.234), looking -0.019, 90.2 %. No line missed. Swings in play by strikes at 28 and 38 % of today's.
- *Said plainly:* on 329 to 352 strikeouts hold by 0.0016. `four.py` first read them from the judge's print, which has two decimals; I promised not to round, so it now reads them unrounded (`exact.py`). The first check fails either way (21.914).
- **`mend.json` is `m2`.** It is checked once on 401 to 424, today's engine beside it (`chead`, `cbuild`), by the same four conditions. *My chance that it passes: 50 %.* Strikeouts over 21.95: 75 %; the tool at 75 or more: 60 %; looking: 95 %; no line missed: 85 %. No third setting.

**The mend's check, 401 to 424 (`check2*.txt`): fails, on the tool alone.** No line missed; strikeouts 22.098 (today 22.230); looking -0.027; **the tool 72.4 %, 75 needed.** Two lines hold it down: swings put in play off the zone, four-seamers 1.28 (limit 1.49) and curves 0.85 (limit 1.00). By the brief I stop: 377 to 400 are not played, no point is frozen, the guards are not rehearsed.

**After the verdict, from stored seasons only (information, not a condition):** all 72 seasons of the mend together (`all72*.txt`): no line missed, the tool 96 %. The same tool on 24 random subsets of 24 of those 72 (`swing75.txt`): 52 to 95 %, 7 of 24 under 75.
