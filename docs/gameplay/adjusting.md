# Adjusting: the talk before R's step 8

*From Dec 24, 2026; the owner and the architect. Every line is **owner's choice**, **Claude's default** or **suggested** (not decided). What was settled before: `decisions.md` ("Player Development, what the Lab can change", "Adjusting is a key part of the game") and `docs/overhaul/player-model.md` section 4.*

## Decided
1. **You aim, and the player gets as close as they can** (owner's choice, Dec 24: "B"). A likely range is shown before you say yes. *Suggested:* a bigger change has a wider range; better Mastery lands closer; the worst case is that it barely takes. No backfiring (option C) for big leaguers.
2. **It isn't instant** (owner's choice, the same message: "I dont want it to be instant"). How long is open.
3. **It shows in results, not as a rating change** (owner's choice, the same message: "Let people see it only through results, not a rating change. Push back when needed").

4. **While a change is on its way you see the pitch itself:** its inches and speed move toward the aim (owner's choice, Dec 24: "Show the pitch itself, add the coach's opinion later"). The game never says whether that made the pitch better. A coach's opinion, which can be wrong, comes later, with the coaches.
   - *Why not results alone:* an inch of ride is worth about 0.9 points of whiffs on a four-seamer (MLB 2021-26, `state.md` 420); *Claude's arithmetic:* over 100 swings luck alone is 4 to 5 points either way.
   - The pitch card (R2.1e) already shows each pitch's speed, spin and break, so it has a home.

5. **When depends on the size** (owner's choice, Dec 24: "C"): small tweaks start any time and settle over a few weeks; big changes (a new pitch, a rebuilt swing) are for the winter. This widens the Lab's "one change each winter" (`decisions.md`, Dec 18).

6. **A real cost, not a ban, is what limits tweaking** (owner's choice, Dec 24: "a real cost like feel, time to practice, or checking if it worked would be nice", and "B for now"): the pitch is less steady while it settles, and a new change starts that over. The player getting annoyed (option C) may come later.
   - *Suggested:* **feel** is the unsteadiness; **practice** is what ends it, counted in throws or swings and not in days; **checking** needs no rule, because luck hides the answer for months.
   - *To measure on MLB before step 9:* are pitches located worse for a while after a pitcher changes them, by how much, and for how many throws (*hypothesis*)?

## Suggested, not decided
- **How far a change can go** is MLB's to answer (Claude's default, by the owner's rule to match MLB): the spread of what the same pitcher or hitter changes from one season to the next, by pitch type. To measure before step 9.
- **Run value by pitch type** (the owner asked, Dec 24: "don't we show pitch run value in the game though?"): **not shown today;** it is on the idea list (`docs/plan.md`, backlog, "Pitch types") and the engine's tools already work it out. It is a result, so it fits choice 3, and it's the best single one. It is still luck to a large part: over a season's 500 sliders, roughly 1 run a 100 pitches either way (*Claude's rough arithmetic,* 0.25 runs a pitch), more than most changes are worth. Shown before and after a change, never with a verdict.
- **A grade or Overall that reads a pitch's shape would give the answer away,** so it catches up slowly, perhaps once a year.

## Decided, the last question
7. **A player may change how they move: arm slot and stance both count** (owner's choice, Dec 24: "I prefer C", then "Yes!" to C with small stance effects). Each hitter has a stance that suits them; a change moves them nearer to it or farther off, so the league's average stays put. Stance effects stay at MLB's measured size (about 0.4 mph of bat speed and 1 point of whiffs for a typical change; `docs/overhaul/player-model.md` section 4, second test: some support, short of that page's bar, built by the owner's choice). Bat speed is shown while it settles; the game never says "this is the right stance". Arm slot is measured on MLB's own changers first.

8. **Swing length becomes a thing a hitter can change** (owner's choice, Dec 24: "B for now"): short and quick or long and powerful, sized on MLB (`mechanics.md`). New to the engine; its work goes with R's step 10.

9. **A player's type of movement decides which changes suit them** (owner's choice, Dec 24: "B"); types give no flat bonus. A timing step is a personal gamble.
10. **Some mechanics are better for a given player** (owner's choice, the same message: "Some mechanics ARE prolly better, just that that differs player to player based on their build, height, previous mechanics and pitches, weaknesses, etc."). So a good fit is a real gain for that player, not only a trade; a bad fit is a real loss. It widens the trade-offs-only idea for big leaguers, for mechanics.
   - *Suggested:* fit = clues you can reason from (build, height, how they move now, pitches, weaknesses) + a hidden personal part. Established big leaguers sit near their best already, so big gains are rare; prospects have more to find. The league's average stays put. What MLB can and can't size: `mechanics.md`, "Who does a change suit?".

11. **The game says nothing about fit before you choose** (owner's choice, Dec 24: "A"): you read the clues yourself. *Claude's reading:* the likely range of choice 1 stays, because it says how close the player will land to the aim, not whether the aim is a good idea.

## Open
- **The layers of fit** (the owner, Dec 24: "Lets work on what layers to add"). *Suggested:* (1) body: height, build; (2) how they move now: type, slot or swing, how far the change is from it; (3) tools: speed or bat speed, the pitches they throw; (4) weaknesses the change would mend or worsen; (5) age and time in the big leagues; (6) a hidden personal part. Layers 1 to 5 must be visible on the player's page, or A is a blind guess. *Asked:* how much of the fit is hidden: about a quarter, about half (the architect's pick), or most.
