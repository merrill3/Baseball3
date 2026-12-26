You are helping me find out why a physics-based baseball simulator differs from MLB in ONE area: the height at which slow pitches (sliders, sweepers, curveballs, changeups) are missed. I need your web search and your baseball knowledge, not code. Everything below is measured, not guessed. Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
MLB hitters miss slow pitches mostly at the knees and below. In my simulator the misses sit about 0.2 to 0.3 ft too high. I have traced it to two separate faults: my pitchers don't throw sliders and sweepers low often enough, and my hitters swing at far too many HIGH curveballs and changeups.

=== DATA ===
MLB: Statcast. Tables A and B: 2024 to 2026. Tables C and D: 2025 and 2026. Bunts out. Simulator: three full 162-game seasons read by the same script. Heights are plate_z in feet; the strike zone is about 1.5 to 3.4.

A) Share of pitches thrown, swings per pitch, and misses per swing, by height
height (ft)             <0.5  0.5-1 1-1.5 1.5-2 2-2.5 2.5-3 3-3.5 >3.5
Slider    thrown  MLB   .06   .09   .17   .22   .21   .14   .07   .04
                  Sim   .03   .07   .15   .24   .27   .16   .06   .03
          swings  MLB   .10   .27   .45   .60   .65   .57   .40   .13
                  Sim   .09   .21   .37   .54   .62   .61   .51   .19
          misses  MLB   .97   .86   .60   .34   .18   .15   .26   .45
                  Sim   .93   .86   .66   .37   .22   .18   .28   .52
Sweeper   thrown  MLB   .04   .07   .15   .23   .23   .16   .08   .04
                  Sim   .02   .04   .12   .25   .31   .18   .06   .02
          swings  MLB   .08   .21   .37   .53   .58   .53   .38   .12
                  Sim   .09   .20   .33   .47   .54   .53   .44   .16
          misses  MLB   .99   .86   .60   .34   .20   .17   .24   .39
                  Sim   .88   .83   .61   .35   .23   .21   .28   .46
Curve     thrown  MLB   .09   .11   .17   .20   .18   .13   .07   .05
                  Sim   .06   .10   .16   .22   .23   .14   .06   .05
          swings  MLB   .13   .32   .51   .60   .54   .40   .20   .03
                  Sim   .13   .22   .37   .50   .55   .53   .45   .16
          misses  MLB   .96   .77   .50   .26   .13   .10   .13   .22
                  Sim   .91   .81   .53   .29   .18   .15   .21   .41
Changeup  thrown  MLB   .06   .10   .19   .23   .20   .12   .06   .03
                  Sim   .03   .09   .18   .24   .23   .13   .05   .04
          swings  MLB   .05   .22   .49   .66   .69   .56   .33   .08
                  Sim   .04   .18   .38   .57   .65   .65   .57   .25
          misses  MLB   .91   .74   .50   .31   .20   .16   .18   .29
                  Sim   .80   .73   .56   .34   .21   .18   .22   .35

B) Which part is to blame: % of all misses at the wrong height, now, and if I swap in one MLB part at a time
             now    MLB's thrown   MLB's swings   MLB's misses per swing
Slider       13.9   7.4            11.6           12.0
Sweeper      13.1   6.2            13.4           11.1
Curve        17.7   14.0           9.2            12.7
Changeup     8.9    6.2            3.6            9.1
So sliders and sweepers are mostly about where they are thrown; curves and changeups mostly about which ones get a swing.

C) Where they are thrown, by strikes: average height, SD, and % under 1.5 ft
                 0 strikes            1 strike             2 strikes
Slider    MLB    2.12  .87  23.1%     1.94  .88  30.5%     1.69  .93  41.8%
          Sim    2.12  .77  19.7%     2.03  .76  22.9%     1.83  .80  29.8%
Sweeper   MLB    2.21  .81  18.3%     2.02  .82  25.5%     1.84  .86  34.0%
          Sim    2.21  .71  14.3%     2.13  .69  16.3%     1.99  .72  20.3%
Curve     MLB    2.11  .97  25.5%     1.86  .97  35.4%     1.53  1.04 48.8%
          Sim    2.13  .91  23.5%     1.98  .89  29.3%     1.65  .93  40.1%
Changeup  MLB    2.02  .86  26.6%     1.84  .86  34.4%     1.69  .88  42.0%
          Sim    2.04  .81  25.0%     1.96  .79  28.5%     1.80  .86  35.4%
