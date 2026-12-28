# Outside question: what do MLB baserunners do between contact and the next base on a single, and how fast do outfielders really throw on a tag-up? (Dec 28, 2026; after 549, brought up to date after 550 and 551)

```
I'm building a baseball simulation calibrated to MLB Statcast data (2024-2026). My baserunners take the extra base on hits far too often, and I have measured the size of the fault but cannot split it into its causes from the public data. I need published numbers, with sources. Please search the web and cite what you find (Baseball Savant / Statcast documentation and leaderboards: Baserunning Run Value, Extra Bases Taken, Lead Distance, Sprint Speed, 90-ft splits, Arm Strength; MLB.com glossary; Tom Tango's blog; FanGraphs, Baseball Prospectus and Hardball Times articles; SABR papers; coaching literature on baserunning and on outfield throwing). Say clearly what comes from a source and what is your own estimate.

WHAT I MEASURED (MLB 2024-2026, balls fielded by an outfielder, no errors; "of 100 runners")
Runner on first, single: reaches third    MLB 33 (out trying: 2 of 100 tries)   mine 57
  by outs (0, 1, 2)                       MLB 28, 29, 42                         mine 51, 52, 65
  by field (left, center, right)          MLB 15, 36, 44                         mine 36, 63, 70
  by runner sprint speed (slow to fast)   MLB 22 25 30 37 40 47                  mine 30 44 52 62 67 75
Runner on second, single: scores          MLB 68 (out: 3 of 100 tries)           mine 79
  by outs                                 MLB 46, 58, 90                         mine 65, 70, 93
Runner on first, double: scores           MLB 40                                 mine 44
Runner on third, caught fly: scores       MLB 80                                 mine 73
Runner on second, caught fly: to third    MLB 30                                 mine 30

How often MLB runners on first TRY for third on a single (fewer than two out), by Savant's own estimate of how often an average runner takes that base, and how many of those who try are thrown out:
estimate 0-10%: 5 try (9 of 100 tries out) | 10-20%: 16 (9) | 20-30%: 30 (5) | 30-40%: 42 (2) | 40-50%: 53 (2) | 50-60%: 64 (1) | 60-70%: 69 (0) | 70%+: 77 (0)
So MLB runners hold very often on plays where nearly everyone who goes is safe.

MY MODEL, in seconds from contact (runner on first, single, two out; 10th, 50th, 90th percentile)
- Lead at pitch release is set to Savant's published leads (11.9, 13.5, 15.1 ft off first; 15.4, 17.2, 18.9 ft off second), plus a walk of about 2.5 ft until the ball is hit (my guess: the lead at contact is not published).
- He starts running 0.13 to 0.30 s after contact with two out; later with fewer out, while he waits to see a ball in the air land.
- He reaches second at about 3.3 s and third at about 6.7 s (a 27.5 ft/s runner). Top speed comes quickly: 10 ft to 90 ft takes 2.95 s.
- The outfielder has the ball at about 3.4 s, and it reaches third at about 7.1 s.
- The runner goes if his estimated margin beats a small threshold (0.07 to 0.18 s), with a judging error of about 0.25 s.
To match MLB's tries on MLB's own batted balls, my runner would still need about 0.75 to 0.8 s LESS to spare going first to third, and about 0.15 s (two out) to 0.8 s (none out) less going second to home, even with Savant's leads built in. That remaining time is either (a) the real runner gets to the next base later than mine, or (b) the real runner demands a much bigger safety margin and misjudges more, or both. MLB's outs among tries (2 to 3 of 100) rule out "margin only" with my judging error.

On caught flies, to match how often MLB runners tag and score, the throw home in my model had to arrive 0.37 s later (0.20 s later to third). My outfielder releases 0.93 s after the catch and throws at his Statcast arm strength (about 87 mph; Statcast's figure is the average of his hardest 10% of throws).
Split by how far the outfielder must turn from his run to the throw home, the missing time was 0.28 s (0 to 30 degrees), 0.34 (30 to 60), 0.45 (60 to 90), 0.57 (90 to 120). I have since added a turning delay (0 s at 30 degrees or less, rising to 0.5 s at 120 degrees), which leaves a flat 0.23 to 0.30 s missing at every angle. By how he caught it: 0.33 s when he came in 15 ft or more, 0.51 s when he stood still, 0.37 s when he went back. So about a quarter second is missing even when he runs straight at home plate, and a fielder standing still loses more than one coming in. On close plays at home MLB outfielders throw at about 1.01 of their Statcast arm strength, so slow throws are not the reason. At third base the same split shows no pattern with the turn (0.23, 0.14, 0.04, 0.22, 0.27 s).

QUESTIONS
1. Times on the bases: any published time for a runner going first to third, or second to home, on a single (by sprint speed if possible), or the time a runner on first reaches second base on a single. How much time does rounding a base cost compared with running straight (the arc, the slowdown)? Is there a standard figure for the extra distance or time of a turn at second or third?
2. The start: how far off the base is a runner at CONTACT (the secondary lead), compared with Savant's lead at release? How long after contact does a runner on first or second commit to running at full speed on a ground ball, on a line drive, and on a fly ball, with fewer than two out and with two out? Any measured "reaction" or "jump" figures for runners on batted balls (not steals)?
3. Acceleration: how long does a runner take to reach top speed from a walking secondary lead? Savant's 90-ft splits are for batters leaving the box; is there anything for runners already moving?
4. The decision: how do runners and third-base coaches decide to try for third or home? What success rate do they require (break-even rates by outs from run expectancy; the "never make the first or third out at third" rule)? Is it documented that MLB runners are much more conservative than break-even says? What actual success rates are published for first-to-third and second-to-home attempts?
5. Where the ball is: how much does it matter whether the play is in front of the runner (right field, he can see it) or behind him (left field, he relies on the coach)? Any numbers?
6. Outfield throws: how long does an outfielder take from catching a fly ball to releasing the throw on a tag-up play (the "exchange" or "transfer" time), and how much is added when he catches the ball moving away from the target instead of coming in behind it? How often are throws home cut off or off line, and how much time does a one-hop throw or a tag at the plate add?
7. Tag-ups: any published data on sacrifice-fly attempts by fly ball depth: how deep must a fly be for runners to score 50% and 90% of the time, and how often are they thrown out?
8. With two out and a full count, runners go on the pitch. Is there any measured effect on first-to-third or scoring from first on a double?
9. For a simple simulation: what would you set for the runner's lead at contact, his delay before committing by batted ball type and outs, the time cost of rounding a base, the safety margin he demands by outs and base, and the outfielder's catch-to-release time and typical throw speed as a fraction of his Statcast arm strength? Please check your numbers against my table: they should produce about 33 of 100 first-to-third with about 2 of 100 tries thrown out.

Please answer each question separately, with numbers where they exist and their sources, and say which of my two explanations (the runner is later than I model, or he demands more margin) the published evidence favors.
```

