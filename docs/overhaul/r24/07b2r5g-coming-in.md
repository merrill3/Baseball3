# Step 7b2r5g: the catch made coming in (a short paper; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r4`). **Report:** `state.md` section 587. **Based on:** docs version 539; 585, 585a.

## Why
585: no luck of any size puts MLB's outs where they are (41 of 100 at .2 to .4 s over the price; the best reading 23), and how far the fielder ran in carries more than anything else our clock lacks. 585 read the run-in as a straight line to 90 ft and sized by physics only where he lets go. A fielder moving toward the plate at the catch also throws harder and has no stop to make, and that cost levels off after a few steps. **This paper asks one thing: is our clock about .3 s wrong for catches made coming in, and is that the bump?** It is the last paper before the second try's sheet (585a).

## Do (tell your numbers first in `plan.md`, pushed; keep it to these)
1. **Where the outs are.** The 85 outs and all tries by his speed toward home at the catch (0 to 5, 5 to 10, 10 to 15, 15 ft/s up) and by feet run in, each cut by seconds over the price (585's five bands). Of the 35 outs at .2 to .4 s: how many in each, against the share of tries there. 2026 apart. Errors by luck (few plays).
2. **A clock that levels off.** Seconds saved = most × (1 − e^(−his speed toward home / scale)), and the same on feet run in. Fitted free on 2024-25, read on 2026: the most, the scale, points against the line. Then **held at physics' size, not fitted:** where he lets go (585's .09 to .18 s) plus the throw's gain from his own speed (state the rule you use and its source) plus no stop to make (our own turn's size as the yardstick). Say what is measured and what is a guess.
3. **With it in** (free, and at physics' size): the outs of 100 in the five bands beside MLB's 9 22 41 24 4; the choice's width pooled and inside bands of distance (585: .40, .53); speed's worth; the luck's sizes; `home` and the asking; the length's tilt.
4. **Against it:** a catch made going back or across: does our turn (0 to .45 s) already do the opposite job rightly? Tries and outs by the turn's angle.

## Rules
- Fit on 2024-25, read 2026; nothing chosen by the rows that judge it; say what you had seen before telling. Survivors named (only a runner who went can be out; a runner holds on the catches he fears most, so the outs on them are few).
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. Your context is long: if it nears its limit, stop at a pushed commit and say where you are.

## Report (section 587, two hashes)
The measure first (where the outs are); the clock that levels off; what moves; told and got; what you aren't sure of. Message the architect in six lines or fewer.
