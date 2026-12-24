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

## Being asked
- **May a player change how they move?** The owner prefers C, stance and arm slot both real (Dec 24: "I prefer C. Stance changes may help or worsen the player, although that'll prolly even out across the entire mlb"). Tested on that question (`docs/overhaul/player-model.md` section 4, second test): some support, short of the bar the page sets, and small (about 0.4 mph of bat speed, 1 point of whiffs for a typical change).
- *Suggested:* build it at MLB's measured size. Each hitter has a stance that suits them; a change moves them nearer to it or farther off, so the league's average stays put. Bat speed is shown while it settles, as a pitch's inches are; never "this is the right stance". Arm slot is measured on MLB's own changers first.
