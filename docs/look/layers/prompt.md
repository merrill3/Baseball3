# Layers brainstorm: the prompt (draft, Session 68)

Based on: docs version 207. Written by Claude at the owner's request ("absolute freedom, except: the layers must not be too niche or small; they must actually matter; fun in managing and player development is a plus"). Every rule below that the owner did not state is Claude's default.

---

## The prompt

This is a docs-only planning session for Diamond Dash (merrill3/Baseball3). No engine code. Read `CLAUDE.md`, the **Stopped at** line in `docs/plan.md`, DESIGN.md sections 5, 8, 10.1–10.4 and 11, and `docs/look/develop/notes.md` (the M6 growth draft). Read the rating hooks in ARCHITECTURE.md so every idea can name the physical input it moves.

### The goal

Diamond Dash already has a full physics engine and a carefully calibrated rating set: a two-error swing (timing in ms, bat height), pitch locations with Command scatter, Recognition and Deception as mirrors, three tendencies (Aggressiveness, Aim, Swing path), four rating-pair synergies, form, injuries, the order penalty, and an M6 growth function (drafted, not built) with a development focus. Players differ in their numbers. They don't yet differ enough in *how* they play, and the manager has few reasons to think about a matchup, a sequence or a career arc beyond "higher ratings are better".

Find **new layers**: systems that make players play differently, make the manager's choices matter, and make development a story worth following. A layer is one of these:

