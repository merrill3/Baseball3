# Layers brainstorm (Session 68)

Page (private): https://claude.ai/artifact/Q4H3kGyg1qrJF7QGqpqodf (the cut and the package, for the phone; source `page.html`).

Based on: docs version 207. Run from `docs/look/layers/prompt.md`, docs only. The owner's notes for this session: the tendencies can be decided case by case (Claude's call); managing and player development should matter a lot; players should be unique in ways other than ratings.

Everything here is a proposal. Nothing is built, and DESIGN.md and the roadmap are unchanged until the owner picks. Every choice in this file is Claude's default unless it says "owner's choice".

---

## The short version

**Recommended package: four layers that feed each other.**

1. **The Guess.** Today a hitter who doesn't pick up a pitch always takes it for a fastball. Instead, the hitter expects what the count, this pitcher's mix so far, and the team's plan suggest. Guess right and the pitch is easier; guess wrong and the hitter is fooled, including being late on a fastball while sitting on a breaking ball (impossible in the engine today). This is the owner's "batters getting used to a pitch thrown too often", and it gives pitch mix a real cost.
2. **The Book.** Each hitter has a pitch-family profile beyond the ratings: better or worse against fastballs, breaking balls and off-speed. Pitchers attack the holes, the league "figures out" a hot rookie, and the Guess punishes a staff that piles on one pitch. Today every pitcher throws the same mix to every hitter.
3. **Delivery and setup.** These are physical attributes, not 20–99 ratings. A pitcher has an arm angle, a height and an extension, which set the release point and so the fastball's approach angle, how wide the platoon split is, and which pitch shapes fit. A hitter has a height (the strike zone's top and bottom), a stride and a spot in the box. Across the league they average out to neutral, but never in a given matchup.
4. **Remakes.** These are development projects that change a player's style, not just the rating points: drop the arm slot, add a leg kick, turn a slider into a sweeper, learn to hit spin, change the swing path. Each is risky, spring training gives early signs, a remake can be reverted, and a player may refuse (owner's choice, Session 55). The CPU teams make them too.

**The loop that makes managing and development matter:** the Book shows a hitter's hole (pitchers start throwing more sliders) → the player's page shows it → you choose a remake or focus → if it works, the league adjusts again (the Book), and the Guess keeps either side from just repeating one thing. Two pitchers with the same overall play nothing alike: a sidearm sinkerballer eats same-side hitters and needs to be hidden from lefties, while an over-the-top four-seam pitcher wins at the top of the zone and loses to flat-swinging hitters.

**What the engine measurements below show:** reading pitches is worth a great deal (a lineup that always picks up the pitch is +0.55 runs a team-game, about 88 runs a season), so the Guess has room to matter at real-world sizes. Throwing more breaking balls helps pitchers against every kind of hitter, so today nothing makes pitch mix a decision.

---

## What was measured

Quick sizing scripts in this folder, using the paired replays from `tools/lib/value.js`. Both lineups are changed, every rating is 60, results are in runs per team-game, and ×162 gives runs a season (10 runs is a win). Run them with `node docs/look/layers/size.js 600` and `node docs/look/layers/mix.js 600 1.3`, about 80 seconds each.

