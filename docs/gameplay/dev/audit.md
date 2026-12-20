# Player Development tab: audit and premise check (planning session 1, Dec 20, 2026)

*Read `../charter.md` first. Everything here is measured or proposed; nothing is decided until the owner says so (`../decisions.md`).*

## 1. The audit: today's Development page
- **Where:** Front Office tab → the Development chip (`#/office/development`). **2 taps from Home.** (The Dec 12 pillars made Player Development a tab of its own; the shell still has M3's Front Office, `js/ui/office.js`.)
- **What it does:** nothing yet. One card, "Comes in M6, with the offseason", and a line on what it will hold. **Taps per core task: no core task exists.**
- **M3's unbuilt design** (planning session d2, `docs/look/develop/`, Session 53: growth curves, a focus per player, breakouts and busts) no longer loads: its sample writes the pre-overhaul arsenal key `grade` (now `mastery`), which the engine refuses. `screens.jpg` still shows it.
- **Screenshots:** `shots/phone-*.png` (390×844), `shots/desktop-*.png` (1280×800): Home, the Front Office, Development. No console errors. Script: `audit-shots.js`.

## 2. What milestone R leaves for changing a player (the code, Dec 20)
- **Stored and changeable:** per pitcher Spin, Extension, Velocity, Command, Stamina, Arm Slot (tendency), Zone Intent (hidden tendency); per pitch Mastery, Shape (−1 fly-ball tilt to +1 ground-ball tilt, hidden), a change-up's speed gap; the pitch list (the mix). Per hitter Swing Path and Aggressiveness (tendencies) and the ratings.
- **Coming in R2.4:** spin efficiency made a real cause of movement, plus seams (R2.4a: the "grip" change); the sweeper as its own pitch (R2.4b: a pitch to learn).
- **Not in the engine:** a per-pitch summary grade (Mastery is the stored quality; Movement is a rollup shown on screen).

## 3. The premise check (`premise.js`, output `premise-output.txt`; *measured*)
One change of about one SD (12 points, or a shape's full step) on every pitcher or every hitter of two average teams; the same 115,382 plate appearances replayed with the same random numbers, so the gap is the change alone. One player's luck over a season is about **11.8 runs per 600 PA** (5.9 per 150).

| Change | Runs per 600 PA (hitter's view; for a pitcher, below 0 helps) | What you'd see |
|---|---|---|
| **Pitcher: Mastery +12, every pitch** (growth) | −7.3 | K +3.0, whiffs +3.3 |
| Pitcher: Command +12 (growth) | −6.3 | BB −1.8 |
| Pitcher: Velocity +12 (growth) | −4.7 | K +3.5 |
| Pitcher: Mastery +12, slider only | −2.3 | K +1.0 |
| Pitcher: Extension +12 | −2.1 | K +1.2 |
| **Pitcher: Shape +1 (ground-ball tilt)** | +4.6 (costs) | **launch angle −6.2°, HR −0.66 pts, K −2.5** |
| **Pitcher: Shape −1 (fly-ball tilt)** | −3.0 | **launch angle +6.1°, HR +0.59 pts** |
| **Pitcher: drop the sinker** | −0.3 | **K +2.2, BB +0.9, launch angle +2.6°** |
| Pitcher: Zone Intent +12 (attack) | −1.1 | BB −1.2 |
| Pitcher: Spin +12 | −0.6 | almost nothing (K +0.4) |
| Pitcher: Arm Slot ±12 | +0.5 / +0.9 | nothing |
| Pitcher: change-up gap 8 → 11 mph; drop the curve | −0.9 / +0.3 | nothing |
| Hitter: Contact / Discipline / Raw Power +12 (growth) | +5.9 / +6.1 / +3.8 | K −3.7 / BB +1.2 / hard-hit +5.3 |
| **Hitter: Swing Path +12 (lift)** | −2.1 (costs) | **launch angle +3.8°, HR +0.40 pts** |
| **Hitter: Swing Path −12 (ground-ball)** | −0.4 | **launch angle −3.8°, HR −0.47 pts** |
| **Hitter: Aggressiveness ±12** | −0.8 / +1.7 | **K and BB −1.2/−1.5 or +1.1/+1.6** |

**What it says (*measured* for an average player; *hypothesis* past that):**
1. **The visible trade-offs are shape, swing path, aggressiveness and the mix.** They move what you can see (launch angle, home runs, strikeouts and walks) a lot and the runs a little, so keeping or rolling one back is a real decision.
2. **The changes that only help are growth** (Mastery, Command, Velocity, Contact, Discipline). They are worth about half a season's luck per SD, with no trade-off.
3. **Spin, Arm Slot, the change-up's gap and dropping the curve barely show today.** Grip (spin efficiency) arrives with R2.4a; until then a Lab can't honestly offer it.
4. **Two trade-offs lean one way at average ratings:** the ground-ball shape costs 4.6 runs and lift costs 2.1. *Hypothesis:* they pay for some players (lift for a high Raw Power hitter; the ground-ball shape in front of good infielders). The brief has to measure that before the prototype relies on it.
5. **Seeing it over a stretch:** a 3.8° launch-angle shift shows over about 100 balls in play (one player's mean has an SE of about 2.6°); a 2-point K% change needs about a season (SE about 1.7 pts over 600 PA). So **launch angle and the spray of balls show a change fast; strikeouts and runs need a season.**
