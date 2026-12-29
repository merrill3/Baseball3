# 7b2w: the wild pitch's scale. What I expect, and the rules for the values (Dec 29, 2026)
Written and pushed before any part is read. Brief: `docs/overhaul/r24/07b2w-wild-pitches.md`. Nothing in `js/` or `tools/tests` changes.

## Seen before writing this (so none of it is blind)
- 637 and 637a: ours .51 (.47 every lever off), MLB .34; the grid gives .00941 a pitch on our places, .00975 on MLB's; third strikes away 62 against 52; balks 170 and 178, pickoffs away 152 and 154.
- `r23r1/out/r23r1.json` `mlb_at_own_chance`: .285, .276, .317 (the grid on MLB's steps, on inferred advances, its own cells).
- `gametest 1000 7` on today's `js/`: off `7aa3cff8`, `hbf` `d6d13505` (both as the brief says).

## Read from the code (not a run)
`wildPitch` draws after a ball that isn't ball four, and a called or swinging strike that isn't strike three, with a runner on and the pitch outside the core. Never on a foul, a hit batter or a ball in play. So the rule makes **none** of MLB's wild pitches or passed balls on ball four or strike three (`droppedThird` is its own draw and logs no `wp`/`pb`).

## Told
1. The grid at scale 1 on MLB's own pitches the rule draws on gives **.29 to .34** a team-game in each year (2 in 3).
2. MLB's wild pitches and passed balls on ball four or strike three are **7 to 15 of 100** of the 1,669 (2 in 3); so the rule's own share of .34 is .29 to .32.
3. The arithmetic value (rule A below) comes to **0.95 to 1.15** (2 in 3).
4. Scale 1 on our seasons reads **.31 to .34** a team-game (3 in 4).
5. Passed balls stay .14 to .16 of the two (9 in 10).
6. Third strikes away: `k3` from MLB's own count comes to .030 to .050 (2 in 3).
7. By pitcher: our top season is **lower** than MLB's top (3 in 4), and our 90th percentile under MLB's (2 in 3). By catcher: ours spread less than MLB's (3 in 4), since no rating reads it.
8. Runs a team-game fall .03 to .08 with the scale alone (2 in 3); steals tried rise by under .03 a team-game (3 in 4).

## The rules, set now
- **The value for `WP.scale`** (the brief's): 1, if the mean of our four seasons at scale 1 is within two of their own standard deviations of MLB's .343 (1,669 a season of 4,860 team-games). Ours at scale 1 is read from the played arm only if rule A lands on 1; otherwise it is **computed** as the grid's sum on our pitches (stated as computed).
- **Else rule A (the grid's own arithmetic, MLB's data only):** scale = MLB's wild pitches and passed balls a team-game **on the pitches the rule draws on** (Retrosheet's codes, ball four's and strike three's taken out) / the grid's sum at scale 1 on MLB's same pitches (Savant's places), 2024 to 2026 pooled. Why: like against like; no season of ours enters.
- The arm plays the value so chosen (1 if the first rule takes it; rule A's otherwise). To choose between the two without playing twice, "ours at scale 1" is **the computed sum on `hbf`'s seasons of 623 to 626** (already played, 637), rerun here; so the choice is made before 631 to 634 are opened.
- **`k3`:** its arithmetic value is MLB's batters on by a third strike that got away (`K+WP`, `K+PB`) / MLB's third strikes in the grid's two lowest rows with first open or two out. Changed only if our reading is more than two season standard deviations from MLB's; not played (the brief's arms are the scale's); what it would read is computed and marked so.
- **Balks and pickoff throws away:** level read, nothing changed.
- Our outliers: the owner agreed on Dec 26 that outlier wild-pitch pitchers may be left out, so a gap at the top is named, not mended.

## Play
`hbf`, `hbf` + the scale, off, off + the scale: seeds 631 to 634, one season each, `rec638.js`. Each file's sha256 pushed before any is read; read once. 585 to 590 and 627 to 630 are not touched.

## The choice, made before 631 to 634 were played (part 1 read; `out/part1.txt`, `out/old.txt`)
- MLB, grid at 1 on its own rule pitches: .330, .318, .358 (pooled .335). Rule A comes to .960.
- Ours at scale 1, computed on `hbf`'s 623 to 626: .3254, .3234, .3413, .3307; mean .3302, sd .0081; .343 is 1.6 sd off, inside two. **So the value is 1.** (.960 is what rule A would have given.)
- `arms/hbfw.json` is `hbf` with `WP.scale` 1; `arms/offw.json` is that lever alone.
- `k3`: not played with a change; the reading and MLB's chance are in the report.
