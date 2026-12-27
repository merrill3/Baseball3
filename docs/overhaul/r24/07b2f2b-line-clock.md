# Step 7b2f2b: the outfield's clock by the lines, link by link (paper only; measures, changes no `js/`)

**One goal:** say where the .8 s is. 541 showed that MLB's outfielders return a low ball by the lines about .8 s later than ours and ruled seven causes out. An outside answer names four more by reasoning (`docs/overhaul/r24/gemini/line-doubles.md`, at its end). Test each on MLB's balls. Report in `state.md` section 544. Branch `claude/r24-07b2f2b`. Opus, medium. Another session is building in `js/core/ball.js` (the infield's reach); you change no `js/`.

**Always on:** `tools/lib/audit/r24-07b2a2/arms/i.json` (the base).

**Read only:** `CLAUDE.md`; `state.md` 541 (whole), 541a, 542c, 540a; `docs/overhaul/r24/gemini/line-doubles.md`; `tools/lib/audit/r24-07b2f2/` (`prep.py`, `toss.sh`, `arm.py`, `late.sh`, `clock.py`, `first.py`, `bands.py`, `tail.py`, `marks.py`, `plan.md`, `out/`); `tools/lib/audit/r24-07b2a2/low.py`; `tools/lib/audit/r24-07b2f/fetch.sh`; in `js/core/ball.js` how an outfielder gets to a ball that is through, picks it up and throws, and how runners take the extra base; in `js/core/tune.js` `FLD`, `POS`, `BALL.gather`, `accel`, `fieldSpeed`, `throwShort`, `throwLong`, `foulRoom`. Copy scripts, don't rewrite.

**How each ball's place is read** (540a, 541a; say it again in your report): a hit an outfielder picks up as written, its direction only (the mark is often the landing, not the pick-up); an infielder's ball at Savant's tracked point (`low.py`). Montreal's park stays out.

**Part 1: every link against a published number** (whole spreads, not means; ours beside MLB's)
| Link | Published | Ours |
|---|---|---|
| Feet an outfielder covers in the first 2.55 s after contact, by position | Savant's Jump leaderboard (about 35) | first step .52 s, 20 ft/s a second, route .915: about 35 by my sum; play it |
| His top speed running to a ball | Savant's sprint speeds for outfielders | `fieldSpeed` |
| Arm: release speed, and a throw's time over 150, 200, 250, 300 ft | Savant's arm strength by position | `throwShort`, `throwLong` |
| Home to first; home to second on a double, slow, middle, fast | Savant's running splits | the runner's clock, with the turn at first |
| The ball: when a low ball is 150, 200, 250, 300 ft out, by exit speed and launch | what MLB's files allow (say what) | the flight and the roll |
Then three standard balls (95 mph at 5 degrees, 85 at 0, 100 at 10; each at 43 and 40 degrees from center and in the gap): our whole clock, link by link, to the throw reaching second.

**Part 2: the four causes, each with a test on MLB's balls**
1. **Turning to throw.** For each MLB ball through our field: the angle between the fielder's run as he reaches the ball and his throw. 541's clocks (doubles, triples, the runner from first) by that angle, by the lines *and in the gaps and at the wall*. *If true:* the lateness grows with the angle everywhere, and a fielder running in shows none. Note that the gaps' triples are over in ours.
2. **The ball bends toward foul ground.** (a) If Savant's infield file also holds the balls that got through, each has a tracked place near the infield and a written place in the outfield: the difference is the bend, measured, by side, exit speed and launch. (b) If it doesn't: at the same bat direction (`r24-07b2e/rec.sh`'s reading), side and exit speed, where infielders' balls go against where the hits are picked up, with the choosing by holes named. (c) The side wall: the lateness by the room beside the line in each park (`BALL.foulRoom`'s source).
3. **Waiting, and a safe route.** The lateness in seconds by feet from the line (at the base and at the pick-up), by whether the ball passed within a corner infielder's reach, and by exit speed. *If a wait for fair or foul:* largest on the line and gone 30 ft inside it. *If a wait on the infielder:* it should show on balls through the middle too.
4. **The mark and relays.** By `marks.py`: are low balls by the lines marked at their landing more often than in the gaps? How long is the throw to second from a pick-up at the corner, and at what distance does MLB's arm data say a relay is the rule?
5. **`gather`** (.5 s, raised at 515 "for balls to the lines"): is it standing in for one of these? What do the gaps ask for alone?

**Part 3: the verdict.** A table: each cause, the seconds it can carry with its error, what it would do to each of 541's eight line bands, the gaps, triples and the runner from first if built alone, and whether its test passed. Then say plainly: built as causes, do they close the lines without opening the gaps? What is still unexplained? Before Part 2, write what you expect for every test in `plan.md`.

**Data.** `fetch.sh bip oaa pos` and Savant's leaderboards as csv. A source that isn't openly published (SMT's challenge data is for its entrants) isn't to be fetched: name it and what it would settle.

**Report** (section 544, in 541's style): the verdict first; the links' table; each cause's test with its table; told and got; faults that cancel; decisions (each "Claude's default"); what you aren't sure of; the checks (`js/` untouched: `node tools/gametest.js 1000 7` prints checksum `7aa3cff8`). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
