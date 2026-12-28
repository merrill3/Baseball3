# Outside question 8: why does a throw to the plate "cost" about .4 s more than a throw to third? (Dec 28, 2026; `state.md` 561, 561a)

The prompt as given to the owner for Gemini. The answer in short and the architect's tests go at the end when it comes back.

```
I'm building a baseball simulation that is checked against MLB Statcast data (2024 to 2026). I need help with one specific puzzle about outfield throws and runners. Please search for published measurements, and keep what a source measured apart from your own reasoning. Push back if you think my framing is wrong; that has been the most useful part of your earlier answers.

THE PUZZLE IN ONE LINE
Fitted to MLB's plays, the defense needs about 0.4 s MORE to get a runner at home plate than to get one at third base, at the same throw length, arm and runner. I can't find the cause.

HOW MY SIMULATION TIMES THE PLAY
Runner (a tag-up): starts from rest on the base at the catch, reaches his own Statcast sprint speed along an exponential curve with a time constant of 0.74 s (fitted to Savant's 90 ft running splits, where it misses by about 20 ms), and runs 90 ft. No slowing for a slide, at either base.
Defense: the outfielder catches the ball; a turn before the throw (0 to 0.5 s, larger when he was running away from the target); the throw leaves at his Statcast arm strength (league 10th / 50th / 90th: left field 82.5 / 86.6 / 90.5 mph, center 83.0 / 87.4 / 93.0, right 84.2 / 88.6 / 93.3); its average speed over the flight is 0.90 of release speed up to 100 ft, sliding to 0.68 at 300 ft (meant to cover the arc, a bounce or a relay); the receiver takes 0.12 s to put the tag down. The same rule for every base.

THE DATA
Baseball Savant's baserunning plays "with a chance" (the runner either tried for the next base or held), each joined to the batted ball. Every MLB ball was replayed through my simulation's field to get "seconds to spare for the runner on my clocks" (positive: my clock says he beats the throw).

Third to home on a caught fly: 4,508 plays; 82.2 of 100 tried; 2.3 outs per 100 tries.
  Seconds to spare on my clocks, 10th / 25th / 50th / 75th / 90th percentile:
  all plays -0.46 / 0.06 / 0.82 / 1.33 / 1.68; those who tried 0.03 / 0.45 / 1.01 / 1.42 / 1.73; those who held -0.95 / -0.72 / -0.48 / -0.19 / 0.06; those thrown out -0.46 / -0.28 / -0.08 / 0.06 / 0.33.
Second to third on a caught fly: 9,552 plays; 33.1 of 100 tried; 1.9 outs per 100 tries.
  all plays -1.21 / -0.79 / -0.25 / 0.30 / 0.65; tried -0.19 / 0.11 / 0.41 / 0.66 / 0.87; held -1.35 / -0.98 / -0.58 / -0.18 / 0.18; thrown out -0.98 / -0.48 / -0.19 / 0.01 / 0.26.

Third to home by how far the fly was caught from home (Statcast hit distance), every base state together:
  150 to 220 ft: 91 plays, 12 of 100 tried
  220 to 250 ft: 249 plays, 35 tried, 26 outs per 100 tries
  250 to 280 ft: 583 plays, 79 tried, 10 outs per 100 tries
  280 to 310 ft: 914 plays, 98 tried, 1 out per 100 tries
  310 ft and deeper: 1,840 plays, 100 tried, 0 outs
So MLB's break-even depth is near 250 ft. On my clocks a throw from 265 ft takes about 3.4 s (turn, flight, tag) and an average runner about 4.0 s, so my simulation would throw most of those runners out; MLB's are safe 9 times in 10.

THE FIT
A joint fit of all caught flies (both bases, none out and one out) and two-out hits, with a per-play error for the runner's read and a "how sure he wants to be" term for each number of outs. The numbers are seconds ADDED to the defense, by base:
  2024-25: home +0.45 (error about 0.04), third +0.07; turn before the throw 0.35
  2026 (kept apart): home +0.43, third -0.08; turn 0.54
The same code run on made-up runners whose true numbers I chose gives them back within 0.08 s.
If the turn is allowed to differ by base instead: turn before a throw home 0.66 s (2026: 0.81), before a throw to third 0.18 (0.29), with home +0.36 and third +0.19 (2026: +0.37, +0.09). It fits a little better. So the data can't say whether the extra time is before the throw or at the plate.
If the throw's flight is plain air drag instead of my rule, both bases need more (home +0.64 to +0.77, third +0.33 to +0.49), and the gap between home and third stays at 0.3 to 0.4 s.
On hits the same +0.42 at home is needed (second to home on a single with two out; first to home on a double), on top of a separate +0.33 s for picking a ball up off the ground.

WHAT I HAVE RULED OUT
1. Arm strength: Savant's measured speed of throws shows outfielders throw as hard on these plays as their listed arm strength.
2. Throw length: the missing time doesn't grow with the length of the throw, within plays to home or within plays to third.
3. The defense conceding the run to hold other runners: with a runner on third ONLY, tries and outs at the same fly depth are the same as with other runners on (250 to 280 ft: 83 of 100 tried and 8 outs per 100 tries with third only; 78 and 8 to 12 with others on). Second to home on a single is likewise the same with and without a runner on first.
4. The year: 2024-25 and 2026 agree.

GUESSES I CAN'T TEST
a. The catcher's tag: since the 2014 collision rule (now 6.01(i)) the catcher sets up in front of the plate and reaches back with a sweep tag, where a third baseman straddles the bag and drops the glove.
b. Throws home are thrown lower and through a cut-off man, often on one hop, and may be less accurate (up the line), where a throw to third is on a line to the bag.
c. A runner can run or slide straight through home plate but must stop on third base, so he slows earlier going into third. (That would make my runner too quick into third, not my throw too quick to the plate; the fit can't tell those apart.)
d. The outfielder's footwork before a long throw home (a crow hop, getting behind the ball) takes longer than before a throw to third.
e. A tag-up from third starts better than one from second (the third-base coach calls the catch; the runner on second has to read it over his shoulder).

MY QUESTIONS
1. Is there any published measurement of an outfielder's exchange or release time (catch to release) on throws home, or of total "catch to tag" time, by throw distance? Statcast, MLB.com features, coaching studies, biomechanics papers, anything with numbers.
2. Is there any measurement of how long a catcher takes from receiving a throw to applying the tag at the plate, before and after the 2014 collision rule, and how that compares with a tag at third or second?
3. How often are throws home made on one hop or cut off, against throws to third? Any measured loss of speed for a one-hop throw on grass or dirt?
4. Any measured difference in a runner's time over the last 90 ft into home against into third (sliding into a base he must hold against running through the plate)? Any published tag-up times from third to home, with the runner's sprint speed?
5. Which of a to e, or something I haven't listed, would you expect to be worth about 0.4 s, and how would you split it between the outfielder, the flight, the catcher and the runner?
6. What number in my framing is most likely to mislead me?
```