- a new rating or trait with its own job,
- a mechanism that remembers something (inside an at-bat, a game, a series, a season, a career, the league's history),
- a style choice (a stance, a delivery, an approach) with real costs and real payoffs,
- a way existing pieces start to interact that they don't today.

### What "matters" means (the owner's one rule)

Each layer must pass all four:

1. **Size.** Managed well against managed badly, it is worth at least about 1 win a season for one regular or ace, or 2–3 wins for a team. Measure in runs from real baseball where you can; estimate otherwise, and say which.
2. **Reach.** It acts in most games, not on a rare play. Anything tied to bunts, balks, pickoffs, extra innings or one ballpark fails.
3. **A decision.** It gives the manager something to choose at least once a week in season (lineup, matchup, pitch mix, bullpen order, rest) or at each offseason (development, signing, trading). A layer the player can't act on is scenery.
4. **Visible.** The player can see it working: a stat, a note on a player's page, a line in the box score, something in the batter's view (M4). If it can only be found in the code, it fails.

Fun in managing and development is the tie-breaker: prefer the layer that gives a player a second way to become good, a weakness to manage around, or a change that happens *because of something the manager did*.

### What stays fixed

- **Realism wins** (owner's choice, DESIGN.md 10.5). The league stays at MLB 2022–2026's levels; each effect's size per unit comes from real baseball. Choose layers where real baseball's effect is big (for example, a fastball's approach angle and its whiffs, or how arm slot widens a pitcher's platoon split) over layers where it is tiny and would have to be faked. Check the size before falling for an idea: the third time through the order looks big but is small once each batter's own level is taken out (+.016 wOBA; DESIGN.md section 10.10), which is why the engine's order penalty is only 1 point. If an idea only matters at an unrealistic size, drop it and say so.
- Every layer works through the engine's physical inputs (the rating hooks), not as "+X% to a stat".
- The CPU uses every layer by the same rules as the player, with no hidden bonus.
- The equal-value rule and the overall still hold. A new rating gets its worth measured like the others.
- Game text never calls a player "he", "him", "his" or "a man".

**Opened by the owner for this brainstorm:** the tendencies (Aggressiveness, Aim, Swing path, and any new ones) no longer have to be value-neutral. Propose how. One reading: neutral across the league, never neutral in a given matchup, park or count. Another: some tendencies are better outright, and the cost shows somewhere else. Pick one, or argue for a third.

### The owner's four starting points

Treat these as seeds to take further, not as the answer:

1. **Extra ratings**, each with a unique job the current twelve don't cover.
2. **Batters adjusting** to a pitch thrown too often: in an at-bat, through a game, across a series against the same pitcher, and maybe across the league over seasons. The engine already has a small, general order penalty (each time through, +1 Recognition and Timing against every pitcher; owner's choice, Session 18). The new layer has to be something else: tied to pitch type, sequence or usage, and so something a pitcher and a manager can play against.
3. **Tendencies that aren't value-neutral** (above).
4. **Batting stances and pitching deliveries** that change the record, through physics (approach angle, release point, plate coverage, timing spread), not through a label.

### Ruled out, for being generic

Assume the owner has seen these in every baseball game. Don't propose them, and don't rename them to get them in:

- Clutch, composure, grit, "big game", leadership, veteran presence, X-factor: any rating that means "better when it matters". (Clutch is parked: owner's choice, Nov 20.)
- A team chemistry or morale meter that adds to every rating. (Personality and morale are after the release; they come back only if they act through a mechanism this brainstorm builds.)
- Momentum, hot hands, streaks. Form already does this (DESIGN.md section 8).
- Perks, badges, abilities or archetype icons that add a flat percentage.
- Hot and cold zones as a 9-box grid of bonuses.
- Plain fatigue, rest days, injury proneness, platoon splits, home field, weather that only moves fly balls. These exist or are a plain number.
- A new 20–99 rating that splits an existing one's job (the hitting and pitching ratings were checked against real skills in Session 11; a split needs that same evidence).
- Anything whose whole effect is a multiplier on an output stat.

**Ruled out, for being the shape of a generic answer:**

- A flat list of 20 one-liners of equal weight.
- Ideas that differ only in which stat they add to.
- A conclusion that recommends "a bit of everything".

### How to search

The default ideas come from asking "what do other baseball games have?". Start from the things Diamond Dash has instead and ask what isn't remembered or used yet:

- **Time scales:** one pitch, one at-bat, one time through the order, one game, a series, a month, a season, a career, an era of the league. Find at least one strong idea at four different scales.
- **Who adapts to whom:** batter to pitcher, pitcher to batter, catcher and pitcher together, a manager to the other manager, the league to a trend (a league where everyone throws sliders gets used to sliders).
- **What the engine already computes and throws away:** the pitch sequence, where a pitch was missed, how late a swing was, what a hitter saw last time up, which pitches a hitter fouled off.
- **What the manager already controls** (lineup order, the pitch the CPU picks, bullpen order, the development focus, playing time) and which of those choices currently have no second-order effect.
- **Trade-offs that real players make** and the game doesn't model: a shorter swing for less power, a lower arm slot for more run and a bigger platoon split, more pitch types for less polish on each.

For each idea, before keeping it, ask: could this be pasted into another baseball game's design unchanged? If yes, it is too general; tie it to Diamond Dash's engine or cut it.

### What to produce

1. **The long list:** about 25 ideas, a line or two each, across the scales and the "who adapts" pairs. Mark which ones you think are the defaults you had to push past.
2. **The cut:** the 8–10 that pass the four tests, each with:
   - the mechanism in engine terms (which physical inputs it moves, and when),
   - the real-baseball evidence and its size, with the source or "estimated",
   - the size in runs or wins, managed well against badly,
   - the decision it gives the manager, and how often,
   - how the player sees it (screen, stat, note, batter's view),
   - how the CPU uses it,
   - how it ties to development (can it be learned, taught, lost with age, changed by a manager's choice?),
   - what it costs: calibration risk, save-format changes, how much it complicates the screens,
   - what it would make worse or break.
3. **The kill list:** the ideas cut and the one-line reason for each, so the owner can bring one back.
4. **One recommended package** of 3–4 layers that work together (show how they interact), with where in the roadmap each fits (after M4, inside M6's growth function, at the checkpoint after the release). The owner decides the placement; don't build past the current milestone.
5. **The big decisions for the owner**, as short questions with Claude's recommendation for each. Everything smaller is Claude's default, labeled.

Write it to `docs/look/layers/notes.md`. If a page would help the owner read it on a phone, publish one private page with the cut and the package. Commit and push. No changes to DESIGN.md or the roadmap until the owner picks.

### Cost

One session, docs only. Quick sizing scripts may go in the scratch folder; don't run `calibrate.js`. Use real data already in the repo where it exists (`tools/realskills.js` and the Session 11 numbers) before fetching anything new.
