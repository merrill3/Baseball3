# Savant-style views: percentile bars, pitch location, spin split

*Design note, Dec 13, 2026 (branch `claude/optimistic-rubin-5osy34`; based on docs version 261). Backlog item 17 in `docs/plan.md`. The outside tool's three mockups are the reference in `docs/design/savant-mockups/` (its review and screenshots are in that folder's README). Nothing is built: no `js/core/` or `js/ui/` change. Labels: **owner's choice** (the owner decided it), **Claude's default** (easy to change), **open** (the owner's to decide, at the end).*

## 1. Verdict
All three mockups are technically clean (no console errors, no network calls, no sideways scroll at 390 px) and the core ideas fit the game. What doesn't fit is the **look** (a dark-only theme with an ice-cyan accent, where the game uses its paper pages, light and dark following the device and the team's color as the accent: DESIGN.md section 9) and the **extras** that go past "watch and manage" (a 3D spinning ball, a Spin Lab that invents pitches, a 3D flight view, time spans the save doesn't keep). Keep the data ideas; rebuild them in the game's own look.

## 2. Fit with the pillars (`docs/feel/pillars.md`)
- **Watch and manage; the manager, front office and coaches.** Percentile bars are a front-office read (who is good at what, at a glance: trades, free agency, the lineup). The location view and spin split are a coaching read (why a pitch plays; later, the coaches' development of spin efficiency in M6). The Spin Lab lets you *change* a pitch with sliders, which no manager can do: dropped (Claude's default).
- **No walls of columns on first open** (ground rule 3; section 4's default views): the bars replace a diagnostics table with one glance, which is the point. The pitch card stays one tap down.
- **Only real causes** (section 4): an expected stat beside the real one (xwOBA against wOBA) shows luck on balls in play, which the engine really has. Good fit, once the engine counts it (section 5).

## 3. Where each view lives, and what a phone shows first
The player page's order is the pillars' (section 4, owner's choice): who the player is, the overall and potential bar, the contract chip, the recent-stats icon, a 6-stat line, the 2 highest and 1 lowest ratings; then full ratings, the arsenal and the movement chart; diagnostics and the career collapsed. Claude's defaults for the new views inside that order:

| View | Where | Phone first screen |
| :--- | :--- | :--- |
| **Percentile bars** | A "Season at a glance" block right under the 6-stat line, for every player with a qualifying sample this season (batters and pitchers; section 4) | The anchor bar and 4 more (5 bars, about 170 px), "All N" one tap to the rest; the full set replaces the collapsed diagnostics table's first view (the table stays one tap deeper) |
| **Spin split bar** | The pitch card (the arsenal), one thin stacked bar per pitch under its row, beside the inches the card already shows (owner's request, R2.4 notes) | Rows as now; the bar adds about 20 px a pitch |
| **Pitch location** | The pitch card, as a toggle on the movement chart: **Movement · Location**, same square, same pitch-type colors and legend | Movement first (it exists from R2.1e); Location one tap |

## 4. Keep, change or drop

### Mockup 1: percentile bars
- **Keep:** a bar a row whose length is the league percentile, with the number at the bar's end (inside, or outside under 14) so it reads without color (Claude's default, from the mockup); the 50 tick; flipped stats already flipped, with a quiet ↓ beside the name; tap a row for the value against the league average and one plain line on what it measures (the Reference's entry, linked); stats in fixed clusters, never re-sorted (the mockup's reason: muscle memory across players).
- **Change:** the colors: **open, question 1** (the game's red → yellow → green table spectrum, Claude's lean, so a 90 looks the same here as in a shaded Library cell, or Savant's blue → grey → red). The paper look and team accent instead of the dark-only theme (DESIGN.md 9, owner's choice of light and dark). Text at least 11 px on a phone (the ruler and headings are 9.5 px). The anchor stat: **wOBA** until the engine counts xwOBA (section 5), then xwOBA with wOBA in its tap line (Claude's default). A **pitchers' list** too (the brief had batters only): ERA estimator (FIP, later xERA), K %, BB %, whiff %, chase %, exit speed against, hard-hit % against, barrel % against, fastball speed, fastball spin, extension (Claude's default). The sample size in the subtitle ("412 PA, qualified") and no bars under a minimum sample (MLB's qualifiers; Claude's default).
- **Drop:** the sample-player switcher (the page has ‹ Prev · Next ›, pillars section 4).

### Mockup 2: pitch location
- **Keep:** the catcher's-view zone with the plate, small dots one color per pitch type, the legend's tap-to-isolate then tap-to-add (the mockup's "1-tap isolate + multi-compare"), the zone % beside it; the heat map as a second mode for one chosen type, with contours.
- **Change:** each pitch a **circle in its type's color**, no shapes (owner's choice, Dec 13: the chart needn't work in grayscale; it replaces Claude's first default of a shape a type). The heat map's palette in the game's colors, not blue → red (follows question 1). **Season only** at first; "Last start" later from the box scores if cheap (Claude's default). One look with the movement chart (the owner's lean in backlog 17 (b)).
- **Drop:** the **3D flight view** (the game screen of M4b owns pitch flight, pillars section 6) and the 30 / 30-days spans and density chips (the save keeps no dates per pitch; Claude's default). The per-dot inspector (speed, spin, result) only if the stored sample carries it (section 5).

### Mockup 3: spin split
- **Keep:** the stacked bar per pitch: ride (backspin, or drop for topspin) and break as saturated parts, gyro hatched and grey, the % inside parts of 14 % or more and a readout line under it with all three, "active %" (ride + break) at its end. It reads without color.
- **Change:** paper look and the team accent. The topspin case: the part keeps the ride color and is labeled **Drop ↓** (as the mockup does), so a curveball isn't read as a riding pitch. The split's arithmetic is the game's own (section 5), shown with the shown **spin efficiency rating** beside Gyro % once R2.4 makes it (owner's choice, Dec 12).
- **The Spin Lab and its 3D ball: kept** (owner's choice, Dec 13, reversing Claude's first default to drop them). How, in section 4a. The tilt clock joins the Lab's readout (Claude's default).

## 4a. The Spin Lab (kept: owner's choice, Dec 13; the rest Claude's defaults, with three pushbacks)
- **Where:** **Player Development** (the coaches' tab, pillars section 2), opened from a pitch's row on the pitch card ("Try in the Spin Lab"). It's the coaches' tool, not the manager's: a game-day manager can't reshape a pitch, but a pitching coach working on a pitcher's spin over a winter can.
- **What it does:** pick a pitch, move the ride / break / gyro split (the mockup's auto-normalizing sliders) and the rpm, flip backspin or topspin; the 3D ball spins on the new axis, and the movement chart shows the new shape beside the pitch's current one and its type's league average, with the estimated ride and break in inches and the pitch's value change (R2.4 prices each pitch by its realized shape).
- **Pushback 1, the engine's own physics:** the numbers come from the engine (`B3.pitch.breakOf` and `B3.tune`'s movement models), not the mockup's straight-line formula (rpm ÷ 2,400 × 21 in), so what the Lab promises is what the game would throw.
- **Pushback 2, no grip toggle:** the mockup's 4-seam / 2-seam switch is dropped: the engine has no seam effects, so it would show a cause that isn't real (pillars section 4), and the two-seamer is a sinker's name by its shape (owner's choice, Dec 12).
- **Pushback 3, a preview, not a cheat:** the sliders stay inside what the pitcher can reach (rpm inside the Spin rating's range, efficiency inside the type's MLB spread, a shaded band showing the reach), and the Lab never changes a pitch by itself. **In M6** a chosen shape becomes a **development goal** for the coaches: it moves the stored spin efficiency rating (R2.4) slowly, by age and work ethic, and may not take. Without that, a slider that rewrites a pitch would make every pitcher elite in one tap.
- **When:** with M6's player development (the goal needs it); the read-only Lab (preview only) can come earlier with the pitch card if M4a has room, as an extra. The 3D ball is canvas only, pauses off screen and stands still with the device's reduced-motion setting.

## 5. The data: what the engine has and what's missing
*(read from the code on this branch, Dec 13; nothing changed)*

| Need | Has it? | Where / what's missing |
| :--- | :--- | :--- |
| K %, BB %, wOBA, FIP | yes | the season's lines (`B3.stats`, the Library's advanced tables) |
| Whiff %, chase %, squared-up %, exit speed, hard-hit %, barrel %, launch-angle spread | yes | the diagnostics counts (`S.diag.bat` / `S.diag.pit`, `library.js` `diagCells`), batters and pitchers against |
| Sprint speed | yes | the Speed rating is raw ft/s (`players.js`) |
| Fastball speed, spin rpm, extension | yes | the pitch card (`B3.pitchCard.of`: speed, rpm, extension ft) |
| **Percentiles** | **computed at view time** | rank among the season's qualified players (no save change; Claude's default); a small pure function in `js/core/library.js` |
| **xwOBA, xBA, xSLG** | **no** | needs an expected value per batted ball (exit speed and launch angle against a table; the table from the Phase 1 Statcast cache) added to the diagnostics counts: a `js/core/` change, after the overhaul |
| **Pitch locations, a scatter** | **no** (counts only) | the save keeps a 5 × 5 count grid per pitcher and type (`S.loc`, `library.js` `zoneOf`): enough for a coarse heat map, not dots. Dots need a small stored sample per pitcher: **about 100 real pitches a pitcher a season** (owner's choice, Dec 13; how they're picked and packed, Claude's default when built: an even reservoir over the season, each pitch its type, location and result, aiming at +0.1–0.2 MB a season) |
| **Spin split per pitch** | **partly** | the pitch card has ride (in), break (in), rpm and gyro % (100 less the pitch's hidden efficiency draw, R2.1f). The split (Claude's default): active = 100 − gyro, shared between ride and break in proportion to their inches. **Waits for R2.4**, where spin efficiency becomes a stored, shown rating per pitch |
| **Spin efficiency rating** | **no** | R2.4 (owner's choice, Dec 12) |
| **The sweeper (ST) and the variants** | **no** | R2.4 (owner's choices, Dec 12); the views just list whatever pitches the arsenal has |

## 6. When it fits (Claude's default; the roadmap is the owner's)
- **Not before the overhaul merges** (R2.5): `js/core/` is mid-flight, the stats the bars rank are being recalibrated (exit speed, barrels, whiffs), and the spin split needs R2.4's data.
- **Then in M4a's core** (owner's choice, Dec 13), with the player page (pillars section 4 already rebuilds its top in M4a): one step, "the Savant views", in two parts: (a) the percentile bars (computed percentiles; no save change) and the spin split bar (R2.4's data); (b) pitch location (the stored sample of 100 real pitches), with xwOBA / xBA / xSLG as their own small `js/core/` task. The Spin Lab with M6 (section 4a).
- Tests when built: `test.js` (percentile ranks, the split's sums to 100, the sample's size in the save), `boot-check.js` at both sizes, a grayscale screenshot check, the save size near 3.6 MB.

## 7. The owner's answers (Dec 13)
1. **Bar colors: Savant's blue → grey → red** (owner's choice). The bars and the location heat map use it; the Library's tables keep their red → yellow → green (Claude's default: the bars are their own view, and the ruler's Poor · 50 · Great labels say which end is good).
2. **Location dots: about 100 real pitches a pitcher, stored** (owner's choice).
3. **The Savant views are in M4a's core** (owner's choice).
4. **The Spin Lab is kept** (owner's choice; section 4a, in Player Development).
5. **Location dots are colored circles**, no shapes; it needn't work in grayscale (owner's choice).
6. **The spin split bar and the movement chart must agree** (owner's choice): parked for a Duet tuning session, then R2.4 (`docs/design/savant-proto/README.md`). ⚠️ **The proposed fix (suggested, for R2.4's plan; backlog 19): movement built as spin + seams**, the bar showing the spin and the chart spin plus a labeled seam arrow, so they always agree.