| Condition (600 games, 45,991 plate appearances) | Runs per team-game | K% | BB% | HR% |
|---|---|---|---|---|
| The league as it is | — | 21.5 | 9.5 | 2.95 |
| Hitters read every pitch (Recognition's read share 0.98) | **+0.545** | 17.5 | 10.4 | 3.06 |
| Read share 0.9 (average is 0.8) | **+0.345** | 19.0 | 10.1 | 3.04 |
| Read share 0.7 | **−0.337** | 24.2 | 8.9 | 2.88 |
| A "leg kick": bat speed +1.5 mph, timing spread × 1.25 | −0.068 | 25.0 | 10.1 | 3.20 |
| A "no stride": bat speed −1.5 mph, timing spread × 0.8 | −0.118 | 18.8 | 9.0 | 2.67 |
| Two strikes: no shortening | −0.130 | 25.6 | 9.4 | 3.17 |
| Two strikes: shortening more (spread × 0.65, −4 mph) | +0.127 | 18.4 | 9.4 | 2.72 |
| Breaking balls thrown × 1.6, average hitters | −0.074 | | | |
| The same, hitters weak against breaking balls (break × 1.3) | −0.088 | | | |
| The same, hitters strong against breaking balls (break × 0.7) | −0.062 | | | |

**How to read it.** At 150 games the stride rows read +0.053 and −0.079, so differences under about 0.1 aren't reliable at these sample sizes. The read rows held steady between 150 and 600 games.

**Findings:**
- **Reading is the big lever.** Each 0.1 of read share is worth about 0.34 runs a team-game, roughly 55 runs a season. A layer that moves the read even a few points, pitch by pitch, is worth wins.
- **Pitch mix has no cost.** More breaking balls help the pitcher against every kind of hitter, and a hitter weak against breaking balls is only slightly more hurt by them than an average one. So today the right mix is "more of whatever is best", held back only by the fixed usage weights (`B3.tune.CPU.pitch.use`). The Guess adds the missing cost.
- **Stride styles are near zero at these guessed sizes.** A stride style has to be fitted to neutral and then given its matchup edge. Alone, a stride doesn't pass the size test; it is one part of the setup layer.
- **Calibration flag (reported, not fixed):** at two strikes, shortening more seems worth about +0.13 runs a team-game for the league, and shortening less about −0.13. So the engine's single two-strike setting may not be where real hitters' trade-off is. Before a two-strike style exists, its sizes need fitting to real per-hitter two-strike data (K% and ISO with two strikes).

---

## 1. The long list

These are grouped by time scale. **[default]** marks the ideas Claude had to push past (what any baseball game would have).

**One pitch**
1. **The Guess:** the hitter expects a pitch family from the count, this pitcher's mix so far and the plan; the unread pitch is fooled against that expectation, not against "fastball".
2. **Approach angle:** release height and extension set how flat the fastball comes in; flat four-seamers miss bats at the top of the zone, steep ones get grounders down.
3. **Tunneling** as its own layer: two pitches that look alike until the hitter decides.
4. **Pitch tipping:** a delivery tell on one pitch type that the other team can pick up during a series.
5. **Umpire zones:** each umpire's own zone. **[default]**

**One at-bat**
6. **Two-strike approach** as a hitter's style: shorten up or stay big.
7. **The hunt:** a hitter or team that ambushes the first-pitch fastball (part of the Guess's plan).
8. **Setup pitches:** a pitch that changes what the next one does (part of the Guess's memory).
9. **Foul-off skill:** spoiling pitches to run up the count.

**One game**
10. **The order penalty by pitch family:** each time through the order, a hitter learns this pitcher's mix, faster against a narrow arsenal (folds the existing familiarity into the Guess).
11. **Arm slot and platoon:** lower slots widen the split, which shapes bullpen use.
12. **Patient lineups wear starters down:** pitch counts → the fade → the bullpen (through Aggressiveness, below).
13. **Defensive positioning** by spray chart. **[default]**
14. **A personal catcher.** **[default]**
15. **Lineup order effects.** **[default]**

**A series and a month**
16. **The Book:** the league's pitchers attack each hitter's weak pitch family and adjust as the hitter adjusts.
17. **Advance scouting** as a resource you spend. **[default]**
18. **Batter-against-pitcher history.** **[default]**

**A season**
19. **A hitter's pitch-family profile** (beyond the ratings; part of the Book).
20. **Park fit:** a hitter's spray and launch against the home park's fences, shown and used in signings.
21. **A hitter's setup:** height (strike zone), stride, distance from the plate, a switch hitter's better side.
22. **Season-long fatigue, a dead arm in August.** **[default]**

**A career**
23. **Remakes:** a new arm slot, a leg kick, a new pitch shape, a new swing path; risky, revertible, refusable.
24. **Learning speed:** a hidden trait for how fast a player adjusts in a game and how well a remake takes.
25. **The late-career reinvention:** a power pitcher becomes a finesse pitcher as the velocity goes (a kind of remake).

**The league's history**
26. **The era:** the league's pitch mix and its hitters' strengths drift over seasons toward what works and against it; the run level stays anchored.
27. **Rule-change eras** (a pitch clock, a shift ban). **[default]**

---

## 2. The cut

Eight ideas pass the four tests (size, reach, decision, visible). For each one: how it works in the engine, the real evidence and its size, the size in runs or wins (managed well against managed badly), the decision it gives you, how you see it, how the CPU uses it, how it ties to development, what it costs, and what it could break.

### C1. The Guess (the hitter's expectation)
- **Mechanism.** On every pitch, the hitter holds a guess: a pitch family (fastball, breaking, off-speed), drawn from weights. The weights come from:
  - the league's mix in this count (a fixed table from MLB data),
  - this pitcher's mix seen so far, by this hitter and, at a smaller weight, by the dugout this game,
  - the hitter's plan (from Aggressiveness or the team's plan: sit fastball, sit spin, no plan).

  `B3.pitch.throw` still draws one read from Recognition against Deception. A read pitch is seen for what it is, as now. An **unread** pitch is expected to be the guessed family, not always the fastball. `expect` (the *where* error's mean) and `cpuTiming` (the *when* error) then use the gap between the guessed family's speed and movement and the real pitch's. Guessing breaking and getting a fastball makes the hitter late, by the speed gap's milliseconds, through the existing timing code. On the pitcher's side, the CPU's pitch choice (`B3.tune.CPU.pitch`) gets one more weight: it throws less of what this hitter is likely sitting on, so pitch choice settles where each pitch pays about the same. The order penalty (`PITCH.familiar`, owner's choice, Session 18) folds in: the guess learning this pitcher's mix *is* the familiarity, refitted to the same total (+.016 wOBA the third time through).
- **Real evidence.** A pitcher's pitch choice by count should settle where every pitch pays about the same, a game-theory argument with support in the data (Tango, Lichtman and Dolphin, *The Book*, 2007, on pitch selection; estimated). Hitters do much more damage on fastballs in hitters' counts, partly because they expect them (the count effect is measurable in Savant, so the build session measures it). Pitch predictability's link to results is real but modest in public studies (estimated). The size comes from the read: the engine's read is the lever, and real hitters' chase and off-speed whiff rates already pin its scale.
- **Size.** The ceiling is +0.55 runs a team-game for perfect reading. A good pitching plan against a bad one, and a good hitting plan against a bad one, are estimated at 1–2 wins a season for a team. A pitcher who leans on one pitch, the "overuse" case, loses about a third of that pitch's edge after its share passes the point where hitters start sitting on it (estimated; the build session fits it).
- **The decision.** Each game: your staff's plan (attack weaknesses, pitch to our strengths, mix it up) and your lineup's plan against today's starter (ambush the first fastball, work the count, sit on the out pitch). Each pitch, in your own at-bats, if the owner wants it: a one-tap guess (question 3 below).
- **How you see it.** The box score's "sat on" line per hitter ("guessed right 14 of 31 unread pitches"). A pitcher's page gets the pitch mix by count and a predictability number. The batter's view in M4 could show the guess as a small icon.
- **CPU.** It uses the same plan rules, chosen from the matchup (a staff picks "attack weaknesses" when its arsenal is deep).
- **Development.** Recognition still sets how often the guess matters at all, since a hitter who reads more pitches guesses less. A remake can change a hitter's plan habits.
- **Cost.** This is the core engine and needs a full recalibration: K%, BB%, whiff and chase by count and by type, and Recognition's and Deception's ladders refitted (`calibrate.js --part=fit`, the equal-value check). The save holds nothing new beyond the plans. The engine's per-pitch cost is small.
- **Could break.** The tuned whiff and chase by count (Sessions 12–37). The two-strike shortening interacts with it (see the flag above).

### C2. The Book (attack plans and pitch-family profiles)
- **Mechanism.** Each hitter gets three hidden profile numbers, in rating points against fastballs, breaking balls and off-speed. They are drawn at generation with a spread of about 5 points and add to 0, so the overall and the ratings' meaning hold. They act on the existing inputs per family: against fastballs, Contact's spread and `timingTop`; against breaking balls, `breakRead` and `track`; against off-speed, the timing of a fooled change-up (`foolTime`). The CPU's staffs see each hitter's *observed* results by family, shrunk toward the league, not the true numbers. They tilt that hitter's mix toward the weak family, within limits, and the Guess (C1) pushes back once a tilt gets predictable. A rookie who starts hot on fastballs sees fewer of them the next month: "the league adjusts".
- **Real evidence.** The fastball share a hitter faces varies a lot across MLB hitters (Savant's pitch-mix-faced data; the build session measures it). How much a hitter's run value by pitch type repeats from year to year is moderate to low (estimated; the build session measures it with `tools/realskills.js`' method), so the profiles stay modest and the observed splits are mostly luck early on, which is exactly what makes the league's adjustments sometimes wrong.
- **Size.** Today, more breaking balls barely hurt a weak hitter more (−0.088 against −0.074), because the engine's per-type weakness is thin. With the profiles, a hitter with a real hole who gets attacked is estimated to lose 0.5–1 WAR until it's fixed. A staff that attacks well against one that doesn't is about 1 win (estimated).
- **The decision.** Your plan (C1); which holes to fix (a remake or focus); whether to trust a hot rookie's start (the league will adjust); in trades, whether to buy a hitter whose hole is a family your division's pitchers don't throw.
- **How you see it.** A hitter's page gets "how pitchers attack them": the mix faced against the league's, and results by family (the hitters' side of M4.3's per-pitch arsenal stats). The opponent's holes show on a pregame card (its look is the owner's choice).
- **CPU.** It uses the same observed numbers and the same rules.
- **Development.** "Learn to hit spin" becomes a focus or remake target (C6). The profiles drift with age a little.
- **Cost.** Generation (three numbers a hitter; the save version goes up with an upgrade step), the stats by family faced (the M2 `diag` counts per family), the overall re-checked, and calibration of the profiles' spread against the league's.
- **Could break.** The equal-value check, if the profiles stack with Recognition. Keeping their sum at 0 limits that.

### C3. Delivery (a pitcher's arm angle, height and extension)
- **Mechanism.** These are three physical attributes, drawn at generation from Savant's real distributions. They are not ratings and not part of the overall's points, but they do count in its measured worth:
  - **Arm angle**, from over the top to submarine.
  - **Height.**
  - **Extension.**

  Together they set the release point. Effects:
  - **Flight time:** `PITCH.releaseFt` becomes per pitcher, so extension shortens the ball's trip, a "perceived velocity" through the existing timing code.
  - **Approach angle:** release height and the pitch's own drop give each pitch a vertical approach angle. A new physical term adds to the *where* error's mean when the ball's plane and the hitter's swing plane differ (C4 and Swing path). A flat high four-seamer slips over a lift swing; a steep sinker low gets topped by a flat swing.
  - **Platoon:** `PLATOON.recognition` and `contactSd` scale with the angle, so lower slots give bigger splits.
  - **Pitch fit:** a slot shifts each type's movement (`hx` and `vz`). High slots give ride and a 12–6 curve, low slots give run and sweep, so generation draws the arm angle first and the pitch shapes to fit. A mismatch (a riding four-seamer from a sidearm slot) plays worse, which is a remake's opening.
- **Real evidence.** Savant has published arm angles since 2024, and release height, extension and plate location for every pitch, so every size here can be measured, not guessed. Public analyses find flatter-approach four-seamers get clearly more whiffs at the top of the zone at the same speed, and sidearm and submarine pitchers show wider platoon splits (both estimated now; the build session measures both).
- **Size.** A sidearm reliever used against same-side hitters against one used blindly: about 0.5–1 win a season (estimated). Bullpen deployment by slot for a team: 1–2 wins.
- **The decision.** Bullpen matchups by slot (the opponent's lefties and righties), and pitchers and hitters by planes (a flat-swinging lineup against your sinkerballer). In signings and trades, whether a pitcher's slot fits the arsenal.
- **How you see it.** The pitcher's card shows the arm angle as a small figure (a line at the angle), height and extension. Pitches show their approach angle. In M4's batter's view, the release point is where the ball appears.
- **CPU.** Its bullpen choices weigh the slot's platoon split; its generation and trades use the fit.
- **Development.** A slot change is the classic remake (C6). Extension can grow a little when young.
- **Cost.** Generation and the save (three numbers a pitcher), one new physical term, the release point in the physics and M4's view, calibration of the platoon size by slot and the approach angle's whiff, and the overall re-measured.
- **Could break.** The platoon edge's league size (DESIGN.md section 10.6), which must still be MLB's on average.

### C4. Setup (a hitter's height, stride and spot in the box; a switch hitter's better side)
- **Mechanism.**
  - **Height** sets the strike zone's top and bottom, as Statcast does per batter (`B3.data.ZONE` becomes per batter).
  - **Stride:** Leg kick, Toe tap or No stride. Each trades bat speed against the timing spread and against how much an unread speed change costs (the change-up's `foolTime`), fitted to about neutral across the league.
  - **Distance from the plate:** On it, Normal or Off it. It moves where the batter covers: the outer edge's `edgeSd` against being jammed (`bar.perFt`) and hit-by-pitch chance (`PITCH.hbp`).
  - **Switch hitters** get a weaker side (a small offset on one side's inputs).
- **Real evidence.** The zone by batter height is real and in Savant's per-pitch data (sz_top and sz_bot). Savant's batting-stance data (from 2025: stance width, depth in the box, distance off the plate) lets the build session measure what setup does. Real effects may be small; if they are, the setup stays small and honest. Switch hitters' better side is a known pattern (estimated).
- **Size.** Alone, small: the stride rows above are within noise of zero. Against the right pitcher: a leg-kick hitter against a change-up specialist, or a tall hitter's bigger zone against a nibbler. Estimated about 0.5 win a season for a hitter, through matchups and the Guess.
- **The decision.** Platoon-like choices beyond handedness (sit the leg-kick hitter against today's change-up ace), and remakes (add or drop a leg kick, move off the plate).
- **How you see it.** The player's card shows height, stride and box spot. The batter's view in M4 shows the stance.
- **CPU.** Its lineups weigh the matchup like a platoon edge.
- **Development.** Stride and box spot are remake targets (C6).
- **Cost.** Generation and the save, the per-batter zone (the umpire's call and the CPU's zone targets read it), and calibration.
- **Could break.** Walks and strikeouts by batter size if the zone's spread is off. Measure it first.

### C5. The two-strike approach (a tendency)
- **Mechanism.** A fourth hitter tendency: Shorten up, or Stay big. It replaces the one engine-wide `SWING.twoStrike` with a per-hitter pair: the *where* spread multiplier and the bat speed lost.
- **Real evidence.** Hitters differ in how much their strikeouts and power drop with two strikes. The build session measures it from Savant (two-strike K% and ISO per hitter, year to year).
- **Size.** Calibration first (the flag above). Once fitted: Stay big pays with Raw Power, Shorten with Contact, the same pattern as Aggressiveness and Aim. A wrong fit costs about 0.5 win a season for a regular (estimated).
- **The decision.** It's a remake target, and the team plan can ask for it ("everyone shorten up against this ace").
- **How you see it.** A tendency chip like the others; two-strike stats on the page.
- **Cost.** Small: one tendency, the calibration fix, and generation.

### C6. Remakes (development projects)
- **Mechanism.** A project on one player, chosen in the offseason (or mid-season, with a few weeks of worse play while the player learns it). Pitchers:
  - a new arm angle (C3),
  - a new pitch, or a reshaped one (slider → sweeper; more ride on the four-seamer),
  - a pitch-mix overhaul.

  Hitters:
  - a new swing path (Ground-ball, Level or Lift),
  - a new stride or box spot (C4),
  - a new two-strike approach (C5),
  - "learn to hit spin" (C2's profile).

  The outcome is drawn: full success, partial success, or failure, which can be reverted with a lost half-season of growth. The chance depends on age (the young adapt), how big the change is, and later the coaches' slot (`coach` in the M6 draft). Spring training shows early signs (spring results are already planned, M6). A player may refuse, veterans more often (owner's choice, Session 55: players may refuse an ask). The CPU's teams run remakes by the same rules, and each makes a news item ("dropped the arm slot: +1.8 mph, the sinker now runs 4 inches more").
- **Real evidence.** Real careers changed by a swing-path change or a new pitch shape (the fly-ball and pitch-design eras) are many, and so are failures. Rates and sizes are estimated; the build session sets them so a typical team gets 2–4 projects a winter and a few succeed.
- **Size.** A successful remake moves a player by 1–3 WAR (estimated). Choosing well across a 40-man roster: 1–3 wins a season, and more over years.
- **The decision.** Every offseason, for every player: which one, who, whether to push a veteran who might refuse. Mid-season: whether to start one now.
- **How you see it.** The Front Office's Development page lists the projects. The player page keeps a history ("2027: added a leg kick, +6 HR, +4 K%"). Spring reports.
- **CPU.** Same rules. Its picks follow the Book (it fixes the holes pitchers attack).
- **Development.** This is the development layer: it changes *how* a player plays, beside the M6 growth function, which changes the *points*. The M6 focus stays.
- **Cost.** It belongs in M6 (about +1 session). It needs C3, C4 and C5's attributes to exist. The CPU's project picks need a rule and a test (a 20-season league must stay at its level: the M6 anchor).
- **Could break.** The league's mean if remakes succeed too often; the anchor (M6 step 5) catches the points, and a style-mix check catches the attributes.

### C7. The era (the league's history)
- **Mechanism.** Each offseason, the CPU's usage weights and new players' generation drift a little toward what worked last season (if sweepers won, more sweepers next year), and the league's hitters' profiles (C2) drift a little toward the families they saw most. The M6 anchor keeps the run level at MLB 2022–2026's.
- **Real evidence.** MLB's pitch mix has drifted a lot over the last 15 years (fastball share down many points, sliders and sweepers up; Savant). Sizes per season are small (estimated).
- **Size.** For a long franchise, buying what the era undervalues (the sinkerballer in a sweeper era) is estimated at 1–2 wins a season. In the first seasons, nothing.
- **The decision.** Offseason signings and remakes.
- **How you see it.** A league page, "the era": the mix and what's working, by season.
- **Cost.** Small once C1–C3 exist. It needs long tests.
- **Could break.** The league's spread over 20+ seasons; needs a long check.

### C8. Park fit (shown and used)
- **Mechanism.** The parks' physics already exists (fences, walls, Denver's air; Session 31's quirky parks), so a hitter's spray and launch already play differently by park. The layer makes it visible and used: each player's expected runs in a park against a neutral one, from the batted-ball model (one measurement per player and park, done offline per season). The CPU's signings and trades weigh their own park.
- **Real evidence.** Park factors by handedness are well documented (estimated: up to about ±20% on home runs in the quirkiest parks).
- **Size.** A roster built for a quirky park against a blind one: about 1 win a season (estimated). Small in the neutral parks.
- **The decision.** Signings, trades, and whom to keep.
- **How you see it.** A "park fit" number on the player page and in the Front Office's lists.
- **Cost.** Small: no physics change.

---

## 3. The kill list

These ideas were cut. Any of them can be brought back.

- **Pitch tipping (4):** it affects only a few pitchers, so it fails the reach test. It's good as a news event inside remakes ("fixed a tell").
- **Tunneling as its own layer (3):** public evidence is weak, and it overlaps Deception. The physical part comes in through the approach angle (C3).
- **Umpire zones (5):** it acts in every game but gives no decision.
- **Foul-off skill (9):** it splits Contact's job, which is ruled out by the prompt (Session 11's real-skill check).
- **Defensive positioning (13):** generic, and its value is small since MLB's 2023 shift rules.
- **A personal catcher (14), a catcher game-calling rating:** the real effect is unproven. The plan (C1) gives that choice to you instead.
- **Lineup order effects (15):** real effects are tiny, and it's generic.
- **Advance scouting as a resource (17):** it belongs with hidden information ("fog"), after the release (DESIGN.md section 11).
- **Batter-against-pitcher history (18):** real head-to-head records are mostly noise. Showing them would teach the wrong lesson.
- **Season-long fatigue (22):** generic, and it fails the "plain fatigue" rule.
- **Learning speed (24):** there's no real evidence it is a separate skill. If wanted, it can be one hidden number inside a remake's success chance.
- **The late-career reinvention (25):** folded into remakes (C6).
- **Rule-change eras (27):** a fun mode (parked in Baseball1's longplan).
- **New 20–99 ratings in general (the owner's seed 1):** no candidate found a job the current ratings don't cover that would pass the Session 11 real-skill test. The uniqueness the owner wants comes from attributes (C3, C4), profiles (C2) and styles (C5), which make players differ in *kind*, not only in level.

---

## 4. The recommended package

**C1 The Guess + C2 The Book + C3/C4 Delivery and setup (one layer, two halves) + C6 Remakes.** C5 rides along with C4 (it's a hitter's style). C7 and C8 come later, as cheap add-ons.

**How they work together**
- **C1 gives C2 its limit.** Without the Guess, attacking a weakness has no cost and the right answer is "throw it every time". With it, there is a balance: pitchers mix, and the manager's plan matters.
- **C2 gives C6 its targets.** The league finds a hole, the page shows it, a remake fixes it (or fails), and the league adjusts back. That loop is what makes development a story worth following.
- **C3/C4 make C1 and C2 differ by player.** A low-slot pitcher's platoon split decides whom it faces. A flat-plane fastball beats a lift swing. A tall hitter's zone changes a nibbler's plan. Two 60-overall players can be opposites.
- **C6 changes C3/C4/C5,** so a player's kind can change over a career, and the CPU's teams do the same, so the league moves too.

**Where in the roadmap (the owner decides):** M4 stays as planned. The roadmap already has a re-plan checkpoint after M4. Claude's recommendation for that checkpoint:
- **A new milestone after M4, "Layers", in 3 sessions:**
  - (a) the Guess and the Book, in the engine, with recalibration;
  - (b) delivery and setup, with the two-strike style: Savant measurements, generation, the physics term, recalibration, the overall re-measured;
  - (c) what shows them: player-page blocks, Library columns, the pregame card, and the guess tap in the batter's view, as the owner chooses.
- **Remakes inside M6** (about +1 session), because M6's growth function should be built knowing that styles exist.
- **The era and park fit after the release.**
- **In total, about 4 more sessions before the release.**

**Why before M6 and not after the release:** remakes belong in the growth function, generation and the save would need an upgrade later anyway, and every calibration after M4 would have to be redone once the Guess changes the read.

---

## 5. The tendencies, case by case (Claude's decisions, as the owner allowed)

The rule Claude picked: **neutral across the league, never neutral in a matchup**. The one exception is a style that fits or misfits a player's own ratings, which can be plainly better or worse for that player (as now: Aggressiveness pays with Discipline). Case by case:
- **Aggressiveness:** stays neutral across the league. In matchups it becomes real through the Guess:
  - Aggressive hitters punish pitchers whose first pitch is predictable (Attackers with a narrow arsenal).
  - Patient hitters punish short-Stamina starters by running up the count (pitch counts → the fade → the bullpen; the engine already has the fade and pulls).
  - The team's plan for a game can lean the whole lineup one way.
- **Aim:** stays neutral across the league. It still pays with Command (owner's choice, Session 4). Its matchup is Aggressiveness: Attackers against patient lineups, Nibblers against aggressive ones.
- **Swing path:** stays neutral across the league. Its matchup becomes physical through the approach angle (C3): Lift handles steep, low pitches (sinkers, curves) and loses to flat high four-seamers; Ground-ball the other way. Park fit (C8) adds its home park. Its partner stays Raw Power (owner's choice, Session 11).
- **Two-strike approach (new, C5):** pays with a partner rating (Stay big with Raw Power, Shorten with Contact), like the others. A misfit is worse for that player. It's built only after the two-strike calibration is fixed.
- **Stride and box spot (new, part of C4):** attributes, neutral across the league, matchup-dependent.
- **Arm angle (C3):** an attribute, neutral across the league. A slot that misfits the arsenal is plainly worse, which is the opening for a remake.

---

## 6. The big decisions for the owner

**On hold** (owner's choice, Dec 7: "put questions on hold for now"). Nothing here is decided; the brainstorm is merged into `main` as a reference only.

1. **The package:** build the Guess, the Book, delivery and setup, and remakes? *Recommendation: yes; the era and park fit later.*
2. **When:** a 3-session "Layers" milestone right after M4 (decided at the re-plan checkpoint), with remakes inside M6, moving the release about 4 sessions later? *Recommendation: yes. The alternative is after the release, which costs a recalibration and a save upgrade later.*
3. **Your own batting:** once the Guess exists, should the batter's view let you guess before the pitch (one tap: fastball, breaking, off-speed, or none)? *Recommendation: yes, optional, with "none" as the default.*
4. **What's shown:** should arm angle, height, extension, stride and box spot be visible on player cards (they're visible in real life), while a hitter's pitch-family profile shows only as observed stats (its true numbers hidden, like potential)? *Recommendation: yes to both.*

## 7. Claude's defaults made in this session

- **The four-test filter's sizes** (1 win for a player, 2–3 for a team). Why: the owner's "actually matter", made checkable.
- **No new 20–99 ratings.** Why: none passed the real-skill test, and attributes and profiles give the uniqueness the owner asked for without touching the overall's scale.
- **The order penalty folds into the Guess at the same total size.** Why: one mechanism for "getting used to a pitcher", and the owner's Session 18 size kept.
- **The tendencies rule** (section 5). Why: it keeps the owner's earlier partner-rating choices and adds the matchup edge the owner wants.
- **The two-strike calibration flag reported, not fixed.** Why: a docs-only session, and it's a calibration matter for the build.
- **Profiles summing to 0, a spread of about 5 points.** Why: so the overall and the ratings' meaning hold.
- **The era and park fit placed after the release.** Why: they need the package first, and they're cheap later.
- **The sizing scripts kept in this folder** (`size.js`, `mix.js`). Why: so the numbers can be rerun.
