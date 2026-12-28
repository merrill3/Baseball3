# Outside question: how fast does a ground ball slow down on a major league infield? (Dec 28, 2026; after 543 and 544)

```
I'm building a baseball simulation calibrated to MLB Statcast data (2024-2026). I need measured numbers, with sources, for how a batted ground ball loses speed as it bounces and rolls across a major league infield (dirt and grass) and then the outfield grass. Please search the web and cite what you find (Alan Nathan's and Rod Cross's papers and pages on the bounce of a ball, The Physics of Baseball (Adair), Statcast and Baseball Savant documentation, Tom Tango's blog, FanGraphs and Hardball Times articles, sports turf research such as Penn State's Center for Sports Surface Research, ASTM tests for ball roll and ball bounce on turf, groundskeeping literature). Say clearly what is from a source and what is your own calculation.

WHY I ASK
Two independent measurements say my soft ground balls die too early, and my hard ones may not slow enough.

Evidence 1, the infield. Baseball Savant publishes, for every ground ball an infielder had a play on, where the ball was when he got to it. For soft grounders, MLB's infielders field the ball FARTHER from home plate than my ball ever travels:

exit speed, launch angle     | MLB: feet from home where fielded (10th, 25th, 50th, 75th, 90th percentile) | my ball's total travel before it stops
50-60 mph, -30 to -15 deg    | 89, 101, 111, 122, 130 | 70 ft
50-60 mph, -15 to -5 deg     | 95, 105, 115, 124, 134 | 85 ft
60-70 mph, -30 to -15 deg    | 99, 110, 122, 132, 141 | 95 ft
60-70 mph, -15 to -5 deg     | 102, 114, 126, 136, 143 | 115 ft
70-80 mph, -30 to -15 deg    | 100, 112, 123, 135, 142 | 120 ft
70-80 mph, -5 to 5 deg       | 112, 122, 136, 147, 154 | 200 ft
80-90 mph, -15 to -5 deg     | 110, 120, 134, 146, 153 | 200 ft

So at 60-70 mph and -30 to -15 degrees, 93 of 100 MLB balls were fielded beyond the point where mine has stopped. Consequences in my game: infielders must charge soft balls much farther, the pitcher fields too many, and too many soft grounders become infield hits (of 100 balls at 60-70 mph that an infielder gets to, 18 are hits in mine, 10 in MLB).

Evidence 2, the outfield. On ground-ball singles and doubles, comparing how often MLB batters take second base with my game on the same batted balls: my soft balls (75-85 mph) come back to the infield relatively too LATE and my hard ones (105 mph and up) too SOON, in every direction. That is what a ball that slows too quickly when soft and too little when hard would do.

MY MODEL
- In the air: drag and lift as usual. The ball starts 2.4 to 3 ft above the ground.
- Each bounce: the vertical speed is reversed and multiplied by 0.33. The forward speed loses 1.07 x (1 + 0.33) x (the downward speed at impact), but never falls below 72% of what it was. So a steep chop loses a lot of forward speed on each bounce and a skimming grounder almost none.
- When the bounce height gets small (rebound under 4 ft/s) the ball rolls, slowing at a constant 17 ft/s per second anywhere within 125 ft of home plate, whatever its speed. That number was fitted earlier to something else (doubles) and I now distrust it. It was 9.2 before.
- Beyond 125 ft (outfield grass): slowing of 10 ft/s per second plus air drag.
- No difference between dirt and grass inside the infield, no spin effects on the ground, no dependence of rolling resistance on speed.

QUESTIONS
1. Rolling: what is the measured deceleration (or rolling resistance coefficient) of a baseball rolling on (a) infield dirt/skin, (b) mown infield grass (bluegrass or bermuda at about 1 to 1.25 inches), (c) outfield grass, (d) artificial turf? Does it depend on speed? Give numbers in ft/s per second or as a fraction of g, with the source and how it was measured.
2. Bouncing: for a baseball hitting grass or dirt at a shallow angle with topspin (as a ground ball does), what fraction of horizontal speed is kept on each bounce, and what is the vertical coefficient of restitution? How do these depend on the angle and speed of impact and on spin? Rod Cross's bounce model (sliding versus gripping) is the kind of thing I mean; please give its formulas and typical parameter values for a baseball on turf and on clay.
3. Is a ground ball mostly bouncing or mostly rolling by the time an infielder fields it at 110 to 140 ft? Roughly how many bounces does a 70 mph grounder hit at -20 degrees take, and how much speed has it lost by 60 ft, 90 ft and 120 ft from home?
4. Any published speed-versus-distance or time-versus-distance data for ground balls: for example how long a grounder of a given exit speed takes to reach an infielder at 120 to 150 ft, or its speed when fielded. Statcast surely measures this; has MLB, Tango or anyone published it?
5. Topspin: grounders leave the bat with heavy topspin. Does that topspin make the ball lose less speed on its bounces (or even gain a little), compared with a ball without spin? How large is the effect?
6. What exactly is the point Baseball Savant records for an infielder's play in its Outs Above Average data (the "intercept point")? Is it where he fields the ball, or a projected point? How far does a typical soft grounder (50 to 70 mph) travel before an infielder gets it, and how far would it go if nobody touched it?
7. Dirt versus grass versus turf: by how much do MLB fields differ (fast and slow infields, grass height, wet grass), and is there a measured effect on ground-ball hit rates?
8. For a simple simulation, what form would you recommend for the ground phase (a per-bounce rule plus a rolling deceleration that depends on surface and maybe speed), and with what numbers? Please check your recommendation against my table above: a 60-70 mph grounder at -30 to -15 degrees should still be moving when it is fielded at about 122 ft (median) and up to 141 ft (90th percentile).

Please answer each question separately, with numbers where they exist, and end with your best estimate of the right rolling deceleration on infield dirt, infield grass and outfield grass, and how sure you are.
```

*What we'll do with the answer:* test each figure on MLB's balls (Savant's pick-up depths by exit speed and launch are the check), then fit the ground phase again as a step of its own. Nothing changes before that.
