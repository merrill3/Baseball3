# 4b8's second reader (488): the method, written before any number of mine

*Dec 24, 2026. Read so far: the brief, 482c, 484 to 487a, the scripts, and the numbers those files print. No pitch file opened, no season played by me. What I already know from the reports can't be unseen; each test below says beforehand which answer means what.*

## What I use
- **MLB:** the raw pitches 2021 to 2026 (the repository's audit-cache releases), read by `../reader/mine.py`: each batter-season's own usual zone, foul tips as misses, no bunts.
- **Ours:** seeds **305 to 316**, already spent, both engines, played again on my own copies: `head` (today) and `point` (trial4/point.json). First check: every stored number of `trial4/out/seasons` must come back the same. If the noise asks for more, 317 to 328 too. **Nothing outside the spent list; 281 to 304 never.**
- Errors by resampling: seasons for ours, games for MLB.

## 1. Misses with two strikes: gate or ladder
The ladder: misses with two strikes less with fewer, inside each hitter x 5 attack zones x 3 pitch classes. The gate: trees on exact place, type and count, ours less MLB. From the published tables, two strikes less fewer is about +0.6 against MLB by the gate and -0.8 by the ladder, and today +1.4 and +0.3. So the two seem to differ by about the same amount in **both** engines: a fault of method or place, not of this step. *Hypothesis,* tested so:
1. **My own copy of the ladder's sum** on the stored form of our pitches and on MLB 2024, 2025, 2026 apart. It must give about -6.7, -5.7 and -5.9, or I am not measuring the same thing.
2. **The deciding test, a swap:** give each of our swings MLB's chance of a miss at that exact place, type and count, and run the ladder's sum on that. If the ladder is a fair judge, it gives MLB's -5.9. If it gives something else, the difference comes from **where** ours swing inside the ladder's wide cells, and that much of its miss isn't the hitters' accuracy.
3. **Finer cells** (types apart, then places of 0.25 ft) in the ladder's own sum, both sides weighted alike. If the gap closes toward the gate's as cells get finer, the gate is right; if it stays, the ladder is.
4. **The case against the gate:** its trees tested on MLB's unseen games weighted to look like our swings, by strikes. And a third method without trees: nearest neighbours by type, count and hand.
5. **What the league shows:** misses a swing with two strikes and strikeouts swinging, a share of batters, against MLB.

**Which decides:** the one that passes its own test on MLB at our places. The ladder's line is misleading if test 2 moves it by 0.5 or more.

## 2. Sinkers off the zone with two strikes
Known differences between the two: the reader's method matches the batter's and pitcher's hands, the gate's is blind to them; the gate measures height in feet past the edge, the reader's scales it; 40 neighbours can reach over the zone's edge.
1. **Turn each on and off:** the gate's trees with and without the hands; with feet and with scaled height; neighbours 10, 20, 40, 80.
2. **Judge them on MLB's unseen games weighted to our sinkers' places and hands.** The one with the smaller error is right.
3. Same hand and opposite hand apart, for us and MLB; and by distance past the edge.
4. **Does it matter:** 3.8 points of swings as strikeouts looking and swinging, walks and runs, by arithmetic through the counts. **It matters if it is worth over 0.05 of 100 batters in strikeouts looking or 0.02 runs a team-game.**

## 3. The 17 ladder values
For each: today, the point, MLB 2024 to 2026 by year, and noise (seasons apart). I work out the chase and swing rows again from 12 seasons a side with my own code, since the ladder has only two seasons. Verdict by a rule set now:
- **Meant:** the row is a swing rate or a chase rate by type, or is made only of them, and the point ends nearer MLB than today, or inside MLB's own range over the three years.
- **Harm:** farther from MLB than today by more than two standard errors on 12 seasons.
- **Noise:** neither.
A named value gets a range it must stay in, not a free pass. The limit for all others stays at 1 % (12) unless I find it can't hold a harmless build. **I also count every verdict that turns from pass to miss,** not only the one the report names.

## 4. Did the fault only move?
1. **Run value by type,** split into takes, misses, fouls and balls in play, on and off the zone: which part moved four-seamers from 0.01 to 0.26.
2. **Hitters apart:** thirds by strikeout rate, sorted on odd games and read on even ones, ours and MLB's the same way. Swings by type at like places against MLB's own third.
3. **Starters and relievers apart,** the same.
4. **By count:** strikes apart, on and off the zone, by type.
**The fault only moved if** any group of 10 % or more of pitches ends farther from MLB than today by over 1 point and two standard errors, or if the groups' average miss isn't at least a third lower than today.

## 5. The method
Order of commits against the read; the rule line by line against the second trial's; the levers against the frozen point; the judge run again; my own chance for 24 new seasons by resampling whole seasons from the 48 the point has; how much each extra trial could flatter the result.

## 6. What would make me say no
A stored number that doesn't come back; a rule line changed after a season was seen; harm by the tests above that no line of the build watches and that costs over 0.05 runs a team-game or 0.3 points of strikeouts or walks; a group in 4 that got worse by its test. **Yes with changes:** guards that would fail a good build, or miss a bad one.

## My guesses
The ladder's gap is place, not accuracy: 75 %. The hands explain at least half of the sinkers' 4 points: 60 %. The sinkers matter under the limits set above: 80 %. Hitters' thirds all improve: 85 %. The answer is yes with changes to the guards: 80 %.
