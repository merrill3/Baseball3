# Step 7b2p2: a player's hidden draws change from league to league (a small engine build, behind a lever)

**One goal:** today every hidden trait drawn "from his id" (`ratings.js`: an FNV-1a hash of the id) is the same in every league, because ids (`p1`, `p2`, ...) are the same in every league (552 point 4; checked by the architect: 1,038 of about 1,100 ids are shared by two leagues). Make the draws the league's own, **behind a lever, off by default**, then re-read the speed gates on leagues that really differ. Report in `state.md` section 555. Branch `claude/r24-07b2p2`. Opus, medium.

**Base:** `tools/lib/audit/r24-07b2p/arms/v3.json` (552a). Seeds: **465 to 472, once.** Tries on 104 to 107.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 552 (all) and 552a; `tools/lib/audit/r24-07b2p/` (`plan.md`, `gates52.py`, `judge.sh`, `out/widths.json`, the 200-groups check of plan point 4); in `js/core/ratings.js` every draw from the id (`residOf`, `rubberZ`, `timingOf`, the hidden ways of hitting, the aim, the liking) and whoever else hashes an id (`pitchcard.js`'s cloud; search `js/` for the rest); how a league is made and saved (`ARCHITECTURE.md`, the saving part; the league's seed).

**Build**
1. **List every draw from an id** in `js/` (name, file, what it sets, who reads it). Say which are a player's trait (to change by league) and which only need to be steady for one player (a card's cloud: leave).
2. **A lever** (your name for it; off: today's draws, checksum `7aa3cff8`). On: each trait's hash takes the league's seed with the id. *No draw from a game's or a league's rng is added or moved,* so nothing else shifts. The salt must be reachable where the draw is made (the functions take a player only): say how you carry it, and what an old save without it does (it keeps today's draws). A player keeps the same traits all through one league, across seasons, trades and reloads: test that.
3. **Tests:** the same player in the same league draws the same twice; in two leagues differently; lever off is today's to the digit; a save made with it on loads the same.

**Measure** (levers on: v3 and the new one)
- **Across leagues, each trait's spread is what it was** (a z stays a z): mean 0 and spread 1 within luck, for every draw in the list, and no two traits of one player drawn from the same hash (say if any are today: that would tie them together; *found, not mended, unless it is a plain slip*).
- **The speed gates of 552, on 465 to 472, eight leagues that now differ.** Two readings: (a) each league alone against 552's widths: how many of the 55 fail in each (552's paper says a group's luck alone fails cutters in half of them: *read*); (b) **the judged one: the mean of the eight leagues' readings at each of the 55 places, within 552's widths.**
- **The three kinds fitted through our fixed draws** (cutters, sweepers, splitters; 552 plan point 4): if (b) fails at their places, set them once to MLB's plain fit on paper (no draw of ours in it) and read the same eight again; say it is a refit, and it is the last.
- **Told, then read** (write the numbers first): misses, strikeouts, walks, runs, homers, exit speed's wrong place, the spread of strikeouts and homers between hitters (`hitspread.py`), `whole.py`. *I expect all the same within luck: the league's traits are the same in kind, only dealt afresh.*
- **Relievers' average four-seamer, 10th percentile** (552's one miss, -.47): read again on these eight, each league and the mean.

**Rules:** percentiles beside every middle; measured or guess on every claim; gates never loosened; no tuning to a total; MLB's files stay outside the repository; `node tools/test.js`, `node tools/gametest.js 1000 7` (checksum `7aa3cff8`), `node tools/e2e/boot-check.js` pass with levers off; say which tests fail with levers on and why. Commit and push after each part. Check, don't trust: remake my count of shared ids first.

**Report** (section 555, in 552's style): the verdict first; the list of draws; the gates table (each league, the mean); told and read; faults bared and faults that cancel; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
