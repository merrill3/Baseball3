# 4d1 (739): plan, written before any new row is read
Paper; spent seasons 631 to 634; nothing in `js/`; no verdict; nothing fitted into the game. Arms `joined` (`6f906e00`) and levers off (`7aa3cff8`): both shown on the repository's own code, "all checks passed", before anything else. No recorder is needed: `audit.js engine-cache` writes our seasons as pitch files in MLB's own columns.

## The code, in words (`js/core/`)
- **Times through the order** (`pitch.js:79 familiar`, `tune.js PITCH.familiar`): each time the hitter has already faced this pitcher today (the plate appearances finished, `game.js:472`), the hitter plays as if 1 rating point better at reading and timing: the share of pitches not read x .9577, the spread of the swing's timing x .9925, the speed lost to a mishit x .9951. The same for every hitter, pitcher, pitch type and club, a straight line by times seen (the third look adds what the second did), a reliever's second look too.
- **The pitcher in the game** (`pitch.js:58 fade`): points lost = 3 x (pitches / Stamina's pitches)^2, steeper past it. Velocity .15 mph a point, Command, and every pitch's movement. At the first pitch the fade is 0 and it only grows: **nothing about a pitcher's first pitches: no warming up, no slower first fastball, no wider first miss.** One draw a game of the day's speed (`PITCH.daySd` .66), the same from first pitch to last.
- **The pitch mix** (`manager.js:142`, `tune.js CPU.pitch.times`; *found after our first part 0 table, before any MLB row: I had searched only the pitch*): the starter's fastballs are weighted by the looks the hitter has had, more the first time and fewer after.
- **Home against away: nothing** in the pitch, the swing, the call or the fielding. The side matters only by the rules (who bats last, the bottom of the ninth, the walk-off).
- **No other part for the first time up** than `familiar` counting from 0 and that mix.

So on paper ours has a first-to-second gain, small, straight, set against a fade that by 40 pitches costs under a point; and no first-inning edge at all.

## What is read, and how
Own levels: each plate appearance less what the hitter's and the pitcher's own season (pulled to the league by 60/70 for strikeouts, 120/150 walks, 250/300 wOBA, `homewho.py`'s) and the hands give; misses a swing by hitter, pitcher x type, place and strikes; chases by hitter and pitcher, place and strikes; wOBA on contact by hitter and pitcher. wOBA with fixed weights on results, intentional walks out.
**A trap in that method, mended:** own level x batters faced mixes in *which* hitters bat 1 to 3 and *which* starters last to batter 19. The level takes out most; for the gain from first to second time I also read it **paired**: only starts that reached batter 18, lineup spots 1 to 9 against themselves, first look less second look (the starter and the hitter are the same).
0. By batters the starter has faced; starter's four-seam speed against the same start's pitches 26 to 50, and miss of target, by pitch count. MLB's spread: by the starter's share of four-seamers and sinkers, number of types, own speed; the true spread between starters by halves of starts.
1. Parts: size on even game ids, read on odd, and by year; 2021 to 2023 whole. Regular starters (over 70 % of their batters as a starter) apart from openers. Home and visitors each against their own level, so a club's strength is out; innings 1 to 8 beside all; the placed runner changes no row by batters faced. Target miss: 2024 to 2026 only (Open Command), same pitcher, type and year at home and on the road.
2. Adding up. Misses become strikeouts, and contact wOBA, by MLB's own relations across pitches, never by a fit to the edge. Games: runs by home and road from 2024 to 2026's scores.
3. In words.
A row is called different only past two errors. Errors are by games (a game is the unit), or the years' spread if larger.

## Mine, told beforehand
1. Ours gains under .6 strikeouts per 100 from the first look to the second (starter, paired); MLB's 2 to 3: 3 in 4.
2. MLB's gain is mostly misses a swing, and bigger for starters who lean on fastballs, past two errors: 1 in 2.
3. Sized on even ids, the visiting read part comes back on odd ids within two errors: 5 in 6.
4. The four parts give 5 to 8 points of wOBA, more on strikeouts than on walks; walks left short by more than half: 3 in 5.
5. A wOBA edge of 7.6 points is worth 2 to 3 games in 100, so under MLB's home share is explained: 3 in 5.
6. The home starter's first-look strikeouts stay high against *home-team* comparisons too: the visiting hitters' extra misses fade by batter 10 in all six years: 1 in 2.
