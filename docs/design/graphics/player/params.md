# Swing settings
Made by `python params.py > params.md`; change the numbers in `params.py`. "Usual" covers about two players in three.

| Setting | What it does | Unit | Plain hitter | Usual | Limits | Basis |
|---|---|---|---|---|---|---|
| `bar` | Front elbow in the load: how much straighter than the study's 72 degrees of bend | degrees | 0 | -12 to 12 | -12 to 35 | average Miami 2011, professional hitters; its spread is 9 at contact, widened here by judgement |
| `fold` | Back elbow in the load: more (+) or less (-) bent than the study's 128 | degrees | 0 | -6 to 2 | -15 to 5 | average Miami 2011, professional hitters; spread by judgement (8 at contact) |
| `gather` | Coil: how far hips and chest wind up (1 = hips 15, chest 27 degrees back) | times | 1 | 0.7 to 1.3 | 0.3 to 2 | Miami: 21 and 22; Welch 1995: 28 and 52; spread by judgement |
| `sep` | Hips ahead of the chest at most (.05 = 25 degrees, .4 = 34, .9 = 49) | setting | 0.4 | 0.2 to 0.6 | 0.05 to 0.9 | Miami 18, Welch's professionals 33, Morishita's college hitter 54 |
| `back` | Extra lean onto the back leg before the stride | inches | 0 | 0 to 2.5 | 0 to 6 | the study's own drift back is always in; the extra is from the owner's stills |
| `shift` | Extra drive onto the front leg | inches | 0 | -0.8 to 0.8 | -1.5 to 3 | 0 = Miami 2011, professional hitters; spread by judgement |
| `stride` | Feet further apart at contact, or closer, than MLB's middle for this stance (42 inches between their middles for a 30-inch stance) | inches | 0 | -3.1 to 3.1 | -7 to 7 | Baseball Savant 2026, 231 batter-sides: what the stance does not explain |
| `kick` | Leg kick higher than plain | inches | 0 | 0 to 5 | 0 to 8 | by eye, from the owner's stills |
| `crouch` | Lower stance | inches | 0 | -1 to 3 | -1.2 to 6 | by eye |
| `feet` | Feet apart in the stance, big toe to big toe | inches | 30 | 24.3 to 35.7 | 17 to 43 | Baseball Savant 2026, 231 batter-sides |
| `angle` | Stance open (+) or closed (-) | degrees | 10 | -0.5 to 24.3 | -5.3 to 50 | Baseball Savant 2026, 231 batter-sides |
| `depth` | How far ahead of the hips' place in the stance the ball is met: an input, ball by ball, once the engine is linked | inches | 30.8 | 27.1 to 34.5 | 21.6 to 38.8 | Baseball Savant 2026, 231 batter-sides |
| `pull` | The bat's direction at contact, to the pull side, away from MLB's line with depth (2 degrees at 30.8 inches, .7 more for each inch): an input too | degrees | 0 | -3.8 to 3.8 | -9 to 9 | Baseball Savant 2026, 209 batter-sides |
| `tilt` | Steepness of the swing's plane over the last 40 ms | degrees | 32.6 | 28.8 to 36.4 | 23.7 to 40 | Baseball Savant 2026, 209 batter-sides; tied to attack angle at r .32 |
| `hands` | Hands held higher | inches | 0 | -1 to 2.5 | -1 to 5 | by eye |
| `dip` | Hands drop and come back up as the leg lifts (1 = about 5 inches in all) | times | 0 | 0 to 0.7 | 0 to 1.2 | the owner's stills; the study's average has 1.4 inches |
| `bat` | Bat held flatter (+) or more upright (-) | degrees | 0 | -8 to 8 | -20 to 13 | by eye |
| `wrap` | Bat tipped toward the pitcher behind the head | degrees | 0 | -3 to 7 | -4 to 11 | by eye |
| `waggle` | Bat waggle while waiting | times | 1 | 0.6 to 1.4 | 0.2 to 2 | by eye |
| `toe` | Front toe lifts after contact | degrees | 20 | 14 to 26 | 5 to 35 | the owner's stills |
| `sink` | Hips drop through contact (a deep finish) | inches | 0 | 0 to 1.6 | 0 to 3 | by eye |
| `settle` | How far the body rises over the front leg in the finish (1 = hips 9 inches forward, the back toe dragging 14 behind them) | times | 1 | 0.6 to 1.4 | 0.1 to 1.7 | by eye: MLB's feet stop at contact and the study at .2 s; the owner's stills hold both a deep and a tall finish |
| `hold` | How much later (+) or sooner (-) the body comes up out of the finish | seconds | 0 | -0.04 to 0.1 | -0.08 to 0.18 | by eye, no source |
| `high` | Hands higher (+) or lower (-) in the finish | inches | 0 | -2.6 to 2.6 | -5 to 5 | the owner's stills of five hitters run from beside the front shoulder to above the helmet |
| `early` | Load and stride start sooner (+) or later (-); the swing itself keeps its time | seconds | 0 | -0.03 to 0.03 | -0.12 to 0.12 | judgement, held small: no source times it, and where the foot is as the pitch is let go is the next dial |
| `out` | Front foot further out (+) or drawn further back (-) as the pitch is let go than MLB's middle for this stance width | inches | 0 | -4.2 to 4.2 | -9 to 9 | Baseball Savant 2026, 231 batter-sides: what the width leaves over, 4.6 inches either way, a little of it left to the clock |
| `onehand` | Lets the top hand go in the finish | share of hitters | 0 | 70% of hitters | 0 to 1 | the owner's choice; 12 of 17 professionals in a 2019 study (from a search summary) |
| `attack` | Barrel rises through the ball | degrees | 10.2 | 6.9 to 13.5 | set by the engine | from the engine's Swing Path; Baseball Savant 2025, 209 regulars |
| `batspeed` | Bat speed | mph | 71.8 | 69.1 to 74.3 | set by the engine | from the engine; Statcast 2025 |
