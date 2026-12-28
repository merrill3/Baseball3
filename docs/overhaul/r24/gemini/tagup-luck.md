# Outside question 13: is the "luck" on tag-ups real? (Dec 28, 2026)

The facts are the runner session's sheet (`tools/lib/audit/r24-07b2r5c/q13-facts.md`), word for word; the architect's opening adds no number, and the one fact added at the end is from a run (`tools/lib/audit/r24arch/out/legs.txt`). **Held, not yet given to the owner** (one question at a time; `state.md` 580a). The answer is tested before anything is built on it.

```
I'm building a baseball simulation whose baserunning is checked against MLB's public Statcast data (Baseball Savant, 2024 to 2026). One part has a number in it that we can't tell is real: on tag-ups from third, MLB's runners' choices and outs are spread over a wider range of time than our clock can account for. I'd like help finding out how much of that spread is real play-to-play variation and how much is our own timing error. Please use web search for published sources (Savant's arm-strength and baserunning pages and CSV notes, MLB.com, Tom Tango's blog, FanGraphs and its community research, Baseball Prospectus, The Hardball Times, biomechanics and coaching papers), and keep three things apart in your answer: (a) what is published, with the source and how many plays; (b) your own reasoning; (c) guesses. Push back wherever our own tables contradict our framing, and say so if a number looks wrong or mislabelled.

Everything below the line is our fact sheet. Every number in it was taken from a run, not from memory.

----------------------------------------------------------------------
FACT SHEET for outside question 13 (steps 7b2r5c and 7b2r5d; every number is from the file named beside its table, in tools/lib/audit/r24-07b2r5c/out/ or r24-07b2r5d/out/, or from the game's code. Regular seasons 2024 to 2026 through what is published; 2026 also shown apart; Denver left out)

THE PROBLEM
   1. A runner on third tags up on a caught outfield fly. At the same seconds to spare on our clock, some MLB runners go and some hold, over a much wider range than we can account for: the choice has a width (one standard deviation) of .41 s, our game's runner .24 s.
   2. MLB's outs at home don't come on the close tries. Two of three come on tries that had .2 s or more to spare over what the score of the inning asks. In our game 1 of 14 do.
   3. Something worth about .35 s a play is in MLB's plays and not in our clock. We can't tell if it is REAL (the exchange, the throw's speed, its line, where the outfielder stood, the tag) or OUR ERROR in timing MLB's plays from public data.

THE WORDS
   - "Seconds to spare": when the tag would be put on him, less when he would get home, had he gone. Plus: he is there first. OUR clock, worked out for each play. No MLB tracking of the throw or the runner was read.
   - "The price": how sure he must be for the try to pay in runs: 75 of 100 with none out, 42 with one out, turned into seconds with an error of .2 s: +.16 s and -.05 s. "Over the price": seconds to spare less that.
   - "Tries": he went for home, safe or out. "Outs of tries": thrown out there, of 100 tries.
   - "Luck": seconds that change from play to play and that our clock can't see. In the reading, the runner sees them (he watches the play) and then judges with an error of .23 s of his own.
   - "Asks": how many seconds over the price he wants before he goes.

HOW OUR CLOCK IS MADE (six lines)
   1. The throw leaves: .95 s after the catch in left and right, .90 in center.
   2. A turn on top, by the angle between his run to the ball and the line of his throw: none under 30 degrees, .45 s from 120 up.
   3. The throw flies at that outfielder's season arm strength (Savant), slowed by air: at 89 mph, 250 ft in 2.66 s, bounce or relay not timed.
   4. .42 s more on every throw to the plate, then .12 s for the tag. The .42 was fitted on these plays; we don't know its cause.
   5. The runner leaves .1 s after the catch, runs 90 ft at his season Sprint Speed (Savant), with a curve that gets him to speed (.74 s; fitted on Savant's 90-ft splits).
   6. Where the ball was caught: the public chart's point. Where the outfielder started: the usual spot for that batter's side and bases, not that play's.

THE TABLES
A. The choice and the outs by seconds over the price (out/mix.txt). MLB: 4,508 flies, 85 outs. Ours: 8,276 flies in six of our seasons, 181 outs.
   seconds over the price   MLB: flies, tries of 100, outs of 100 tries   2026 alone: flies, tries      ours: flies, tries, outs of tries
   -.6 to -.4                116    3   33 (1 out)                           34    3                       207    1  100 (2)
   -.4 to -.2                169   14   25 (6)                               59   17                       263    9   96 (22)
   -.2 to 0                  201   24   13 (6)                               65   22                       375   36   66 (89)
   0 to .2                   245   45   12 (13)                              68   44                       466   67   17 (54)
   .2 to .4                  305   71   16 (35)                             106   71                       547   92    2 (12)
   .4 to .6                  313   85    3 (9)                              104   89                       528   97    0 (1)
   .6 to .8                  293   95    4 (11)                              91   96                       530   99    0
   .8 to 1.0                 320   98    0 (1)                              108   98                       611  100    0
   1.0 to 1.2                352   99    0 (1)                              117   98                       622  100    0
   1.2 up                   2105  100    0 (1)                              705  100                      3919  100    0
   The flies themselves match: seconds to spare, 10 25 50 75 90th: MLB -.10 .42 1.14 1.65 2.00, ours -.10 .42 1.15 1.69 2.01.

B. Of all outs at home, how many of 100 come at each distance from the price (out/luck.txt)
                              under -.2   -.2 to .2   .2 to .4   .4 to .8   over .8   | outs of 100 tries
   MLB                             9          22          41         24          4    | 2.3
   MLB 2026 (25 outs)             16          20          44         20          0    | 2.0
   Ours                           14          79           7          1          0    | 2.5

C. Where half of MLB's runners go (s over the price) and the width of the choice (out/choice.txt; by field from a check with the same code)
   all +.12, width .41 | 2024-25 +.14, .41 | 2026 +.10, .41 | ours .00, .24
   by field: left +.14, .46 | center +.19, .33 | right +.08, .39
   by launch angle: 20 degrees or less -.21, .72 (few plays) | 20 to 35 +.02, .45 | 35 to 50 +.11, .35 | over 50 +.21, .36
   by his arm (season): under 86 mph +.13, .51 | 86 to 90 +.13, .40 | 90 up +.10, .31

D. Goes and outs read together on 2024-25, luck held at a size; "worse" is points of log-likelihood under the best (errors in brackets; out/luck.txt). Then MLB's own flies played with those numbers.
   luck        more on the throw home   asks over the price   worse, 2024-25; 2026    tries, outs of tries    outs of 100 at: under -.2, -.2 to .2, .2 to .4, .4 to .8, over .8
   .07 (ours)        .40 (.03)               +.16 (.02)           179;  78               82.2   1.3              10  74  13   2   0
   .20               .34 (.02)               +.08 (.01)            46;  20               82.3   2.1              12  53  23  12   0
   .35               .33 (.02)               +.04 (.02)           best; best             82.2   2.5              15  39  21  21   4
   .50               .36 (.03)               +.01 (.02)            19;  13               82.7   2.7              17  32  17  23  11
   MLB                                                                                   82.2   2.3               9  22  41  24   4
   READ IT SO: tries come out right at any size. Only the width and where the outs come call for the luck. Even at .35 our outs bunch nearer the price than MLB's.

E. Two patterns our clock misses, both again in 2026 (out/come.txt, out/score.txt)
   - How far the outfielder ran IN to the catch: the more, the fewer MLB runners go beyond what our seconds say (+22 points of likelihood; +20 on 2026 with 2024-25's size). As a clock change it would need a throw about a second quicker after a long run in, which we don't believe. It doesn't shrink the luck.
   - The runner's speed: each ft/s of Sprint Speed is worth .06 s less at home than our clock gives (our clock: about .12 s). The outs say so too: with 0 to .3 s to spare, 22 of 100 tries by fast runners are out (45 tries), 6 of 100 by slow ones (85 tries).

WHAT WE CAN'T SEE IN PUBLIC DATA
   - The catch-to-release on that play; the throw's speed and line on that play, its bounces, a cutoff man; where the outfielder stood that day; the catcher's catch and tag; when the runner left the bag; a runner who broke and went back; a throw that made him hold.
   - The chart's point and Savant's hit distance agree within a foot on most flies: they are one measurement, so we can't use one to check the other.

WHAT EACH ANSWER WOULD CHANGE
   - The exchange, the throw's speed and its line together vary by about .3 s or more a play: the luck is real. We put it in the game, where it belongs (the throw), and MLB's outs should follow.
   - They vary by .15 s or less: most of the luck is our own error in timing. We don't put it in. The runner then asks about .1 s more, and the outs' places can't be judged by our clock.
   - In between: only the measured part goes in.

THE QUESTIONS
   1. How much does an outfielder's catch-to-release vary from play to play: for one man, and between men? On throws to the plate after a caught fly, if anyone has measured it. The spread, not only the mean.
   2. How much does the speed of the throw vary from play to play for one outfielder? Savant lists a season arm strength; is it published throw by throw anywhere?
   3. How often is a throw to the plate off line, short, or cut off, and what does that cost in seconds at the tag? Any measured accuracy (feet from the plate, or the share a catcher takes in place)?
   4. How far from his usual spot does an outfielder stand, play to play, with a man on third and fewer than two out?
   5. What is known, measured, about the choice to tag for home: by score, by inning, by the third base coach? We found MLB asks .18 s (.03) more when behind by 3 or more and nothing past luck at any other score. (Seen in search results only, not read: community.fangraphs.com "Are Third Base Coaches Too Hesitant in Sacrifice Fly Situations?"; tht.fangraphs.com "To Go or Not to Go?"; a 2026 Baseball Prospectus piece on sacrifice flies.)
   6. Does an outfielder who catches the ball moving toward the plate release sooner or throw harder than one standing still? By how much, measured?
   For each: say what was measured, on how many plays, by whom, and what is only opinion.

----------------------------------------------------------------------
ONE MORE FACT, AND TWO MORE QUESTIONS
   A check on table E's second line, from other data: on Savant's own running splits (home to first, by 5 ft; 533 runners in 2024 and 549 in 2025, joined to their season Sprint Speed) each ft/s of Sprint Speed is worth .11 s over the 90 ft (error .002; by thirds of the way .033, .034, .044). So the legs give about what our clock gives (.12), and the .06 seen on tag-ups is not in how runners get up to speed over 90 ft as the splits measure it.
   7. Why would a fast runner gain only half as much on a tag-up from third as he does from home to first: the slide and the last steps into the plate, a later or more careful break from the bag, better throws made against fast runners, or how fast and slow runners are chosen for such plays? Is anything measured?
   8. Which of our numbers or readings is most likely to be misleading us, and what one check on public data would you run first?

```

