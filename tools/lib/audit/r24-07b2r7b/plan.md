# 7b2r7b: told before it is read (Dec 29, 2026)

Already seen when this was written: the six checksums (off, `hbf`, `hbm` on 7 and 8) come back as the hand-off says; MLB's tables in `../r24-07b2r7/out/behind.txt`; the code. No count of ours with the runner behind.

## What the code has and hasn't (read whole)
1. **On a tag-up our defense always throws at the lead.** "Too much to spare" lives only in a hit's throw: no throw at .4 s or more (`hit()`, `m < 0.4`). So the brief's "when it would today" has no number of its own on a fly. *Default: a hit's .4, the only such number in the game, on the race as it is (his true arm, the clean catch seen, the luck unseen), and only when somebody behind goes. Nobody behind goes: the throw goes to the lead at any margin, as today.*
2. **There are no seconds for a throw that is cut.** Line 68's cutoff is a comment on one average speed; no man stands in the line, and no place is written for him. **So the cut branch is stopped, as the brief says.**
3. **There are seconds for a throw that arrives and is sent on from the base it was thrown to** (`caughtBall`: `free`, the man's own `xfer`, `throwTime`, `cover`). That is "until that throw could be turned back at him" with no new number, but it is not a cut. So two arms, not one:
   - **`hbs`, the strict one:** a throw for the lead: the runner behind stays (the branch is stopped).
   - **`hbr`:** a throw for the lead: he has until the ball has arrived there, been tagged with, and been sent on to his base.

## Defaults in the rule (none has a number in it)
- He guesses where the throw goes by what he can see (`armSeen`); the defense goes by what is (`arm`). He can guess wrong.
- One draw of error for each runner behind, on his own race only, front to back. He asks `tagupAsk`'s seconds. For second base that is `clockAsk(2)` alone: `third` and `plate` are measured for their own bases (the function as written would give the man on first the plate's .23).
- He goes only if the man just ahead of him goes.
- Two behind and the throw behind the lead: at the closer play, as on a hit.
- A throw is sent on only for a play closer than .4, at the closest. No luck draw on a throw to third or second, as today.
- When the throw goes behind him the lead is safe. A third out behind him counts his run only if he crossed first.
- With one out, an out on the lead ends the inning: nobody behind is written as having gone.

## Told, part 0
- The copy's added rows are a file of their own (`.tag`), so `.run`, `.f32` of `hbf` on 623 to 626 come back with 635's sixteen digits. *(19 in 20)*

## Told, parts 1 to 3
- **`hbr` misses, and high:** a ball at the plate needs about two seconds more to reach third, so nearly every runner goes when the throw is for the lead: over 85 of 100 in every field at 260 to 320 ft, where MLB has 5 to 70. From second in all: 80 to 95 (MLB 50). *(4 in 5)*
- **`hbs` misses the other way in shallow and middle flies:** near 0 where the lead is thrown at, so right field at 260 to 320 under 30 (MLB 68, 70). Deep balls near MLB in center and right, left too low. From second in all 25 to 45. *(3 in 5)*
- **Field order right, center, left:** in `hbs` yes *(4 in 5)*; in `hbr` weak *(1 in 2)*. **The low at 290 to 320 ft:** in neither *(3 in 4)*.
- Cells within 10 of 100: `hbr` 4 or fewer, `hbs` 6 or fewer. *(3 in 4)*
- His outs: under 4 of 100 tries in both. *(2 in 3)*
- The man on first: `hbr` far too often (over 60; MLB 11 to 24); `hbs` nearer. *(2 in 3)*
- The lead's rows: no A or B row moves by two errors of the pair. A3 (outs at home) falls a little, since a lead with .4 or more is no longer thrown at when somebody goes behind him. *(4 in 5)*
- Runs: up less than .04 a team-game.
- **Part 4:** the missing part is his time against a cut throw. One number would carry it: how far from the lead's base the cut man stands. *(3 in 5 that it is the one worth sizing.)*
