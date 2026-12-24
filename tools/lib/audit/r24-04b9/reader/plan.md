# 4b9, the second reader: method and expectations, written before any answer of mine

*Dec 24, 2026 (UTC). The brief: `docs/overhaul/r24/04b9-reader.md`. I had read 484b, 489b to 490a and the trial's `plan.md` and `part1.md` when I wrote this, so their numbers are known to me; none of mine are. No season played, no pitch counted yet.*

## Method
1. **490 again.** Run its judge. Rebuild the two-strike table with my own code: MLB from the raw cache (v2), ours from replays of the read's seeds (329 on), checked against the stored seasons first. Count MLB with and without bunts, position players pitching, intentional walks and foul tips as misses, and by year.
2. **A chain of counts.** Every plate appearance is 12 counts; at each, a pitch is a ball, a called strike, a miss, a foul, in play or a hit batter. From those rates the chain gives batters reaching two strikes, strikeouts (swinging, looking), walks and balls in play exactly. First check: it must give back each side's own totals.
3. **Split by cause.** MLB's chances of a swing, a called strike, a miss and a foul at a place, count, type and batter's side, learned by my own trees on 2024-25, and apart on 2025. Then five parts, each switched from ours to MLB's: places thrown (with types), swings, called strikes, misses, fouls. Each part is measured alone from ours, alone from MLB's, and as the mean over all orders, so the split adds up. Early counts and two strikes apart.
4. **The umpire:** called thirds by the same chain, against 2024, 2025 and both.
5. **Tries** a to e: first by the chain, then the promising ones played on 104 to 127 (at most 36 seasons), then the shared judge's tool for the chance, with a cut for the flattery 487 and 490 saw. Noise of lines from the stored seasons.

## What I expect
| | Odds |
|---|---|
| 490's judge gives the same one miss | 98 % |
| My table is within 0.1 of 490's on every row | 80 % |
| No choice after a result that changes the verdict | 90 % |
| Early balls in play are more the places and swings than fouls or misses at like places | 60 % |
| Called strikes in early counts are part of the missing two-strike counts | 65 % |
| The umpire alone gives under 0.3 of strikeouts against 2025 at our places (484b nearer right than 490) | 75 % |
| Against 2024-25 together it gives 0.3 or more | 60 % |
| Two-strike misses at like places are not short; fouls neither; what is short is places and calls | 60 % |
| Mending the two-strike spread alone passes, but by missing more than MLB does | 60 % |
| Some honest try gets 80 % or more on new seasons | 55 % |

## The two mends, written before they are played (Dec 24, 2026)
Numbers from the point's own fitting seasons (104 to 115, `out/b4.txt`), never from 329 to 352. Slopes by arithmetic (`slope.py`).
- **Mend a, early contact (24 seasons, 104 to 127):** at like places the point's hitters foul off too little with one strike (-0.60 points of contact) and with two (-0.29), and miss too little with none and one (-0.33, -0.20). One new number, `fairShare.one` 0.985; `two` 0.9455 to 0.938; `noStrike` 1.1592 to 1.1702; `oneStrike` 1.0534 to 1.0602. Two-strike misses, `reach`, places and `lift` stay. *Expected:* strikeouts +0.26 against the point on the same seeds (22.07 to 22.33), all four gaps within 0.3 of 0, runs down 0.01 to 0.03. No line missed: 65 %.
- **Mend b, the two-strike spread alone (12 seasons, 104 to 115):** x 1.0101. *Expected:* strikeouts +0.19, two-strike misses +0.75, over their line (0.68).
- 116 to 127 were never seen by the point: they say how much 104 to 115 flatter it.