**Given to the owner Dec 28, 2026; answered the same day.**

## The answer in short (whole in `answers/2026-12-28-1535-1.md`), and what is being tested (`state.md` 580b)

- **Its verdict:** the .35 s is a mix of real variation and our clock's own error; don't put it into the game's throws yet. One size of luck can't move the outs a quarter-second from the price.
- **Its pushback from our tables:** (1) luck the runner sees before he goes (the fielder's true depth, the catch coming in or off balance) widens the choice; luck after the catch (the exchange, the throw, the hop, the tag) makes outs on good margins and doesn't; (2) Savant's outfield arm strength is the average of the top 10% of throws, so our throw is too fast by an amount that grows with distance, and a flat .42 s can't stand in for it; (3) that one tilt would make the run-in pattern, fast runners' outs (they sit on shallower flies in the same band of seconds), the swing by launch angle and the outs at .2 to .4 s; (4) the price's label (.2 s) doesn't give +.16 and -.05; (5) the Baseball Prospectus piece is from 2025.
- **Published, as it reports:** no public measure of outfielders' catch-to-release, throw speed by throw, or accuracy at the plate; physics pieces on the cutoff and the bounce throw (The Hardball Times); coaches read as too careful on sacrifice flies (FanGraphs community 2021, 3,174 flies; Baseball Prospectus 2025). Its sizes for the exchange, the throw and the tag are guesses.
- **Its one check:** going and outs by the catch's distance from home, with launch, speed, arm and outs in one reading; the width inside fixed bands.
- **Checked by the architect:** the top 10% is on Savant's own page: true. The price: the code uses hypot(.2, .12) = .233, which gives +.157 and -.047; the sheet's words left the .12 out. **The rest goes to paper 7b2r5f.**
