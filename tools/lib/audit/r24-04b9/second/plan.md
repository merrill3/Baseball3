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
