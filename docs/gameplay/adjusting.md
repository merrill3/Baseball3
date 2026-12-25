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

12. **Six layers of fit, and about half of it hidden** (owner's choice, Dec 24: "B I guess. Lets work on specifying the plans for the six layers"). This makes height and build real traits (`docs/overhaul/player-model.md`, open question 3). The plan is below.

13. **The natural spot drifts slowly with age** (owner's choice, Dec 24: "Ok, got it." to B with three limits): it hardly moves for years and matters from about the early 30s; a player who never adjusts just ages normally, and a tune-up wins a little back without stopping aging; the drift follows what you can see, such as lost speed. A major injury may move it once: left for the injury pass after R.

14. **Run value by pitch type is shown on the pitch card, by fixed periods** (owner's choice, Dec 24: "A, but fixed time periods, like per month stretched to 162G"): each month's value at a full season's pace, no verdict. *Noise (Claude's rough arithmetic, 0.25 runs a pitch):* 100 sliders in a month are off by about 2.5 runs either way, about 15 once stretched to six months. *Claude's default:* the number of pitches stands beside it, and the season to date.

## The plan of the six layers (suggested; the shares and sizes are Claude's defaults to tune in a trial)
**One idea under all six:** for each thing that can change (arm slot, swing path, swing length, stance, timing step) a player has a **natural spot**. Move nearer to it and the player gets a little better; move off it and a little worse. The spot = where the clues point + a hidden offset. Nothing on screen names the spot. Nobody gains from a type by itself, so the league's average stays put.

| Layer | Share of the fit | What it holds | What you see | From MLB or ours |
|---|---|---|---|---|
| **1. Body** | 10 % | height; build (slim, average, strong) | on the player's page and in the look | **Height from MLB** (hitters 5-8 to 6-4 for nine in ten; read exactly from the 2026 strike zone). Taller goes with a faster bat (r 0.45), a longer swing (0.29), a steeper bat (0.30) and more misses (0.36). *Not found:* that height tells whom a change helps, so its share is small and ours. Build: ours |
| **2. How they move now** | 20 % | movement type, slot, swing; how far the change is from them | the animation, slot and swing numbers | ours, the biggest visible share: a short step is safer than a rebuild |
| **3. Tools** | 10 % | speed or bat speed; the pitches thrown | ratings, the pitch card | what a slot does to each pitch: **MLB**; the pull on the spot: ours |
| **4. Weakness** | 10 % | what goes wrong: strikeouts, late on speed, a flat fastball | stats | **partly MLB:** a longer swing suits low-strikeout, flat swingers (4.0 and 3.1 SE) |
| **5. Age and experience** | none: it sets **how much there is to find** | prospects start farther from their spot, established big leaguers near it | age, seasons played | **MLB for hitters:** real change in a year, attack angle 2.0 degrees at 20-25 to 1.4 at 32+, swing length 1.9 to 1.2 in. Pitchers' slots: no clear change with age (3.4 to 2.9 degrees). "Farther from their spot" is ours |
| **6. The hidden part** | 50 % | the player's own offset for each thing | never | ours; Muncy's surprise |

- **Size of a good or bad fit:** a typical change is worth about 0.4 mph of bat speed and 1 point of whiffs for a hitter (MLB's stance changes). A Muncy-sized jump must be rare. For pitchers no effect on results was seen beyond the new shapes, so a slot's fit must stay smaller than luck in a season; its form (location, speed) is chosen after the measuring before step 9.
- **Learning is fair:** the hidden offsets are drawn once and don't reroll, so undoing and retrying teaches you something real.
- **Before building:** pitchers' heights and weights need a source (the 2026 zone covers hitters only); the whole thing goes through a scratch trial that leaves the league as MLB's.
- Tests: `tools/lib/audit/r24arch/mechanics/` (`body.py`, `fit.py`).

- **Height and injury** (the owner asked, Dec 24): *read, from search summaries:* no clear link found. An informal look saw no strong tie between height and missed games ([Pitcher List](https://pitcherlist.com/injury-prone-or-bad-luck-part-i/)); speed is the steadier risk. One 2016 study of 104 elbow surgeries listed smaller stature as a risk (*from memory, not confirmed*; [record](https://pubmed.ncbi.nlm.nih.gov/27159303/)). *Suggested:* height gives no injury bonus; speed and workload carry the risk, in the injury pass after R.

- **One change at a time for each player, and no cap for the club** (Claude's default): the unsteadiness of choice 6 is the limit.

## Open
Nothing blocks step 8: the talk is done (Dec 24). Still to measure before step 9: see "To measure" above and in `mechanics.md`.

**Trading Contact** (owner's choice, Dec 25, 2026; `state.md` 495m): a hitter can give up some Contact for damage, or the other way. *Claude's default for how:* through the swing itself (length, aim), with the cost and the fit above, not by moving rating points.

**What hitters expect** (owner's choice, Dec 25, 2026; `state.md` 503b): hitters guess from the pitcher's usual mix, the count, and what they've just seen. Sized to MLB, where the first look finds small effects, and a repeated pitch is missed a little *more*. **A guard past MLB's range** (owner's choice, the same day: "A."): hitters catch on to a pitch called far more than any MLB club would. *Claude's default:* it starts where MLB's range ends, measured first, and grows bit by bit.

**What Raw Power is made of** (the owner opened the talk, Dec 25, 2026, with a text from another AI: bat speed = strength x elastic recoil x mechanics). **Decided: A** (owner's choice, the same day: "Lets go with A"): Raw Power stays one rating on screen, and three hidden parts decide how it grows and fades. For steps 10 to 12 (adjusting, players, aging); nothing changes before them.
- **Today:** Raw Power is bat speed, one number. Nothing says where it comes from.
- ***Measured*, MLB 2024 to 2026** (`r24arch/swinglen.py`, 991 hitter seasons of 400+ swings): hitters differ by 2.6 mph (one SD); swing length goes with a third of that (r .58). Six inches more length goes with 2.1 mph more inside one hitter (depth, place, speed and strikes held), 1.9 across hitters, and 2.2 points more whiffs at the same bat speed inside a hitter (.8 across). Bat speed barely moves from year to year (r .93; a usual change is 1.0 mph). Height goes with it at .45 (above).
- **Not in public MLB data:** strength, tendons, hip-shoulder separation, sequence. The text's numbers for them have no source and weren't checked. Sizes for them would be ours.
- **The three parts** (owner's choice as offered): **strength** comes as the body fills out, so a skinny 19-year-old has room; **snap** is mostly inborn and fades with age and leg injuries; **mechanics**, with swing length, is what you can change.
- *Claude's defaults:* the parts never touch a game's results, only Raw Power's path; the game never names them, and scouts and the player's look (build, age, swing) give clues; the league's bat speeds, their yearly change and their aging must still match MLB's. **Open, for step 12:** the parts' sizes, which MLB can't give.
