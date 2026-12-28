# Outside question 8, corrected: why does a throw to the plate cost .33 to .42 s more than a throw to third? (Dec 28, 2026; `state.md` 569a, 570, 570a, 570b)

The first version of this question (`throw-home.md`) left the outfielder's catch-to-release out of what it told the reader, so its answer's main point answered a wrong input. This is the question again with every number taken from the session's logged runs and tables (570, 570b). The answer in short and the architect's tests go at the end when it comes back.

```
FIRST, ABOUT YOUR LAST REPLY (it answered my short correction note; the full corrected question follows below)
- "1.05 s against 1.8 s" was my rough hand sum, and it gave third no turn. The fitted totals are in the tables below: at the median 1.38 s at third and 1.69 s at home on caught flies. The fitted turn replaces my engine's own turn and applies to both bases.
- The safety margin is NOT shared between bases. The fit has six free "how sure he wants to be" terms: fly home and fly third, each at none out and at one out, and hit home and hit third at two out. A second fit uses only out-or-safe among runners who tried, and separate fits at none out and at one out were run too; all give the same offsets (below).
- Your point that runners trying for third survive negative margins better than runners going home is right, and it is in my tables: it is the "no play" share at third in item 8 below. I can't tell whether it is selection (a runner who must be safe 89 times in 100 goes only when he sees something my clock can't) or throws that never become a play.
- Your physical check: on the fitted clock the median play from 250 to 280 ft gives the runner +0.39 s, and MLB's runners go 74 of 100 with 8 outs per 100 tries; from 220 to 250 ft it gives him -0.07 s, and they go 28 of 100 with 16 outs per 100 tries. What makes me believe the clock: with it, what runners going home ask for matches the run-expectancy price to 0.02 s at none out AND at one out (item 3). With home at +0.2 s instead, they would be asking 0.2 s more than the price at both. Please tell me if that argument is circular.

I'm building a baseball simulation that is checked against MLB Statcast data (2024 to 2026). This is a corrected version of a question I asked you before: my first version left out part of my own defense clock, so please disregard that version and its answer. Please search for published measurements, keep what a source measured apart from your own reasoning, and push back if my framing is wrong.

THE PUZZLE IN ONE LINE
Fitted to MLB's plays, the defense needs 0.33 to 0.42 s MORE to get a runner at home plate than to get one at third base, at the same throw length, arm and runner. It shows on caught flies and on hits alike. I can't find the cause.

HOW MY SIMULATION TIMES THE PLAY (every number logged from runs, not from memory)
Runner (a tag-up): starts from rest on the base at the catch, reaches his own Statcast sprint speed along an exponential curve with a time constant of 0.74 s (fitted to Savant's 90 ft running splits; it misses them by about 20 ms), and runs 90 ft. No slowing for a slide or for holding the bag, at either base.
Defense on a caught fly:
  catch to release: 0.93 s (logged 10th / 50th / 90th: 0.88 / 0.93 / 0.97), the same toward every base
  plus a turn of 0 to 0.35 s: nothing while the target is within 30 degrees of the direction he was running, rising to the full 0.35 s at 120 degrees (the size is fitted to the plays, one rule for both bases; on caught flies the median outfielder needs about the same share of a full turn toward home as toward third, 0.82 and 0.85)
  the throw leaves at his Statcast arm strength (league 10th / 50th / 90th: left field 82.5 / 86.6 / 90.5 mph, center 83.0 / 87.4 / 93.0, right 84.2 / 88.6 / 93.3)
  flight: average speed 0.90 of release speed up to 100 ft, sliding to 0.68 at 300 ft. Example: 250 ft at 89 mph takes 2.66 s (plain air drag would give 2.54 s)
  the receiver takes 0.12 s to put the tag down, at every base.
On a hit the clock is the same catch-to-release and turn, plus 0.33 s for picking the ball up off the ground (fitted to the plays; the same number for every kind of ball).

THE DATA
Baseball Savant's baserunning plays, each joined to the batted ball; every MLB ball replayed through my simulation's field to get "seconds to spare for the runner on my clock" (positive: my clock says he beats the throw).
Third to home on a caught fly: 4,508 plays; 82 of 100 tried; 2.3 outs per 100 tries.
Second to third on a caught fly: 9,552 plays; 33 of 100 tried; 1.9 outs per 100 tries.
Third to home by how deep the fly was caught (launch angle up to 50 degrees, 3,958 plays; seconds to spare on the clock described above, 10th / 50th / 90th):
  220 to 250 ft: 28 of 100 went, 16 out per 100 tries; -0.79 / -0.49 / -0.20
  250 to 280 ft: 74 went, 8 out per 100 tries; -0.37 / -0.03 / 0.30
  280 to 310 ft: 97 went, 1 out per 100 tries; 0.12 / 0.54 / 0.91
  310 ft and deeper: 100 went, 0 out; 0.75 / 1.20 / 1.70
Outs per 100 tries going home on a fly, by seconds to spare on the clock described above (the luck of the count in brackets):
  -0.6 to -0.4: 10 (4) | -0.4 to -0.2: 19 (4) | -0.2 to 0: 11 (2) | 0 to 0.2: 3.5 (1.2) | 0.2 to 0.4: 2.4 (0.9) | 0.4 to 0.6: 0.3 (0.3)
The same for the other plays, but on my game's own slightly different clock (the runner starts at a steady 20 ft/s per second, and there is no turn on a throw to third), so read the shape and not the exact seconds:
  third on a fly: under -0.6: 9 (3) of 86 tries | -0.6 to -0.4: 10 (4) of 60 | -0.4 to -0.2: 8.9 (2.6) of 135 | -0.2 to 0: 5.7 (1.5) of 263 | 0 to 0.2: 2.1 (0.7) of 387
  home on a two-out single: -0.4 to -0.2: 21 (10) of 20 | -0.2 to 0: 13 (4) of 69 | 0 to 0.2: 11.6 (2.7) of 157 | 0.2 to 0.4: 9.0 (1.8) of 271 | 0.4 to 0.6: 6.0 (1.2) of 393

WHAT THE FITS SAY (seconds ADDED to my defense clock; error in brackets; fitted on 2024-25, 2026 kept apart)
The whole fit (tries and outs, a per-play error for the runner's read, how sure he wants to be for each base and number of outs):
  home +0.42 (0.03), third +0.09 (0.05). 2026: home +0.41 (0.05), third -0.04 (0.08).
The race alone (out or safe among runners who tried, no holds in it): home +0.42 (0.02), third +0.09 (0.03).
By outs: none out home +0.35 (0.06), third +0.16 (0.04); one out home +0.46 (0.03), third +0.05 (0.03).
High, easy flies only (about 4.8 s of hang time, no long run for the fielder): home +0.44 (0.07), third +0.12 (0.07).
On hits (second to home and first to third on two-out singles), the throw home needs the same extra as on a fly: -0.07 (0.08) different.
Made-up runners with a known +0.5 s hidden at third: the fit gives back 0.44 to 0.61. So third is not hiding half a second.
Total "glove to hand plus anything more at the base" that MLB's plays ask for (10th / 50th / 90th): a fly to third 1.10 / 1.38 / 1.45 s; a fly home 1.43 / 1.69 / 1.78; a two-out hit to third 1.40 / 1.49 / 1.67; a two-out hit home 1.73 / 1.80 / 1.99.

WHAT I HAVE RULED OUT, WITH THE TEST
1. A missing catch-to-release. Mine is 0.93 s. Left free as one number for both bases, MLB's plays ask for 1.03 s (2026: 0.89). Holding it at a set catcher's 0.65 s fits clearly worse and makes the home-third gap larger (0.67 s), not smaller.
2. The defense conceding the run to hold other runners. With a runner on third alone, at 250 to 280 ft he goes 83 of 100 with 8 outs per 100 tries; with other runners on, 78 and 8 to 12. Second to home on a single is the same with and without a runner on first.
3. The runner's caution. With the price of a tag-up read from a run-expectancy table (after the catch: home must be safe 74 of 100 with none out and 33 with one out; third 67 and 89), MLB's runners going home ask for exactly that price (fitted +0.15 and -0.08 s; priced +0.15 and -0.10). Runners to third ask about 0.15 s more than the price.
4. The throw's flight rule. With plain air drag in place of my rule the gap between home and third is 0.35 s (2026: 0.43).
5. Throw length: the missing time doesn't grow with the length of the throw, within plays to home or within plays to third; and it is there on high easy flies.
6. A softer throw home. On Savant's speed of every throw, taken as a share of the thrower's listed arm strength (10th / 50th / 90th) on close plays with one lone runner: singles, throws home 0.62 / 0.97 / 1.06 (971 throws), throws to third 0.63 / 0.85 / 1.01 (1,546). At the same throw length, throws home are 0.01 to 0.04 of his arm strength HARDER than throws to third, not softer. On caught flies, throws home 0.80 / 1.02 / 1.07 (224); I have no throws to third on flies to compare. Soft throws home (under 0.75 of his figure) are only 6 to 10 of 100 on close flies.
7. A hidden error at third: see the made-up runners above.
8. One thing the plays CANNOT settle: whether the throw home is slow, or whether a share of throws never become a play at the base (cut off, up the line, thrown to another base). Letting a "no play" share free at home alone changes nothing (it comes out 16 of 100 and home stays +0.40). Letting it free at BOTH bases, the plays ask for a large share at third (about 75 to 80 of 100; it rests on only 8 outs in 86 tries that my clock calls lost by 0.6 s or more), and then home's seconds can be anything from 0 to +0.4 with 72 down to 18 of 100 throws home "no play", all fitting equally well. Against a big share at home: with one out a runner needs to be safe only 33 times in 100, so if most throws home were no play he should go on nearly every fly, yet MLB's runners hold on about half of the flies at -0.4 to -0.2 s; and few close throws home are soft (item 6).

WHAT YOUR EARLIER ANSWER ALREADY GAVE ME (so you needn't repeat it)
- No public leaderboard or paper measures a catcher's catch-to-tag time, or how often throws home are cut off or bounced.
- Slide studies (Ficklin and Dapena 2016; Hosey et al. 2003): a head-first slide costs about 0.05 s against running through, and running to a stop without sliding is clearly the slowest.
- A clean one-hop throw is about as fast as an air throw.
- Your own reasoning put the catcher's setup and sweep tag at +0.15 to +0.25 s.
Your other two pieces (a missing baseline exchange of 0.4 to 0.55 s, and a fitting artifact of 0.2 to 0.3 s at third) came from my wrong description and are ruled out by tests 1 and 7 above.

MY REMAINING GUESSES (none measured)
a. The catcher's tag: he must leave the lane open, catch the ball in front of the plate and sweep back, and the runner can slide wide or past the plate, where at third the fielder straddles a fixed bag.
b. Holding the bag: a runner going to third has to stop ON the bag, while a runner going home can cross the plate at full speed. My runner clock slows for neither. If stopping at third costs him 0.05 to 0.15 s, my fit would have put that into third's clock as "the defense is quicker there", and the true gap at the plate would be that much smaller.
c. Accuracy: the plate is a harder target (the catcher can't leave it, and the throw is aimed low through a cutoff man), so more throws pull the catcher off line or arrive on a short hop. That is a spread of extra time, not one number. (Effort is ruled out by item 6.)

WHAT I NEED FROM YOU
1. With the corrected clock, how would you now split 0.33 to 0.42 s between the catcher's tag, the runner stopping at third, off-line throws, and "no play" throws? Say where you are reasoning and not citing. Does a +0.15 to +0.25 s sweep tag still look right to you, or too small or too large?
2. Anything INDIRECT that bounds the catcher's part: frame-by-frame or broadcast studies of plays at the plate, college or amateur tracking, catcher-coaching timing drills, replay-review data on plays at the plate against plays at third, or studies of tag plays on steals of home.
3. Anything that bounds "no play" throws: how often the cutoff man cuts a throw home, how often a throw home is off line enough that no tag is tried, from any level of baseball.
4. Is there a difference between home and third that I haven't listed and that could be worth 0.1 s or more? For example the runner's start (a runner on third watching the catch with the coach beside him), where the runner's path ends (the back of the plate against the near edge of third base), the third baseman's position on a tag-up (already at the bag) against the catcher's, or anything in how Statcast or the scorer records these plays.
5. How does Statcast define an outfielder's "arm strength" (which throws it averages), and is there any published speed, height or hop count of throws home against throws to third?
6. Is there a public data source I could use to MEASURE it myself: tracked throw arrival times, tag times, or the position of the ball when the runner reaches the base?
7. Which number above is most likely to be misleading me this time?
```

