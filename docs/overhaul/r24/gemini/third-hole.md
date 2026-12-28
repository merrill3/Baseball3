# Outside question 11: the third baseman toward the hole (Dec 28, 2026)

The facts are the infield session's sheet (`tools/lib/audit/r24-07b2f6/q11-facts.md`), word for word; the architect's opening and questions 6 and 7 add no number. Given to the owner Dec 28. The answer is tested before anything is built on it (`state.md` 574b).

```
I'm building a baseball simulation whose fielding is checked against MLB's public Statcast data (Baseball Savant's infield outs-above-average play tables, 2024 to 2026). One miss has survived three rounds of measuring and I'd like help finding its cause. Please use web search for published sources (Tom Tango's and MLB's write-ups of infield Outs Above Average, Savant's own pages and CSV notes, MLB.com, FanGraphs, Baseball Prospectus, coaching material, papers), and keep three things apart in your answer: (a) what is published, with the source; (b) your own reasoning; (c) guesses. Push back wherever our own tables contradict our framing, and say so if a number looks wrong or mislabelled.

Everything below the line is our fact sheet. Every number in it was taken from a run, not from memory. It is long because the tables are whole.

----------------------------------------------------------------------
FACT SHEET for outside question 11 (7b2f6; every number from the file named beside its table in tools/lib/audit/r24-07b2f6/out/, or from the game's code; 2024 and 2025 regular seasons unless said; 2026 read apart and never fitted; Denver left out where a ball's launch angle or seconds are used)

THE PROBLEM. In the same time, MLB third basemen stop fewer hard ground balls to their glove side (toward the shortstop) than our game's third baseman, but about as many to their bare-hand side (toward the line). It repeats in 2026, and we can't say why.

THE WORDS
   - "Hole": between the third baseman and the shortstop. For the third baseman it is his GLOVE side, for the shortstop his bare-hand side (right-handed throwers).
   - "Hard ground ball": 85 mph or more off the bat, launch angle under 10 degrees, no bunts.
   - "Feet aside": how far from his starting spot the ball crosses, measured across the line from home to him.
   - "Seconds he has": from contact until the ball is level with him, straight out from home at his depth. OUR game's ball flight at the MLB play's exit speed and launch angle; no MLB clock was read.
   - "Stops": he has the ball, out or not. "Of 100": of the balls charged to him.
   - Directions: degrees from the line home to second. -45 is the left field line, 0 is second base.
   - "Ours": our game's fielders, playing the same MLB balls. "Ours less MLB": plus means ours does more.
   - "Charged": Savant's table lists each play under one fielder. A ball that goes through is listed under a fielder too, by a rule Savant doesn't give in the file. For ours we copy its habit: a ball through is handed to a fielder by chance, in the shares Savant uses for that direction, batter's side and speed. *We can't copy how it depends on where he stood that day.*
   - "Savant's point": the place where a ball was fielded, in steps of 15 ft. So are the starting spots. We spread both evenly over their 15 ft, so one play is uncertain by up to 7.5 ft each way. For a ball NOBODY touched the point is worked out by Savant, not seen.
   - MLB's plays: Savant's fielder table joined to its search file for the launch angle; 65 of 100 plays join one to one, weighted back to all (question 9's sheet).

HOW OUR THIRD BASEMAN GETS TO A BALL (from the code)
   1. Start: his usual spot against that batter's side, with a spread from play to play. Degrees, 10 50 90: right-handers -41.2 -36.6 -32.1, MLB -39.6 -35.4 -33.5; left-handers -31.8 -25.3 -20.2, MLB (2025) -30.8 -26.4 -18.4. Depth 120 and 121 ft, MLB 118 and 121. (yr.txt)
   2. First step: .24 s after contact. For the question "does he stop it" .14 s, with each foot to the side counted as 1.7 ft, BOTH SIDES ALIKE. Those two numbers were fitted earlier on MLB's plays.
   3. Legs: from a standstill, 20 ft/s more each second, up to his top speed.
   4. Glove: he has a ball that comes within 4.4 ft. A dive adds 4 ft, only if he is less than .35 s late, and works more often the less late he is. Some balls he reaches are knocked down or go off him.
   5. Nobody leaves a ball to anybody: whoever can have it first takes it. No fielder is slower or shorter to one side.

THE TABLES
A. How many feet farther our man stops balls than MLB's, at the same seconds (balls 6 to 27 ft aside, .8 to 1.6 s). In brackets: 10th and 90th percentile when MLB's plays are drawn again. (q11-shift.txt, q11-shift-2026.txt)
   "Nearest": the same, but our balls through charged to whoever came nearest. "Charging alone": NONE of our fielders in it. MLB's own plays, their balls through charged OUR way, against MLB's as Savant has them. It should be 0; what it shows is made by our charging.
                                                    side       2024-25: ours less MLB       nearest charging alone         | 2026: ours less MLB          nearest charging alone
   Third, toward the hole                           glove      +4.0 (+3.3 +4.7), 2442 plays +4.4    +1.9 (+1.4 +2.4)       | +4.5 (+3.5 +5.5), 1129 plays +5.4    +1.2 (+0.6 +2.0)
   Third, toward the line                           bare hand  +0.1 (-0.5 +0.7), 1573 plays +0.4    -0.7 (-1.4 +0.1)       | -0.2 (-1.1 +0.8), 691 plays  -0.1    -1.3 (-2.0 -0.3)
   Short, toward the hole                           bare hand  +0.9 (+0.2 +1.7), 1498 plays -1.6    -0.9 (-1.7 +0.1)       | +0.9 (-0.1 +2.0), 748 plays  -1.9    -0.5 (-1.7 +0.7)
   Short, toward the middle                         glove      +1.5 (+0.8 +2.1), 1677 plays +0.3    +0.4 (-0.2 +0.9)       | +0.7 (-0.1 +1.5), 898 plays  -0.4    +1.6 (+0.7 +2.2)
   Second, toward the middle                        bare hand  +0.7 (+0.0 +1.4), 1911 plays -0.5    -0.1 (-0.7 +0.4)       | +2.4 (+1.6 +3.3), 932 plays  +1.1    +0.2 (-0.8 +0.8)
   Second, toward first                             glove      +2.0 (+1.3 +2.7), 1553 plays -1.6    -0.1 (-1.0 +0.7)       | +1.4 (+0.3 +2.3), 823 plays  -2.0    -1.2 (-2.3 -0.2)
   Third, toward the hole, right-handed batters     glove      +3.1 (+2.4 +3.9), 1982 plays +4.0    +1.3 (+0.8 +2.0)       | +4.5 (+3.5 +5.3), 878 plays  +6.0    +0.8 (+0.1 +1.6)
   Third, toward the line, right-handed batters     bare hand  +1.0 (+0.3 +1.6), 1278 plays +1.5    +0.4 (-0.2 +1.1)       | +0.0 (-1.3 +1.1), 543 plays  +0.5    -1.3 (-2.2 -0.4)
   Third, toward the hole, left-handed batters      glove      +9.6 (+7.5 +11.5), 460 plays +6.4    +3.4 (+2.6 +4.5)       | +4.1 (+1.7 +6.4), 251 plays  +2.3    +4.6 (+2.5 +6.3)
   Third, toward the line, left-handed batters      bare hand  -2.1 (-3.4 -0.9), 295 plays  -2.4    -3.9 (-5.1 -2.7)       | -0.1 (-1.2 +1.5), 148 plays  -0.5    -1.5 (-4.3 +1.1)
   Third, toward the hole, 85 to 98 mph             glove      +3.6 (+2.8 +4.3), 1284 plays +3.8    +3.0 (+2.1 +3.9)       | +2.5 (+1.3 +4.0), 635 plays  +4.2    +2.8 (+1.8 +3.8)
   Third, toward the line, 85 to 98 mph             bare hand  +0.6 (-0.1 +1.4), 872 plays  +0.9    -0.0 (-0.9 +0.9)       | -0.4 (-1.6 +0.9), 389 plays  -0.6    -3.5 (-4.5 -2.6)
   Third, toward the hole, 98 mph up                glove      +4.2 (+3.3 +5.2), 1158 plays +4.8    +1.4 (+0.8 +2.1)       | +5.1 (+4.0 +6.4), 494 plays  +6.1    -0.0 (-0.9 +0.8)
   Third, toward the line, 98 mph up                bare hand  -0.6 (-1.6 +0.4), 701 plays  -0.2    -1.3 (-2.4 -0.3)       | -0.4 (-1.9 +1.2), 302 plays  -0.3    +0.5 (-1.1 +1.7)
   READ IT SO: of the 4.0 ft at third toward the hole, about 1.9 are our charging (2026: 1.2 of 4.5). That leaves 2 to 3 ft we can't explain (a subtraction, not a fit). Left-handed batters: too few plays; the charging alone makes 3.4 to 4.6 there.

B. Balls stopped of 100, by seconds he has and feet aside: MLB / ours, the difference, (MLB's plays). Columns: 0-5, 5-10, 10-15, 15-20, 20-27 ft. A dot: under 40 plays. (stop3.txt, stop3-2026.txt)
   2024-25
   Third, toward the hole, 85 mph up
   0.50 to 0.80 s |  57/ 57  +0 (  52) |       .           |  17/ 24  +7 (  48) |       .           |       .
   0.80 to 0.95 s |  68/ 63  -5 ( 153) |  55/ 53  -2 ( 135) |  38/ 33  -5 (  93) |  15/ 21  +6 (  90) |   4/ 13  +9 (  75)
   0.95 to 1.10 s |  79/ 74  -6 ( 218) |  56/ 64  +8 ( 176) |  40/ 52 +12 ( 134) |  21/ 35 +14 (  94) |  17/ 24  +6 ( 108)
   1.10 to 1.30 s |  89/ 85  -4 ( 329) |  81/ 80  -1 ( 263) |  54/ 69 +16 ( 199) |  43/ 60 +16 ( 154) |  36/ 45  +9 ( 164)
   1.30 to 1.60 s |  96/ 95  -1 ( 341) |  91/ 93  +1 ( 298) |  84/ 92  +9 ( 266) |  72/ 87 +16 ( 217) |  78/ 79  +1 ( 168)
   Third, toward the line, 85 mph up
   0.50 to 0.80 s |  56/ 54  -2 (  40) |       .           |       .           |       .           |       .
   0.80 to 0.95 s |  64/ 64  +1 ( 133) |  58/ 59  +1 (  79) |  34/ 50 +16 (  54) |       .           |       .
   0.95 to 1.10 s |  80/ 77  -3 ( 193) |  79/ 71  -8 ( 151) |  60/ 56  -3 (  81) |  61/ 39 -23 (  48) |  21/ 21  +0 (  48)
   1.10 to 1.30 s |  92/ 83 -10 ( 291) |  84/ 84  -1 ( 205) |  75/ 73  -2 ( 149) |  60/ 60  +0 (  86) |  40/ 37  -3 (  74)
   1.30 to 1.60 s |  99/ 95  -4 ( 405) |  95/ 93  -2 ( 266) |  91/ 89  -2 ( 190) |  81/ 81  +0 ( 135) |  54/ 68 +15 ( 100)
   2026
   Third, toward the hole, 85 mph up
   0.50 to 0.80 s |       .           |       .           |       .           |       .           |       .
   0.80 to 0.95 s |  56/ 66 +10 (  74) |  53/ 53  -0 (  53) |  35/ 36  +1 (  45) |       .           |       .
   0.95 to 1.10 s |  83/ 70 -13 ( 107) |  68/ 61  -7 (  67) |  28/ 49 +20 (  60) |  20/ 34 +14 (  61) |  15/ 22  +8 (  67)
   1.10 to 1.30 s |  88/ 82  -6 ( 131) |  80/ 78  -1 ( 115) |  52/ 71 +19 ( 110) |  38/ 58 +20 (  71) |  40/ 46  +6 (  69)
   1.30 to 1.60 s |  96/ 93  -4 ( 162) |  91/ 92  +1 ( 152) |  86/ 92  +6 ( 117) |  75/ 86 +10 (  97) |  74/ 81  +6 (  74)
   Third, toward the line, 85 mph up
   0.50 to 0.80 s |       .           |       .           |       .           |       .           |       .
   0.80 to 0.95 s |  76/ 56 -20 (  67) |  65/ 59  -6 (  44) |       .           |       .           |       .
   0.95 to 1.10 s |  83/ 70 -14 (  79) |  74/ 68  -7 (  61) |       .           |       .           |       .
   1.10 to 1.30 s |  91/ 82  -9 ( 141) |  86/ 80  -6 (  93) |  71/ 72  +1 (  62) |       .           |       .
   1.30 to 1.60 s |  96/ 96  -0 ( 159) |  96/ 95  -0 ( 104) |  94/ 91  -3 (  84) |  76/ 83  +7 (  56) |  62/ 65  +3 (  63)

C. The same, .8 to 1.6 s, split by speed, batter's side, and where he started: MLB/ours (MLB's plays). First five: toward the hole, 0-5 5-10 10-15 15-20 20-27 ft. After the bars: toward the line. A dot: under 30 plays. (q11-stop.txt, q11-stop-2026.txt)
   2024-25
   85 to 98 mph                           91/ 87 ( 546)  82/ 83 ( 460)  67/ 77 ( 363)  53/ 68 ( 291)  49/ 54 ( 273)  ||   92/ 87 ( 544)  86/ 85 ( 376)  77/ 77 ( 243)  67/ 66 ( 185)  43/ 48 ( 144)
   98 up                                  81/ 76 ( 495)  67/ 71 ( 412)  52/ 60 ( 329)  36/ 48 ( 264)  28/ 33 ( 242)  ||   84/ 78 ( 478)  82/ 76 ( 325)  69/ 69 ( 231)  60/ 53 ( 115)  31/ 35 (  99)
   85 up, against R                       87/ 83 ( 865)  77/ 78 ( 706)  62/ 71 ( 574)  47/ 58 ( 449)  41/ 43 ( 409)  ||   89/ 83 ( 814)  84/ 83 ( 580)  74/ 76 ( 409)  66/ 65 ( 244)  38/ 47 ( 164)
      started -45 to -38 degrees          92/ 83 ( 335)  90/ 81 ( 305)  78/ 73 ( 249)  61/ 57 ( 224)  45/ 41 ( 260)  ||   86/ 83 ( 250)  74/ 85 ( 121)  54/ 85 (  62)       .             .
      started -38 to -34 degrees          90/ 84 ( 346)  70/ 75 ( 284)  52/ 66 ( 253)  36/ 55 ( 179)  37/ 43 ( 134)  ||   95/ 82 ( 352)  88/ 81 ( 268)  74/ 78 ( 188)  59/ 65 ( 113)  28/ 53 (  80)
      started -34 to -28 degrees          74/ 81 ( 178)  64/ 78 ( 115)  47/ 73 (  70)  28/ 71 (  43)       .        ||   84/ 83 ( 201)  85/ 83 ( 179)  82/ 70 ( 150)  75/ 60 ( 101)  52/ 44 (  74)
   85 up, against L                       80/ 79 ( 176)  64/ 70 ( 166)  48/ 62 ( 118)  32/ 55 ( 106)  28/ 43 ( 106)  ||   86/ 81 ( 208)  83/ 74 ( 121)  68/ 64 (  65)  57/ 43 (  56)  37/ 29 (  79)
      started -34 to -28 degrees          85/ 76 (  52)  72/ 63 (  47)  48/ 60 (  31)  33/ 54 (  45)  19/ 44 (  34)  ||   85/ 74 (  38)       .             .             .             .
      started -28 to -22 degrees          78/ 80 (  68)  60/ 71 (  70)  43/ 62 (  53)  37/ 58 (  42)  28/ 48 (  50)  ||   87/ 80 (  89)  86/ 70 (  37)       .             .        25/ 28 (  38)
      started -22 to -14 degrees          77/ 80 (  47)  59/ 75 (  39)       .             .             .        ||   86/ 85 (  79)  86/ 80 (  52)       .             .             .
   85 up, started 100 to 114 ft deep      86/ 81 ( 234)  75/ 77 ( 184)  62/ 68 ( 131)  46/ 55 ( 108)  31/ 38 ( 100)  ||   88/ 81 ( 232)  80/ 78 ( 140)  72/ 69 ( 105)  67/ 55 (  49)  31/ 42 (  36)
   85 up, started 114 to 124 ft deep      88/ 83 ( 326)  79/ 78 ( 299)  67/ 69 ( 248)  49/ 56 ( 203)  44/ 43 ( 198)  ||   89/ 82 ( 321)  81/ 82 ( 216)  77/ 73 ( 124)  64/ 62 (  72)  29/ 42 (  48)
   85 up, started 124 to 140 ft deep      85/ 81 ( 373)  72/ 76 ( 309)  52/ 69 ( 255)  41/ 63 ( 195)  34/ 47 ( 179)  ||   89/ 85 ( 376)  87/ 83 ( 284)  76/ 77 ( 220)  67/ 62 ( 156)  42/ 43 ( 134)
   2026
   85 to 98 mph                           86/ 85 ( 256)  82/ 83 ( 223)  67/ 78 ( 179)  52/ 65 ( 157)  45/ 55 ( 128)  ||   91/ 85 ( 260)  90/ 84 ( 178)  84/ 79 ( 107)  60/ 67 (  73)  47/ 48 (  80)
   98 up                                  82/ 75 ( 218)  73/ 68 ( 164)  45/ 59 ( 153)  28/ 47 ( 108)  27/ 32 ( 114)  ||   86/ 74 ( 186)  75/ 74 ( 124)  67/ 67 (  98)  54/ 56 (  55)  42/ 32 (  49)
   85 up, against R                       86/ 82 ( 387)  81/ 77 ( 304)  58/ 72 ( 266)  42/ 59 ( 207)  38/ 45 ( 174)  ||   89/ 80 ( 366)  86/ 82 ( 252)  80/ 77 ( 166)  61/ 68 (  92)  51/ 49 (  95)
      started -45 to -38 degrees          90/ 81 ( 168)  93/ 81 ( 155)  77/ 74 ( 121)  47/ 62 ( 102)  35/ 42 ( 114)  ||   86/ 81 ( 123)  85/ 81 (  45)       .             .             .
      started -38 to -34 degrees          89/ 81 ( 151)  79/ 72 ( 113)  49/ 68 ( 103)  36/ 51 (  91)  40/ 49 (  54)  ||   94/ 79 ( 155)  86/ 80 ( 124)  77/ 77 (  74)  37/ 73 (  42)  60/ 50 (  43)
      started -34 to -28 degrees          72/ 83 (  65)  43/ 73 (  36)  34/ 70 (  39)       .             .        ||   84/ 81 (  85)  92/ 83 (  78)  92/ 71 (  68)  91/ 59 (  41)  47/ 47 (  41)
   85 up, against L                       77/ 75 (  87)  67/ 72 (  83)  48/ 62 (  66)  37/ 48 (  58)  30/ 37 (  68)  ||   88/ 78 (  80)  69/ 71 (  50)  59/ 63 (  39)  48/ 44 (  36)  29/ 26 (  34)
      started -34 to -28 degrees          76/ 67 (  40)       .             .             .             .        ||        .             .             .             .             .
      started -28 to -22 degrees          78/ 78 (  30)  70/ 70 (  40)       .             .        29/ 37 (  31)  ||   79/ 79 (  32)       .             .             .             .
      started -22 to -14 degrees               .             .             .             .             .        ||        .             .             .             .             .
   85 up, started 100 to 114 ft deep      83/ 78 ( 111)  79/ 77 (  81)  63/ 73 (  75)  46/ 52 (  46)  31/ 39 (  45)  ||   76/ 78 (  99)  84/ 78 (  62)  71/ 70 (  41)       .             .
   85 up, started 114 to 124 ft deep      86/ 82 ( 147)  76/ 75 ( 138)  57/ 68 ( 119)  41/ 57 (  96)  34/ 42 (  98)  ||   90/ 80 ( 130)  87/ 79 (  94)  86/ 74 (  53)       .        47/ 44 (  30)
   85 up, started 124 to 140 ft deep      86/ 79 ( 160)  79/ 76 ( 135)  53/ 69 ( 110)  38/ 63 ( 103)  40/ 47 (  81)  ||   97/ 82 ( 164)  82/ 82 ( 124)  76/ 76 (  92)  64/ 65 (  63)  48/ 42 (  63)
   READ IT SO: against right-handers the gap is not even. When he starts near the line (-45 to -38 degrees) there is none toward the hole. When he starts off the line (-34 to -28) it is 26 of 100 at 10-15 ft (2026: 36, on 39 plays), and toward the line it turns the other way. Two readings, and we can't tell them apart: he plays off the line on days when he covers the hole differently; or the 15 ft steps blur his start, which bends exactly this way when real starts vary less than ours do.

D. Who has the ball, by its direction only, whoever it is charged to. Flat ground balls (launch -30 to 10). Of 100 hit there: MLB, then ours less MLB. "Others": pitcher, first and second baseman. (q11-dir.txt, q11-dir-2026.txt)
   2024-25
   degrees                      -46..-42 -42..-38 -38..-34 -34..-30 -30..-26 -26..-22 -22..-18 -18..-14 -14..-10
   90 to 98 mph, right-handed batters
      MLB plays                     404      918      946      833      865     1026      958      829      755
      through                     38 +0    13 +6     7 +8    19 +4    27 +1    22 -8    10 -7     4 +2    10 +5
      3B outs                     51 -2    76 -3    83 -8    67 -6   39 -13     6 +4     1 +2     0 -0     0 +0
      3B hits                      8 +3     7 -2     6 +1     6 +0     4 +0     0 +1     0 -0     0 +0     0 +0
      SS outs                      0 +0     0 +0     0 +0     3 +4   23 +11    59 +6    82 +5    89 -2   82 -14
      SS hits                      0 +0     0 +0     0 +0     3 -0     4 +2    10 -3     4 -1     3 -1     5 +0
   90 to 98 mph, left-handed batters
      MLB plays                      39       76       79      124      144      214      269      204      305
      through                     97 -4    96 -5    62 +3    45 -2   36 -10   47 -15    48 -4    39 -2    20 +4
      3B outs                      0 +4     4 +4    32 -5    45 -0    56 +9   45 +15    38 +6    21 +2     8 +3
      3B hits                      3 +1     0 +1     6 +1     6 +4     1 +5     6 -2     3 +2     0 +3     1 +1
      SS outs                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +0     6 -3    26 -1    58 -8
      SS hits                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +1     2 -0     9 -1     9 -3
   98 mph up, right-handed batters
      MLB plays                     416      993     1088     1046     1272     1586     1597     1376     1136
      through                     56 -1    27 +6   17 +10    38 +3    52 -1    37 -5    16 -5    12 +2    23 +9
      3B outs                     33 +5    62 -2    73 -7    53 -5    23 -6     2 +3     1 +1     0 +0     0 +0
      3B hits                      9 -3     8 -2     8 -2     4 +0     3 +0     0 +0     0 +0     0 +0     0 +0
      SS outs                      0 +0     0 +0     0 +0     1 +2    16 +8    49 +5    76 +5    81 -1   69 -11
      SS hits                      0 +0     0 +0     0 -0     2 +0     5 -0     9 -4     5 -1     4 -0     6 -1
   98 mph up, left-handed batters
      MLB plays                      36       46       95      109      175      256      343      269      379
      through                     97 -1    93 -7    75 +1    50 +6    43 +0    52 -9    57 -2    59 -1    38 -0
      3B outs                      0 +2     2 +6    19 -1    38 -2    48 +4   41 +10    34 +2    17 +1     3 +5
      3B hits                      0 +2     4 +1     5 +1     7 -0     8 -4     5 +0     2 +2     1 +0     1 +0
      SS outs                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +0     3 -2    14 +2    46 -3
      SS hits                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +0     1 +1     4 -0     9 -3
   2026
   degrees                      -46..-42 -42..-38 -38..-34 -34..-30 -30..-26 -26..-22 -22..-18 -18..-14 -14..-10
   90 to 98 mph, right-handed batters
      MLB plays                     174      427      427      378      419      477      446      390      355
      through                     40 -1    13 +9    4 +10    19 +1    33 -7    23 -8     9 -6     5 +1     9 +5
      3B outs                     49 -1    77 -6    85 -9    67 -6    35 -8     5 +5     0 +2     0 +0     0 +0
      3B hits                      7 +3     6 -1     5 +2     5 +2     3 +1     0 +1     0 -0     0 +0     0 +0
      SS outs                      0 +0     0 +0     0 -0     3 +4   24 +10    58 +7    85 +2    89 -3   84 -12
      SS hits                      0 +0     0 -0     0 +0     3 +0     4 +4    10 -3     2 +2     2 +0     3 +2
   90 to 98 mph, left-handed batters
      MLB plays                      26       40       48       52       92      112      129      100      173
      through                     92 +1    82 +1    62 +3    37 +3    27 +4   49 -14    53 -7    45 -8    13 +9
      3B outs                      4 -3     8 +1    31 -9    42 +8    55 +5   47 +11    37 +3    21 +1     6 +4
      3B hits                      0 +5    10 -2     6 +5    15 -7    14 -6     3 +2     4 +2     2 +1     1 -0
      SS outs                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +1     3 +1    23 +6   63 -11
      SS hits                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +0     2 -0     7 -0    13 -5
   98 mph up, right-handed batters
      MLB plays                     212      447      483      464      532      693      662      641      533
      through                     52 +3    27 +8   18 +13    45 -4    57 -6    36 -3    17 -7    13 +2    24 +9
      3B outs                     41 -2    64 -5   72 -11    46 +1    18 +0     2 +4     0 +1     0 +0     0 +0
      3B hits                      6 -1     7 -2     8 -2     5 -0     2 +0     0 +1     0 -0     0 +0     0 +0
      SS outs                      0 +0     0 +0     0 +0     1 +2    18 +6    52 +1    76 +5    82 -3   67 -11
      SS hits                      0 +0     0 +0     0 -0     1 +1     4 +0     8 -3     3 +1     4 -0     4 +1
   98 mph up, left-handed batters
      MLB plays                      15       42       48       69       85      132      126      135      196
      through                    100 -5    98 -9   67 +10    55 +3    36 +1   61 -15    65 -6    57 +1    39 +3
      3B outs                      0 +5     0 +8    23 -9    39 -5    58 -3   33 +16    27 +3    16 +0     3 +3
      3B hits                      0 +0     2 +0     8 +0     6 +2     5 +2     2 +1     5 -1     1 +0     1 +1
      SS outs                      0 +0     0 +0     0 +0     0 +0     0 +0     0 +0     1 +2    13 +4    42 -1
      SS hits                      0 +0     0 +0     0 +0     0 +0     0 +0     1 -0     1 +1    10 -6    11 -5
   READ IT SO: against right-handers, at -30 to -26 degrees, our third baseman makes 6 to 13 of 100 FEWER outs than MLB's (2026: 0 to 8) and our shortstop 8 to 11 more (2026: 6 to 10): ours cuts in, and it is not MLB's third baseman who leaves the ball there. One step nearer second (-26 to -22) 5 to 8 of 100 more go through in MLB (2026: 3 to 8). Against left-handers at -26 to -22, where no shortstop reaches, our third baseman makes 10 to 15 more outs and 9 to 15 more go through in MLB (2026: 11 to 16, and 14 to 15). That part needs no charging and no fielder's feet.

WHAT WE RULED OUT, AND HOW
   - Chance: 2026, never fitted, gives the same (A).
   - The throw: on balls he has, 7.5 to 22.5 ft toward the hole, 90 mph up, nobody on, MLB makes 87 outs of 100 and ours 88; 2026 88 and 88. (shallow.txt, shallow-2026.txt)
   - Men on base, or the batter's speed: that rate is within 4 of 100 of MLB's for each. *It is about balls he has, not about reaching them.* (the same files)
   - The average start: within 1.2 degrees, about 2.5 ft (yr.txt). *Its spread from day to day is not ruled out (C).*
   - Charging alone: it makes some of it, not all (A), and the left-handers' part of D stands without it.
   - One number for his glove side (a foot counts 2.2 or 2.6): it doesn't close the gap in our game, because he runs on and picks the ball up later, too late to throw. (side3-h.txt, judge-h.txt)

SURVIVORS (what the plays can't show)
   - Savant's fielder table lacks at least 10 of 100 of the hits at 98 mph up (our report 567). That flatters MLB's fielders, so the true gap may be larger.
   - A ball he could have had and left to the shortstop is listed under the shortstop. We can't see that it was left.
   - Balls through: the point is worked out, not seen, and the choice of fielder is Savant's.
   - Only 65 of 100 plays join to a launch angle.

WHAT EACH ANSWER WOULD CHANGE
   - "He leaves it to the shortstop": our fielders would need a rule for who takes a ball both can have. Table D says it isn't so on outs against right-handers.
   - "First step or stance differs by side": a first step by side, or a foot to the glove side that costs more, at third.
   - "He is shallower or quicker to the line by design (guarding the line, bunts)": a lean in his start or first step that changes by situation.
   - "It is how Savant charges balls through, or how it writes his start": nothing in the game changes; our reading does.
   - No known reason: we leave it and name it as our infield's limit.

THE QUESTIONS
   1. At equal time, MLB third basemen stop fewer hard ground balls 10 to 20 ft to their glove side than a model that treats both sides alike, but match it to their bare-hand side. Is that known, and why?
   2. Is the third baseman taught to leave a ball in the hole to the shortstop, or to take everything he can reach? Does it change with a left-handed batter, when the shortstop is far away?
   3. Does his set position, his first step (crossover or drop step) or his dive differ by side? Any measured times or feet by side.
   4. How does Savant choose the fielder charged with a ground ball that goes through, and is his starting spot the one on that play or an average?
   5. Is there tracked data on the third baseman's range by side (Savant's own directional outs above average, or another source)?

----------------------------------------------------------------------
TWO MORE QUESTIONS
   6. Table C: against right-handed batters there is no gap when the third baseman starts near the line and a large one when he starts off it, and toward the line it turns the other way. Savant gives his start in 15 ft steps. Could this pattern come from the steps alone (a recorded start that is noisier than the real one), and how would we test that on public data? Does Savant publish finer starting positions anywhere?
   7. Which of our numbers or readings is most likely to be misleading us, and what one check on public data would you run first?

```