*The numbers are 561's tables (a cloud session's) and the architect's own cut of Savant's plays (`tools/lib/audit/r24arch/home566.py`).*

## 🚩 Read this first: the question above carried a wrong input (Dec 28, 2026; `state.md` 569a)

The question says our defense has "a turn before the throw (0 to 0.5 s)" and nothing else between the catch and the release. **That is wrong: the game's outfielder takes .90 to .95 s from catch to release (`xfer`), and the turn is on top of it on throws home.** Its hand sum (a throw from 265 ft "takes about 3.4 s") left the .93 out as well. So the answer's main conclusion, that a baseline exchange is missing at every base, answers an input the architect gave wrongly, and test 1 and test 3 below are a misreading of the code. The right sums: a fly to third 1.05 s, a fly home about 1.8. **Home is still the odd one.** A corrected question is to be written from 570's tables if it is still without a cause.

## The answer in short, and the architect's tests (Dec 28, 2026; `state.md` 569; tests 1 and 3 are wrong, see above)

**The answer in short.** The framing is upside down. Home isn't .4 s slow: **our defense is missing a real catch-to-release (.5 to .7 s) at every base, and the fit hid that at third.** Its evidence: a set catcher's exchange on steals averages .65 s (Savant's pop time); one tracked outfield throw (a bases-loaded double play at home) took .93 s from catch to release; a turn of .18 s before a throw to third (our second fit) is not possible. Its split of home less third: the catcher's tag under the blocking rule (catch in front of the plate, sweep back; throws up the line) +.15 to +.25 s, its own reasoning, no measurement; the tag-up's start at second +.05 to +.10; sliding 0 to +.05 (two timing studies of slides: .02 to .05 s between kinds); a bounce about nothing (a long hop is as fast as an air throw); **and .2 to .3 s it calls an artifact:** a runner asks far more to try for third than for home (with one out a try for third must be safe 89 times of 100 to pay, for home 32), and a fit that shares the asking would push that into third's clock. Three tests it names: let the asking differ by base and outs, or fit out against safe among those who tried only; fit none out and one out apart; keep only routine high flies for second to third (a runner at second goes halfway on a ball that may drop, and then can't tag). **And it caught a mismatch in my own prompt:** my hand sum says a runner loses by .6 s at 265 ft, while the table's 25th percentile, about 280 ft, reads +.06.

**The architect's tests**
1. **Our catch-to-release, read in the code:** after a caught fly the throw leaves .05 s after the catch (`throwT`), plus the turn (0 to .5 s, on throws home only, 551). **So the engine's exchange is .05 to .55 s.** Measured, ours.
2. **Savant's pop time, fetched** (`/root/w/pop/`): catchers' exchange on steal tries: 2025 mean .655 s over 83 catchers (.55 to .77); 2026 .648 over 93 (.53 to .75). **Confirmed. A catcher who is set and still takes .65; an outfielder on the run can't take .05.**
3. **The four clocks added up** (ours and what the fit added): a fly, home: .05 + turn .35 + .45 = **.85**; a hit, third: gather .5 + .07 + .33 = **.90**; a hit, home: .5 + .45 + .33 = **1.28**; **a fly, third: .05 + .07 = .12.** *Three are within reach of a real exchange (.65 to 1.05) with something more at the plate. The one that can't be is the tag-up to third. So the puzzle is turned over: not why home is slow, but why the tag-up from second looks as if the defense were .7 s quick.*
4. **Where its reasoning rests on my loose wording:** the fit already has an asking for each base and number of outs (six), not one for each number of outs. *But third's clock and third's asking may still be nearly one number: few runners are thrown out there (60), and the errors the fit gave were taken one number at a time. Not tested by me: the plays are in the session's files.*
5. **Not checked by me:** the one tracked outfield exchange (.93 s), the slide studies and the throw reconstructions: read as its sources say, unverified. The catcher's sweep tag has no measurement at all.

**So:** the build's step 1 doesn't get "+.42 at home". **7b2r4c** (`docs/overhaul/r24/07b2r4c-exchange.md`) runs the three tests and a fit with a real exchange in it, on the session's plays.
