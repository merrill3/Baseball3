# Outside question: how far does a fly ball really hook or slice? (Dec 27, 2026; after 537c)

```
I'm building a baseball simulation whose batted-ball flight is calibrated to MLB Statcast data (2024-2026). One size in it can't be checked on public data, and I need published physics for it. Please search the web and cite sources (Alan Nathan's papers and blog posts, especially "Why does a fly ball carry better to center field?" and his trajectory calculator; Kensrud, Nathan and Smith 2017 on spin from bat-ball collisions; Sawicki, Hubbard and Stronge 2003; any Hawk-Eye or TrackMan study that reports the sideways curve of batted balls). Say clearly what is from a source and what is your own reasoning.

THE PROBLEM
Public Statcast gives where a ball landed or was fielded (hc_x, hc_y), its exit speed, launch angle and distance. It does not give the direction the ball left the bat, and it does not give batted-ball spin. So I can see how carry depends on direction, but not how much the ball curved sideways on the way.

MLB's carry by landing direction (2024-25, 95 to 101 mph, 24 to 32 degrees of launch, adjusted to 98 mph and 28 degrees; direction is degrees from center field toward the batter's pull side, negative is the opposite field; feet):
  -40: 338   -30: 347   -20: 358   -10: 367   0: 373   +10: 376   +20: 375   +30: 368   +40: 357
So carry is best about 10 to 15 degrees to the pull side of center, and falls about 35 to 40 ft toward the opposite-field line and about 20 ft toward the pull line.

MY MODEL
Spin comes from how the bat met the ball. Backspin grows with how far the launch is above the bat's own upward path. Sidespin grows with how far the ball's direction is from a neutral point 10.5 degrees to the pull side of center: balls pulled past it hook toward the pull line, balls the other way slice toward the opposite line. Lift, sideways force and extra drag all grow with total spin and level off. The sizes were fitted so that carry by direction, hang time and distance match MLB. The fit reproduces the carry table above within a few feet.

What that fit implies for the sideways curve (98 mph, no wind; feet the landing point is moved sideways from a straight line, by launch angle 10 14 18 22 26 30 34 38 42 46 50):
  ball that starts 35 degrees to the pull side (hooks):       22  39  57  72  81  84  83  78  71  63  55
  ball that starts 25 degrees to the opposite side (slices):  28  48  68  84  96 101 102  98  91  82  73
At 28 degrees of launch: a ball that starts 35 degrees pull lands at 49 degrees (foul); one that starts 20 pull lands at 26; one that starts dead center lands 7 degrees to the opposite side (about 46 ft); one that starts 25 degrees opposite lands at 42.

So my model needs 80 to 100 ft of hook or slice on well-hit flies near the lines to explain the lost carry. That looks too large to me, but I have no data to check it.

QUESTIONS
1. What has been measured or published about how far MLB fly balls curve sideways (in feet or degrees) as a function of spray direction, launch angle and exit speed? What is typical for a 95 to 100 mph fly at 25 to 30 degrees hit toward the opposite-field line, and toward the pull line?
2. What sidespin (rpm) do batted balls have as a function of spray angle, and how does it compare with their backspin? Nathan's trajectory calculator uses formulas for both; please give them and say what sideways curve they produce in the cases above.
3. Is the slice to the opposite field larger than the hook to the pull side, and is there slice on a ball hit to dead center? Why?
4. Why does carry fall 35 to 40 ft toward the opposite-field line at the same exit speed and launch angle? How much of it is (a) the spin axis tilting, so less of the spin lifts, (b) extra drag from more total spin, (c) lower backspin on opposite-field contact, (d) something in the measurement (for example exit speed or launch angle read differently on glancing contact, or distance measured where a ball was caught)? If the published sideways curve is only 20 to 40 ft, what explains the rest of the lost carry?
5. Is there any public data source with the batted ball's initial direction as well as its landing point (MLB's Hawk-Eye spray_angle fields, college TrackMan files, minor league data), so I could measure the curve myself?
6. Does the sideways curve grow faster than distance with exit speed (my flight says roughly as speed to the power 1.1 to 1.4 at a fixed launch)? Is that right?

Please answer each question separately with numbers where they exist, and end with your best estimate of the true sideways curve for the two cases in my table at 26 to 30 degrees, and how sure you are.
```

*What we'll do with the answer:* if the published curve is much smaller than ours, the flight's shape is re-fitted in step 7c with the turn held to the published size, and the carry lost toward the lines gets another cause, shown on MLB's balls first. Nothing changes before that.

## The answer, and what the test said (Dec 27, 2026; `state.md` 542b)
**The answer in short:** 80 to 100 ft isn't too large. Nathan's published flight gives 85 to 90 ft near either line; a ball to dead center slices 35 to 40. Ours is about right to the pull side and 15 to 25 % too large to the opposite field, because **backspin rises toward the opposite field** (his fit: 21 rpm a degree) and ours doesn't, so our fit paid for the short carry there with sidespin alone. Best guess for MLB: 65 to 80 ft pulled, 68 to 85 opposite.

**Tested** (`r24arch/sideturn.js`, `sideturn.py`): his flight, integrated here, turns 86 ft pulled and 85 opposite (ours 83 and 99). MLB's carry by where the ball landed, launch band by launch band, turns over: low balls carry longest to the opposite field, high ones to the pull side. Only backspin by direction does that.

**Corrected the same day (`state.md` 545, 545a):** that test flew our balls with no bat. Our flight already takes backspin off pulled balls, through the bat's climb (MLB's bats climb about 2 degrees on balls to the opposite line and 17 to the pull line); with it ours reads 3.6 ft off, not 12.2, and turns over with launch as MLB's does. So the answer's claim about backspin is true of MLB and was already in our game. Its size claim stands: 85 to 90 ft by his flight, ours 83 pulled and 99 opposite. MLB's carry can't size the turn (60 to 90 ft fit alike).