## The answer in short (Dec 28, 2026; whole in `answers/2026-12-28-1427-1.md`), and what is being tested (`state.md` 574c)

- **Its pushback from our own tables:** (1) with the charging taken off, nothing is left at 85 to 98 mph (+.6, 2026 -.3) and the rest sits at 98 mph up (+2.8, +5.1); toward the line ours is ahead too (+.8, +1.1), so the true lopsidedness is 1.3 to 2.2 ft; (2) by direction (table D) our third baseman has *fewer* stops in the hole against right-handers than MLB's, our shortstop cuts in, and ours lets 8 to 13 of 100 more through straight at him; (3) our third baseman's start is spread 9.1 degrees against MLB's 6.1 (with the cells' blur in it), so ours wanders; (4) inside MLB's own rows the stop rate toward the hole falls as he plays deeper, which can't be real and marks the cells.
- **Published, as it reports:** no source gives a glove-side shortfall for third basemen. Coaching says he takes everything he can reach in front of the shortstop. Savant's infield plays carry a direction (in, back, toward third's line, toward first) and its own estimated success, made from unbinned places and tracked clocks; the start is the play's own; the rule for charging a ball that got through isn't published.
- **Its main idea (reasoning): the 15 ft cells do it.** A real start that varies less than one cell is spread over the whole cell, so "started off the line" is mostly a start mis-read toward the hole: balls "10 to 15 ft toward the hole" are really 14 to 21 ft away, and the rows flip sign. The same blur makes the depth rows turn over.
- **Its one check:** Savant's own estimate by side at 98 mph up, and where the missing 98 mph hits lie by direction.
- **Checked by the architect on Savant's own plays (`tools/lib/audit/r24arch/esr3.py`, `bin3.py`, `out/`):** the file has **Savant's own distance for the fielder in 1 ft steps and its own side.** Against it the cells' distance is off by -10 to +12 ft (5th to 95th), on cells we cut 5 ft wide. **And in Savant's own terms MLB's third basemen are not short toward the hole:** outs less Savant's estimate, 85 to 98 mph, hole -2.0 (.5), line -1.8 (.8); 98 up -2.8 (.5) and -3.5 (.7); 2026 the same. *The question we sent rests on a reading of ours.*
