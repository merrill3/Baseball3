# Step 7b2g3: which swings miss (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 616 (two hashes). **Based on:** docs version 565; 596 (parts B to E), 604, 604a, 610, 610a. Base `tools/lib/audit/r24-07b2r5i/arms/g8.json`.

## Why
Every row of the bat's that is read on touched balls is read on a picked sample: the swings that didn't miss. Three open rows now point at the picking:
- **610:** among touched balls our bat's direction follows the pitch's height too strongly (high -2.6 degrees, low +2.1; 44 of 100 hard low balls come off high pitches, MLB's 33), while over all swings it is right.
- **604:** who keeps their speed: MLB's slow swings keep .99 of their best at the 90th (ours .97); a hitter's own fast bat keeps less (.88 to .83; ours .86 to .85); hitters' spread in exit speed is 1.82 to 1.96 against 2.32 and every form made it worse.
- **604:** fouls off the inner edge: four-seamers right, every other kind 8 to 16 of 100 short.
- **596:** the misses' price: the count billed; movement charged twice; too-early priced too high; high four-seamers missed 8.5 of 100 too seldom (no cause).

## Tell first (pushed before any reading): what you expect for each part.

## Parts
1. **The ruler and its controls first (594a):** the chance of a miss, of a foul and of a fair ball for a swing, as MLB's files let it be read: by the bat (its speed, its direction, its climb, how far out front: with the camera's error on both sides), by the pitch (kind, speed, side, height, movement, the gap under the pitcher's usual fastball), by the count, by the hitter. Controls: ours against ours with other luck reads 0; a known change in which swings miss (one you put in) reads as itself; **and say what MLB's bat tracking leaves out (which swings have no bat reading, and whether those are picked: checked swings, bunts, the slowest): that is a picking inside the ruler.**
2. **Where ours differs, the whole shape:** misses, fouls, fair by each of those, ours less MLB's, 2024, 2025 and 2026 each alone, 10 25 50 75 90 beside every middle. **Then what the picking does downstream:** give our touched balls MLB's picking (weight our swings by MLB's chance of touching at the same bat and pitch) and read again the direction's tie to height, the share kept by swing speed and by hitter, the fouls off the inner edge, hard low balls in the wrong 5 degrees. How much of each closes?
3. **Hitters:** does a hitter's own miss rate, at the same bat and pitch, differ between hitters as much as MLB's (the spread, not the middle)? Is the picking different for a fast bat and a slow one?
4. **The cause, if found, in the engine's own words:** which words of `resolve` decide a miss (`SWING.pass`, `mistime`, the reach, `push`), what each lacks, and whether 596's four parts (count, movement twice, too early, high four-seamers) are the same fault or others. **No fit, no candidate, no seasons beyond `g8`'s on seeds 104 to 107.**

## What could cancel (name what you find)
Misses against fouls (a swing that should miss fouls instead); high against low; fast bats against slow; one kind of pitch against another inside a right total (595a: total 24.9 against 25.5 with four-seamers -1.8 and change-ups +2.5).

## Rules
Paper only; lever-off proof `7aa3cff8`; `g8` `eb4c1a9b`. Don't play seeds 449 to 452, 561 to 566, or 573 up. Montreal out. Launch cut as Savant writes it (rounded to the nearest). Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request. Say how much of your context is used; if it is past two thirds, say so before starting part 2.

## Report (section 616)
Told and got; the tables; your own decisions; what isn't verified; what you'd do next. Message the architect in eight lines or fewer.
