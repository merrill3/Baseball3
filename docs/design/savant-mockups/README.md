# The outside tool's Savant-style mockups (reference only)

Made by an outside design tool from `docs/briefs/outside-mockups.md` (Dec 12–13, 2026) and kept unchanged as the reference for `docs/design/savant-views.md`. They are not game code: nothing here is loaded by `index.html`, and the game rebuilds what it keeps on its own data and look.

- `1-percentile-bars.html`: a batter's 12 stats as percentile bars.
- `2-pitch-location.html`: a pitcher's locations as a scatter, a heat map and a 3D flight view.
- `3-spin-split.html`: five pitches' spin split bars, a 3D spinning ball and a "Spin Lab".
- `handoff-log.md`: the tool's own design log (its decisions, not the owner's).
- `shots/`: screenshots at 1280×800 and 390×844 (`shots/shoot.js` retakes them with the pre-installed Playwright).

## Review (Claude, Dec 13; Chromium from `file://`)
| Check | 1 Percentile bars | 2 Pitch location | 3 Spin split |
| :--- | :--- | :--- | :--- |
| Console errors / network requests | none / none | none / none (all three modes) | none / none (Spin Lab open too) |
| Sideways scroll at 390 px | none | none | none |
| Phone fit | all 12 bars in one screen (844 px) | scroll: the scatter fills the first screen, the filter and summary below | long: 5 rows fill two screens, the ball and Lab a third |
| Smallest text | 9.5 px (the Poor · 50 · Great ruler, the cluster headings on a phone) | 9.5–10 px (Catcher View, pitch codes, summary labels) | 10 px (column heads, pitch codes) |
| Without color (grayscale) | works: every bar carries its percentile, and its length is the reading | the scatter's pitch types can't be told apart (color only); the heat map reads by its contours | works: each segment carries its %, gyro is hatched, and the readout line repeats all three |
| Engine fit | xwOBA, xBA, xSLG and squared-up as defined are not counted by the engine yet | time spans (Last start · 30 days) and per-pitch dots need data the save doesn't keep | the split's numbers come from the pitch card; the Lab invents pitches nobody throws |