*Every number is from 570, 570b and 570d (`tools/lib/audit/r24-07b2r4c/out/`) or 561's table; the session that holds the plays read this text against its tables and six corrections of its are in (570e). Not checked by it: the arm-strength percentiles by field and item 2 of the ruled-out list (the architect's, `r24arch/home566.py`).*

## The answer in short (Dec 28, 2026; asked in a fresh chat, so the opening block above wasn't needed), and what is being tested (`state.md` 570g)

**Its main point, from our own table by outs:** home less third is .19 s with none out and .41 with one out, and nothing physical at the plate changes with the outs. The four offsets go in the order of how bold the runner is (home one out +.46, home none out +.35, third none out +.16, third one out +.05). Its reading: a real gap of about .25 to .35 s at the median play, and .08 to .15 s made by the fit, because our catch-to-release is nearly one number (.88 .93 .97) where real catches vary, the runner sees the bad ones and our clock doesn't, so tries at -.5 s are the ones with a hidden delay. The made-up runners couldn't show it: they were drawn from the same model.

**Its split of .33 to .42 (all reasoning, it says so):** the catcher's tag on a throw on line +.10 to +.16 (down from its earlier .15 to .25); stopping on third against sliding past home +.05 to +.10; throws off line costing more at the plate +.05 to +.10; no-play throws +.03 to +.08 (10 to 18 of 100); made by the fit +.08 to +.12.