*What we'll do with the answer:* test each figure on MLB's plays (549's tables are the check), then build the runner's clock and choice as one step. Until then only the published and measured pieces are built (549a).

## The answer (pasted by the owner, Dec 28, 2026), in short, with what is sourced and what is its own
**Its verdict:** both, about half and half going first to third (the runner is later than ours, and he asks more margin), **and a third fault that hides part of the first: our throws arrive too soon,** so on second to home with two out a runner .45 s too quick and a throw .30 s too quick leave the .15 s we see.
- **Sourced:** Statcast's 2016 averages (MLB.com): first to third 7.92 s. Baseball Prospectus: first-to-third tries have been safe 95.3 to 98.2 of 100 for half a century (Carleton, 2018); the break-even is near 75 and the real rate over 90 (2010); in 2024, 920 of 1,175 sacrifice-fly chances were tried, 95.3 safe (Dubuque, 2025). Kagan (2015) and Carozza and others on the path round a base (about 10 ft more at the best arc). Palmer (2012): with two out and a full count runners go on the pitch nearly always. Savant's arm strength is the mean of a fielder's hardest tenth of throws. A one-hop throw is no slower than one in the air (Dominijanni, 2018). Savant publishes no lead at contact, no runner's reaction on a batted ball, no outfielder's exchange time.
- **Its own arithmetic from the run table** (checkable): what a runner must be surer of than break-even, by outs. First to third: 63 to 68 of 100 with none out, 69 to 72, 78 to 89 with two. Second to home: 81 to 94, 62 to 73, 38 to 40.
- **Its own estimates:** a start that builds as an exponential with tau .95 s; .42 s lost rounding a base and .10 sliding; a walk of 3.5 to 4.5 ft from release to contact, moving at 2 to 5 ft/s; .22 s to commit with two out, .40 on a grounder, .65 on a liner, .95 on a fly that drops; .20 s to take the throw and tag at third, .25 at home; an outfielder standing still takes 1.12 s to let go, one coming in .95; a judging error of .40 s (he commits before he sees the pick-up) and a margin of .50 to .60 s to third, .60 .45 .20 to home by outs.

## Tested (the architect, Dec 28; `r24arch/run552.py`, `out/run552.txt`)
1. **The 7.92 s is published** (found again on MLB.com). *But it is the mean of every first-to-third, with waits on balls in the air and runners easing in unopposed, so it bounds a runner at full effort and doesn't measure one.*
2. 🚩 **The start: its tau .95 is too slow, and our total is already MLB's.** Savant's 90-ft splits (1,015 batter-seasons, 2024 and 2025): a batter loses .74 s to getting up to speed over 90 ft (10th to 90th percentile .66 to .81), swing and all. Ours from rest loses .69; tau .95 would lose .94. **What is wrong in ours is the shape:** we are at top speed by 19 ft, MLB's batters by about 55 (84 of 100 of it at 20 to 30 ft, 92 at 30 to 40, 97 at 40 to 50). From 10 to 90 ft MLB loses .24 s, ours .05, tau .95 .33; tau near .75 fits. *So the start isn't .4 to .5 s of the fault; over a whole base it is under .1, unless a runner off a lead starts worse than a batter out of a swing, which nothing shows.*
3. **Our numbers beside its estimates** (`tune.js`): rounding a base .12 s (its .42), the tag .12 s (its .20 and .25), the judging error .14 x Baserunning (its .40). *None of its three can be read off a public file directly.*
4. **549 already showed** the clock alone, with our margins, puts 5.0 of 100 tries out at third (MLB 2.0). So a later runner can't be all of it, as the answer says.
5. **What can split them, and the step's job:** tries move the same with a later runner or a bigger margin; **outs of 100 tries don't** (later: more outs; more careful: fewer). And rounding counts by the turn: first to third and second to home have one, first to home on a double two.
