# Savant views: working prototypes (design only)

Built Dec 13, 2026 to tune the **Spin Lab** and the **pitch location chart** before M4a builds them (`docs/design/savant-views.md`; backlog 17). Not loaded by the game; nothing in `js/core/` or `js/ui/` changed. Every choice is Claude's default unless the design note says owner's choice.

- `location.html`: a pitcher's real pitches (up to 100 sampled from 45 days of a season, the owner's choice of about 100 stored a pitcher) as dots, one **colored circle** a type (owner's choice, Dec 13: no shapes); tap a type to show it alone, tap others to add; tap a dot for its type, speed and result. **Heat map**: one type, the whole season, smoothed from the save's existing 5 × 5 counts, in Savant's blue → grey → red (owner's choice).
- `spin-lab.html` (**needs the ratings overhaul's engine**: it runs on branch `claude/optimistic-rubin-5osy34`, and on `main` only once the overhaul merges; before that it shows a note instead): loads the game's own `js/core/` scripts and throws the pitch with the engine (`B3.pitch.breakOf`, the same steps as `B3.pitchCard.of`; "Now" matches the pitch card exactly). Sliders: **spin efficiency** (as a 1–99 rating, 50 = the type's MLB median, R2.4's plan), **Spin** (moves every pitch) and **Mastery**, each with a shaded ±10 "winter's reach" band. Shows the spin split bar Now and Lab, the movement chart against the type's league ring, the numbers (speed, rpm, ride, break, active spin, "beyond its type", the engine's own movement measure) and the ball spinning on its axis (gyro points the axis at the catcher). No grip switch (backlog 19).
- `proto-data.js`: made by `node docs/design/savant-proto/make-data.js [seed=7] [days=45]` (40 pitchers: 28 starters, 12 relievers; about 150 KB).
- URL options for screenshots: `?i=N` (pitcher), `?scheme=light|dark`, `?mode=heat` (location), `?pitch=SL&eff=85` (the Lab).

## Checked (Chromium from `file://`, 1280×800 and 390×844, light and dark)
No console errors, no sideways scroll. "Now" in the Lab equals `B3.pitchCard.of` for every pitch tried (ride, break, rpm, gyro).

## Found while tuning (for R2.4's plan; nothing changed)
- **Efficiency barely moves some pitches' inches.** The engine's movement is fitted to MLB data, not built from spin physics: a pitch's efficiency adds only `MOVE.effLink` inches a point (slider: +0.05 ride, −0.11 break). So on a slider, 31 % → 43 % active spin moves the split bar a lot (25 / 6 / 69 → 42 / 1 / 57) but the ball only +0.6 in ride, −1.4 in break. The bar and the chart can tell different stories. R2.4 should decide whether the split bar shows the inches' direction (as now) or the spin's, and whether the Lab should promise more than the data says efficiency does.
- **Some generated pitches sit far from their type's ring** (this league's first starter's slider rides +6.9 in with 1.5 in of arm-side break, outside the slider ring). Real draws, but worth a look in R2.4's generation step.

## Parked for a Duet tuning session: the split bar and the chart must agree (owner's choice, Dec 13)
The owner wants the spin split bar and the movement chart to tell the same story (the first finding above): tune them together so a change in active spin moves the ball as much as it moves the bar. Whether that means a different split formula, a bigger `MOVE.effLink`, or both, is for R2.4's data to settle; the Duet session proposes, the architect checks it against MLB's numbers before any `js/core/` change.

## For a Duet tuning session (the owner's idea, Dec 13)
Open both pages, try 5–10 pitchers at both sizes, and tune only inside `docs/design/savant-proto/`: dot size and opacity, the heat map's smoothing (`0.62` of a cell) and color stops, the reach band's size, the chart's scale, the readout wording. Report what changed with before / after screenshots. Don't touch `js/core/` or `js/ui/`.