**Published, as it reports them (the architect checked only the first):**
- Savant's arm strength is the average of a fielder's hardest throws: outfielders the top 10 of 100, second, short and third the top 5, first the top 1. *Checked on Savant's own page.* So a hard throw home sits at or over 1.0 of the figure and routine throws under it (570d's .97 and 1.02 against .85).
- With 18 in bases (2023 on) the runner's way is 87 ft 1 in from third to the plate's front and 87 ft 9 in from second to third, edge to edge; our clock runs 90.0 ft, and Savant's 90 ft splits are home to first after a swing.
- Replays: plays at the plate are reviewed far more than plays at third (2014: 225 against 134), and blocking the plate is reviewable where blocking third isn't.
- Hosey 2003 (200 frames a second, 20 college players): head first 3.65 s, feet first 3.67, running through quicker than both.
- No published count of throws home cut off, and no published speed, height or hops of throws home against third.

**Its own guesses of other differences:** a runner on third starts on the coach's word facing home, one on second can't see a catch in right field behind him (.08 to .18; test by field); on two-out singles the runner on second has 4 to 6 ft more lead than the one on first (.12 to .20, hits only); the catcher sees ball and runner across each other (.05 to .10); check that second-to-third tag-ups with a runner also on third aren't in third's pool.

**Ways to measure it, as it gives them:** SMT's minor league tracking (*for its entrants; not ours to fetch*), and counting frames on MLB's own video for 40 close plays at each base (catch, release, the receiver's catch, the tag).

**Being tested by the session that holds the plays (570g):** a delay the runner sees and our clock doesn't, in the fit and in made-up runners fitted without it; both fits by field; third without a runner on third; the true feet; the leads on singles.
