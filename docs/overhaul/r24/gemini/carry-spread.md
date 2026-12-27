# Outside question: why does a fly ball's carry vary least near 26 degrees? (Dec 27, 2026; after 537)

```
I'm building a baseball simulation whose physics is calibrated to MLB Statcast data (every pitch, 2024-2026). I need help telling two explanations apart, and I need real sources (Alan Nathan's papers and blog, MLB's home run committee reports of 2018 and 2019, Hawk-Eye / Statcast accuracy studies, anything peer-reviewed). Please search the web and cite what you find. Say clearly when something is your own reasoning and not from a source.

THE FINDING
For batted balls with the same exit speed, launch angle, spray direction and batter side (cells of about 90 to 98 mph, 4 degrees of launch), I measured how much the hit distance (Statcast's hit_distance_sc) varies from ball to ball. Standard deviation of distance, in feet, by launch angle from 14 to 50 degrees in 4-degree steps:

MLB 2024-25:  16.3  14.3  11.0  9.1  9.9  11.4  12.5  13.3  14.0

So the spread is smallest near 26 degrees and grows on both sides.

My simulation's flight (drag plus Magnus lift from backspin and sidespin, fitted to MLB distance and hang time) gave a spread that only fell with launch, from 14.6 ft at 14 degrees to 9.2 at 50. In my model each ball draws its own drag multiplier (standard deviation 5.5 %) and its own spin, independently.

EXPLANATION A (physical): the thing that varies from ball to ball changes drag and lift together. If I let each ball's drag draw also scale its lift, the fit asks for lift to take 99 % of the drag's draw, the U shape appears, and the misfit to MLB's spread falls from 251 to 76 on the fitted years and from 206 to 63 on 2026, which was held out. Near 26 degrees more drag and more lift cancel in distance; at low and high launch they add up. My guess at the physical reason: air density (temperature, altitude, humidity) multiplies both forces.

EXPLANATION B (measurement): Statcast's launch angle has random error. If each ball's recorded launch is off by about 1.1 degrees (standard deviation), the same U shape appears, because distance is flat against launch near the best angle and steep away from it. The misfit is about the same (81 and 57). My data can't tell A from B.

WHY IT MATTERS: one percent of drag changes home runs by about 6 % in my model, and the shape of this spread decides how many balls near the fence go over. Under A the true carry of low and high flies varies a lot; under B it doesn't, and I should add reading noise only when I compare with MLB.

QUESTIONS
1. How accurate is Statcast's launch angle for a single batted ball in the Hawk-Eye era (2020 on)? Any published random error in degrees, and for exit speed and hit distance? Note that the public files round launch angle to whole degrees, and that hit_distance_sc is a projection for home runs and balls that hit walls.
2. How much does drag vary from ball to ball and from day to day in MLB? What standard deviation of the drag coefficient did the home run committee and Alan Nathan report, and what did they put it down to (seam height, surface, something else)?
3. Across MLB games, how much does air density vary (temperature, altitude, humidity, in percent), not counting Denver?
4. Do lift and drag go up and down together? Air density scales both. Do higher seams or a rougher ball raise the lift coefficient at a given spin as well as the drag?
5. Has anyone published how much carry varies at a fixed exit speed and launch angle, as a function of launch angle? Is a smallest spread near 25 to 30 degrees known, and how is it explained? How much does wind add, and at which launch angles most?
6. Batted-ball backspin also varies at a fixed exit speed and launch. Does more backspin add distance at low launch and take it away at high launch, with little effect near 25 to 30 degrees? If so, spin variation alone could make this U shape. How large is the ball-to-ball spread in backspin at a fixed launch?
7. Which tests on public Statcast data would separate A from B? My own ideas: (a) parks with a fixed or closed roof have steady air and no wind, so under A their spread should be smaller and flatter, under B unchanged; (b) under A the spread should grow with the day's temperature range and shrink within one game; (c) under B, hang time for the same recorded launch should scatter in a way that pure drag changes can't produce. Are these sound, and are there better ones?

Please answer each question separately, with numbers where they exist, and end with which explanation you think is more likely and how sure you are.
```

*What we'll do with the answer:* test its claims on MLB's files before anything changes (the roof test first). Arm g's `BALL.share` stays off in the game either way until then.

**Answered and tested the same day: `state.md` 537b.** It isn't the cameras (the spread didn't change when they went from 100 to 300 frames a second). High flies vary more because of the day's air and wind: flat near 10 ft under a roof, up to 15 in open air. Spin has the sign the answer said. Its guess that caught liners are measured short was refuted.