Four-seam MLB    2.72  .78            2.84  .80            3.06  .85
          Sim    2.74  .76            2.82  .76            3.05  .74
Pitches in the zone match within 3 points for every type (sliders 44.9% MLB, 47.3% mine). In the dirt (under 0.5 ft): sliders 5.8% MLB, 3.0% mine; curves 9.3% and 5.4%.

D) Swing % at the same height, by strikes (0, 1, 2)
              HIGH, 3.0 to 3.5 ft       LOW, 1.0 to 1.5 ft
Slider    MLB   22  46  67              33  46  53
          Sim   38  60  71              22  36  50
Sweeper   MLB   18  42  64              25  37  45
          Sim   28  52  62              17  32  47
Curve     MLB    8  21  45              30  53  65
          Sim   28  58  73              17  33  54
Changeup  MLB   19  34  52              35  47  58
          Sim   44  60  71              23  34  50
Four-seam MLB   46  69  81               6   9  16
          Sim   39  58  70              11  19  32
So MLB hitters take high curves even in the zone, especially early in the count, and chase low ones. Mine judge every pitch type nearly the same way by height. Fastballs show the opposite fault.

E) One thing I already found in MLB data: swings on each pitch type center lower the more the pitch drops late. With f = how many feet more a pitch falls over its last 29 ft than an average four-seamer, the center of swings moves down by about 1.06 x (1 - exp(-f / 0.60)) ft. It holds across all eight types and on a season it wasn't fitted to.

=== HOW THE SIMULATOR WORKS ===
Pitcher: picks a type, then a target. With a chance set by the count the target is in the zone, 0.3 to 0.9 ft inside an edge, low or high by a chance for that type and count. Otherwise it is off the plate by a drawn distance, usually past one edge. With two strikes there is a small extra chance to bury it. Then a bell-curve miss is added, sized by the pitcher's command, the same for every pitch type, plus a small random change in each throw's break.
Hitter: sees where the pitch will cross with a random error (smaller for better hitters), and swings if that spot is inside a line set by the count. A slow pitch that isn't recognized is seen partly as a fastball, so it looks higher than it really is. BUT that mistake may only move a pitch TOWARD the zone, never away from it. So a low curve looks like a strike and gets chased, while a high curve never looks too high. I suspect this one-way rule is a big part of the fault. The line has one small in-or-out shift for each pitch type but no idea of UP versus DOWN. There is also a chance to take the pitch no matter what, by count and type.

=== WHAT I ALREADY KNOW ===
- Overall swing rate, miss rate, strikeouts, walks and zone % are close to MLB for each type. Please don't suggest general recalibration.
- I tried shifting the hitter's judged height by a fixed amount per degree of drop. High curves came right (22% swings), but strikeouts rose 3.9 points and walks fell from 8.4% to 5.2%, because hitters chased at both ends. So the rest of the swing rule has to be refitted with it.

=== QUESTIONS, IN ORDER ===
Q1 (most important). Why do MLB hitters let high curveballs and changeups go, even in the zone, and mostly with 0 or 1 strike? Rank the causes: the pitch "pops up" out of the hand and is read as a ball, hitters sit on fastballs early, hitters choose not to swing at pitches they can't damage, umpires call it less often, or something else. For each, say how it would differ by count, by pitch type and by hitter quality.
Q2. How do MLB pitchers get sliders and sweepers down so often without losing strikes? Is it lower targets, more misses low than high, a wider spread up and down than fastballs, or chasing with 2 strikes only? Is there published data on intended target versus actual location by pitch type (catcher's glove targets, command studies), with the size of the miss up-down and side to side?
Q3. Do pitchers miss differently by pitch type: is a slider's or curve's miss larger up and down than a fastball's, and is it tilted along the arm slot? Numbers with sources, please.
Q4. What is known about how early hitters recognize a curveball or changeup, and how that changes their swing decision by height? Sizes from vision, occlusion or VR studies, or from Statcast bat tracking.

=== HOW TO ANSWER ===
- For each claim say: SOURCED (with a link you actually opened) or MY REASONING. Don't mix them.
- Rank your explanations and give each a rough probability.
- For your top two in Q1 and your top one in Q2, give a test I can run on public Statcast columns (name the columns), with the result you predict in numbers and the result that would prove you wrong.
- If the published evidence is thin, say so. A plain "nobody has measured this" helps me.
- Don't write code. Answer Q1 and Q2 fully before moving on. If you run out of room, stop there and I'll ask for the rest.
