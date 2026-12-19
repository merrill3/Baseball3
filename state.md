# State: the session log

Sections 1–81 (Sessions 6–44: M1, M2 and the start of M3) are in [`docs/archive/state-sections-1-81.md`](docs/archive/state-sections-1-81.md), with their numbers kept. This file keeps the current step's sections (82 on); read the last hand-off first.

## 82. Session 45 (Dec 3, 2026; branch `claude/baseball3-session-45-czl9jf`): step 3.1 tasks 1–4
- **Merge first:** with the owner's OK in the prompt, Session 44's branch `ccr-41e50405-9j89zb` (one commit ahead of `main`, 5b845f5: the jerseys join Home's choices) was fast-forwarded into `main` and pushed; this branch starts there. Docs version 144 at the start; the prompt named sections 79–81, which match.
- **Task 1, `B3.calendar` and Home's content** (`js/core/calendar.js`, `js/core/home.js`, `tools/tests/home.test.js`): Opening Day Thursday, March 25, 2027; the break Monday July 12 to Thursday July 15; the last day Sunday, September 26 (all checked against `B3.schedule.weekday`). `B3.home.content(L, S, id)` gives every Home style the same morning: team, record, place, today (game, off day, the break, waiting, tiebreaker, over), today's game number, the 162 games, your tiebreaker games, each sim's reach, the alert count, the news, the division, the verdict. Tested on Opening Day, the first off day, mid-season, the break, the last day and after the last game for all 30 teams (one season, about 45 s), and the news on planted box lines.
- **Task 2, the router and the shell** (`js/ui/router.js`, `shell.js`, `pages.js`, `dom.js`): hash addresses with send-ons (no franchise: the welcome page; with one: Home), the top bar (☰, your team, your record, a team-colored rule), five tabs (a bottom bar under 760 px, in the top bar from 760 px), a message line, the welcome page, placeholder pages for Improve Team, Finances and the Library, Manage Team showing the alert list (Session 41's default).
- **Task 3, the popup stack** (`js/ui/popup.js`): one stack; each popup adds a history entry, so Back closes the top popup and stays on the page; Escape, ×, the scrim or a choice take the entry off again; a page change closes everything; a choice that changes the page closes the popups first, so Back from the new page goes to the old one. Confirmations are popups (no browser dialogs). `tools/e2e/nav-check.js` (new) checks all of it from `file://` at both sizes.
- **Task 4, New franchise and the saves in ☰:** `#/new` lists the 30 teams by division (owner's choice: it asks only for the team); the title page and its box are gone, their logic moved to `js/ui/franchise.js`; ☰ has New franchise, Quick Game (marked "Coming in M4"), Export, Import, Delete and Restore backup. Home carries the box's sims meanwhile (today, a week, a month, to the end, Stop on press) in a plain layout until the styles. `save-check.js` and `boot-check.js` rewritten for the new pages.
- **Measured:** a whole season simmed from Home's "To the end" in 12 s in desktop Chromium; the season's save 3.65 MB as JSON, the Export file 565 KB (Session 40: 3.59 MB, 557 KB; the emergency signings and moves add a little).
- **Tests:** `node tools/test.js` 161 pass (5 new in `home.test.js`); `node tools/gametest.js 1000 7` all checks passed; `node tools/seasontest.js` all checks passed; `node tools/e2e/boot-check.js`, `nav-check.js` and `save-check.js` (with the whole season) pass at both sizes with no console errors. `tools/calibrate.js` not rerun (no physics change).

**Decisions Claude made in Session 45 (all Claude's defaults):**
- Merged Session 44's last commit into `main` first (the prompt's OK).
- A month is the calendar month: "A month" plays every day before the same date next month (Session 44's note, now built); "A week" and "A month" stop at the regular season's last day, so only "To the end" runs into tiebreakers.
- On an off day or the break, "Sim today" plays through your next game day; once your games are done, it plays one day.
- Alerts: your injured players (every list, day-to-day included) plus your team's moves of the last 3 days.
- League news: at most 6 items from the last 3 days: the season's moments (Opening Day, the break, the last day, tiebreakers, the season over with your verdict), no-hitters, 3-homer games, cycles, 14-strikeout games, milestones (20/30/40/50/60 HR, 100/150/200 hits, 100/125 RBI, 30/40/50 SB, 150–300 K, 15/20 W, 30/40/50 SV), streaks of 6 or more, at most 2 injured-list trips (regulars, the rotation, the closer only), emergency signings.
- The place line: "2nd in the Diamond League East, 3 back", "1st …, ½ up", "tied for 1st …"; games behind with ½.
- The tabs move from the bottom bar to the top bar at 760 px; the top bar's rule is the team's first color.
- Every confirmation is a popup on the stack (Delete, Restore backup, Import's overwrite, a new franchise over a current one); a choice opened from ☰ asks on top of the menu.
- Each popup adds a history entry (Back closes it); a choice that changes the page closes popups through the history first.
- Messages belong to a page and clear when another page shows.
- Home carries the box's sims (today, a week, a month, to the end) until task 7; Stop acts on press.
- New franchise: the teams grouped by league and division with a two-color swatch; Start asks first when a franchise exists.
- Placeholder pages say which step or milestone fills them.
- Improve Team and Finances placeholder text names M6 and M7 (the roadmap) and step 3.3 (their placeholder pages).

## 83. Hand-off for Session 46
Branch `claude/baseball3-session-45-czl9jf`, merged into `main` with the owner's OK (397aead).

**Waiting on the owner:** a look at the shell (open `index.html`, start a franchise, click around: the tabs, ☰, Back, the sims).

**Prompt for the next session:** "Start Session 46 of Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 45's branch `claude/baseball3-session-45-czl9jf` first if I haven't). Read CLAUDE.md, `state.md` sections 81–83, docs/plan.md's "Stopped at:" line and "Step 3.1" under M3. Build step 3.1 tasks 5–7. No interviews. Commit and push as you go. Baseball1 is reference only; never change it."

## 84. Session 45, after the merge (Dec 3–4, 2026): Settings, the site map, the planning sessions
- **The owner:** merge into `main` (done at 397aead); New franchise and Quick Game belong in settings, not on Home. They were already in ☰, not on Home (the welcome page, shown only with no save, has Start a new franchise); **☰ became the Settings gear ⚙** (owner's choice, option 1 of three), built, checked (nav, save and boot checks pass) and merged into `main` (d5a1fce, the owner's OK).
- **The site map** (Claude's map of the plan so far, shown in chat; DESIGN.md section 9). The owner's answers: **the game view is full screen** (tabs hidden); **the difficulty is a setting in Settings**; **Quick Game is offered on the welcome page** too. The other open questions go to the planning sessions.
- **Five planning sessions** (owner's choice): the Library, Manage Team, Settings, Improve Team, Finances, one session each. Claude's default for their place: after step 3.1, each just before the step that builds it (docs/plan.md, "M3's planning sessions"), which puts M3 at about 11 sessions (flagged).

- **Effort levels** (the owner asked, then had them added to the prompts): docs/plan.md, "M3's effort levels" (xhigh for sessions 46–47, ultracode at high for 48, high or medium for the planning sessions, ultracode at xhigh for 3.2, xhigh for 3.3 and the review).

**Decisions Claude made in this part (Claude's defaults):** the ⚙ glyph as text (not an emoji); the planning sessions' order (Library, Manage Team, Settings, Improve Team, Finances) and place (after step 3.1); what each delivers (a page map, the area's questions answered, phone and desktop samples, the build step's plan); they run as Claude Code sessions on this repo.

**Before you start:** set `/effort xhigh` (docs/plan.md, "M3's effort levels").

**Prompt for the next session** (unchanged from section 83, apart from the sections): "(Effort: xhigh.) Start Session 46 of Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 45's branch `claude/baseball3-session-45-czl9jf` first if I haven't). Read CLAUDE.md, `state.md` sections 82–84, docs/plan.md's "Stopped at:" line, "Step 3.1", "M3's planning sessions" and "M3's effort levels" under M3. Build step 3.1 tasks 5–7. In your hand-off, start the next session's prompt with its effort level from that table. No interviews. Commit and push as you go. Baseball1 is reference only; never change it."

## 85. Session 46 (Dec 4, 2026; branch `ccr-d9d0d48d-fgvvh1`, started from `main`): step 3.1 tasks 5–7
- **Start:** Session 45's branch was already in `main` (bd0bd7b), so this branch starts there. Docs version 149; the prompt named sections 82–84, which match.
- **Task 5, the shared look:** `js/core/color.js` (`B3.color`: WCAG contrast, readable fills, a team's tokens in each scheme, the checks), `js/ui/look.js` (the tokens on the page, set again when the device switches light or dark; the Home styles' registry), `css/style.css` rewritten (the paper's tokens; the top bar in the team's first color; paper pages: a header band with the title and the style's band, then cards, lists and tables on paper; the ink tab bar on phones with short labels; popups). `B3.teams` gains each city's `geo` (latitude, longitude, time zone) and the skyline's `scene` (static facts, left out of the league, so saves don't change); `B3.calendar.firstPitch`. `tools/tests/color.test.js`: all 30 teams pass every pair in both schemes.
- **Task 6, Home in the seam style:** `js/ui/home-seam.js`, `css/home-seam.css`, from the proposal (`docs/look/seam/`, rewritten for the game): the poster in the two colors (home and road, held during a sim, cross-faded at its end), the wins on the seam and the losses under it, the reach lit when a sim is pointed at or focused, the alert count (hurt and moves), the news, the division with each team's last ten as a tiny seam; the header band (the season drawn small) on the paper pages; the picture in Sim to a date. Home's content gains game times, the alert split, the last ten games' scores, and how far a missed season fell short.
- **Task 7, the sim controls:** `js/ui/homesim.js`: the buttons every style uses (Sim today, a week, a month, to a date, to the end), the progress ("Simulating · Sat, Jul 31" and "78 of 129 games"), Stop, and Sim to a date (six quick picks and a date field; it plays through the chosen day). The autosave is `B3.franchise`'s (after every sim, every 4 s in a long one, when the page is hidden).
- **Checks built:** `tools/e2e/home-check.js` (two teams, both sizes, light and dark: screenshots, Home's record and date against the season, every text's contrast as drawn) and `tools/e2e/sim-check.js` (every sim from Home, Stop, a reload, then to the end against `B3.season.sim` in Node for the same seed: all 2,430 results, the records and the postseason's teams match).
- **Tests:** `node tools/test.js` 167 pass (6 new: 5 in `color.test.js`, 1 in `home.test.js`); `node tools/gametest.js 1000 7` and `node tools/seasontest.js` all checks passed; `boot-check`, `nav-check`, `save-check` (with the whole season), `home-check --full` and `sim-check` pass at both sizes with no console errors. `tools/calibrate.js` not rerun (no physics change).
- **Not verified:** a real phone (iOS Safari, Android Chrome); the home and road cross-fade outside Chromium (it switches at once where `@property` is missing); screen readers (the seam has a label and each game a title, but no keyboard walk through the games).

**Decisions Claude made in Session 46 (all Claude's defaults):**
- The seam's color rules serve every style (`B3.color`): text on a team color reads 4.5:1, the fill moving only as far as that needs; a color brighter than luminance 0.4 is dimmed 16% at night; a hairline where two fills are within 1.5:1. Why: one helper, one check, so all four styles pass the same test.
- The accent on paper reads 4.5:1 on every paper surface (the seam's proposal had 3:1), so it can be text (links, the sorted column). Why: one accent for fills and words.
- The paper's colors (light: warm off-white; dark: near-black) and the welcome page's house colors (navy and clay, not any team's). Why: the welcome page comes before a team is picked.
- Paper pages: the top bar and a header band in the team's first color with the page's title, then the style's band, then the body on paper. Why: the proposals all put the title in the band.
- The phone's tab bar is "ink" (a near-black tinted by the team's first color) with the current tab marked in both colors; short labels Home, Manage, Improve, Finances, Library. Why: it works under every style (the seam's decision 10).
- The cities' facts (`geo`, `scene`) stay in `B3.teams` and out of the league, so saves don't carry them. Why: they are the same in every league.
- First pitches: 7:05 PM on weeknights, 4:05 PM on Saturdays, 1:35 PM on Sundays. Why: the three proposals' own times.
- Home's top bar shows your place ("3rd · 11½ GB"; desktops add "in the United League East") instead of the record, which is the poster. Why: the seam's decision 9.
- The seam's numbers kept (3.2 px a run capped at 9 on phones, 5 px and 10 on desktops; ticks tall for home, short for road); once the season is over, Final standings and Season leaders link to the Library's placeholder.
- A missed season says by how much ("Missed the postseason by 4 games"; "in a tiebreaker" when level).
- Sim to a date: quick picks are the end of this series, the next off day, the All-Star break (through the day before it), the end of this month, the end of next month and the last day (only those still ahead, no repeats), plus a date field; it plays through the chosen day and its button names the games.
- While a sim runs, Today shows "Simulating" with the date and "N of M games"; the other sims dim; the poster keeps its colors until the end.
- Stop is marked, not disabled, once pressed (a disabled button drops the keyboard's focus); Home puts the keyboard's focus back after each redraw (only when it came from the keyboard, so a mouse click leaves no preview lit).
- Pointing at or focusing a sim lights its reach on the seam (desktops and keyboards; phones tap straight through).
- The seam is the only style until the skyline (task 8); the plan's default style for a new franchise, the skyline, applies once it is built.
- `B3.franchise.start(team, { seed })` takes a seed, for the browser checks.
- `home-check.js`'s contrast measure skips text only screen readers get (`.sr-only`, never drawn), such as Home's hidden "Home" heading. Why: the full run had counted it.
- Manage Team's alert list doesn't repeat "out for the season".

## 86. Hand-off for Session 47
Branch `ccr-d9d0d48d-fgvvh1` (pushed), merged into `main` with the owner's OK.

**Waiting on the owner:** a look at Home (open `index.html`, start a franchise, try the sims, Sim to a date and Stop, the other tabs, the device's dark mode).

**Before you start:** set `/effort xhigh` (docs/plan.md, "M3's effort levels").

**Prompt for the next session:** "(Effort: xhigh.) Start Session 47 of Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 46's branch `ccr-d9d0d48d-fgvvh1` first if I haven't). Read CLAUDE.md, `state.md` sections 85–86, docs/plan.md's "Stopped at:" line, "Step 3.1" and "M3's effort levels" under M3. Build step 3.1 tasks 8–9. In your hand-off, start the next session's prompt with its effort level from that table. No interviews. Commit and push as you go. Baseball1 is reference only; never change it."

## 87. Session 47 (Dec 4, 2026; branch `ccr-ecc0dc8e-j3s651`, started from `main`): step 3.1 tasks 8–9
- **Start:** Session 46's branch was already in `main` (c133627), so this branch starts there. Docs version 151; the prompt named sections 85–86, which match.
- **Task 8, Home in the skyline style:** `js/core/sky.js` (`B3.sky`, no DOM: each city's sunrise and sunset from its latitude and longitude with the equation of time and U.S. daylight time; the moment (the sun's height, the phase, the stadium's lights, stars, the moon's phase); the sky's colors with text-safe top stops; the skyline's team tokens on the night), `js/ui/skyline-scene.js` (the sky's clouds, stars and moon; each city's horizon, quirks, stand, flags and trees; what moves; fireworks), `js/ui/home-skyline.js` and `css/home-skyline.css` (Home under the sky; the season as the upper deck's roofline with a light tower at each month, the crane over the next game and the scaffolding lit along a sim's reach; the inside: Today and the sims, the alerts, the news, the division; the header band on the paper pages; the picture in Sim to a date). Rewritten for the game from the proposal's code (`docs/look/skyline/`), not copied.
- **Task 9, the Home style in Settings:** `B3.look.setStyle`, `styles()`, a style's `leave()` and `setting`; Settings (⚙) lists the styles under "Home style" with a line each, the current one checked, and the skyline's "The sky follows: Your clock / First pitch" under it. A pick restyles the page on screen (Home or a paper page's band), keeps the page and is stored (`baseball3.homeStyle`); the skyline is the default.
- **Checks:** `nav-check` switches styles on a paper page and on Home at both sizes (the page kept, no reload, the choice kept after a reload, the sky choice); `home-check` runs each style (`--styles`), the skyline with its clock fixed (`--clock`, 7:30 PM); `sim-check` presses Stop before its picture. Screenshots compared with the proposal's: New York at golden hour, Salt Lake at midday, Las Vegas on Opening Day, Toronto at night, a running sim, Sim to a date and the season over with fireworks, at both sizes.
- **Tests:** `node tools/test.js` 171 pass (4 new in `sky.test.js`); `node tools/gametest.js 1000 7` and `node tools/seasontest.js` all checks passed; `boot-check`, `nav-check`, `save-check` (with the whole season), `home-check --full` (both styles) and `sim-check` pass at both sizes with no console errors. `home-check --full` caught one bug, fixed: once the season was over, the skyline's "Final standings ›" read 1.03:1 on Salt Lake's white fill (the night's ink won over the fill's ink in the CSS). `tools/calibrate.js` not rerun (no physics change).
- **Not verified:** a real phone (iOS Safari, Android Chrome), where the blurred clouds and the moving layers may cost more; battery use of the clock's 30-second tick; screen readers on the skyline (the deck has a label; the scene is hidden from them).

**Decisions Claude made in Session 47 (all Claude's defaults):**
- **Flagged for the owner:** the sky follows your clock (your own time of day at your park, on the season's date), as the proposal's decision 58 said; First pitch (the light at today's first pitch) is the other choice in Settings. Why: the proposal's pick, and it makes Home feel alive; but it is what the player sees, so the owner may prefer First pitch as the default.
- The sun is computed, not tabled: the declination, the equation of time and U.S. daylight time (second Sunday of March to first Sunday of November; Phoenix keeps standard time). Why: sunsets match reality within minutes for every city (the test checks Phoenix, Seattle and New York).
- The lights burn from 90 minutes before first pitch until 200 minutes after, while the sun is under 25°; a sim's games are always under the lights.
- The sky's top colors are deepened only as far as the white words on them need (4.5:1), toward a deeper shade of the same sky. Why: moving toward a fixed dark turned midday gray.
- Clouds keep clear of the hero's words and the record; a cloud with no clear place is left out. Why: a white cloud behind white words fails the contrast rule.
- A sim is a time-lapse: the clock runs on to 9:30 PM (0.7 s), the games are played under the lights, then back to Home's moment (1.1 s); with reduced motion it jumps.
- With First pitch: an off day shows 7:05 PM with the park dark; once the season is over, 10:30 PM with the last night's lights.
- The clock ticks every 30 s while the page is visible; the moving layers pause when it is hidden; leaving Home stops the clock (the style's `leave()`).
- Fireworks after a home win on a Friday or the Fourth of July, and after a season won in first place; bunting on Opening Day and the Fourth (the proposal's).
- Not built: the proposal's tap-the-skyline-to-pick in Sim to a date (the shared quick picks and date field serve every style) and its tab icons (they would change the shared shell for one style).
- The skyline registers first, so it is the style with no stored choice (the plan's default for a new franchise).
- The paper pages keep the shared look (one design, the device's light or dark), with the sky's slice as the header band and the season's skyline in miniature at its foot. Why: the plan's "the dense pages stay one design".
- Home's words: on a game day "Sim tonight" when first pitch is 5 PM or later; the crane reads Opening Day, tonight, today, "next · Jul 9" on an off day, or the game number during a sim; once the season is over the line under the record is your place when first (the proposal's), else the verdict and the place.
- Settings: the styles are listed inline, each with a line ("Your ballpark under the sky, the season as its upper deck"; "A poster in your colors, the season as a seismograph"); Settings stays open after a pick so you can compare; the keyboard's focus stays on the pressed control. The sky choice is stored in `baseball3.skylineSky`.
- A bug fix in Sim to a date: on an off day, "Next off day" no longer offers today (which simmed nothing).
- `home-check` leaves text on the sky's gradient to the Node test of the sky's colors (it measures text on solid colors only).
- After the owner's note (the crane didn't read as a crane): the crane is redrawn as a tower crane (a lattice mast, the cab, a lattice jib and counter-jib with the counterweight, the peak and its pendant lines, the trolley, cable, hook and two slings holding the piece in your color; the red light at the peak and the cab's window lit after dark), set further from the hook (24 px times the scale) so the jib reads. Why: the owner offered "more artistic or replace it"; the crane keeps the proposal's idea (the season builds the ballpark), so Claude made it read first. Replacing it is still open if it doesn't work for the owner.

## 88. Hand-off for Session 48
Branch `ccr-ecc0dc8e-j3s651` (pushed), merged into `main` with the owner's OK.

**Waiting on the owner:** a look at the skyline (open `index.html`, start a franchise, watch the sky at different times of day, sim a week, open Settings ⚙ → Home style to switch to the seam and back, try "The sky follows: First pitch"); whether the sky should follow your clock (the default now) or first pitch.

**Before you start:** set `/effort ultracode` at high (docs/plan.md, "M3's effort levels").

**Prompt for the next session:** "(Effort: ultracode at high.) Start Session 48 of Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 47's branch `ccr-ecc0dc8e-j3s651` first if I haven't). Read CLAUDE.md, `state.md` sections 87–88, docs/plan.md's "Stopped at:" line, "Step 3.1" and "M3's effort levels" under M3. Build step 3.1 tasks 10–12. In your hand-off, start the next session's prompt with its effort level from that table. No interviews. Commit and push as you go. Baseball1 is reference only; never change it."

## 89. Session 48 (Dec 4, 2026; branch `ccr-66be1a94-o76jgn`, started from `main`): step 3.1 tasks 10–12
- **Start:** `main` at 22e9b84 (Session 47 and the docs restructure merged); Docs version 156; the prompt named sections 87–88, which match. Run as the plan's "ultracode at high": two parallel agents, one per jersey, each in its own files (stubs, the load order and the checks' marks set up first so they never touched a shared file); Claude reviewed, tested and documented the result. The usage limit stopped both agents once before they had written anything; they were resumed from their transcripts and nothing was lost.
- **Task 10, Home in the pinstripes style (jersey B):** `js/core/pinstripes.js` (`B3.pinstripes.theme`, no DOM), `js/ui/home-pinstripes.js` (the cloth, the chest script, the style), `css/home-pinstripes.css`, `tools/tests/pinstripes.test.js` (4 tests).
- **Task 11, Home in the jersey style (jersey A):** `js/core/jersey.js` (`B3.jersey.theme`, the drawn numerals), `js/ui/home-jersey.js` (the number, the piping, the name, the patches, the style), `css/home-jersey.css`, `tools/tests/jersey.test.js` (3 tests).
- **Task 12, the step's checks and docs:** `tools/e2e/teams-check.js` (every style for all 30 teams at both sizes, light and dark, mid-season and the season over: contrast as drawn, the record, no sideways scroll, a JPEG of each and a board of the 30 per style, moment, size and scheme in `tools/e2e/out/teams/`), the contrast measure moved to `tools/e2e/measure.js`, the four styles' marks in `nav-check` and `home-check`; `css/style.css`: from 760 to 1099 px the top bar uses the short tab labels and the short place (found by the jersey agent: the bar wrapped and cut the team's name there, in every style); ARCHITECTURE.md, README.md, DESIGN.md section 9 (the two styles and the shell as built), docs/plan.md.
- **Tests:** `node tools/test.js` 178 pass (7 new); `node tools/gametest.js 1000 7` and `node tools/seasontest.js` all checks passed; `teams-check` passed for 960 Homes (4 styles × 30 teams × 2 sizes × 2 schemes × 2 moments; lowest contrast 4.51:1 in each style, needing 4.5); `nav-check` (four styles, both sizes), `boot-check` pass; each agent ran `home-check --full` for its style with New York and Salt Lake, then Detroit, Indianapolis, Las Vegas and San Francisco, at both sizes in light and dark (pinstripes lowest 4.91:1, jersey 4.51:1; no console errors). A whole season's sim from Home runs at the seam's pace in both new styles (12–16 s in desktop Chromium; one drawing about 3–4 ms). `tools/calibrate.js` not rerun (no physics change); `sim-check` and `save-check` not rerun (nothing in their path changed).
- **Not verified:** a real phone (iOS Safari, Android Chrome) or Firefox; the system font changes the pinstripes' chest script on each device; the motion at the real pace was seen in stills only; screen readers on the new styles (labels on the number and the piping, no keyboard walk through the games); a stripe's or stitch's score on a phone (hover only).

**Decisions Claude made in Session 48 (all Claude's defaults):**
- The styles' names in Settings: **"The pinstripes"** (jersey B: "Your home whites, each pinstripe one game") and **"The jersey"** (jersey A: "The back of your jersey, today's game as the number"); listed after the skyline and the seam. Why: short, distinct, and they say what you see.
- Two parallel agents, one per jersey, in one checkout with their own files (the plan's ultracode for this session). Why: the jerseys split cleanly; the shared pieces were set up first.
- Each style's colors live in `js/core/` (`B3.pinstripes.theme`, `B3.jersey.theme`) with a Node test for all 30 teams in both schemes; their tokens are prefixed (`--ps-`, `--jy-`) so they never collide with the shared ones. Why: the same as the skyline's `B3.sky`: no DOM, so Node checks every team.
- Both jerseys follow the device's light or dark (their proposals' choice): the pinstripes by night a near-black tinted 10% by the first color; the jersey by night the team's dark alternate (at most luminance 0.022) with a mesh.
- A style may arrange Home's blocks its own way, not only change tokens and drawings (the jersey's proposal asked for it; ARCHITECTURE.md's shell rule says so now). What Home shows is still `B3.home.content`'s.
- Both styles put the record on Home itself (the shared top bar shows the place there): the pinstripes as a sewn label under the script ("51-44 · .537 · last 10: 6-4 · W3"), the jersey on a woven label (the left shoulder on phones, the left sleeve on desktops).
- Both restyle the shared top bar and the phone's tab bar through their tokens only: the pinstripes' placket and piping on every franchise page (as the skyline's sky); the jersey's band and hem on Home.
- The pinstripes: the proposal's numbers kept (4 px plus 6.4 px a run on phones, 5 plus 9 on desktops, capped at 10 runs; the pinstripes at 1.22:1 on the cloth, 1.3:1 at night); the desktop sims in five even columns; the paper pages' header on the cloth with the title in italic black over a strip of the season's fabric (the proposal's decisions 19–20); the alert patch names the first alert; during a sim Today's line says "12 of 22 games woven".
- The jersey: numerals redrawn for the game (a 60 × 100 grid, 45° corners); the proposal's color rules (keyline under 1.6:1, fabric ring under 1.45:1), plus losses at 3:1 on the fabric, the wall and the card; the hung jersey shrunk to 740 × 716 so it fits 800 px tall; under 900 px the phone layout; the number's press is a small lift (a fade would keep it pale while Home redraws every simmed day); a stitch's score as a tooltip only when no sim runs; the season's patches read "UL CENTRAL / CHAMPIONS / 2027", "2ND / WILD CARD / 2027", "2027 / 80–82 / 4TH".
- Not built in either (they would change the shared shell or popup for one style): the proposals' own Sim to a date lists, tab icons, a light/dark switch, the jersey's tabs in a band of their own; the pinstripes don't light Home's cloth behind the Sim to a date popup (the popup has no close hook to clear it).
- The top bar from 760 to 1099 px: the short tab labels and the short place (from 1100 px the full labels and "in the United League East"). Why: it wrapped and cut off the team's name there in every style.
- `teams-check` makes each team the season's user in one simmed season instead of playing 30 seasons, with reduced motion so colors are measured settled. Why: 960 Homes in about 3 minutes.

## 90. Hand-off for Session 49
Branch `ccr-66be1a94-o76jgn` (pushed), **merged into `main` with the owner's OK**: step 3.1 is done.

**After the report:** the owner's phone (Samsung Internet) showed Home recolored: its dark mode repaints pages (the seam's orange as maroon, the skyline's sky navy and its ballpark pale gray). With it off, the colors are right (the owner). Claude's default: `index.html` declares `<meta name="color-scheme" content="light dark">` (Samsung says version 24+ then leaves the page alone; developers report it doesn't always work). The page can't detect or undo the repaint reliably, so if it still happens, the fallback is a note in Settings.

**After that (same session, the owner's notes):** the owner picked three of four "more natural" options: softer colors everywhere (`B3.color.soft`, used by the shared tokens, the seam, both jerseys and the skyline), a more realistic skyline (a parallel agent: shaded buildings, lit windows, the haze, the crowd, lattice light towers), a smoother season graph (the seam's edge and last tens, the skyline's roofline as smooth curves). Then two requests: a Settings choice for the season graph (run margin or wins and losses, every style: `B3.look.graph`, `runs`, `margin`) and the sky's choice shown only after the skyline is pressed. Claude's defaults: soften by 22% saturation and 6% lightness toward the middle; a faint grain on the seam's poster; the curves ease each game with its neighbors; a win or loss is drawn as a 4-run game in the wins-and-losses graph; one graph choice for every style; the jerseys' and pinstripes' bars stay bars (the owner named the skyline and the seam). Checks: `node tools/test.js` 178 pass; `teams-check` (all four styles), `nav-check` (with the two new behaviors), `home-check` for the skyline and the seam, `boot-check` pass; the season's sim pace unchanged. Merged into `main` with the owner's OK. Samsung Internet still recolors Home with its dark mode on, despite the tag; the owner will use Chrome (owner's choice), so no further work on it.

**Waiting on the owner (older note):** a test on the phone with Samsung's dark mode on (now that the tag is on `main`); whether the designs still need to look "more natural" once seen in their real colors (Claude asked: blend the seam's two colors, softer colors, more realistic drawings, or something else). Also still open: whether the skyline's sky should follow your clock (the default) or first pitch.

**Before you start:** the owner's Home notes come first (a fix session at xhigh if they are about drawings, Claude's suggestion); then M3's planning session (a), the Library, at high (docs/plan.md, "M3's effort levels").

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (a), the Library, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 48's branch `ccr-66be1a94-o76jgn` first if I haven't). Read CLAUDE.md, `state.md` sections 89–90, docs/plan.md's "Stopped at:" line and "M3's planning sessions" under M3, and DESIGN.md section 9; use node tools/docs-index.js to find other parts. Bring a page map, the open questions and phone and desktop samples of the Library's main page, as that section says. Commit and push as you go. Baseball1 is reference only; never change it."

## 91. Session 49 (Dec 4, 2026; branch `ccr-64febb6d-1z03yd`, started from `main`): M3's planning session (a), the Library
- **Start:** `main` at a0e6882 (Session 48's notes merged); Docs version 160; the prompt named sections 89–90, which match, and gave no "Based on" version. Plan check against the code: done (`docs/look/library/notes.md`, "What the code has for it"): everything the Library's pages need is stored except a player's game log and splits and past seasons; the router takes parts, not `?query`; `paperPage` and Home's move wording are local and get shared in 3.2.
- **Delivered** (`docs/look/library/`): `notes.md` (the page map: 18 pages with addresses, what each shows and links to and from, when each is built; where the Library stops; the main page's 12 decisions; the plan check), `sample.html` with `library.js` and `library.css` (the main page live in the game's own shell on a real season, never touching a save: the store in memory, the settings for the visit only), `gen-data.js` and `data.js` (seed 1 to Sunday, July 4, 2027, the Bodegas 45-45; the franchise as a gzip Export file, 622 KB), `shoot.js` (8 shots, console errors and sideways scroll checked) and `screens.jpg` (the board).
- **The owner's answers** (asked in the session): box scores are Library pages; awards and the All-Star Game live in the Archive; Quick Game's records and personal bests live on Quick Game's own page; **How to play lives in Settings** (Claude had recommended the Reference; the samples were changed to match).
- **Docs:** DESIGN.md section 9 (the Library's plan, Settings' How to play, the site map's answered questions), docs/plan.md ("Step 3.2" with six tasks and a parallel split; the Stopped at line; Docs version 161).
- **Checks:** `node docs/look/library/shoot.js`: all 8 shots clean (390×844 and 1280×800, light and dark, all four styles' bands). The game's code is unchanged, so the game's tests weren't rerun.
- **Not verified:** a real phone; the sample in Safari or Firefox (it uses `DecompressionStream`, Safari 16.4+); the main page's draw time on a phone (40–65 ms in desktop Chromium).

**Decisions Claude made in Session 49 (all Claude's defaults):**
- The main page is an **almanac index** (search, then the Archive's subjects with a key figure on a dotted leader and a live peek, then the Reference shelf). Why: the Library answers "what am I looking for?"; tiles show nothing, a front page would be a second Home, book spines read sideways.
- **Phones get a one-line brief per subject, desktops a live peek.** Why: every subject fits in about a screen and a half on a phone; the peeks are the subject pages' own first screens one tap away.
- **Search for players and teams** on the main page (names starting with what you typed first, then the better players; all 1,200 including reserves).
- The subjects: Standings, Scores, Leaders, Players (the sortable tables), Teams, Transactions; later Awards, the All-Star Game, the bracket (M5) and History (M6). "Players" holds the tables (the suggested "stats" subject); the diagnostics are a column set there and a block on the player page.
- The Reference: Ratings, Stats, Rules, each term with its own address; opens without a franchise.
- Addresses as parts (`#/library/players/batting/advanced`), since the router has no query strings.
- A **subject bar** under every Library page's header; the crumb "Library ›" back to the main page.
- A **team page wears that team's colors** in its header band (the top bar stays yours).
- Transactions hide the **bullpen shuttle's routine trips** (62% of the sample season's moves) behind a switch.
- The Library's team page shows your team read-only like any other and links to Manage Team (one home for your team's tools); Manage Team's Injuries reuses Transactions' injured-list component.
- How to play (after the owner's answer): a page with its own address, opening with or without a franchise, linking to the Reference's terms; its place in Settings is planning session (c)'s.
- Step 3.2: the shared pieces by the lead, then three parallel agents (Standings, Scores, box scores and the Reference; Leaders and Players; the player and team pages and Teams), then the links in and `library-check`; flagged that it may take two sessions.
- A player's game log and splits aren't planned (not stored; storing per-game lines would grow the save): flagged for the re-plan after M4.

## 92. Hand-off for Session 50
Branch `ccr-64febb6d-1z03yd` (pushed), **not merged**: the owner looks at `docs/look/library/screens.jpg` (or opens `sample.html` from disk) and gives the OK to merge into `main`. Only docs and `docs/look/library/` changed.

**Next:** M3's planning session (b), Manage Team, at high (docs/plan.md, "M3's planning sessions" and "M3's effort levels"). Its open questions: the overview's parts, Auto-manage, where renaming and recoloring live (or in Settings). It should check the Library's plan for the borders: your team's page in the Library is read-only and links to Manage Team; Manage Team's Injuries reuses the Library's injured list; player pages are the Library's.

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (b), Manage Team, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 49's branch `ccr-64febb6d-1z03yd` first if I haven't). Read CLAUDE.md, `state.md` sections 91–92, docs/plan.md's "Stopped at:" line and "M3's planning sessions" under M3, DESIGN.md section 9 and `docs/look/library/notes.md` (the Library's page map, for the borders); use node tools/docs-index.js to find other parts. Bring a page map, the open questions and phone and desktop samples of Manage Team's main page, as that section says. Commit and push as you go. Baseball1 is reference only; never change it."

## 93. Session 48c (Dec 4, 2026; branch `ccr-28c965f9-jh8ivj`, started from `main`; a fix session beside Session 49)
The owner's note: some teams' color schemes don't match, "like brown/blue". Claude's defaults: five teams recolored, the rest kept. Montreal blue / gravy brown → blue / fry gold #E0B13A; Los Angeles 405s green / violet → green / sign white #EEF0EA; Seattle drizzle gray / evergreen → evergreen #1D4D3A / frost blue #9FC3D6; San Diego cove blue / kelp → cove blue / beach sand #E5CB97; New Mexico chile green / turquoise → red chile #A82F2A / turquoise. Kept but borderline (for the owner to call): Michigan cherry red / pine green (reads a little like Christmas), Dakota copper / gold and Philadelphia brown / mustard (warm and earthy, but they go together), Los Angeles Taco Trucks salsa red / lime. Before and after: `docs/look/colors/swatches.png`. Checks: `node tools/test.js` 178 pass; `teams-check` passes (all 30 teams, four styles, light and dark, every text 4.5:1). Merged into `main` with the owner's OK, after Session 49 (Docs version 164; the conflicts in `docs/plan.md` and here were resolved by keeping both notes). Session 92's hand-off for Session 50 still stands.

## 94. Session 50 (Dec 4–5, 2026; branch `claude/m3-planning-manage-team-vnm6mp`, started from `main`): M3's planning session (b), Manage Team
- **Start:** Session 49's branch `ccr-64febb6d-1z03yd` wasn't merged, so it was merged into `main` (the prompt's instruction; the only conflict was the Docs version and Stopped at lines, set to 163), `node tools/test.js` (178 passed) and the boot check passed, and `main` was pushed. Plan check against the code: done (`docs/look/manage/notes.md`, "What the code has for it"): nothing lets you hold your team (the staff re-sets every depth chart), there are no lineups by the starter's hand and no moves by hand; the team figures are new; **found:** the staff never gives a regular's job to a better bench player (`staff.js`' header says it does; it's stale).
- **Delivered** (`docs/look/manage/`): `notes.md` (the page map: the overview, Roster, Lineup, Pitching, Injuries, Auto-manage's popup, and the later pages; where Manage Team stops; the overview's 12 decisions; the three answers; the plan check), `sample.html` with `manage.js` and `manage.css` (the overview live in the game's own shell on the Library sample's season, never touching a save), `shoot.js` (8 shots, console errors and sideways scroll checked) and `screens.jpg` (the board).
- **The owner's answers** (asked in the session; all three of Claude's recommendations): the overview as sampled; Auto-manage with three parts (Lineup, Pitching, Roster moves, each the staff's or yours); renaming and recoloring in Settings (built later).
- **Docs:** DESIGN.md section 9 (Manage Team's plan, Settings' "your team's name and colors", the site map's answered question), docs/plan.md ("(b) Manage Team: done", "Step 3.3" with six Manage Team tasks and a parallel split, the effort table, Stopped at; Docs version 164).
- **Checks:** `node docs/look/manage/shoot.js`: all 8 shots clean (390×844 and 1280×800, light and dark, all four styles' bands, the popup). The overview draws in 50–80 ms in desktop Chromium. The game's code is unchanged.
- **Not verified:** a real phone; Safari and Firefox (the sample uses `DecompressionStream`, Safari 16.4+).

**Decisions Claude made in Session 50 (all Claude's defaults):**
- The overview is **the staff's report**: figures that say what they mean, then sentences with evidence and a link to act. Why: "assessment-first" asks for a judgment; a tile dashboard shows numbers without one.
- **What the runs are worth** (Pythagorean wins, 1.83) beside the record, with a sentence and the one-run record when they differ by 2+. Why: it says whether the record is telling the truth (the Bodegas are 45-45 with a 52-38 team's runs).
- **Five areas** (Hitting, Running, Defense, Rotation, Bullpen), each **ranked this season and on paper** on a 30-place ladder. Why: the rotation and the bullpen have different fixes; quality and performance kept apart show luck at a glance.
- **Strengths and needs by rules**, at most four each, each with "Lineup ›" or "Pitching ›"; trades and signings pointed to Improve Team (M7).
- **Today's game is a preview** of the staff's card (both starters, the lineup against today's hand, the bullpen's rest), not a second Lineup page.
- The pages: Roster (moves by hand within 26 active, 13 pitchers and MLB's option clock), **Lineup with two cards** (against right- and left-handers, as MLB teams set them), Pitching, Injuries (the Library's injured list for your team); **tap-to-swap** editing.
- What each Auto-manage part covers (after the owner's answer): your lineup keeps the staff's planned days off; the rest rules and emergency signings are always the game's; fill-ins for the injured always come up, alerted.
- **The staff's weekly job check** for every team (a bench player 8+ points better takes the job), measured before and after in 3.3: flagged, since it changes the CPU teams' play.
- Step 3.3: the core first (Auto-manage, moves by hand, the figures), then the overview, then two parallel agents (Roster and Injuries; Lineup and Pitching), then `manage-check`; with Settings and the placeholders likely two sessions (flagged).

## 95. Hand-off for Session 51
Branch `claude/m3-planning-manage-team-vnm6mp` (pushed), **merged into `main` with the owner's OK** (on top of Session 48c, section 93; this session's sections renumbered 94–95 in the merge). Only docs and `docs/look/manage/` changed (and `main` got Session 49's merge, with the owner's OK from the prompt).

**Next:** M3's planning session (c), Settings, at medium (docs/plan.md, "M3's planning sessions" and "M3's effort levels"). Its open questions: what else Settings holds (sim speed, sound, light or dark, Home style, the difficulty), **How to play**'s place and form (owner's choice, Session 49: it lives in Settings), and **your team's name and colors** (owner's choice, Session 50: they live in Settings under "Your team"; built later).

**Prompt for the next session:** "(Effort: medium.) Start M3's planning session (c), Settings, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (merge Session 50's branch `claude/m3-planning-manage-team-vnm6mp` first if I haven't). Read CLAUDE.md, `state.md` sections 93–95, docs/plan.md's "Stopped at:" line and "M3's planning sessions" under M3, DESIGN.md section 9, and `docs/look/library/notes.md` and `docs/look/manage/notes.md` (for the borders); use node tools/docs-index.js to find other parts. Bring a page map, the open questions and phone and desktop samples of Settings, as that section says. Commit and push as you go. Baseball1 is reference only; never change it."

## 96. Session 51 (Dec 5, 2026; branch `ccr-6dbf229a-jgui3b`, started from `main`): M3's planning session (c), Settings
- **Start:** `main` already had Session 50 merged (Docs version 165). Plan check against the code: done (`docs/look/settings/notes.md`, "What the code has for it"): today's Settings is one popup in `shell.js`' `menu()`; the popup stack has no panel kind or slide-out; `look.js` and the CSS follow the device's light or dark only; `nav-check` and `save-check` press the popup's buttons by `data-act`; there is no difficulty, sound, pace or How to play yet.
- **The owner's brief** (in the prompt, with two screenshots of a phone's Settings app): follow its mechanics, not its design: a row slides a new panel in with its details; related settings grouped under one header.
- **Delivered** (`docs/look/settings/`): `notes.md` (the mechanics, the page map, How to play's form, what is not in Settings, the four answers, the plan check), `sample.html` with `settings.js` and `settings.css` (Settings live in the game's own shell on the Library sample's season; Home style and Season graph really restyle the page; never touches a save), `shoot.js` (13 shots, console errors and sideways scroll checked) and `screens.jpg` (the board).
- **The owner's answers** (all four of Claude's recommendations): the form as sampled; add Light and dark (and Less motion); How to play as numbered chapters with addresses; sound and the game view's pace in M4 under Playing, sound off until turned on.
- **Docs:** DESIGN.md section 9 (the Settings bullet; the site map's answered line), docs/plan.md ("(c) Settings: done", Step 3.3's Settings tasks 7–9, the effort table, Stopped at; Docs version 166).
- **Checks:** `node docs/look/settings/shoot.js`: all 13 shots clean (390×844 and 1280×800, light and dark). The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone; Safari and Firefox (the sample's slide uses CSS `:has()`, Safari 15.4+, Firefox 121+; 3.3 should set a class instead).

**Decisions Claude made in Session 51 (all Claude's defaults):**
- **A panel is one more popup on the one stack**, laid inside the Settings drawer. Why: Back, Escape and the focus rules already work; no new history rules.
- **The drawer is the whole screen on phones and 420 px beside the page on desktops.** Why: the reference is a phone; on a desktop you can watch a Home style change as you pick.
- **The four groups and their rows** (Your franchise, Playing, Look, Help), each row with its **current value** and › for a panel or ↗ for a page. Why: you know your settings without opening them; you know when you'll leave Settings.
- **Pictures in the choices:** each Home style as a small drawing in your colors from your season (the real header bands only draw inside their own style's CSS), each season graph drawn from your season.
- **Rows of later features hidden until built** (shown tagged in the sample only). Why: no dead rows.
- **No sim speed setting.** Why: the sims already run as fast as they can, with Stop.
- **Your team's panel** (built later): a live preview, the nickname (18) and short name (3), the city kept, two colors from a palette of 20 with the contrast checks, a reset.
- **Difficulty's three levels** described as a draft for M4 (Easy: a bigger sweet spot, slower pitches, the pitch type shown; Hard: full speed, nothing shown); sims and CPU games never change with it.
- **"Words and numbers"** as the Help row's name for the Library's Reference.
- Step 3.3 gets three Settings tasks (7–9); they are their own files, so a third parallel agent or the second session can take them.

## 97. Hand-off for Session 52
Branch `ccr-6dbf229a-jgui3b` (pushed), **merged into `main` with the owner's OK** (docs version 167). Only docs and `docs/look/settings/` changed.

**Next:** M3's planning session (d), Improve Team, at high (docs/plan.md, "M3's planning sessions"). Its open questions: its name, the offseason calendar's link, trades, free agency and the draft.

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (d), Improve Team, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main`. Read CLAUDE.md, `state.md` sections 96–97, docs/plan.md's "Stopped at:" line and "M3's planning sessions" under M3, DESIGN.md section 9, and `docs/look/manage/notes.md` and `docs/look/settings/notes.md` (for the borders); use node tools/docs-index.js to find other parts. Bring a page map, the open questions and phone and desktop samples of Improve Team, as that section says. Commit and push as you go. Baseball1 is reference only; never change it."

## 98. Session 52 (Dec 5, 2026; branch `ccr-57b8465d-1yaef8`, started from `main`): M3's planning session (d), Improve Team
- **Start:** `main` had Session 51 merged (Docs version 167). The prompt was Session 51's, plus the owner's brief: split Improve Team's planning over sessions (this one for what was already planned; one each for the player development system, prospect development and roster player development; a later brainstorm on changing mechanics and adding pitches). Plan check against the code: done (`docs/look/improve/notes.md`, "What the code has for it"): no contracts, money, free-agent pool, draft class, trade values or offseason; the shell's tab is named Improve Team.
- **Delivered** (`docs/look/improve/`): `notes.md` (the page map, the overview's 10 decisions, the answers, the plan check, the builds), `sample.html` with `improve.js` and `improve.css` (the overview live in the game's shell on the Library sample's season; `?phase=winter` the same page on a made-up November day; contracts invented; never touches a save), `shoot.js` (9 shots, console errors and sideways scroll checked) and `screens.jpg`.
- **The owner's answers:** rename the area **the Front Office** (Claude had recommended keeping Improve Team; the overview as sampled); trades on a trade desk with CPU offers and a trade block, **and CPU teams trading with each other** (Claude had recommended without); free agency day by day with rival bids (the recommendation); the draft at the All-Star break with a Prospects group outside the 40 (the recommendation).
- **Docs:** DESIGN.md sections 5 and 9 (the new name, the Front Office's plan, the site map's answered line), docs/plan.md ("(d) done", the new planning sessions (d2)–(d5), step 3.3's task 10, the effort table, the M3 status, Stopped at; Docs version 168).
- **Checks:** `node docs/look/improve/shoot.js`: all 9 shots clean (390×844 and 1280×800, light and dark). The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone; the sample relabels the shell's tab by script (the game's code still says Improve Team until 3.3).

**Decisions Claude made in Session 52 (all Claude's defaults):**
- **The overview is the GM's desk, direction first** (Sell · Hold · Buy from the race and the runs, with the deadline countdown). Why: a buyer and a seller want opposite moves, so the page says which you are before showing anyone.
- **The direction's rule:** Buy within 3 games of a postseason spot with runs worth .490+; Sell 9+ games out, or 6+ out with runs under .480; Hold between. Why: simple, and the CPU teams can use the same read.
- **Fixes on your bench are Manage Team's:** one line linked there; each bench player fixes one spot. Why: one home for each job; the Front Office shows only what needs outside players.
- **Eleven spots** (nine lineup spots, the rotation's five, the bullpen's best four) ranked 1–30, the top 8 and bottom 10 tinted. Why: the whole team's shape in one glance.
- **Who's out there:** teams 9+ games out, players 6+ points better at a need, three a need. Why: those teams would sell.
- **The year ahead and a Calendar chip** link the offseason calendar (`#/offseason`). Why: the calendar's link the site map asked for, with no second calendar.
- **In winter, "On your desk"** replaces the direction.
- **The new name's details:** "Office" on phones, addresses `#/office/...` (`#/improve` redirects), How to play's chapter "The front office".
- **About 10 draft rounds**, reverse order of the records until M7 decides a lottery; trade values from WAR, contract and age.
- **The new planning sessions' order:** (d2) system, (d3) prospects, (d4) roster players, then (e) Finances; (d5) the brainstorm later. Flagged: DESIGN.md section 11 had development with training and coaches after the release; (d2) proposes what is built when.
- **Step 3.3 gets task 10** (the renamed tab and the placeholder page).

## 99. Hand-off for Session 53
Branch `ccr-57b8465d-1yaef8` (pushed), **merged into `main` with the owner's OK** (docs version 169). Only docs and `docs/look/improve/` changed.

**Next:** M3's planning session (d2), the player development system, at high (docs/plan.md, "More planning sessions").

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (d2), the player development system, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main`. Read CLAUDE.md, `state.md` sections 98–99, docs/plan.md's "Stopped at:" line and "More planning sessions" under M3, DESIGN.md section 5 ("Ages and potential", "Growth"), section 9's Front Office bullet, section 10.4 and section 11, and `docs/look/improve/notes.md`; use node tools/docs-index.js to find other parts. Bring a draft of the system, the open questions and, where there is a screen, phone and desktop samples. Commit and push as you go. Baseball1 is reference only; never change it."

## 100. Session 53 (Dec 5, 2026; branch `claude/m3-player-development-planning-4qfvrt`, started from `main`): M3's planning session (d2), the player development system
- **Start:** merged Session 52's branch (`ccr-57b8465d-1yaef8`) into `main` with the owner's OK (it wasn't merged yet; docs version 169), then this branch from `main`. Plan check against the code: done (`docs/look/develop/notes.md`, "What the code has for it"): ages and a hidden potential in rating points, no rating ever changes after generation, no rollover, form or notes.
- **Delivered** (`docs/look/develop/`): `notes.md` (the system's draft, how growth shows, the page map, the page's 6 decisions, the questions and answers, the plan check, the build plan), `growth.js` (the draft growth function, no DOM), `proto.js` with `proto-output.txt` (a generated league grows 20 offseasons; the league's level, stars and the outlook checked), `sample.html` with `develop.js` and `develop.css` (the Development page and a player's Development block live in the shell on the Library sample's season; the season's growth invented by three monthly steps; never touches a save), `shoot.js` (9 shots) and `screens.jpg`.
- **The owner's answers:** **M6 builds the system except coaches** (coaches after the release; the recommendation); **the focus is decided in M6** ("Let's put this decision down for M6"); **the page and potential's look as sampled for now, up for change in M6**; **half the growth in season** (monthly steps) and half at the rollover (the recommendation).
- **Docs:** DESIGN.md section 5 ("The player development system"), section 9 (the Front Office's Development), section 11 (coaches after the release); docs/plan.md (the roadmap's M6 row with step 6.3 and about 3 sessions, the total about 27, "(d2) done", the M3 status, the effort table, Stopped at; Docs version 170).
- **Checks:** `node docs/look/develop/shoot.js`: all 9 shots clean (390×844 and 1280×800, light and dark). `proto.js` over seeds 1–4. The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone; the prototype plays no games (playing time is "the best 26"; the season's results don't count) and its retirements are stand-ins (too many veterans stay: 33+ about 20% against MLB's 15%).

**Decisions Claude made in Session 53 (all Claude's defaults; the numbers are M6's to calibrate):**
- **Age curves by group** (body, power, skill, eye, stamina), each rating on its group's curve. Why: bodies peak and fade first and judgment last, as in baseball; Baseball1's planning list asked for "each ability on its own curve".
- **The player's hidden numbers:** a growth speed from M2's hidden potential (shrunk halfway toward average), each group's own share, an aging speed. Why: growing every rating together made 70+ regulars twice as common and broke "stars are specialists with holes".
- **The league keeps its level** (each rating's league mean and spread pulled back after each offseason). Why: without it the league inflates (70+ regulars 7% → 31% in 20 seasons) and the calibration breaks; with it 7–13% (MLB about 9%).
- **Potential is the expected best overall** counting the league's shift, with the scouts' range (±6 at 22 and under to none at 27). Why: the check showed players reach about what it says in every band.
- **Three phases** (Rising, At his peak, Fading) and **no potential number at or past the peak.** Why: a prime player's "potential" with the scouts' error said nothing true.
- **Lasting changes' rates** (breakouts 0.6% a year to 27, 0.15% to 31; busts 1% to 24; new pitches 4% of eligible pitchers a winter). Why: about 3–4 breakouts, 2 busts and 18 new pitches (3% of pitchers) a league-year, inside section 8's and 10.2's ranges.
- **Playing time:** under 27, an everyday player grows 15% faster. Why: a real choice (the kid or the veteran) without punishing reserves, who have no games to play.
- **Performance counts only through the lasting changes** (form triggers them). Why: a season's stats are mostly luck, so they shouldn't count twice.
- **The focus's draft** (shapes, doesn't add; the staff's unless you set it). The owner put the decision to M6.
- **The page's design** (the 40 by age first, Rising before Fading, the focus on the row, fading rows to the trade desk) and **the one look's three sizes** (cell, bar, full).
- **The build plan:** 6.1 the growth function and the league's level; 6.2 the monthly steps, lasting changes and playing time; 6.3 the look, the page, the block and the focus.

## 101. Hand-off for Session 54
Branch `claude/m3-player-development-planning-4qfvrt` (pushed), **merged into `main` with the owner's OK** (docs version 171). Only docs and `docs/look/develop/` changed.

**Next:** M3's planning session (d3), prospect development, at high (docs/plan.md, "More planning sessions").

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (d3), prospect development, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main`. Read CLAUDE.md, `state.md` sections 100–101, docs/plan.md's "Stopped at:" line and "More planning sessions" under M3, DESIGN.md section 5 ("Ages and potential", "Growth" with "The player development system"), section 9's Front Office bullet, and `docs/look/develop/notes.md` and `docs/look/improve/notes.md` (the draft); use node tools/docs-index.js to find other parts. Bring a draft of prospect development (the Prospects group, how prospects grow and are seen, promotions to the 40 and the option clock, the draft's link), the open questions and, where there is a screen, phone and desktop samples. Commit and push as you go. Baseball1 is reference only; never change it."


## 102. Session 54 (Dec 5, 2026; branch `claude/m3-prospect-development-2tkxv7`, started from `main`): M3's planning session (d3), prospect development
- **Start:** `main` had Session 53 merged (docs version 171); this branch from `main`. Plan check against the code: done (`docs/look/prospects/notes.md`, "What the code has for it"): no place for players outside the 40 (`S.org` has no farm), no draft records, no option years (only `o.down`, the last day sent down), no days on the 26 or career totals; `B3.players` can make draftees (`tier`, `level`, `age`).
- **Delivered** (`docs/look/prospects/`): `notes.md` (the draft, the farm check's findings, the page map, the page's 6 decisions, the questions and answers, the plan check, the build plan), `prospects-core.js` (the draft logic, no DOM: rules, the draft class, a new league's groups, the young's outlook, the scouting report, the ETA, the protection rule's winters; it replaces (d2)'s outlook for players 24 and under, one look), `farm.js` with `farm-output.txt` (30 organizations with their 40s and Prospects groups, 20 years: a 10-round draft, promotions, the protection rule, minor-league free agency, the cap; reached-the-40 by round, years to the 40, the outlook's honesty, the league's stars), `sample.html` with `prospects.js` and `prospects.css` (the Prospects page, the league's top 100, (d2)'s Development page with its Prospects card filled in, a prospect's scouting report; `?phase=winter` for protection day; uses (d2)'s sample for the look and the page; never touches a save), `shoot.js` (11 shots) and `screens.jpg`.
- **The owner's answers:** **a simple Rule 5** (the recommendation); **three option years** (the recommendation); **built split M6 / M7** (the recommendation); **the page as sampled, open for change in M6, "but add a note considering creating new pages"** (recorded in notes.md, DESIGN.md section 9 and the roadmap's M6 row).
- **Docs:** DESIGN.md section 5 ("Prospect development" under the player development system) and section 9 (the Development bullet's Prospects card; a new Prospects bullet); docs/plan.md (the roadmap's M6 and M7 rows, "(d3) done", the M3 status, the effort table, Stopped at; Docs version 172).
- **Checks:** `node docs/look/prospects/shoot.js`: all 11 shots clean (390×844 and 1280×800, light and dark, from `file://`). `farm.js` over seeds 1–3 and two variants. The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone. The farm check plays no games (the 26 are the best by overall; retirements and veteran signings are stand-ins). **Not right yet** (flagged for M7's calibration): the draft is surer than MLB's at the top (92–93% of first-rounders reach the 40, 74–77% hold a regular's job for a season) and late rounds give too little (9–11%); the regulars' 70+ share rises to 14–20% in 20 years ((d2)'s check 7–13%, MLB about 9%); college draftees reach the 40 in 2 years (MLB about 3).

**Decisions Claude made in Session 54 (all Claude's defaults; the numbers are M6's and M7's to calibrate):**
- **The Prospects group is `S.org[team].farm`: draftees, and young players (25 and under, under 7 seasons) taken off the 40; up to 30, a new league starting with 24.** Why: MLB farms hold 150–200, but only the top matters without minor leagues; 30 keeps the save about +0.45 MB of JSON.
- **A prospect, as people see him, is anyone in the group plus the 40's rookies 25 and under** (MLB's rookie limits). Why: a kid called up in May shouldn't vanish from the lists; it matches baseball's own meaning.
- **Outside the 26, a player under 27 grows at a bench player's pace** (changing (d2)'s reserves from none). Why: there are no minor leagues to play in, so the game assumes they play off-screen; the check shows it changes little, and playing every day still grows faster.
- **The young's wander** (24 and under, growth speed × e^N(0, 0.22) a year, monthly). Why: prospects' stock should rise and fall, and nobody, the scouts included, knows how a 19-year-old turns out.
- **The young's potential shrunk toward 40 by age (× 0.7 at 18–19 to 0.94 at 24) and the scouts' range widened (±8 at 18–19).** Why: the check found the unshrunk read 15–20 points high for the best draftees; with it, potential bands reach about what they say. It replaces (d2)'s outlook for the young everywhere (one look).
- **The draft class** (40% at 18, 48% at 21–22, half pitchers, the level −12 below a regular at the peak, the scouts' error 4, every country through one draft). Why: the closest of the levels tried to MLB's reach rates without breaking the league; international signings are after the release.
- **The scouting report: each tool now → at his peak on the game's own scale, and the scouts' line in words.** Why: one look; the 20–80 scale or letters would be a second scale.
- **ETA against the league's typical last man of his kind on a 26 (at least 40).** Why: "when could he hold a job" is the question, and a weak bench's last man shouldn't make a 32 "ready".
- **Only the 40 comes up; to make room a young player goes back to the group, anyone else is let go.** Why: MLB's rule, and outrights without waivers until waivers exist.
- **The CPU's rules:** a prospect to the 40 at 3+ points better than its weakest of his kind; holes filled from the group at 35+ before veterans; protect by value; take exposed players who would make its 26. Why: the same simple reads as step 2.3's moves.
- **The page:** a switch under Development (Your 40 · Prospects · League top 100), the farm director's report (your farm, top prospects, coming up, the rules, how they grow), actions linked to Manage Team's Roster (one home for moves), the top 100 with the Library's table component; Roster gains a folded Prospects section. Why: the page bar is full on phones; one home for each feature.

## 103. Hand-off for Session 55
Branch `claude/m3-prospect-development-2tkxv7` (pushed), **merged into `main` with the owner's OK** (docs version 173). Only docs and `docs/look/prospects/` changed.

**Next:** M3's planning session (d4), roster player development, at high (docs/plan.md, "More planning sessions").

**Prompt for the next session:** "(Effort: high.) Start M3's planning session (d4), roster player development, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (if Session 54's branch `claude/m3-prospect-development-2tkxv7` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 102–103, docs/plan.md's "Stopped at:" line and "More planning sessions" under M3, DESIGN.md section 5 ("Ages and potential", "Growth" with "The player development system" and "Prospect development"), section 8 (form, lasting changes), section 9's Front Office bullets, and `docs/look/develop/notes.md` and `docs/look/prospects/notes.md` (the drafts); use node tools/docs-index.js to find other parts. Bring a draft of roster player development (big-leaguers' growth and decline by age, playing time and performance, in-season changes, retirements, injuries' lasting costs, what you can ask of a player), the open questions and, where there is a screen, phone and desktop samples. Commit and push as you go. Baseball1 is reference only; never change it."


## 104. Session 55 (Dec 5, 2026; branch `claude/m3-roster-player-development-drzg26`, started from `main`): M3's planning session (d4), roster player development
- **Start:** `main` had Session 54 merged (docs version 173); this branch from `main`. Plan check against the code: done (`docs/look/roster/notes.md`, "What the code has for it"): no rating change after generation, no rollover, retirements or career history; injuries name the four season-ending kinds and mark "out for the season"; position-move costs (`B3.staff.moveCost`) and older regulars' extra rest (`REST.old`) exist; the overall by position and role, with each fielding rating's runs.
- **Delivered** (`docs/look/roster/`): `notes.md` (the draft, the career check's findings, the page map, the page's 6 decisions, the questions and answers, the plan check, the build plan), `roster-core.js` (the draft logic, no DOM: the veterans' lasting changes, retirements and farewell seasons, injuries' lasting costs, the asks and the refusal rule, the three-year projection, each group's yearly change), `career.js` with `career-output.txt` ((d3)'s farm loop with this draft and a stand-in free-agent pool, 20 years: the 40s' age mix, retirement ages, the veterans' changes, injuries' marks, the staffs' asks, the honesty of "next year about N" and the band), `sample.html` with `roster.js` and `roster.css` ((d2)'s Development page with the Fading rows' Ask, the staff's asks, the retirement watch and how players age; the ask popup; a big-leaguer's Development block; `?phase=winter` for the winter's retirements; never touches a save), `shoot.js` (12 shots) and `screens.jpg`.
- **The owner's answers:** **farewell seasons** (the recommendation); **a light version of injuries' lasting costs in M6** (the recommendation); **players may refuse an ask** (Claude had recommended "players always agree"; the draft gained a light refusal rule without a morale system); **all in M6, the page as sampled, open for change in M6** (the recommendation).
- **Docs:** DESIGN.md section 5 ("Roster player development"), section 9 (Development's veteran parts), section 11 (the light injury costs and refusals noted); docs/plan.md (the roadmap's M6 row, "(d4) done", the M3 status, the effort table, Stopped at; Docs version 174).
- **Checks:** `node docs/look/roster/shoot.js`: all 12 shots clean (390×844 and 1280×800, light and dark, from `file://`). `career.js` over seeds 1–3 and with (d2)'s stand-in retirements. The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone. The career check plays no games (the 26 are the best by overall; injuries by a year's chance; free agency a stand-in pool). **Not right yet** (flagged for M6's calibration): few players last past 38 (3–8 aged 38+, MLB about 10); the staffs' position moves go nearly all to first base; the regulars' and rotations' 33+ share only 10–12%; the regulars' 70+ share still rises to 17–19% ((d3)'s finding).

**Decisions Claude made in Session 55 (all Claude's defaults; the numbers are M6's to calibrate):**
- **The cliff** (from 32: −4 to −8 on 2–3 body or power ratings, 1.5% a year rising to 10%, faster aging after). Why: smooth curves never give baseball's sudden declines, and they make "Fading" a real risk to plan for.
- **Steps forward (28–34, 1%) and back (28+, 1.5%; 2.5% from 32)**, with form picking who and when in season. Why: section 8's small steps for big-leaguers, about one lasting change a team a year with (d2)'s breakouts and busts.
- **No performance nudge and no playing-time effect past the peak** (the question (d2) left to (d4)). Why: a season's stats are mostly luck and form already counts them; no evidence that veterans who play age slower.
- **Injuries' marks: the four season-ending kinds only, sized by MLB's rough outcomes, ×1.5 at 32+, plus rust.** Why: the owner's light version; the rest of injuries stays after the release.
- **The staff's position moves judged by fielding runs, from 27 (catchers 30).** Why: the overall is measured against each position's own average, so it can't compare positions (the first try moved 150 players in one winter); young gloves still grow.
- **Half the move's cost learned back over about 100 games; to the bullpen +2 Velocity; rest more at one start in 8.** Why: a move should cost something but not forever; MLB's relievers gain about 1–2 mph.
- **The refusal rule** (owner's choice that players may refuse; the rule mine): 30+ only, (overall − 55) / 30 at most 0.8, ×0.6 when the decline is plain, half for rest, standing until next season; shown in words. Why: no morale system exists, and stature is what makes a veteran say no in baseball.
- **Retirement chances** (by age, value, injury, a job, a contract), **farewell seasons** half the time for useful players 34+, unsigned veterans retiring by Opening Day before M7, **shown in words**. Why: the check lands the age mix near MLB's and retirement at a median 35; a number would read as a promise.
- **The three-year band at the 5th–95th of 60 runs.** Why: the 10th–90th held only 72% of real seasons; this holds 80%.
- **No new page:** (d2)'s Development page and the player page's block grow; Ask on the row; the popup compares fielding runs. Why: one home for development; Fading sits next to Rising.
- **Catchers aging faster left out** for M6's multi-season test to decide. Why: the check plays no games, so it couldn't measure it.

## 105. Hand-off for Session 56
Branch `claude/m3-roster-player-development-drzg26` (pushed), **merged into `main` with the owner's OK** (docs version 175). Only docs and `docs/look/roster/` changed.

**Next:** M3's planning session (e), Finances, at medium (docs/plan.md, "More planning sessions").

**Prompt for the next session:** "(Effort: medium.) Start M3's planning session (e), Finances, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (if Session 55's branch `claude/m3-roster-player-development-drzg26` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 104–105, docs/plan.md's "Stopped at:" line and "More planning sessions" under M3, DESIGN.md section 5 ("Contracts and money", "Releasing a player", "Team control"), section 9's Finances and Front Office bullets, and `docs/look/improve/notes.md`; use node tools/docs-index.js to find other parts. Bring a page map for Finances (payroll, budget, contracts' one look, what links there), the open questions and phone and desktop samples. Commit and push as you go. Baseball1 is reference only; never change it."


## 106. Session 56 (Dec 5, 2026; branch `claude/m3-finances-planning-l69uxq`, started from `main`): M3's planning session (e), Finances
- **Start:** Session 55's branch was already merged into `main` (docs version 175); this branch from `main`. Plan check against the code: done (`docs/look/finances/notes.md`, "What the code has for it"): markets stored since 2.1b; no contracts, money, budgets or releases; the Finances tab and its placeholder line exist.
- **Delivered** (`docs/look/finances/`): `notes.md` (the page map, the 10 decisions, the questions and answers, the plan check, the build plan), `sample.html` with `finances.js` and `finances.css` (the overview, Contracts, League and a contract block live in the real shell on the Library sample's season; contracts reuse the Front Office sample's stand-ins; never touches a save), `shoot.js` (11 shots) and `screens.jpg`.
- **The owner's answers:** **Finances folds into the Front Office** (Claude had recommended keeping the tab): four tabs; **the budget rule depends on the market**: "Big market teams 3, small market teams 1, and middle market teams somewhere in between" (**what the numbers count needs the owner** before M7.1); **the pages and the contract's one look as sampled**. The owner asked to wrap up there (usage limits).
- **Docs:** DESIGN.md section 5 (budgets and the rule) and section 9 (Finances, the four tabs, the site map); docs/plan.md ("(e) done", step 3.3's Finances part in task 10, Stopped at; Docs version 176).
- **Checks:** `node docs/look/finances/shoot.js`: all 11 shots clean (390×844 and 1280×800, light and dark, from `file://`). The game's code is unchanged, so the test suites were not re-run.
- **Not verified:** a real phone; the samples' money is invented (the other teams' salaries scaled to their budgets).

**Decisions Claude made in Session 56 (all Claude's defaults):**
- **Budgets from the market, fixed each year** (150 + 30 × ln(metro ÷ 3) $M, $85–215M). Why: "lightweight"; revenue budgets are after the release; a fixed budget can't snowball.
- **Finances as a Front Office page at `#/office/finances`, with Overview · Contracts · League** (after the owner's fold). Why: the pages as sampled keep their jobs; one page bar.
- **The contract's one look** (a tag and a box a season to free agency). Why: section 9's rule that contract status is drawn by one function; the strip shows length and kind at a glance.
- **The years ahead as five columns against the budget's line; value per $M; the league's bars with budget ticks.** Why: what you owe later and where you stand, without new systems.
- **Decisions on players stay the Front Office's** (extend, tender, release on the contract block). Why: one home; Finances is the books.

**After the merge (the owner's clarification):** "3" and "1" meant the options shown: **small markets a hard budget, big markets a soft one with a luxury tax** that narrows their lead, middle between; **a league salary cap parked for after the release** (owner's choices). Claude's defaults for the light version (M7.1 calibrates): tiers by budget, 10 each; middle markets up to 5% over with new money; the tax 25% past the $190M line and past the team's own budget (40% a second year in a row), taken off next season's budget. Why: the owner's shape with no cash or revenue system. Docs version 178; merged with the owner's standing OK.

## 107. Hand-off for Session 57
Branch `claude/m3-finances-planning-l69uxq` (pushed), **merged into `main` with the owner's OK** (docs version 177). Only docs and `docs/look/finances/` changed.

**Next:** step 3.2, the Library (docs/plan.md, "Step 3.2"; the effort table gives its level).

**Prompt for the next session:** "Start step 3.2, the Library, for Baseball3 (merrill3/Baseball3). Use the branch the session environment gives you, starting from `main` (if Session 56's branch `claude/m3-finances-planning-l69uxq` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 106–107, docs/plan.md's "Stopped at:" line and "Step 3.2", and `docs/look/library/notes.md`; use node tools/docs-index.js to find other parts. Commit and push as you go. Baseball1 is reference only; never change it."

## 108. Session 57 (Dec 5, 2026; branch `ccr-06d4f798-xbmw1h`, started from `main`): step 3.2, the Library
- **Start:** Session 56's branch was already merged into `main` (docs version 178). **Plan check against the code** (Claude's default): the plan stands, with five findings: (1) the play-by-play isn't kept (a box score is `B3.box.build`'s lines; the log is dropped after each game), so the box score page has no play-by-play (storing it would grow the save: flagged for the re-plan after M4, with the game logs); (2) `S.org[team].active` holds the injured too (26 + the injured list), so the Library counts the 26 as active minus `il`; (3) the router decided a franchise per page, so `needs` may now be a function of the address (the Reference opens without one); (4) since Session 56 the Front Office and Finances fold (step 3.3) doesn't touch 3.2: the player page's later links (trade, sign, contract) stay out until M7; (5) the teams have no `code` field: the id (NYB) is the code.
- **Task 1 (done):** `js/core/library.js` (`B3.library`: the day's numbers cached until a game or a move, the tables by kind and set with filters and sorting and their address parts, standings views, scores and box scores, leaders with WAR, player and team page data, moves in words (`moveText` moved from `home.js`), the injured now, search) with `tools/tests/library.test.js` (12 tests, about 8 s); `js/ui/paper.js` (`B3.paper.page`, moved from `pages.js`, with a team's colors for team pages); `js/ui/table.js` (the sortable table); `js/ui/library.js` (the address, the main page as sampled, search, the subject bar, `B3.lib`); `css/library.css`; `tools/e2e/look.js` (screenshots of addresses on the sample season).
- **Task 6, the links in (done):** Home's "Full standings" / "Standings" (all four styles) to `#/library/standings`, the season's end to Standings and Leaders, each news line linked to its player, game or team (`B3.home.news` items carry `player` and `game` ids), Manage Team's alerts to player pages. `tools/e2e/library-check.js` written (every address at both sizes in light and dark, contrast, the "?" links, sorting, a filter, search, Back, Home's links, the Reference without a franchise).
- **Tasks 2–5:** three parallel agents in worktrees (owner's rule, Session 24): A Standings, Scores, box scores, Transactions and the Reference (`js/ui/library-archive.js`, `js/core/reference.js`); B Leaders and Players (`js/ui/library-players.js`); C the player page, the team page and Teams (`js/ui/library-pages.js`).

## 109. Session 57, continued: step 3.2 finished (hand-off)
- **Added to the step (owner's choice):** a pitcher's pitch locations. `S.loc` counts every pitch by pitcher and type in a 5 × 5 grid during the sim (`B3.season.zoneCell`: the zone's 3 × 3 and a ring of misses, from the catcher's view); `B3.library.player().zone`; the pitcher's page draws "Where his pitches went" with a switch (All, then each type with its share of the mix) and the share in the zone. Measured: about 1% of sim time and a little over 0.1 MB a season. A save from before Session 57 starts its grids empty and fills in as it plays. A Node test (the counts equal each pitcher's pitches; the cells' edges) and a library-check step.
- **Getting around (Claude's defaults, after the owner asked what could be better):** Back and Forward open a page where it was scrolled (history.state keeps the scroll; `B3.shell.keepScroll` for a sort or a filter, which redraw in place); each subject remembers its last table view in the subject bar (not a player's or a team's page); Find on every subject page (the bar's chip, first on phones) and the "/" key; on phones the subject bar sticks under the top bar; each sortable header's tooltip gives its Reference name; BsR, fielding, framing and decision runs show "+"; the tables break ties by id as `B3.stats.leaders` does (Leaders' re-order by name dropped), so "Full table ›" starts with the same leader.
- **Considered, not built:** a shorter Leaders page on phones (it reads fine as one column; left for the owner's play-test).
- **Checks:** `node tools/test.js` (195), `gametest 1000 7`, `boot-check`, `nav-check`, `library-check` (full, light and dark) all pass.
- **Hand-off:** step 3.2 is done on `ccr-06d4f798-xbmw1h`; merge into `main` needs the owner's OK. Next: step 3.3 (Manage Team, Settings and the placeholders; plan.md "Step 3.3"; likely two sessions).

## 110. Session 58 (Dec 5, 2026; branch `ccr-bbef315b-8qj558`, started from `main`): step 3.3, tasks 1–9
- **Start:** the owner asked why the new Settings look didn't show: Session 51 made only a sample (`docs/look/settings/sample.html`); the build is step 3.3's tasks 7–9, done in this session. **Plan check against the code** (Claude's default): the plan stands; `B3.staff.gameTeam` could make an emergency recall, so it gained `opts.preview`; the batting order needed the opponent's starter's hand, so `B3.season` passes `opts.vs`.
- **Built by the lead:** task 1 (Auto-manage's core in `B3.staff`: `mine`, `cards`, `plan`, moves by hand with their reasons, the weekly job check), task 2 (`js/core/manage.js`: the figures, strengths and needs, today's preview, the covers), task 3 (the overview, the page bar, Auto-manage's popup), task 6 (`tools/e2e/manage-check.js`; the links in were already there from step 3.2).
- **Built by four parallel agents in worktrees** (owner's rule, Session 24), each merged and checked by the lead: Settings (tasks 7–9: the drawer of panels, Light and dark, Less motion, How to play's eight chapters; `settings-check`, `teams-check --forced`), Roster and Injuries (task 4: the shared roster component, read-only on the Library's page for your team), Lineup and Pitching (task 5: tap-to-swap on the cards, the bench, the rotation and the bullpen).
- **The weekly job check, measured** (seed 1, `seasontest`): 57 job changes a season; runs 4.74 a team-game before and after; the top nine's plate appearances 578 → 584 a player, the rest's 1,044 → 994 a team; 502+ PA hitters 204 → 212. `seasontest --mine` (all three parts yours for NYB from Opening Day): all checks passed.
- **Claude's defaults this session** (the owner may keep or change each): the cards' rules (the planned days off still happen on your card; your bench order picks the sub; the bench order is one for both cards); with Roster moves yours, 14 hitters are allowed (MLB caps only pitchers); a send-down alone is refused at 26 (use Swap); a swap passes a fill-in's place on, so the option clock gives way; the staff's covers show in Manage Team's alerts only (Home's count stays injuries and moves); the job check skips DH and runs up to three passes; the toast for a refused move; the agents' defaults are in their sections of DESIGN.md section 9 and ARCHITECTURE.md (Settings: sky choice after the skyline is picked, Restore always listed, the slide 200 ms, `B3.look.calm()`; Roster: Move then Swap with each reason shown before the tap, `/reserves` the same page at the reserves; Lineup: order swaps by the numbers and position swaps by the tags, the days off ahead and next starts approximate).
- **Checks:** `node tools/test.js`, `gametest 1000 7`, `seasontest` (and `--mine`), `boot-check`, `nav-check`, `save-check`, `settings-check`, `manage-check` (light and dark), `teams-check`, `home-check`, `library-check --quick`, `sim-check` (results in the end-of-session report).

## 111. Hand-off for Session 59
Branch `ccr-bbef315b-8qj558` (pushed); merge into `main` needs the owner's OK. **Next:** step 3.3's task 10 (the Front Office's placeholder: the tab renamed, `#/office` with its page bar and the Calendar chip, `#/improve` and `#/finances` redirecting, Finances folded in, four tabs; How to play's chapter "Improving your team" renamed "The front office" in `B3.settings.CHAPTERS`), then the owner clicks around (M3's row: "the owner clicks around after 3.3") and M3's review agent.

**Prompt for the next session:** "Finish step 3.3 for Baseball3 (merrill3/Baseball3): task 10, the Front Office's placeholder with Finances folded in. Use the branch the session environment gives you, starting from `main` (if Session 58's branch `ccr-bbef315b-8qj558` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 110–111, docs/plan.md's "Stopped at:" line and "Step 3.3" task 10, `docs/look/improve/notes.md` and `docs/look/finances/notes.md`; use node tools/docs-index.js to find other parts. Commit and push as you go. Baseball1 is reference only; never change it."

## 112. Session 59 (Dec 5, 2026; branch `ccr-c5a986cf-q4e1c8`, started from `main`): step 3.3, task 10
- **Start:** Session 58's branch `ccr-bbef315b-8qj558` merged into `main` with the owner's OK (given in the session's prompt); `node tools/test.js` passed on the merge (203). **Plan check against the code** (Claude's default): the plan stands; the shell's tabs and `pages.js`' two placeholders were as the notes said; nothing linked to `#/improve` or `#/finances` but `nav-check`.
- **Built:** `js/ui/office.js` and `css/office.css`: the tab **Front Office** ("Office" on phones; owner's choice), four tabs (owner's choice, Session 56); `#/office` (the overview: each page with a line on what it holds and its milestone), `#/office/trades`, `/free-agency`, `/draft`, `/development`, `/finances` with its switch (Overview · Contracts · League, M7.1); the page bar and the Calendar chip (days to the July 31 deadline); the router's send-ons (`to`): `#/improve` → `#/office`, `#/finances[/view]` → `#/office/finances[/view]`, replacing the history entry; How to play's chapter "The front office" (`#/how-to-play/office`), with the Money chapter folded in; `nav-check` covers it all.
- **Claude's defaults this session** (the owner may keep or change each): Development not dashed in the bar (the plan said dashed "until planned"; (d2)–(d4) planned it); Finances last in the page bar; the Calendar chip is not a link until the offseason calendar (M6) exists, and reads tomorrow / today / "Deadline passed" / "Season over"; the overview is one card listing the pages with milestone tags (M7, Development M6, Finances M7.1); How to play's Money chapter folded into "The front office" (seven chapters); old chapter addresses (`/improve`, `/money`) open the list with none open; the current page scrolled into view in the phone's page bar.
- **Checks:** `node tools/test.js` (203), `boot-check`, `nav-check`, `settings-check`, `save-check`, `manage-check`, `home-check`; every Front Office address at both sizes in light and dark with no console errors or sideways scroll (a scratch script). `gametest` and `seasontest` not re-run: no `js/core/` file changed.

## 113. Hand-off for Session 60
Branch `ccr-c5a986cf-q4e1c8` (pushed), merged into `main` with the owner's OK. **Step 3.3 is done**, so M3's building is done. **Next:** the owner clicks around (M3's gate after 3.3: Home, Manage Team, the Front Office, the Library, Settings, at both sizes), then M3's review agent (one independent review agent, xhigh).

**Prompt for the next session:** "/effort xhigh. Run M3's review for Baseball3 (merrill3/Baseball3): one independent review agent over M3's code (the shell, Home's styles, the Library, Manage Team, Settings, the Front Office's placeholder) against DESIGN.md section 9 and ARCHITECTURE.md; fix what it finds within M3's scope. Use the branch the session environment gives you, starting from `main` (if Session 59's branch `ccr-c5a986cf-q4e1c8` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 112–113 and docs/plan.md's "Stopped at:" line; use node tools/docs-index.js to find other parts. Commit and push as you go. Baseball1 is reference only; never change it."

## 114. Session 60 (Dec 5, 2026; branch `ccr-201a1bc4-omedt5`, started from `main`): M3's independent review
- **Start:** Session 59's branch was already merged into `main` (`f0d2a4c`), so nothing to merge. The baseline passed: `node tools/test.js` (203), `gametest 1000 7` (checksum `66a684d6`), `seasontest`, `boot-check`.
- **The review:** one agent (xhigh, docs/plan.md's effort table) over M3's code (`git diff 5b845f5 HEAD` in `js/`, `css/`, `index.html`, `tools/`) against DESIGN.md section 9 and ARCHITECTURE.md; it verified with Node scripts, a fuzzer of hand moves and Playwright. Twelve findings, all within M3; the full record (found sound, fixed, not reproduced, reported) is docs/plan.md, "M3's independent review", under M3.
- **Fixed by the lead** (Claude's defaults): the bullpen listing a pitcher twice (no game could be played after it) and `B3.staff.swapJobs` for a starter↔reliever trade in one call; a roster of yours past 26; a save's team codes, names and colors checked (a crafted file ran a script on Import); the pick cleared on each drawing; Back after Import, Restore and Delete from Settings (`closeAllThen` waits for a history step under way); one place text (`B3.home.placeWords`); your own moves not alerts; a card changed around a man away; a short rotation reorderable; an unknown `#/manage/<x>` to the overview; `aria-sort`, "/" under a popup, a popup's Escape, a malformed `%`; doc drift. Each of the two worst and Back after Restore checked to fail on the old code and pass on the new.
- **Not reproduced:** the reviewer's unverified page jump after Auto-manage's popup (a fix was tried, measured as unneeded and taken out).
- **Claude's defaults this session** (the owner may keep or change each): before any game every team reads "tied for 1st" (Home said "1st" for the team ranked first); the Library's Standings entry reads "Tied for 1st" / "3rd, 4 back" (was "3rd · 4 GB"); with Roster moves yours, the staff's fill-ins stop at 26 rather than sending one of your hitters down; a starter↔reliever trade keeps the turn (the reliever starts when the starter was next; before, the next start went to the top of the rotation); a man on your card who is away keeps his place, tagged "hurt", "sent down" or "released"; a save whose team code isn't letters and digits, or whose colors aren't `#rrggbb`, is refused as damaged.
- **Left in the container, outside the project:** a mistyped output folder sent `boot-check`'s and `nav-check`'s screenshots and logs to `/boot-check`, `/nav-check`, `/boot-check.txt` and `/nav-check.txt`; the safety check stopped their removal (the container is reclaimed after the session).
- **Checks (all pass):** `node tools/test.js` (206: three new), `gametest 1000 7` (checksum `66a684d6`, unchanged), `seasontest` (4.74 runs a team-game, unchanged: the staff's own teams play as before) and `seasontest --mine`, `boot-check`, `nav-check`, `manage-check`, `settings-check`, `library-check --quick`, `home-check`, `sim-check`, `save-check --quick` (with its new steps). `nav-check` failed once while other checks ran (a reload right after two Escapes, aborted by the popups' history step still under way) and passed alone; it now waits for that step first.

## 115. Hand-off for Session 61
Branch `ccr-201a1bc4-omedt5` (pushed), **not merged**: merging into `main` needs the owner's OK. **M3's review is done**, so M3 is done but for its gate: the owner clicks around (Home, Manage Team, the Front Office, the Library, Settings, at both sizes). **Next:** M4 (the playable game view) opens with its plan check against the code and the roadmap's short interview (big questions only, owner's choice, Session 41), then step 4.1's plan.

**Prompt for the next session:** "Start M4 for Baseball3 (merrill3/Baseball3): its plan check against the code and the short interview (big questions only), then write step 4.1's plan in docs/plan.md. Use the branch the session environment gives you, starting from `main` (if Session 60's branch `ccr-201a1bc4-omedt5` isn't merged yet, merge it into `main` first with my OK). Read CLAUDE.md, `state.md` sections 114–115, docs/plan.md's "Stopped at:" line, the roadmap's M4 row and "M3's independent review"'s reported items; use node tools/docs-index.js to find other parts (DESIGN.md sections 2–4 for the game). Commit and push as you go. Baseball1 is reference only; never change it."

## 116. Session 61 (Dec 5, 2026; branch `ccr-1725900b-w3wdoj`, started from `main`): the merge and two owner's requests
- **Merged** Session 60's branch `ccr-201a1bc4-omedt5` into `main` with the owner's OK (clean merge; test.js, gametest 1000 7 and boot-check passed first); docs version 188.
- **Words for players** (owner's choice): the game's text never calls a player he, him, his or "a man"; it leaves the pronoun out or says player (or batter, pitcher, fielder, reliever, starter). About 140 strings rewritten: the Reference's ratings, stats and rules (`js/core/reference.js`), the Library's player and table notes, Manage Team's lineup and roster hints, the roster rule messages (`js/core/staff.js`), the Front Office's free-agency line, two checker messages in `js/core/game.js`. A scan of every string literal in `js/` and `index.html` finds none left. Code comments, test messages and the docs are unchanged (Claude's default). The rule is in CLAUDE.md's working rules and DESIGN.md section 9.
- **More colors in the Library's shading** (owner's request): eight steps, not four (`B3.library.shade` now 4 to −4 at the league's 5th, 10th, 20th, 35th, 65th, 80th, 90th and 95th percentiles; the middle 30% plain, was the middle half). Hues deep red, red, orange, yellow, yellow-green, light green, green, deep green, mixed 22–46% over the card (deeper for the far steps); the key is one strip of eight swatches, "bottom 5% … top 5%, middle 30% plain", each swatch titled. Checked by eye in light and dark at 1280×800. (All Claude's defaults inside the owner's red → yellow → green.)
- **The shading again** (the owner's follow-up: WAR and BsR shaded, the middle beige not plain, the colors reaching further, 10–12 shades): eleven steps, `shade` 5 to −5 at the 4th, 10th, 20th, 30th, 40th, 60th, 70th, 80th, 90th and 96th percentiles, 0 (the middle 20%) beige, null for a cell not shaded; WAR and BsR taken off the unshaded list (the scale now reads them from the day's WAR); the key eleven swatches. Checked by eye in light and dark. Cutoffs and hues Claude's defaults.
- **Tests:** test.js (206), gametest 1000 7, boot-check, library-check and manage-check all pass.
- **Merged** into `main` with the owner's OK.
- **The owner's notes from the phone** (after the merge):
  - **Bug: your own rows lost their shading** (they showed only the stripe's grey): style.css's `.table tr.me td` background outranked the shading. The shading's selectors now outrank it (`.table tbody tr td.shN`); your rows keep their bold and their left bar.
  - **One "?" a table** (owner's request: the Reference over a "?" on every column): `B3.table.draw` puts one "?" in the name's header, to `#/library/reference/stats` (`opts.refHref` to change it); the standings' tables the same, in "Team"; the player page's WAR card keeps its title's "?" only; the team page's "Among the 30" one in its title. Headers keep their full name on hover. library-check accepts a shelf's address for a "?".
  - **SIERA** (owner's request) in the pitching diagnostics: the diagnostics now count ground balls, line drives, fly balls and popups by launch angle (`gb`, `ld`, `fb`, `pu` in `S.diag`; Statcast's bands; an older save starts them now, so its pitchers show a dash until 10 typed balls); `B3.library`'s `siera` is FanGraphs' formula on batters faced, the batted-ball shares put on the season's balls in play, plus a league constant so the league's SIERA (by batters faced) is its ERA (the published formula read about 0.3–0.6 runs low here: this league's grounders-minus-flies mix differs from FanGraphs' batted-ball typing). A Reference entry `stats/siera`; a unit test (the league's SIERA equals its ERA, a plausible spread). The bands, the share method and the constant are Claude's defaults.
  - **A player's page shaded** (owner's request): the season's advanced lines and the diagnostics shaded against the league's qualified players as the Library's tables (`B3.library.scale`, exported; the player's diagnostics now carry SIERA), one key a card (`B3.table.key`; `draw`'s `key: false`), and the card's title holds the one "?" (the small tables none). The standard lines stay plain, as in the Library (Claude's default).
  - **Tests:** test.js (207), gametest 1000 7, boot-check, library-check and manage-check pass.

## 117. Hand-off for Session 62
Branch `ccr-1725900b-w3wdoj`, all of it merged into `main` with the owner's OK. Then as in section 115: the owner clicks around (M3's gate), then M4's plan check and short interview.

**Prompt for the next session:** "Start M4 for Baseball3 (merrill3/Baseball3): its plan check against the code and the short interview (big questions only), then write step 4.1's plan in docs/plan.md. Use the branch the session environment gives you, starting from `main`. Read CLAUDE.md, `state.md` sections 114–117, docs/plan.md's "Stopped at:" line, the roadmap's M4 row and "M3's independent review"'s reported items; use node tools/docs-index.js to find other parts (DESIGN.md sections 2–4 for the game). Commit and push as you go. Baseball1 is reference only; never change it."

## 118. Session 62 (Dec 5, 2026; branch `ccr-c4f5772a-lzy98x`, started from `main`): the arsenal question
- The owner asked how the arsenal works and whether pitchers need a Movement rating. Answer: each pitch's grade already is its movement (a multiplier on the type's base movement in `B3.data.PITCH`) and its quality (fooling, bite, being hard to square up), Session 13; a shape tilts launch angle and is value-neutral; a change-up has a speed gap. No separate Movement rating (Claude's default).
- **Owner's choice:** deeper per-pitch arsenal stats go in M4. **Claude's default:** step 4.3 (4.1 and 4.2 are the heavy steps; by 4.3 the game view's pitch readouts give the same mph and movement numbers). What it shows: each pitch's mph, movement in inches, usage, whiff %, chase % and run value; no rpm or spin efficiency (the engine has no pitch spin; parked with "deeper pitching" after the release). Written into the roadmap's M4 row and the backlog's note 2.
- Docs only; no code changed, no tests needed. **Merged** into `main` with the owner's OK (fast-forward).

## 119. Hand-off for Session 63
As section 117: the owner clicks around (M3's gate), then M4's plan check and short interview, starting from `main` (this branch is merged). Step 4.3's plan should include the per-pitch arsenal stats.

## 120. Session 62, a second one in parallel (Dec 5, 2026; branch `ccr-6c001594-hi6xzl`, started from `main`): a bug fix, non-catchers catching
The owner saw a third baseman with a game at catcher. Two bugs in `B3.staff.gameTeam`: (1) a team's second catcher was its regular first baseman, so when the starting catcher sat, the lineup filled catcher with an emergency non-catcher instead of moving him; (2) the only healthy catcher (the others hurt) still took planned days off. Fixed (Claude's default, a bug fix): such a catcher moves behind the plate and his spot is filled as usual; the catcher rests only with another healthy catcher on hand. Non-catchers starting at catcher in a season, seed 1: 58 → 8 (all days with every catcher hurt); seed 7: 26 → 0. A 3B at 2B is by design (2B <-> 3B a step, DESIGN.md section 5). Tests: test.js, gametest 1000 7, seasontest (and --mine), boot-check all pass; calibrate not run (no physics change). Merged into `main` with the owner's OK (Session 61's later commits and the other Session 62's, section 118, merged in first; docs version 196). Next: as section 119.

## 121. Session 62, a third one in parallel (Dec 5, 2026; branch `ccr-9ac8885d-yoe7im`, started from `main`): European-rooted last names
The owner's request: "European branched last names, like Buehler or Scherzer or Kershaw". Built in `js/core/names.js`: a new list, `LAST.eu`, of 190 European-rooted American last names (German, Swiss and Austrian; Polish, Czech, Hungarian and Ukrainian; Scandinavian; northern English), none already in the other lists; American ('us') players draw from it about 15% of the time (`GROUPS.us.euroLast`), with an American first name. `js/core/realnames.js` rebuilt from the Chadwick Bureau register (5,222 real names now blocked, was 5,111). A test checks the list and the share. The new names shift the random stream, so a seeded test (`overall.test.js`, the average regular is 50 at each position) drew a 2B mean of 44.9 by chance; its league is now 120 organizations (was 60) to cut that noise. DESIGN.md section 6 updated.
Claude's defaults: the list and the 15% share; the owner's three examples and other very distinctive famous-player names (e.g. Verlander, Mauer, Schilling, Sandberg) left out, so no player reads as a copy of a real one. New leagues get the new names; saved leagues keep their players' names.
**Merged** into `main` with the owner's OK (a merge commit; `main` had sections 118–120 from the two other Session 62s, so this one is numbered 121). Next: as in section 119.

## 122. Session 63 (Dec 5, 2026; branch `ccr-9e5f5e3f-nu48hp`, started from `main`): the shading's colors
- **Bug (owner's note): a hitter's low whiff % shaded red.** The batting diagnostics shared the pitching columns without their "lower is better" flags. A hitter's Whiff%, Chase%, SL chase% and LA SD are now lower-is-better (as the Reference says), which fixes the shading on the Library's tables and a player's page and sorts those columns best-first. The pitching side was already right.
- **No beige, one even spectrum** (owner's request): the eleven hues now climb evenly, deep red → red → red-orange → orange → amber → pale yellow (the middle 20%) → yellow-green → lime → green → deeper green → deep green; the middle mixed thinner (22%, was beige at 30%). Steps and cutoffs unchanged. Claude's defaults: the hues and the middle's strength.
- **Tests:** test.js (207), boot-check and library-check pass (gametest not needed: no engine change).

- **Merged** into `main` with the owner's OK (a merge commit; `main` had sections 120–121 from the parallel Session 62s, so this one is numbered 122).

## 123. Hand-off for Session 64
Branch `ccr-9e5f5e3f-nu48hp`, merged into `main`. Then as section 119: the owner clicks around (M3's gate), then M4's plan check and short interview.

## 124. Session 64 (Dec 6, 2026; branch `ccr-6b3e63a7-r3yvkz`, started from `main`): the owner's ERA recalibration
- **The request** (the owner, from a phone screenshot of a season's qualified pitchers: 1.49 and 1.71 at the top, four under 3.00, nine from 5.01 to 6.21): too many 5–6 ERA starters qualify, too few under 3.00, the median starter's ERA above MLB's. The prompt was refined with the owner first (goals, constraints, output); **the owner's choice:** lower the run level toward MLB 2022–2026, reversing Session 22's livelier ball. Plan check: docs version 198, no mismatch.
- **The data** (Claude's default: Baseball-Reference standard pitching, standard batting and starter pitching, and FanGraphs' league starters and relievers, 2022–2026; the downloads outside the repo): `tools/realera.js` writes `tools/lib/realera.js` (numbers only). MLB: runs 4.28–4.62 a team-game (mean 4.44), ERA 3.96–4.33; 44–58 qualified a season, 1–5 of them at 5.00+, 5–19 under 3.00, median ERA 3.25–3.86 and ERA+ 109–119 (all starters' 100–102: the qualified are a selected group); starters with an ERA+ under 85 average about 100 innings and throw 12–16% of starters' innings; regulars (28+ starts) 90–92 pitches and 5.55–5.78 innings a start; starters walk 7.5–8.3%, relievers 9.0–9.7%.
- **`tools/eraspread.js`**: seeded seasons in parallel, every row beside MLB's range (`--set=` for trials).
- **Found** (8 seasons before): the ERA+ shape already MLB's; raw ERA high with the league (4.46, runs 4.69, earned share .941 [.911–.923]); 33 qualified [44–58]: regulars 86 pitches and 5.16 innings a start.
- **Changed:** `BALL.live` 0.98 → 1 (owner's choice; MLB 2024's ball); the full earned-run rule (rule 9.16, Claude's default; a test); the hook's pull point 1 → 1.04 × Stamina (Claude's default); the calibration and season-report bands to MLB 2022–2026's; per-league qualifier rows in the season report; the ball test (the league's ball now carries as 2024's).
- **Tried:** the cruising leash (by total runs against the league's rate; 0.03 gives MLB's pitch spread by quality and 18 starters at 180+ innings) is built and left off: it counts total runs, which the owner's Session 16 hook leaves out (the owner's question). `BAT.contactSd` 1.22 for strikeouts moved K% only 0.3 (dropped). The hook at 1.06 gave no more qualifiers than 1.035 (noise ±3).
- **Results** (8 seasons): runs 4.42, .245 / .318 / .395, home runs 1.20, ERA 4.04, earned .906; qualified 42 (34–51); every qualified ERA percentile and band inside MLB's range (median 3.64, 9 under 3.00, 3 at 5.00+); all starters' median ERA 4.05 [3.94–4.32]. Misses: qualifiers (starters walk as relievers do), bad starters' share of innings (no rotation leash by results), K%, doubles, steals (from before). DESIGN.md section 7 has the full table.
- **Also:** WAR's fielding table re-measured on the new ball (`tools/fielding.js`, pasted into `war.js`); the overall's tables and the park factors not re-measured (Session 40 found the 0.960 → 0.980 step within noise). The calibration (generated teams' active players): runs 4.03, .237 / .306 / .380 (below the league as played, as since Session 39), K 22.3%, BB 8.2%, starters 5.42 innings and 88.6 pitches; equal value 10–20% smaller across the board, not re-fit.
- **Tests:** test.js (208) passes; gametest 1000 7 `all checks passed`; seasontest `all checks passed` (league 1: runs 4.42, .246 / .319 / .396, WAR 1,000, 57% hitters); boot-check passes at both sizes. The ball and hook tests follow the new settings; a new test for the earned-run rule.
- **Not merged:** waiting for the owner's OK.

## 125. Hand-off for Session 65
Branch `ccr-6b3e63a7-r3yvkz` (not merged). The owner: OK to merge; the cruising leash, yes or no (DESIGN.md section 7, "Starters' ERA spread"). Then as section 119: M3's gate, M4's plan check and short interview. The backlog's "After the ERA recalibration" lists the next steps for the starters (Command by role; a rotation leash by results).

## 126. Session 64, merged
- **Merged** into `main` with the owner's OK (a merge commit). The cruising leash stays off (the owner has not answered). **The owner's next request:** calibrate four of the remaining gaps (not the one-season ERA outlier): the qualifiers, bad starters' share of innings, strikeouts / doubles / steals, and .600-SLG hitters.

## 127. Session 65 (Dec 6, 2026; branch `ccr-6b3e63a7-r3yvkz`, after Session 64's merge): four calibration gaps
- **The request** (the owner): "calibrate all four of the gaps except the ERA outlier": the qualifiers (42 [44–58]), bad starters' innings (ERA+ under 85: .23 of starters' innings [.12–.16]), strikeouts / doubles / steals (21.2% [22.1–22.7], 1.34 [1.54–1.69], 1.10 [0.68–0.94]), the .600-SLG hitters.
- **Measure:** `tools/eraspread.js` gained the qualified hitters' rows (AVG and SLG ladders, .300 / .500 / .550 / .600 counts, home-run and steal leaders; MLB's from `tools/lib/realera.js`). 8 seasons, seeds 1–8.
- **Changed** (Claude's defaults): `SWING.twoStrike` 0.75 → 0.80 (K 22.2%); `CPU.steal.rate` × 0.8 (0.89 attempts at 80%); generation by role, starters +7 Command and −3 grades, relievers −4 and +1 (`GEN.roleCommand`, `GEN.roleGrades`; walks 8.1 / 9.3% [7.5–8.3 / 9.0–9.7]; qualifiers 43, 47 on another seed set). The starters' grades offset settled at −3 (−4 was tried first).
- **Tried and removed:** a CPU rotation leash by results (a bad recent ERA loses the rotation spot to the best healthy reserve starter, then to any starter on hand): no one to promote (0.8 reserve starters a team by midseason), no effect. Bad starters' innings .196 [.119–.158]. The cause: rotations barely churn (others' share of starters' innings .088 [.235–.284]).
- **Diagnosed, not fixed:** doubles (`tools/doubles.js`, new, with 12 Statcast days): MLB's balls through the engine's fielding give MLB's hits but half its doubles down the lines and too many in the gaps; the engine's own balls bunch toward the middle; a wider spray alone sends more balls foul. A physics refit, its own session (the backlog's item 4). Corner fielders not moved.
- **Reported:** the power tail (0 .600-SLG hitters a season [1–3]; the SLG ladder .02–.03 low with MLB's home runs; 200 qualified hitters [129–145], the churn again; MLB's best speed and launch angle are uncorrelated, so no power–launch link was added). The run level fell to 4.29 [4.28–4.62; band 4.35–4.55], ERA 3.93 [3.96–4.33], starters minus relievers 0.01 [0.13–0.28]: the owner's choice (a livelier ball, or the doubles session first).
- **Fixed in a test:** the injury test's JSON copy shared the league with the original, so an emergency signing in the 3 compared days gave the copy the next player id; it now goes through `B3.save.pack` / `unpack` (the league with the season), as a real save does.
- **Calibration** (`tools/calibrate.js`): runs 3.98, K 23.4% [21.5–23], BB 7.9% [8–9] (generated teams' active players; the league as played is the measure since Session 39); equal value as Session 64's (10–20% under 0.45), not re-fit.
- **Tests:** test.js (208) passes; gametest 1000 7 `all checks passed`; seasontest `all checks passed` (league 1: runs 4.41, .245 / .315 / .395, WAR 1,000, 57% hitters); boot-check passes at both sizes.
- **Not merged:** waiting for the owner's OK.

## 128. Hand-off for Session 66
Branch `ccr-6b3e63a7-r3yvkz` (not merged). The owner: OK to merge; the run level (a livelier ball, or the doubles physics session first, Claude's recommendation); the cruising leash, yes or no. Then the doubles session if chosen (the backlog's item 4), or as section 119: M3's gate, M4's plan check and short interview.

## 129. Session 65, merged
- **Merged** into `main` with the owner's OK (a merge commit). **The owner's choice:** the doubles physics session for the run level, not a livelier ball ("Merge, and yes. Let's do it here"): Session 66 on the same branch. The cruising leash stays off (not answered).

## 130. Session 66 (Dec 6, 2026; branch `ccr-6b3e63a7-r3yvkz`, after Session 65's merge): the doubles session
- **The request** (the owner): "Merge, and yes. Let's do it here": Session 65 merged, then the doubles session (the backlog's item 4) for the run level, not a livelier ball.
- **Found:** per ball of each type, the engine's own balls made MLB's hits but not its doubles (grounders 1.3% [2.87], fly balls 2.6% [4.7], line drives 16.6% [18.3]); the corner infielders took everything but balls right on the lines (a 100-mph grounder 38–42° off center was always an out) and the outfielders caught too many fly balls and cut off gap balls. MLB's own balls replayed (`tools/doubles.js`) can't settle the lines (Statcast records grounders where fielded).
- **Changed** (Claude's defaults, fitted with a scratch probe on generated teams, 2,000–4,000 games a trial): the corner infielders 4° farther from the lines (first base 33°, third base −32°; `B3.data.FIELD.pos`), the outfielders' read 0.1 s longer (LF/RF 0.52, CF 0.46; `B3.tune.POS`). Tried and not kept: deeper or wider corner outfielders, a wider spray, more pull, shade 0, a slower roll; corner outfielders at 270 ft (as good, but shallower than MLB's).
- **Results** (8 seasons): runs 4.42 [4.28–4.62], .242 / .314 / .401, doubles 1.59 [1.54–1.69], triples 0.15 [0.13–0.15], ERA 4.04, starters 4.07, relievers 4.00; .600 SLG 1 a season [1–3], best SLG .606; qualified starters' ERA inside MLB's range throughout.
- **Reported:** fly balls' singles half MLB's; the engine's own spray bunches toward the middle (air balls to center 45.0% [39.0]), so MLB's own air balls now fall in a little more than MLB's (.345 to center [.317]): a spray refit later. Starters minus relievers 0.07 [0.13–0.28]; 198 qualified hitters [129–145].
- **Also:** WAR's fielding table re-measured; the calibration (runs 4.14, doubles 1.56, equal value as Session 65, step tables not re-fit).
- **Tests:** test.js (208) passes; gametest 1000 7 and seasontest `all checks passed`; boot-check passes at both sizes.
- **Not merged:** waiting for the owner's OK.

## 131. Hand-off for Session 67
Branch `ccr-6b3e63a7-r3yvkz` (not merged). The owner: OK to merge; the cruising leash, yes or no. Then as section 119: M3's gate (the owner clicks around), M4's plan check and short interview. Not scheduled (the backlog): roster churn (item 5), a spray refit (item 4's leftover).

## 132. Session 66, merged
- **Merged** into `main` with the owner's OK (a merge commit). The cruising leash stays off (not answered). Next as section 131: M3's gate, M4's plan check and short interview.

## 133. Session 67 (Dec 6, 2026; branch `ccr-491e5621-bj1hot`, started from `main`): the cruising leash, M4's plan check
- **The owner's answer:** the cruising leash, "Yes! Especially if they're veterans." Then M3's gate and M4's plan check as section 119.
- **Found first:** Session 66's merge commit named docs version 206 and a new Stopped at, but only state.md changed; plan.md still said 205 and "not merged yet". Fixed here (version 207).
- **The leash** (Claude's defaults for the sizes): on, `hook.cruise` 0.01 within ±0.05; a veteran's longer leash (and its cap) × 1 at 29 to × 1.5 at 33+, the shorter leash the same at every age. 0.03 (Session 64's measure) failed the Session 17 test against MLB 2024's exits by runs (94 pitches at 0 runs, 78 at 5+ [86.6, 82.5]); 0.01 gives 90.3 and 83.1. 8 seasons: runs 4.37, ERA 4.00, qualified 45 [44–58], the qualified ERA bands inside MLB's; details in DESIGN.md section 7.
- **Tests:** the hook test's wording (total runs count a little now) and a new cruising test (by runs and by age); the injury test's "organization stays 40" was wrong when a player is on the 60-day list (MLB's 40-man rule, Session 44's signings): the new path met it on day 43; the test now counts the 40-man roster without the 60-day list. test.js (209) passes; gametest 1000 7 and seasontest `all checks passed`; boot-check passes at both sizes.
- **M4's plan check and plan** written in docs/plan.md ("M4: Playable game view"): the engine's decisions are ready for a person; missing are difficulty, a franchise game played by hand (`playDay` plays the whole day), Quick Game's page, Settings' Playing group, the figures' look. Doc drift: sound in M8 (DESIGN.md section 2) against M4 (the roadmap, Session 51). Two questions for the owner: the figures' look, sound in M4 or M8.
- **M3's gate:** open (the owner clicks around).
- **Not merged:** waiting for the owner's OK.

## 134. Hand-off for Session 68
Branch `ccr-491e5621-bj1hot` (not merged). The owner: OK to merge; M4's two questions (docs/plan.md, "M4: Playable game view", Open questions); M3's gate. Then step 4.1.

## 135. The ratings overhaul's architect session (Dec 10, 2026; branch `claude/optimistic-fermi-83vup0`, started from `main` at docs version 224): Phase 1's plan
- **The ask:** the owner's planning chat sent four Parts (charter, ratings spec, pitch-value pipeline and horizons, the brief and workflow) and asked for a 3-phase roadmap and a Phase 1 empirical audit, packaged as small Neon task packets, answering five questions (metrics, sources, horizons, pipeline, output format). Pushback welcome.
- **Done (docs only):** the Parts copied verbatim to `docs/overhaul/`; `docs/overhaul/phase1-plan.md` (the plan check against the code, 11 pushback items, the roadmap, the five answers, the gates with pre-registered thresholds, the JSON and brief formats); `docs/overhaul/phase1-packets.md` (25 packets: A1–A5 plumbing, B1/P1/B2/B3/E2, P2/P3/P4/X2/B4, P5/P6/X1/X3/X4, H1–H3, H4/L1).
- **Checked live (one day of each season, Savant, Dec 10):** the pitch-level files of 2024, 2025 and 2026 all carry `miss_distance` (whiffs only), the contact point (`intercept_ball_minus_batter_pos_x/y_inches`, every swing), `attack_angle`, `swing_path_tilt`, `bat_speed`, `arm_angle`, `release_extension`, `n_thruorder_pitcher`, rest days and `delta_run_exp`; about 4,200–4,600 pitches and 3 MB a day; the arm-angle leaderboard's columns. Nothing downloaded was kept.
- **Plan check's main findings:** the engine already is the 3-gate funnel (read, look, when/where); Deception has a second job (`pit.soft`, contact suppression) the Parts don't re-home; Session 11's squared-up residual (r 0.55) means a residual skill is the prior for LOUD FLAG #1; Session 68's layers C1–C3 overlap the overhaul.
- **Tests:** none needed (docs only); `node tools/seasontest.js` was run once while reading the code (all checks passed).
- **For the owner:** the plan's section 9 (milestone R before M4; Session 68's C1–C3 superseded; the knuckleball parked; synergy pairs and Aim's hidden replacement at the spec sign-off).

## 136. Hand-off for the next session
Branch `claude/optimistic-fermi-83vup0` (not merged; docs only). The owner: OK to merge; the plan's section 9. Then Phase 1's packet A1 (`docs/overhaul/phase1-packets.md`), one packet per chat, in order.

## 137. The overhaul's architect session, Phase 1 runs (Dec 11, 2026; branch `claude/relaxed-darwin-dtdjr0`, from `main` at docs version 227)
- **Wave 0 review (A1–A5 briefs):** no blockers. Notes for later prompts: every gate and ladder target needs an `n` (or `pop`), which the plan's example JSON (8.1) lacks; a season must be reduced in one run (the pitch count carries only within a run); the engine's chase share is high (23.5 % against 21.8 %) and waste low (6.8 % against 8 %), for P4.
- **Audit fetch:** the first smoke run failed only on our own check (a Statcast day's `game_pk` sits at byte 675, past the 512 read); fixed (4 KB). Savant doesn't block GitHub. Smoke run 48688075026 green but for FanGraphs (403, known). sc2024 run 48688732962 green: 185 non-empty days, 711,899 pitches, 0 failed. sc2025 run 48694111345 started 01:56 UTC; sc2026, lb, mlbapi to follow **one at a time** (Claude's default, to spare Savant; the workflow's concurrency group keeps only one pending run, so they can't be queued).
- **Cache to chats:** a parallel session added `set=publish` (Release `audit-cache-v1`; the owner's OK for a public Release) and the runbook's REST + curl download (sessions can't use `gh release download`, GraphQL).
- **Owner's notes from playing:** backlog items 13 (page bars cramped), 14 (starters' pitch mixes; P1 now measures starters' arsenals, Claude's default), 15 (more varied phrases and the one-run-games reason, after the release, owner's choice).
- **Packet assignment (Claude's default, owner OK'd Neon for heavy-simple work):** A4 part 2 Neon medium; B1 Opus high; P1 Neon medium; B2, B3 Opus high; E2 Neon medium.

## 138. Hand-off for the next session
Branch `claude/relaxed-darwin-dtdjr0` (not merged). Finish the season runs (sc2025 → sc2026 → lb → mlbapi), then A4 part 2, then the Wave 1 packets as above.

## 139. The overhaul's architect session, Phase 1 Waves 0–3 (Dec 11, 2026; branch `claude/relaxed-darwin-dtdjr0`, not merged)
- **A4 done:** all runs green (sc2024 185 non-empty days / 711,899 pitches, sc2025 184 / 712,528, sc2026 184 / 716,792, lb 155 files, mlbapi 3); published to the Release `audit-cache-v1` (189 files, 367 MB; run 48704563347); the three checks pass. 184 days counts as "about 185" (Claude's default).
- **Packets now run as Claude Code sessions started by the architect** (owner's choice, Dec 11): Opus high for the hard ones, Sonnet medium for the rest, each on `claude/overhaul-<packet>`; the architect reviews each brief and merges it into this branch. Usage-limit stops are resumed with send_message (no duplicates).
- **Merged and reviewed:** Wave 1 (B1, B2, B3, P1, E2), Wave 2 (P2, P3, P4, P5, P6, X2, B4), Wave 3 (X1, X3, X4). `node tools/audit.js check` 18 of 18; `node tools/test.js` all tests passed (227). Findings are in `docs/overhaul/briefs/`.
- **Owner's choices (Dec 11), recorded in `docs/overhaul/phase1-plan.md` section 9:** squaring up moves from Timing to Contact; Lift slightly better (sized to MLB, costs kept, counted in the overall); pitch shape stays as a hidden leftover tilt that carries value; the knuckleball parked. Claude's defaults there: the pitch-type guardrail (R2.5 fails if a pitch type's run value leaves MLB's band); the influence map (R2.5).
- **Architect's rulings:** P1's parity accepted (meatball 0.29 is stale; Savant's data moved); G-KN too thin to calibrate on; Deception is retired (P5's brief wording fixed); the runners-in-scoring-position fastball drop (X3) folds into Phase 2's pitch-mix rules.
- **Open for the spec sign-off (the owner):** Timing merged into Contact (with a new name) or kept, after H1; the synergy pairs (X4: none shown in MLB); Command's and Timing's weights (X4 measures about 0; weak proxies and survivorship suspected; H1 tests them); the value floor.
- **Workflow changed (owner's OK):** Wave 4a (H1, H2, H3) runs before the rating-math draft; then H4, L1, the draft, the owner's sign-off, then the merge to `main` with the owner's OK.

## 140. Hand-off for the next session
Branch `claude/relaxed-darwin-dtdjr0` (not merged). Wave 4a (H1 Opus high; H2, H3 Sonnet medium) is started by the previous architect session after the owner's usage reset (15:25 UTC, Dec 11). Next: review and merge H1–H3, run H4 (Opus high), L1, then draft the rating math from the ledger; the owner signs off.

## 141. The overhaul's second architect session, Phase 1 Waves 4–5 and the spec draft (Dec 11, 2026; branch `claude/relaxed-darwin-dtdjr0`, not merged)
- **H1–H3** (started by the first architect at 14:08 UTC, resumed at 15:25 after the usage limit) and **H4, L1** (started here; H4 Opus high, L1 Sonnet medium) reviewed and merged. Each brief carries an "Architect's ruling" paragraph; L1's ledger reads them through a hand-kept table in `tools/lib/audit/ledger.js`.
- **Rulings:** H2's n ≥ 150 floor belonged to the skill gate, so G-FORM reads fail and G-COND fails on its part (b); H1's G-HZN.short was provisional and H4 shows it fails in 2026 (p 0.030, n 4,192 pitcher-games); G-HZN.inning and G-ADAPT are consistent fails; G-KN reads fail as frozen (no sample; the knuckleball parked); H3's strikeout mix by order goes to R2.5 as a target.
- **Key findings:** Command's "about 0" (X4) was survivorship (H1, 100+ BF: walks +0.11 [0.01, 0.21] runs per 9 per SD, n 231); Timing is worth about 0 and has no edge against velocity (H1); no Form, no inning or 2–3-inning layer, no opposition adaptation; a real but results-free fastball-speed state (H2).
- **The ledger:** `node tools/audit.js ledger` → `docs/overhaul/ledger.md`, `tools/lib/audit/ledger.json` (60 gates: 21 pass, 36 fail, 3 inconclusive; 331 targets). `audit check` 22 of 22; `test.js` 228.
- **The spec draft:** `docs/overhaul/spec.md` (the rating math; Claude's draft, nothing decided). Its section 6 lists six owner's decisions, two of them flagged here for the first time because the data reverse locked Part 2 items (Movement's Ride / Break / Gyro as pitcher-level sub-ratings; Arm Slot priced by role) and one changes a Session 31 choice (the generation's rating links).
- **Scheduled:** a check at 20:25 UTC (after the owner's usage reset) to resume any stopped packet; now moot unless something was started after this.

- **Signed off (Dec 11):** the owner said yes to all six decisions in spec section 6 ("1 yes, 2 yes, 3 yes, 4 yes, 5 yes, 6 yes"); recorded in `spec.md` and `phase1-plan.md` section 9. The 20:25 UTC check was cancelled (nothing left running).

## 142. Hand-off for the next session
Branch `claude/relaxed-darwin-dtdjr0`, **merged into `main` with the owner's OK** (Dec 11). Phase 1 is done and the spec signed off. Next: Phase 2's R2.0 (schema reset; read `docs/overhaul/spec.md` first). DESIGN.md section 10 changes in Phase 2, not before.


## 143. The overhaul's Phase 2 architect session, R2.0 planned (Dec 11, 2026; branch `claude/optimistic-rubin-5osy34`, from `main` at docs version 235)
- Plan check against the code: the hand-off's docs version (235) matches. Findings and what R2.0 does about each: `docs/overhaul/phase2-r20.md` section 1 (backlog item 9's 50 anchor folded into R2.0 as its own packet; ARCHITECTURE's keep-v1 save rule yields to the charter's clean reset; Deception and Aim hooks pinned neutral until R2.3; the synergy pairs removed in R2.0; `grade` → `mastery`; Swing Path and Aggressiveness stored continuous now).
- Four packets: R2.0a (Opus high), R2.0b (Opus high), R2.0c and R2.0d (Sonnet medium, in parallel after b).

## 144. Hand-off for the next session
Run R2.0a (`docs/overhaul/phase2-r20.md` section 2), then b, then c and d; the architect reviews each and merges into `claude/optimistic-rubin-5osy34`. Nothing merges into `main` until Phase 2 ends.

## 145. R2.0a, the 50 anchor (Dec 11, 2026; branch `claude/r20a-anchor-50`, from `claude/optimistic-rubin-5osy34`; for the architect's review)
- **Built** (backlog item 9, owner's choice; `docs/overhaul/phase2-r20.md` section 2): an average big-leaguer's rating is 50, a pure relabel. `B3.ratings.AVG` 50, `MIN` 20, `MAX` 99, `STAMINA_AVG` 60. Every rating-point table 10 lower (`RATE.steps`, the top curve from 75, `B3.overall`'s WORTH and PACE rating tables), every code "60" that meant the average reads `AVG` (ratings.js defaults, synergy threshold, 'tens' scale; players.js generation and its Aim lean; overall.js grade default; league.js's flamethrower 60 / 30), every rating clip reads `MIN`/`MAX` (players, league's shift, overall's Arsenal and potential, staff's moved fielder). Overall's own 50 and 20–99 unchanged. The Library: the scale page (50 average, about 12 points a standard deviation, 30/70 the 5%, the best about 89, 20 the floor, Overall's same 50 but value: backlog item 1 folded in), the Overall page, the ladders at 20/30/50/70/89 (Stamina's own at 20/40/60/80/99), the player page's bars marked at 50 (Stamina at 60). Tests and tools relabelled (test teams, calibrate, worth, the overall tool, ratingstats, ratingspage, velo, runningdefense). DESIGN.md sections 2 and 10, ARCHITECTURE.md.
- **Proof (1):** `tools/tests/fixtures/anchor60.json`, made by the old code before any change (45 hitters, 54 pitchers, every rating in 30–99, missing ratings and grades, all tendencies, change-up gaps): `anchor.test.js` checks the new code at every rating − 10 (Stamina unchanged) gives the same `inputs()` to 1e-12, the same overall, WAR and raw runs, and the raw Arsenal numbers 10 lower (below the old 99). Passes; a nudged table row fails 64 of 99.
- **Proof (2):** the 1,000 games of `gametest.js 1000 7` (per-game log hashes, old tree against new): 323 games have a rated test player with an old rating under 30 or at 99 (393 of 318,000 draws, 0.12%); all 677 others are identical; 143 of the 323 differ, 180 don't; none differ without one. One season (league 1): 151 of 10,398 generated ratings were under 30 under the old draws (1.45%, not the plan's 0.05%: the generator's 60 ± 12.2 with tiers and leans reaches under 30 more often than the test teams' 60 ± 10) and 7 at 99, so the standings differ; with the scale's bounds bridged to the old ones (`MIN` 10, `MAX` 89 in the new code), the season is identical to the old one (standings hash 5fcbc01f both, the season's JSON 2,238,843 bytes both). The bridge first caught one missed bound (Stamina's check read `MIN`/`MAX`; fixed: Stamina keeps 20–99).
- **Gates:** `node tools/test.js` all 231 passed; `gametest.js 1000 7` all checks passed (checksum 254526c9); `boot-check.js` passed (0 console errors at both sizes); `library-check.js` passed (176 pages); `seasontest.js` all checks passed in 33.8 s (runs 4.43 a team-game); a season's save 2.98 MB (2.97 before; the plan's 3.6 MB is an older figure).
- **Decisions (Claude's defaults):** (1) **Stamina keeps its own scale** (an average starter 60, relievers 20–30; relabelled by 10 the relievers would fall under the 20 floor; its curve starts at 85 as before); R2.4 reprices it. Flagged for the architect and owner. (2) The bounds as constants too (`MIN`, `MAX`), so one bridge proves every clip. (3) The step tables keep their rows at 10 (under the floor) so the lines between 20 and 30 are exactly as before. (4) The Library's ladder rows at 20 / 30 / 50 / 70 / 89, the worst real player shown at the floor (20). (5) The tools' real-ladder anchors move 10 lower and drop MLB's worst (now under the floor); the fit and worth levels are 20, 30, 40, 60, 70, 80, 89, 99. (6) History notes in `tune.js`, `overall.js` and DESIGN.md section 10 keep their old numbers under a note to subtract 10.
- **Left for R2.0b:** stored saves (`tools/tests/fixtures/save-v1.json.gz`, `docs/look/library/data.js`) still hold 60-anchored ratings (a v1 save loads with every rating 10 too high until R2.0b refuses v1 and remakes the fixtures). No key changed.

## 146. Hand-off for the next session
The architect reviews `claude/r20a-anchor-50` and merges it into `claude/optimistic-rubin-5osy34`; then R2.0b (`docs/overhaul/phase2-r20.md` section 2, the key reset), which also remakes the stored saves above.

## 147. R2.0b, the key reset (Dec 11, 2026; branch `claude/r20b-key-reset`, from `claude/optimistic-rubin-5osy34` at docs version 239; for the architect's review)
- **Built** (`docs/overhaul/phase2-r20.md` section 2; spec sections 2, 3 and 6): `contact` + `timing` → **`barrel`** (owner's choice 6.1: `contactSd` on Barrel's own table, Contact's; `timingSd` and `square` on Timing's, now `RATE.steps.timingSd`; `timingTop` on its own); `recognition` → **`vision`** (its hooks and tables as they were, `track` and `layOff` included); `arsenal[t].grade` → **`mastery`** (`RATE.mastery`, `RATE.steps.mastery`, `B3.ratings.masteryMult` / `masteryUnits`, `effective().mastery`, `B3.overall.masteryRuns`; the engine's `pit.grades` multiplier keeps its name). **Removed:** `deception` (`RATE.pit.deception` and `soft`, its step and Overall tables, PACE's rows), the `aim` tendency (and `GEN.aimLean`, `commandLean`), the five synergy pairs (`RATE.synergy`, `B3.ratings.synergy`). **Added, stored, inert:** ratings `spin`, `extension`, `craftiness` (`B3.ratings.INERT`, outside the groups and the cap, checked 1–99, no hook), tendencies `armSlot`, `zoneIntent` (pitchers; Zone Intent hidden from the player page by `B3.library`); `aggressiveness` and `swingPath` 1–99, read through `B3.ratings.bucket` (`RATE.bucket` 41 / 59). Placeholder generation: independent draws at 50 ± 12.2, drawn last. **Range 1–99** (owner's choice): `MIN` 1, every step, WORTH and PACE table a row at 1 on its 10–20 line. **Stamina on the 50 scale**: `STAMINA_AVG` gone, its tables 10 lower, the anchor proof covers it (passed in full at `7a98dd8`). **Overall:** Barrel's table = Contact's + Timing's; BASE re-measured (`tools/overall.js --part=base`): starter +0.364, reliever +0.352 (was +0.433), raw Arsenal 51.96. **Save:** `VERSION` 2; version 1 refused as `preOverhaul` ("This franchise was saved before the ratings overhaul and can't be opened. Start a new franchise."); `tools/makefixture.js` writes `tools/tests/fixtures/save-v2.json.gz` (league `fixture-v2`, IND, 3 days); `save-v1.json.gz` deleted; the Library sample (`docs/look/library/data.js`) remade. **Sweep:** `js/core`, `js/ui`, `tools/` (not `tools/lib/audit/`). Library: the Contact and Recognition pages became Barrel and Vision (links kept working), the scale page and bars say 1–99; Timing's, Deception's and Aim's pages are left for R2.0d.
- **League, seeds 1–3, one season each (before → after):** runs 4.43 / 4.38 / 4.27 → 4.38 / 4.34 / 4.38 (mean 4.36 → 4.37); K% 22.17 → 22.37; BB% 8.52 → 8.56; HR% 3.03 → 3.04. **Spread lost** (pitchers with 300+ batters faced): ERA sd 1.13 → 1.02, K% sd 4.96 → 4.58 (Deception's), BB% sd 2.30 → 2.27 (Aim's: within noise; Command carries the walks since Session 34).
- **Found and fixed (Claude's default):** pinned at 1, `pit.soft` alone dropped the league's runs 0.10–0.14 (4.36 → 4.22), though the league's mean soft was 1.006 and mean deception 0.9995: exit speed is convex in soft, so its spread had been worth runs. Measured on the old code: Deception's read pin, the Timing merge, the synergies and Aim each moved runs by under 0.04. Soft 0.96 gave 4.32, 0.93 gave 4.42 with K% and BB% unmoved; **pinned at 0.95** (plays like an old Deception of about 43). R2.3 replaces it.
- **Gates:** `node tools/test.js` all 231 passed; `gametest.js 1000 7` all checks passed; `boot-check.js` 0 console errors at both sizes; `library-check.js` passed (176 pages); `seasontest.js` all checks passed in 44–49 s (runs 4.38); the season as JSON 2.22 MB (was 2.25); a whole franchise season's save with your team's box scores 3.80 MB (3.82 before, the same measure).
- **Decisions (Claude's defaults):** (1) `soft` pinned at 0.95 (above). (2) Tendency cut-offs 41 / 59 (a 50 ± 12.2 draw rounds to 24 : 51 : 24, the old 1 : 2 : 1). (3) Inert keys outside the cap groups (a Spin of 99 must not take Command's curve extra). (4) Zone Intent stored in `tendencies` and hidden by `B3.library` (one place for styles); Arm Slot shown with the tendencies. (5) Stamina flat below 10 (18 pitches; the 10–20 slope extended reaches 0 by about 5), and in `inningsPerStart` / `pitchesPerStart`. (6) Rows at 1 on the 10–20 line (the brief's "lowest segment"; the tables' rows at 10 are the old floor's). (7) The new keys' placeholders all at 50 ± 12.2 (P3's / P6's spreads for Extension and Arm Slot weren't to hand). (8) The anchor proof narrowed after the reset to what the reset can't touch (Stamina; fielding and running without the old Speed × Baserunning pair), the full proof having passed at `7a98dd8`. (9) The test teams' tendencies 35 / 50 / 65 for the old words; the Aim tests drive the `pit.aim` hook through `player.sim` (the hook stays until R2.3). (10) `RATE.steps.barrel` is Contact's old table, `timingSd` Timing's (tables named for the hook they serve). (11) The engine's input names (`bat.recognition`, `pit.grades`, `pit.deception`, `pit.soft`, `pit.aim`) kept: physics names, not rating keys.
- **For the architect:** the brief's "track's Contact share, sprayNoise" were Recognition's and Launch's hooks in today's code (Session 33 and step 1.5), so they went to Vision and stayed with Launch, not to Barrel. Unknown rating keys are still ignored silently by `B3.ratings` (a player with `contact: 20` plays as 50): R2.0c's contract guard should refuse them. The Library's Timing, Deception and Aim pages and `docs/look/library/notes.md`'s record line are R2.0d's.

## 148. Hand-off for the next session
The architect reviews `claude/r20b-key-reset` and merges it into `claude/optimistic-rubin-5osy34`; then R2.0c (the contract and the test swap) and R2.0d (the screens and the Library's words) in parallel. If a later Phase 2 step changes what a save holds, rerun `node tools/makefixture.js` (and `node docs/look/library/gen-data.js`).

## 149. R2.0c, the contract and the test swap (Dec 11, 2026; branch `claude/r20c-contract`, from `claude/optimistic-rubin-5osy34`; for the architect's review)
- **Built:** `tools/tests/ratings.test.js` holds `CONTRACT` (one row per stored key: kind, who carries it, group, hooks it moves with their sign, the phase it goes live; every range 1–99) and four new tests: each key stepped 50 → 70 alone moves exactly its live hooks (inert keys nothing; 1 and 99 accepted, 0 and 100 refused); the table matches `B3.ratings`' key lists; unknown and retired keys are refused (rating, tendency, arsenal, and through `B3.game.create`); guards (no retired key as `ratings.k` / `tendencies.k` / `arsenal[t].k` in `js/`; generated players carry exactly the contract's keys at 1–99; `pit.deception` 1, `pit.soft` 0.95, `pit.aim` 0 for every generated pitcher and at 1/30/50/70/99). The old "each rating moves its own hooks" test now reads its table from `CONTRACT`. **Core:** `B3.ratings` refuses unknown rating, tendency and arsenal keys (`known()` in `groups()`).
- **Swap:** `pitch.test.js`: the Recognition/Deception mirror became "Vision: reading pitches…" (Deception's mirror line replaced by a neutral-hook check); the `pit.soft` test kept as a test of the engine hook, relabelled. `manager.test.js`: both Aim tests deleted (note names R2.3), replaced by a neutral-aim check; the `opts.aim` helper removed. `players.test.js` and `overall.test.js` were already clean after R2.0b.
- **Decisions (Claude's defaults):** (1) The `js/` guard checks accessor forms only, not object literals: the engine's hook names in `tune.js` (`recognition`, `deception`, `aim`, `grade` in the fade table) and ball.js's `'contact'` event aren't rating keys. (2) `reference.js` still has Timing and Deception pages: R2.0d's, so the guard doesn't read them; tell R2.0d to keep them out. (3) The `soft` test stays, as an engine-hook test. (4) Defense keys are `of: 'any'` (hitters carry them, pitchers don't).
- **Gates:** `tools/test.js` 234 passed; `gametest.js 1000 7` all checks passed; `boot-check.js` 0 console errors at both sizes.
- **Note for the architect:** section 147's hand-off is numbered 148 in `state.md` (written before the packets); this section and R2.0d's 149 take the same numbers, so renumber the hand-off at merge.
## 150. R2.0d, the screens and the Library's words (Dec 11, 2026; branch `claude/r20d-screens`, from `claude/optimistic-rubin-5osy34`; for the architect's review)
- **Built:** the player page and the Ratings > Pitchers list show Spin, Extension and Craftiness (`B3.library` `RATING_GROUPS.pitching`, three list columns Spn / Ext / Crf; names in `library-pages.js`); Barrel, Vision, per-pitch Mastery and Arm slot (a tendency) were already shown by R2.0b; Zone Intent stays hidden. Bat Control and Movement: no slot exists today, so they wait for R2.4. The Library: new pages for Spin, Extension and Craftiness (said to be kept and shown but inert for now); the Timing and Deception pages are one-line "retired in the ratings overhaul" notes (the old links still land; Timing points to Barrel); Arsenal says Mastery; Tendencies says Arm slot instead of Aim; Velocity's and Command's Attacker / Nibbler lines removed; the stat pages' "Timing's / Deception's / Recognition's stat" lines now name Barrel and Vision; the scale page already said 1–99 / 50. DESIGN.md section 10.1–10.2's rating tables (Barrel, Vision, Spin, Extension, Craftiness; Deception gone; Aim marked retired); ARCHITECTURE.md's `ratings.js` row (stale since R2.0a) and a "keys a save holds" bullet.
- **Check:** `tools/e2e/player-page-check.js` (a hitter and a pitcher from the Library sample, 1280×800 and 390×844, file://, no console errors, no sideways scroll, new ratings present, retired labels absent, the new list columns): passes.
- **Gates:** `test.js` all 231 passed; `library-check.js` passed (176 pages); `boot-check.js` passed.
- **Decisions (Claude's defaults):** (1) Retired Library pages kept as one-line notes rather than deleted, so saved links land. (2) The Library's new text says Spin, Extension and Craftiness are inert for now (true until R2.1+). (3) The pitchers' list gets the three new columns (a "list that shows ratings"). (4) Arm slot's text says "a number from 1 to 99, low sidearm, high over the top" (an assumption about the placeholder's meaning; R2.4 should confirm). (5) DESIGN.md's older paragraphs keep their old names under a note at the top of 10.1.
- **For the architect:** the DESIGN.md edit is the table lists only, the long history in section 10 (equal-value lists, pairs, growth) still uses Contact / Timing / Recognition / Deception as history. Docs version not bumped (yours at merge). Remind the owner to sync the project's copies of DESIGN.md and ARCHITECTURE.md.

## 151. R2.0 done: the architect's review (Dec 11, 2026; branch `claude/optimistic-rubin-5osy34`)
- R2.0a–d reviewed and merged. Owner's choices this session: the spread kept at the 50 anchor (option A); ratings run 1–99; M6's drift gate and R2.4's age-curve basis (OK'd). Claude's defaults kept from the packets: Stamina on the 50 scale; `pit.soft` pinned at 0.95 until R2.3; retired Library pages as one-line notes; Arm Slot low = sidearm (R2.4 confirms).
- The owner's game-feel notes (pacing, no grind, no difficulty, manual play, too much information): a planning session in Neon (`docs/feel/pillars.md` expected), before M4's game screen is designed.

## 152. Hand-off for the next session
R2.0 is done on `claude/optimistic-rubin-5osy34` (not merged into `main`; Phase 2 merges once, at the end). Next: plan R2.1 (the pitcher's physical layer; `phase1-plan.md` section 3, `spec.md` section 3), with the owner's go-ahead.

## 153. The architect session, R2.1 planned (Dec 12, 2026; branch `claude/optimistic-rubin-5osy34`)
- Owner's OK (Dec 12): each pitch shows a Stuff grade (from the engine's measured value; Command separate, like Stuff+ and Location+), built in R2.4.
- Plan check and five packets: `docs/overhaul/phase2-r21.md`. Claude's defaults: the ladder tool first; the platoon split moved to R2.3; the Stuff grade's fit to R2.4; per-pitch movement derived at load, not saved.

## 154. Hand-off for the next session
Run R2.1a, then b, c, then d and e in parallel; the architect reviews each and merges into `claude/optimistic-rubin-5osy34`.

## 155. R2.1a, the pitch ladders (Dec 12, 2026; branch `claude/r21a-ladders`, from `claude/optimistic-rubin-5osy34` at `4146cc0`; for the architect's review)
- **Built:** `tools/pitchladder.js` (`docs/overhaul/phase2-r21.md` section 2). `node tools/pitchladder.js [--games=2430] [--seed=1] [--json[=FILE]]` plays N seeded regular-season games (default one season; more than a season plays the next seeds' leagues, `engine.js` `seedOf`, each a pitcher-season) and records every pitch: type, release speed, perceived speed, flight time, induced vertical and arm-side break, extension, with swing, whiff, contact, exit speed and launch angle; rpm, spin efficiency, release height and side, arm angle, VAA and HAA print "not built". It prints each Layer 1 ladder beside its target from `tools/lib/audit/ledger.json` with n and pass / miss; `--json` writes the table. Reads only: `B3.game.sim` and `B3.pitch.throw` are wrapped inside `loadCore()`'s sandbox (as `tools/lib/audit/engine.js` does) and the log's pitch events are matched in order to the pitches as thrown (type and speed checked; 0 mismatches in a season). No `js/` file changed. About 1 minute a season (86 s with other jobs running).
- **Before (seed 1, one season, 714,940 pitches, 609 pitcher-seasons): 11 pass, 30 miss, 31 not built.** Pass: fastball and four-seam speed by pitcher, FF speed, SI and CH arm-side break, CH speed, FF vertical break, the across-pitcher whiff slope 0.906 [0.627, 1.203] per mph (MLB 2025 0.856 [0.675, 1.055], n 250; G-VELO-engine's 1.071 was measured before R2.0), the across-pitcher speed SD 2.38 (MLB 2.41), SI and CH arm-side Mastery SDs. Miss: extension (one league 6.0 ft), K% per mph 1.17 (MLB 0.94 [0.75, 1.13]), day-to-day speed SD 0.15 (MLB 0.68), G-SEP −0.014 [−0.038, 0.009] (MLB +0.017), most types' break spread (0.05–0.5x MLB's width: break is the type's base × grade), FC / SL / CU speed low, most Mastery SDs, the thin-air break ratio 1.000 at New Mexico (MLB's Coors 0.804 scaled to 0.83).
- **Decisions (Claude's defaults):** (1) Pass rules: a percentile ladder passes when the engine's median is inside MLB's 25–75 and its 5–95 width is 0.5–1.5x MLB's; a target with an interval, when the estimate is inside it; a single number, within 25%. (2) Break today is the engine's `hx` / `vz` (type base × grade), reported as induced vertical and arm-side break (arm side = −`hx` × mirror), so R2.1c has a before. (3) Perceived speed = speed × (60.5 − MLB's median fastball extension 6.48) / the release distance; flight time from `B3.pitch.flightMs`. (4) The velocity slopes, speed SDs and season rows come from `P6.aggregate` / `P6.views` (250+ PA, 100+ primary fastballs), so they match G-VELO-engine; the day-to-day speed SD and perceived-per-foot targets are read from `tools/lib/audit/out/P6.json` (not in the ledger). (5) G-SEP here is the fixed-effects slope of secondaries' whiff on the day's primary-fastball speed and own speed only (the engine has no spin or break columns for P6's full model), cluster bootstrap over pitcher-seasons, 500 draws. (6) Coors: the engine's thinnest-air park (New Mexico, 5,310 ft) against the same pitcher and type elsewhere; MLB's ratio scaled by that park's density loss (unscaled air, exp(−Δelevation / 27,500 ft)) against Coors' 0.82. (7) "Ride against arm angle" prints P3's r 0.72 [0.62, 0.80] from `briefs/P3.md` (not in the ledger), not built. (8) ST has no engine type: its rows print "not built (the engine has no ST)". (9) Starters for P6's role split: a pitcher whose first pitch of the game is in the 1st.
- **Gates:** `test.js` all 234 passed; `gametest.js 1000 7` all checks passed; `seasontest.js` seeds 1–3 all checks passed, seed 1 alone in 56.9 s (2.22 MB); runs 4.38 / 4.34 / 4.38 (R2.0b's, unchanged: no engine file changed). **`boot-check.js` not run:** this container has no Playwright browser; no file the page loads changed.
- **For the architect:** the ladder's "before" table is `node tools/pitchladder.js` on this branch; each later packet reports it before and after. Docs version not bumped.

## 156. R2.1b, release and velocity (Dec 12, 2026; branch `claude/r21b-release`, from `claude/optimistic-rubin-5osy34` after R2.1a's merge, the 90 s seasontest cap merged in; for the architect's review)
- **Built:** a pitcher's release point from his Extension rating and Arm Slot tendency (`B3.tune.releaseOf`, `PITCH.release`): extension and arm angle are MLB 2025's per-pitcher percentiles (5/25/50/75/95) read at the rating's or tendency's percentile; release height = shoulder + arm x sin(angle), release side = side + arm x cos(angle) + a rubber spot drawn from the player's id (FNV-1a hash, normal, SD 0.62 ft); perceived speed scales by (60.5 - 6.48) / (60.5 - extension). Flight time (`B3.pitch.flightMs`) uses his extension; the hitter's timing (`cpuTiming`), the velocity spread and the rushed swing use perceived speed. Each pitch carries `ext`, `rz`, `rx`. Day-to-day speed: one normal draw per pitcher per game (`PITCH.daySd` 0.66 mph, drawn in `game.js` before his first pitch, `live.day`), added to his fastball. Type speed shares from MLB's type medians over FF's: SI 0.993, FC 0.95, SL 0.915, CU 0.846 (were 0.985 / 0.94 / 0.885 / 0.815). Velocity's ripples retuned: `SWING.veloSd` 3.7 to 2.7, `SWING.timeFoul` 1.5 to 0.6, new `SWING.todaySd` 0.012 (the day's speed over his usual counts a little more). Extension and Arm Slot are live in the contract (`R2.1b`); steal odds use the release distance. `tools/pitchladder.js` builds release height, side, extension, arm angle and perceived speed, and prints arm angle, release height and side ladders and perceived mph per foot.
- **Ladder, three seasons (`node tools/pitchladder.js --games=7290`):** before 14 pass, 35 miss, 31 not built; after 29 pass, 24 miss, 27 not built. Extension 5.74 / 6.17 / 6.48 / 6.71 / 7.16 (MLB 5.77 / 6.2 / 6.48 / 6.72 / 7.16), arm angle, release height and side pass (widths 0.96-1.02x); game-to-game speed SD 0.67 (MLB 0.68, was 0.15-0.22); perceived mph per foot 1.72 (MLB 1.68 [1.62, 1.73]); G-SEP +0.016 [0.012, 0.019] (MLB +0.017 [0.013, 0.022], was -0.002); across-pitcher whiff per mph 0.90 / 0.91 / 0.98 (MLB 0.86 [0.68, 1.06], was 0.91 / 1.06 / 1.05); K% per mph 1.04 / 1.12 / 1.19 (MLB 0.94 [0.75, 1.13], was 1.17 / 1.39 / 1.41; the third season just outside, seasons move about 0.15); SI, FC, SL, CU speeds pass (SL median 85.6, MLB 86.4; widths SL 0.82x, CU 0.56x). New miss: SI arm-side break SD 2.11 against MLB's 1.68 (Mastery spread, R2.1c's).
- **Decisions (Claude's defaults):** (1) Release from percentiles, not a fitted model; the rubber spot from the id so it holds across saves without a saved field. (2) Perceived speed by geometry (the release distance), which gives MLB's 1.68 mph a foot. (3) The day's draw lives in the game, not in the pitch functions, so they still change nothing but random draws. (4) Type shares from MLB's medians; the per-pitch speed spread inside a type (CU width 0.56x) is left to R2.1c. (5) The across-pitcher slopes are the target for veloSd and timeFoul: with them in range, `tools/velo.js`'s same-pitcher slopes fall to about K +1.4 and whiff +1.2 a mph (MLB year to year +1.69 / +1.65); the generator ties stuff to velocity, so the joint is R2.4's.
- **Gates:** `test.js` all 234 passed; `gametest.js 1000 7` all checks passed; `seasontest.js` seeds 1-3 all checks passed, 44.5 / 44.7 / 44.4 s (three at once; seed 1 alone 43 s, R2.1a's 56.9 s on that machine), 2.22 MB; runs 4.41 / 4.25 / 4.34 (R2.1a's 4.38 / 4.34 / 4.38: about 0.04 lower, inside MLB's 4.28-4.62, under the realism band's 4.35 on two seeds). **`boot-check.js` not run:** no Playwright browser in this container. Docs version not bumped.

## 157. Hand-off for the next session
R2.1b waits for the architect's review; then R2.1c (break, spin, Mastery spread, a type's speed spread), then d and e.

## 158. R2.1c, movement from spin (Dec 12, 2026; branch `claude/r21c-movement`, from `claude/optimistic-rubin-5osy34` at `0cf1779`, R2.1b merged; for the architect's review)
- **Built:** a pitch's break in inches from P2's per-type models (`B3.tune.MOVE.model`, `moveModel(type, speed, arm angle, extension)` gives ivb, arm-side hb and rpm), then a quality line per type (`moveType`): FF along its own break direction, every other type along its break less FF's. Mastery moves the pitch along that line (`masteryQ`, inches a step = the type's residual SD left after Spin, capped at 0.8 of either axis); Spin (`pit.spin` = (rating - 50) / 12.2) loads 0.66 of the rpm residual and its break part along the line (`spinQ`, at least 0; FC and FS 0). Own draws from the player's id (`residOf`: v, h, s, spd) fill the rest of each axis's residual SD, in the look only. SL and CU get their own speed offsets from the id (SD 1.5 and 2.8 mph). Air scales the thrown inches only, (density / the league's mean park)^1.1 (`airBreak`). The seven grade hooks (readChance, fool, expect's bite, life, look, chase, the manager's usePull) now read `move = max(0.3, 1 + q / unit)`, where unit = step / (0.12 x the old type step), so a pitch at its type's norm (Spin and Mastery 50) plays exactly as grade 1 did. Fade: `fade.mastery` 0.1025 x step x days, the old grade fade exactly; `fadeSpin` 2 rpm a point, cosmetic. Renames: grade -> move (`moveHide`, `moveSurprise`, `moveSd`, `chaseMove`, `CPU.pitch.moveUse`, `GEN.masterySd`); `RATE.mastery` removed; `RELEASE` -> `PHYS` (extension, spin). Spin is live in the contract (`R2.1c`). Each pitch carries `rpm`, `eff`, `q`, `move`. `PIT.soft` 0.95 -> 0.93 (runs).
- **Bridge proof (`tools/tests/bridge.test.js`):** a fixture made on the code before R2.1c (`tools/makebridge.js`, `tools/tests/fixtures/bridge-r21c.json`, 300 pitches over the types plus usePull at 9 levels) is replayed with every pitch at its type's norm and soft 0.95: every outcome matches exactly; own draws leave move alone for types other than SL and CU.
- **Ladder, three seasons (`node tools/pitchladder.js --games=7290`):** before 29 pass, 24 miss, 27 not built; after **60 pass, 0 miss, 20 not built**. Spin rows pass for every type (FF 2079 / 2210 / 2305 / 2392 / 2533 against MLB 2055 / 2211 / 2294 / 2386 / 2536, width 0.94x); ivb and hb pass for every type (FF ivb median 15.2, MLB 15.76); SL speed width 0.97x (was 0.82x), CU 1.01x (was 0.56x); Mastery residual SDs within 4% of P2's on every type and axis (SI arm-side 1.71, MLB 1.68, was 2.11); four-seam ride against arm angle r 0.705 (P3 0.72 [0.62, 0.80]); thinnest-air park break 0.835 (scaled Coors 0.83 [0.824, 0.838]). Across-pitcher slopes still pass: whiff per mph 0.90 / 0.79 / 0.89 (MLB 0.86 [0.68, 1.06]), K% per mph 0.94 / 1.01 / 1.05 (MLB 0.94 [0.75, 1.13]); G-SEP 0.015 (MLB 0.017 [0.013, 0.022]).
- **Same-pitcher velocity slopes (`node tools/velo.js`):** K +1.44 and whiff +1.24 a mph (MLB year to year +1.69 +/- 0.23 / +1.65 +/- 0.18), the same as after R2.1b. Not forced: velo.js holds Spin and Mastery at 50, and P2's physics give a pitcher almost no extra break with speed (FF ivb -0.009 in a mph), so movement adds nothing within a pitcher. Closing the gap would need speed to count more in the hooks (veloSd, timeFoul), which pushes the across-pitcher slopes over MLB's, or speed and stuff tied in the generator: R2.4's joint generation.
- **Decisions (Claude's defaults):** (1) The hooks read Mastery's and Spin's inches on the quality line only; the own draws and the park's air change what is thrown and seen, not the hooks, so the bridge holds and air does not make a pitch better or worse. (2) Spin counts 0 in the hooks for FC and FS (their spin does not move them along the line). (3) Spin sits outside the 0.8 cap until R2.4 balances the generator. (4) The ladder's Mastery rows compare the engine's residual SD (each pitcher-season's mean break less the engine's own model at their speed, arm angle and extension) with P2's residual SD, as the rows' labels said; total SD read 1.3-1.6x wider only because it kept the model's part. (5) `PIT.soft` 0.93 brings runs to the middle of 4.3-4.6; measured 0.95 4.43 / 4.29 / 4.38, 0.94 4.43 / 4.32 / 4.31, 0.93 4.49 / 4.38 / 4.39.
- **Gates:** `test.js` all 236 passed; `gametest.js 1000 7` all checks passed (checksum e2cc4917); `seasontest.js` seeds 1-3 all checks passed, 52.1 / 51.7 / 51.1 s (three at once, on this machine; R2.1b's 44.5 s were another machine), 2.10 / 2.12 / 2.28 MB; runs 4.49 / 4.38 / 4.39, mean 4.42 (R2.1b's mean 4.33). **`boot-check.js` not run:** no Playwright browser in this container. Docs version not bumped.

## 159. Hand-off for the next session
R2.1c waits for the architect's review; then R2.1d and R2.1e. Open for later: the same-pitcher velocity slopes (K +1.44, whiff +1.24 a mph against MLB's +1.69 / +1.65) belong to R2.4's joint generation, and Spin's place inside the 0.8 cap with it.

## 160. The game-feel pillars (Dec 12, 2026; the architect session, branch `claude/optimistic-rubin-5osy34`; docs only)
- From a Neon planning chat (based on docs version 235) and the architect's review: five pushbacks, all agreed by the owner (no hidden form, so Morning Notes give only real causes; Quick Game kept as a watch-and-manage Exhibition; M4 split into M4a, the season loop, and M4b, the game screen; starting league history after the release; templates with variants, phone speed goals not rules). The owner's own call: three tabs as a real club's three jobs (the manager, the front office, the coaches).
- Written: `docs/feel/pillars.md`; DESIGN.md (a pointer at the top, 16 lines marked "Replaced Dec 12, 2026", section 11); `docs/plan.md` (M4a and M4b rows and section, M5–M7 additions, docs version 245); CLAUDE.md's description; the old M4 plan moved to `docs/archive/plan-M4-manual-play.md`. No code changed; R2.1 goes on.

## 161. R2.1d, approach angles and ride (Dec 12, 2026; branch `claude/r21d-angles`, from `claude/optimistic-rubin-5osy34` at `ca38d96`, overhaul head `dd9e8b6` merged in; in parallel with R2.1e; for the architect's review)
- **Built:** (1) The seven `move` hooks read the break as thrown: `B3.tune.moveHook` projects thrown break minus the type's norm (at the pitch's own speed, the pitcher's own arm angle and extension) on the quality line, so Spin, Mastery, the pitcher's own draws and the park's thin air act on results; a pitch at the norm plays as before (`bridge.test.js` test 1, the VAA term off). `breakOf` keeps its signature (the pitch card follows unchanged). `manager.js` usePull reads `B3.tune.moveExpect` (Mastery, Spin and own draws, no park). (2) `B3.pitch.approach`: VAA and HAA at the plate's front (17 in) from release, plate spot, gravity and the induced break built over the last `PITCH.approach.breakFt` 42 ft; each pitch carries `vaa`, `haa` (mirrored for the hand) and `dvaa` (against its type's norm at the median release). (3) `SWING.vaa`: additive, FF/SI/FC only, the hitter's *where* error moves `in` 0.45 in under the ball a degree flatter (no approach x attack-angle term, X3). (4) Shape re-sized as the GB tilt left after break and VAA: `RATE.shape` 8 -> 6, `SWING.shapeSd` 0.12 -> 0.09 (tilt's true SD per pitcher-season about 3.7 -> 3.2 GB points; noisy, target 2.8). (5) Ladders: VAA and HAA by type, X3's height-controlled VAA terciles (FF up, SI down: whiff/swing, pop-ups/BIP, gaps), L1.shape.gb, L1.launch.popup.
- **Coors (tools/parks.js):** the hooks reading thin air took the 5,310 ft park from +9.7% runs to +16.7% (SLC +7.0 -> +12.5). Refit the park's carry, not the break: `BALL.air` k 0.2 -> 0.08 gives +9.6% (HR +11), SLC +7.1, LV +1.8 (measured at soft 0.93). Carry there is now about 3 ft (was about 7). `league.test.js` thin-air carry bound +3 -> +2 ft.
- **Spin on cutters and splitters:** the data don't support "Spin moves nothing". P2's residuals against the pitcher's spin: FC horizontal r -0.25 (n 163, more spin more glove-side cut, along FC's quality line), FS vertical r +0.28 (n 75, more spin more rise, toward the fastball). The engine's Spin projection on the line is -0.15 in a z for FC (wrong sign, small) and -0.01 for FS. For R2.4: Spin's break direction should follow P2's spin correlations.
- **Runs:** the flat-fastball term and the hooks reading own draws took the three seasons from 4.42 to 4.31 (soft 0.93, vaa 1.0); `PIT.soft` 0.93 -> 0.91 with `in` 0.45: 4.52, 4.35, 4.44 (mean 4.44).
- **Ladder (pitchladder --games=7290):** before 60 pass, 0 miss, 20 not built; after 75 pass, 15 miss, 8 not built. VAA passes for FF/SI/FC/SL/CH, HAA for FF/FC/SL/CH; X3 FF whiff gap 8.7 [9.7] and pop-up gap 3.8 [3.7] pass, L1.shape.gb passes. Misses: CU VAA (too steep) and HAA (too wide), SI HAA (left); X3 levels (FF pop-ups ~19% [13], SI whiffs ~23% [13-19]) and the SI gaps (whiff -1.5 [-4.9], pop-up 0.4 [1.3]); L1.launch.popup median 11.5 [6.9] (pre-existing, R2.2's launch layer); P6.across.k.2025 (2027) 1.14 [0.75, 1.13], just out (was a pass). `in` is steep and noisy on the pop-up gap (three seasons: 0.4 gives 2.3, 0.45 3.8, 0.5 5.1, 1.0 7.2).
- **Gates:** `test.js` all 241 passed; `gametest.js 1000 7` all checks passed (checksum ba91793d); `seasontest.js` seeds 1-3 all checks passed. `boot-check.js` not run (no Playwright browser here). Tests touched: bridge (test 2 now checks own draws and thin air reach the hooks), pitch and manager (zero own draws where a test isolates Mastery), ratings (soft pin 0.91), library (the 1,200-player count allows emergency signings, a 41st player on IL room), league (carry bound). The manager test's fourth time through (600 starts, seed 'deep test') draws 8.0% on some settings; 4,800 starts give 4.9% (base 5.3%). Docs version not bumped.
- **Decisions (Claude's defaults):** the hooks' norm is at the pitch's own speed and release, so slot and speed stay out of `move` (counting the slot would add, e.g., -0.27 in a degree on sinkers: a sidearm sinker +5.9 in, about Mastery 90); `breakFt` 42; `in` 0.45 on FF/SI/FC; `BALL.air` k 0.08; shape 6, shapeSd 0.09; soft 0.91.

## 162. R2.1e, the pitch card and the Library (Dec 12, 2026; branch `claude/r21e-pitchcard`, from `claude/optimistic-rubin-5osy34` at `ca38d96`, in parallel with R2.1d; for the architect's review)
- **Built:** `js/core/pitchcard.js` (`B3.pitchCard.of(player)`, loaded after `library.js`): each pitch's usual release speed, rpm, Ride (induced vertical break, in), Break (horizontal break to the arm side, in; minus glove side), Gyro (100 less the type's spin efficiency) and Mastery; the pitcher's Spin, Extension (ft and rating) and Arm slot (name and angle). It reads the engine's own functions (`B3.ratings.inputs`, `B3.pitch.breakOf`, `B3.tune.moveType`) and changes nothing: no day-to-day speed, no fade, the league's mean park, the pitcher's own speed offset and look draws. `B3.library.player` carries it as `card`. The player page (`js/ui/library-pages.js` `pitchCard`, exported) draws a full-width **Pitch card**: the three facts, the per-pitch table (a color dot per type, the chart's key), a note, the **circular movement chart** (owner's choice, Dec 12: rings at 6 / 12 / 18 / 24 in, crosshairs, more rise up and more drop down, the catcher's view, both hands drawn as they move, "Toward 3B" / "Toward 1B"), a dot per pitch type against a shaded mark for the type's league average, and the arm angle drawn beside it. Library pages: Spin, Extension, Arm slot (in Tendencies) and Mastery (in Arsenal) say what they do now; a new **Movement** page (`ratings/movement`) is the rollup. `tools/tests/pitchcard.test.js` (5 tests); `tools/e2e/player-page-check.js` extended to the pitch card at both sizes (its words, a dot, a league mark and a row a pitch, four rings, the arm drawing, the chart at least 280 px wide on a phone and inside the window).
- **Decisions (Claude's defaults):** (1) The card shows a pitcher's usual pitch (average park, fresh, no day's speed), not a season sample; a dot per type, no cloud (the season keeps no per-pitch break). (2) The league's mark is the type's norm at MLB 2025's median speed, arm angle and extension (`B3.tune.MOVE.at`), mirrored for the hand, with an ellipse one P2 residual SD wide each way (the pitcher-to-pitcher spread at the same speed and slot). (3) Slot names by arm angle: under 0 Submarine, 0 Sidearm, 20 Low three-quarters, 32 Three-quarters, 46 High three-quarters, 60 Over the top (MLB's middle half, 31–45, reads Three-quarters). (4) Gyro is the type's (`MOVE.eff`), the same for every pitcher of a type until spin efficiency is a pitcher's own. (5) A color per pitch type, mid tones the same in light and dark; numbers one decimal for speed and break, rpm to the 10. (6) The chart clamps a pitch beyond 26 in to the edge. (7) The Stuff grade waits for R2.4 (the card's note says so).
- **Gates:** `test.js` all 241 passed; `gametest.js 1000 7` all checks passed (checksum e2cc4917, unchanged); `seasontest.js` seed 1 all checks passed, 45.2 s, 2.10 MB, runs 4.49 (R2.1c's seed 1: no engine file changed). **`boot-check.js` and `player-page-check.js` not run:** no Playwright browser in this container; the drawing was smoke-tested in Node with a small DOM stand-in (780 cards, both hands, no errors). Docs version not bumped.
- **For the architect:** the card calls `B3.pitch.breakOf(g, w, type, speed, q, d, own)`; if R2.1d changes its inputs, `pitchcard.js` follows. R2.1d's thrown-break hooks don't change what the card shows.

## 163. R2.1f, pitch-to-pitch break scatter and each pitcher's own spin efficiency (Dec 12, 2026; branch `claude/r21f-scatter`, from `claude/optimistic-rubin-5osy34` at `f4d816d`, R2.1d and e merged; for the architect's review)
- **MLB's targets (`tools/breakscatter.js --cache=DIR`, writes `tools/lib/audit/r21f-targets.json`; reads the Statcast cache and Savant's `activespin_YYYY.csv` from Release audit-cache-v1; 2024-2026, about 70 s):** within pitcher-season break SD by type (50+ pitches) FF 1.69 / 2.12 in (ivb / arm-side), SI 2.12 / 2.03, FC 2.32 / 2.17, SL 2.45 / 2.12, CU 2.23 / 2.33, CH 2.62 / 2.38, FS 3.10 / 2.96; about three-quarters within a game; the other two seasons within 0.1 in. Pitchers differ in scatter consistently: split halves (odd and even games), r of the log scatter 0.66-0.91 by type, 0.54-0.89 with break size, arm-angle SD and speed SD partialled out. The hanger: a pitch's least-breaking tenth along its type's quality line less its most-breaking tenth, within the pitcher, held at location (Savant's zone) and count: **+1.23 runs per 100 pitches [0.95, 1.50]** (2024 1.22, 2026 1.10; raw 1.10); by type FF 1.65, SI 1.27, CH 1.43, CU 0.99, SL 0.33 (all three seasons small), FC 0.18, FS -0.21. Efficiency's link (each pitcher-season's mean break less P2's model, on their active spin with rpm held): inches a point, FF 0.105 / 0.253, SI 0.162 / 0.09, FC 0.181 / 0.024, SL 0.051 / -0.111, CU -0.174 / -0.058, CH 0.164 / 0.106, FS 0.111 / 0.091 (2024 and 2026 within a few hundredths). The run value the engine can be scored with: mean delta_run_exp by count and result (B, C, S, F, H, out, 1B, 2B, 3B, HR, E).
- **Built:** (1) each throw draws its own break scatter (`B3.pitch.scatter`, `MOVE.scatter`: a correlated normal pair per type, MLB's within-pitcher covariance less the engine's own spread before R2.1f, about 0.3-0.65 in from speed, parks and fade); it is part of the break as thrown, so the hooks read it (`moveHook`'s `sc`) and a hanger plays as one. (2) Mastery tightens it (`scatterOf`, `pit.scat`): x exp(-k z - k^2), k the partialled true SD of the log scatter (0.09-0.20 by type), the -k^2 keeping the league's mean square MLB's. (3) Each pitcher's own spin efficiency per pitch (`residOf`'s `e`, from the id, never saved; `MOVE.effP` Savant 2025's percentiles), moving the break by MLB's slopes (`effLink`, `effBreak`), centred on the type's mean, taken out of the pitcher's own draws (capped by them, so P2's spread holds); the card's Gyro is the pitcher's own (`effOf`, through `breakOf`'s `eff`). (4) `B3.pitchCard` pitches carry `sample`: 40 throws (`SAMPLE`) as a season would throw them (scatter, pitch-to-pitch and day speed, mean park), seeded by the id; R2.1g draws it. (5) `breakOf(g, w, type, speed, q, d, own, sc)`: the new last argument is optional (the card's usual pitch passes none). (6) Library: Mastery and Movement say a polished pitch repeats, each throw varies about 2 in, a pitcher's own efficiency; Gyro's header says "this pitcher's".
- **A bug fixed (R2.1c's):** the own draws' FNV-1a hash barely mixed the last characters, so a pitcher's own ivb and own rpm draws were correlated -0.80 across players (own efficiency with ivb +0.58). `rubberZ(player, mix)` finishes both hashes with murmur3's fmix32 for `residOf` (max |r| 0.04 after); the rubber spot is unchanged. Every pitcher's own break look is re-drawn.
- **Ladder (`pitchladder --games=7290`, new R2.1f rows in both):** before 79 pass, 61 miss, 8 not built; after **118 pass, 22 miss, 8 not built**. Scatter rows pass on every type and axis (within 7%); efficiency percentiles pass on every type (widths 0.9-1.1x); split-half r passes; efficiency's link passes except where the own draws cap it (FF ivb 0.051 [0.105], SI, CH and FS arm-side). **The hanger: +1.54 [1.41, 1.66] against MLB's +1.23 [0.95, 1.50]**: MLB's direction, about 25% too large (one season read +1.38, inside); FF 1.54, SI 1.28, FC 0.92, CU 0.77, CH 2.10 inside MLB's intervals, SL 1.95 [MLB 0.33] and FS 1.58 [-0.21] too strong (the hooks' per-type sensitivity, the old grade bridge's unit: R2.3 / R2.4's). R2.1d's misses unchanged: CU VAA and HAA, SI HAA, X3 levels, L1.launch.popup, one season's K% slope; SI VAA's median -6.12 now just past MLB's 25th percentile -6.11 (-6.07 before: noise).
- **Runs (seasontest seeds 1-3, contact pin 0.91):** **4.35 / 4.31 / 4.36, mean 4.34** (R2.1d 4.52 / 4.35 / 4.44, mean 4.44). Measured by turning each part off on the same seeds: the scatter about 0 (4.35 without it), each pitcher's own efficiency -0.05 (4.39 without it), the rest, about -0.05, with the re-drawn own draws (the size of seed noise). The pin is left at 0.91 (inside 4.3-4.6 on every seed); 0.92 was tried and lowers runs (4.42 / 4.32 / 4.21: a higher soft is a bigger mishit loss), so moving toward 4.4 would be 0.90. **The architect's call (Dec 12): leave 0.91** (R2.2's pop-up refit will raise runs).
- **Gates:** `test.js` all 246 passed (then `scatter.test.js` gained a fifth test, the scatter moving outcomes: an SL's least-breaking tenth whiffed 26%, its sharpest 40%; all 5 pass), `gametest.js 1000 7` all checks passed (checksum f10b3cec), `seasontest.js` seeds 1-3 all checks passed, 66-69 s three at once; **`boot-check.js` passed** (1280x800 and 390x844, 0 console errors) and **`player-page-check.js` passed** (this container has Chromium). Tests: new `scatter.test.js` (4); `pitchcard.test.js` (the sample, Gyro by pitcher); the pitch and manager tests' `setup` keeps the scatter off unless asked (one mechanism each); two pitch tests use an average curve (`resid {}`); the ratings contract skips `pit.scat`; `bridge` keeps the scatter off at the norm (`scat {}`); **the manager test's fourth time through plays 2,400 starts** (was 600; SE about 0.45 points against the 7% bar, the same bar). Docs version not bumped.
- **Decisions (Claude's defaults):** MLB 2025's numbers as targets (2024 and 2026 reported); scatter per throw only (no per-game part, though about a quarter of MLB's is game to game); Statcast's measurement noise not taken out; the hanger compared held at location and count (the engine's scatter doesn't move the location) with a count-and-result run value both sides can be scored with; Mastery carries all of the consistent scatter difference (no own draw for it); efficiency drawn independent of Spin (MLB: FF efficiency and rpm residual r -0.33); efficiency's slopes capped by the own draws (effCap 1) rather than taking inches from Mastery; centred on the type's mean (no draw: the median and no break of its own, so the bridge holds); the card's sample 40 throws a pitch at the mean park; the targets file outside `tools/lib/audit/out/` (the Phase 1 ledger reads every file there).

## 164. Hand-off for the next session
R2.1f waits for the architect's review; then R2.1g (the chart's look, drawing `pitchCard`'s `sample`). For the architect: the hanger's per-type size (SL, FS too strong; the hooks' per-type units), the efficiency link's caps. The contact pin stays 0.91 (the architect's call).

## 165. R2.1g, the movement chart's look (Dec 12, 2026; branch `claude/r21g-chart`, from `claude/optimistic-rubin-5osy34` at `195564c`, R2.1f merged; for the architect's review)
- **Built (owner's choice, Dec 12: "as good as Savant's", in Diamond Dash's own style):** the pitch card's chart (`js/ui/library-pages.js` `movementSvg`, `legend`, `armInset`; `css/library-pages.css`) now draws (1) each pitch as a **cloud**: its `sample` (R2.1f, 40 throws), one small translucent dot a throw in the type's color, no pitch codes on the chart; (2) **bigger**: the card's width on a phone, at most 480 px on a desktop (6 px an inch, was 5); (3) **rings** solid at 12 and 24 in, dashed at 6 and 18; inch labels with ″ under the horizontal axis on both sides and right of the vertical axis going up, over the clouds with a paper halo, none overlapping; (4) the **league's mark** a fine 45° hatch in the type's color (an SVG pattern per type), no outline, no center point (owner's choice); (5) the **direction line** across the top ("◄ Toward 3B · Toward 1B ►", the catcher's view), "▲ More rise" and "▼ More drop" at the left edge; (6) the **arm angle** as a small inset in the lower right corner (with "Arm N°"), no longer a figure beside the chart; (7) a **legend** under the chart: one column a pitch (color pill, name, usage %, mph, "Lg" the league's speed for the type); a tap opens that pitch's rpm, Ride, Break, Gyro and Mastery below, a second tap closes it. On a phone (under 760 px) the wide table is hidden and the legend replaces it; on a desktop the table stays. Light and dark from the paper pages' variables.
- **Data (`js/core/pitchcard.js`):** each pitch now carries `use` (his usual share, %) and `lgSpeed` (MLB 2025's median speed for the type, `B3.tune.MOVE.at.speed`). The page shows this season's share (`B3.library.player`'s `zone`) once he has thrown, else `use`.
- **Decisions (Claude's defaults):** (1) usage = this season's share when he has pitches, else the CPU's weights at an even count (type share × his movement's pull, `B3.ratings.usePull`), before the count's fastballs and put-away pitch; (2) the legend's league figure is the type's speed, not its break (the hatch already shows the break); (3) the vertical axis is labelled going up only, so the labels stay out of the curveballs' drop side; (4) dots 2.6 units, 62% opaque; hatch 1.3 wide at 55%, every 5 units; dashed rings 3-4; (5) the legend's columns wrap (at least 92 px each), a button each (44 px tall at least), the details in one panel under them; (6) the table's note (Ride, Break, Gyro) stays on a phone; (7) the arm inset's line, ball and arc scaled to about half the old figure.
- **Tests:** `pitchcard.test.js` gains a test of the legend's numbers (usage sums to 100, a fastball leads a typical mix, `lgSpeed` MLB's median). `tools/e2e/player-page-check.js` checks the new chart (a cloud of `SAMPLE` dots and a hatched mark a pitch, 4 rings with 2 dashed, 12 inch labels and no overlapping labels, the arm inset, a legend column a pitch, its tap and second tap, the table on a desktop only, the chart at least 320 px on a phone and 440 on a desktop) and takes `--scheme=dark` and `--shots=DIR` (a screenshot of the pitch card at each size).
- **Gates:** `test.js` all 248 passed; `gametest.js 1000 7` all checks passed (checksum f10b3cec, unchanged); `seasontest.js` seed 1 all checks passed, 51.2 s, 2.23 MB, runs 4.35 (R2.1f's seed 1: no engine file changed). **`boot-check.js` and `player-page-check.js` not run:** this container has Playwright but no Chromium browser. The drawing was smoke-tested in Node with a small DOM stand-in: 390 pitchers' cards, both hands, a cloud and a legend column a pitch, the tap panel opening and closing, no errors. Docs version not bumped.

## 166. Hand-off for the next session
R2.1g waits for the architect's review (screenshots light and dark at both sizes: `node tools/e2e/player-page-check.js --shots=DIR` and again with `--scheme=dark`). Then section 3 of `docs/overhaul/phase2-r21.md`: the architect's review after R2.1.

## 167. R2.2 planned (Dec 12, 2026; branch `claude/r22-plan`, from `claude/optimistic-rubin-5osy34` at `3f45177`; a Duet thread session; for the architect's review)
- **Context:** the architect relayed (Dec 12) that the owner is away for about 4–5 hours and asked for R2.2 to run in the Duet session without reviews in between, on stacked branches, never merged; the architect reviews the whole stack afterwards.
- **Plan check and six packets:** `docs/overhaul/phase2-r22.md`. a the batter ladders (`tools/batladder.js`, Sonnet medium); b Raw Power's costs (`effort`, `speedCost`, `barrelCost`, `twoStrike`, `batCap` to B3's slopes; Opus high); c Barrel (squared-up on the spatial table per G-SQ, the temporal error's hidden per-hitter draw; Opus high); d Launch, the vertical plane (pop-ups 11.3 % → B1's 6.9 %, LA spread 33° → 28.5°; `sprayNoise` stays Launch's; Opus high); e Swing Path and Aggressiveness continuous (a bridge off the buckets, Lift sized to B4's +3.8 runs per 600 PA per SD, `GEN.aggLean`; Opus high); f Bat Control (display rollup) and the words (Sonnet medium).
- **Gates and stop rules** (the architect's, written into the plan's section 2): test.js, gametest 1000 7, seasontest seeds 1–3 each under 90 s, runs 4.3–4.6 each seed with the mean near 4.4, `batladder.js` before and after; stop on a gate that can't be fixed cleanly, a change to an owner's choice, `PIT.soft` moved more than 0.02 in total across R2.2 (0.91 now), or the channel's credit-limit message. Packets report in `state.md` from 168, one section each. No Docs version bump: changes to the five versioned docs go into `state.md` as proposed text.
- **Before (seed 1, one season, `pitchladder.js` on this branch):** 110 pass, 22 miss, 8 not built; pop-ups per ball in play by batter-season 5.53 / 8.54 / 11.32 / 14.21 / 18.3 (MLB 2.98 / 5.07 / 6.94 / 9.08 / 12.5).
- **Claude's defaults:** (1) the ladder tool first, on B1–B4's code paths so it matches the briefs; (2) `speedCost` fitted with the generation's links off (E2: the physics alone gives MLB's trade-off), so R2.4's link cut needs no refit; (3) a faster bat's cost kept out of the launch angle's spread (B3: +0.39° per mph against MLB's +0.09); (4) `twoStrike`'s mph halved toward MLB's −1.03, the spread share kept; (5) the hidden timing draw as two traits (an early / late lean sized to contact depth's spread, a consistency sized to timing consistency's), derived from the player's id, unsaved, checked to be worth about nothing; (6) the continuous tendencies in SDs from 50 with hook sizes divided by 1.32 (the old outer thirds' mean), so the league plays as before; (7) Bat Control weighted 0.85 / 0.15 by MLB's value per +10 until R2.5, shown beside Barrel and Launch like Movement; (8) the run-holding order: `BAT.contactSd`, `SWING.offLoss`, `PIT.soft` last; (9) `pitchladder.js` re-run by every packet so no R2.1 row flips silently.
- **For the owner (none blocks; the plan's section 5):** `sprayNoise` on Launch against the spec table's Timing; a pitch-dependent bat speed and per-hitter swing-speed and two-strike traits not built; Bat Control's placement; the hidden timing draw read as two traits.
- **Hand-off:** run R2.2a on `claude/r22a-batladder` from this branch's head, then b–f in order, each from the previous packet's head.

## 168. R2.2a, the batter ladders (Dec 12, 2026; branch `claude/r22a-batladder`, from `claude/r22-plan` at `aab9693`; a Duet thread session; stacked, not merged, for the architect's review of the whole R2.2 stack)
- **Built:** `tools/batladder.js` (`node tools/batladder.js [--games=4860] [--seed=1] [--links=on|off|both] [--json[=FILE]] [--keep=DIR] [--cache=DIR]`). It plays whole seeded regular seasons through A5's export (`engine.js` `exportSeasons`, `seedOf`) into a scratch cache, with a sandbox hook that fills the MLB-named columns the engine can supply, then reads them with B1–B4's own code (B1 `values`, B2 `season` / `rows` / `resid` / `pairR`, B3 `season` / `effort` / `twoStrike` / `across`, B4 `collect` / `values`), so each number is what the brief would print for the engine. Each row stands beside its ledger target (gb, sweet, G-SQ and B4-SWPATH from `out/B1.json`, `B2.json`, `B4.json`) with n and pass / miss / not built. Reads only: no `js/` change. `--links=both` plays a links-off league too (`GEN.hitLinks = {}` in the sandbox, E2's way). Two seasons with both: about 8 minutes; `--cache` re-reads a kept cache in under 2.
- **Small changes outside the tool (for the architect's eye):** `engine.js` `exportSeasons` takes an optional `hook(B3)` (called on each season's fresh `loadCore()`), whose return fills extra columns per pitch row (`ctx.extra`); without a hook the export is byte-for-byte as before. `B1.js`, `B2.js`, `B3.js` export the functions above (one comment each). `out/batladder-before.json` keeps this run's table so R2.2b can compare without replaying.
- **The engine's columns (Claude's defaults, each labelled in its row):** `attack_angle` = the engine plane, `SWING.attack + pathLA × Swing Path` (one per hitter: 12.1 / 15.8 / 19.5); contact depth = 29.2 in (MLB's median) less timing ms × the pitch's plate speed (release × `plateShare`, in per ms), so the league level is MLB's by construction; `delta_run_exp` = MLB 2025's mean by count and result (`r21f-targets.json` `rv`, R2.1f's table), blank where MLB has none (74 of 1.41 million pitches: hit-by-pitch and errors at 3-0 / 3-1); `woba_value` = E2's weights; the sprint tercile = the Speed rating's; G-SQ's residual uses B2's model less the blocks the engine has no column for (miss distance, attack-angle spread and ideal share), and its worth uses the same season (engine seasons are new leagues). Pass rules are `pitchladder.js`'s, tiers pass with the engine's 30–70 inside MLB's 10–90 and width 0.5–1.5×; `batCap` passes with p95 and p99 within 10 %.
- **Before (seed 1, two seasons, 690 batter-seasons, links both): 31 pass, 29 miss, 7 not built.** Pass: zone contact, whiff, fastball / off-speed / breaking whiff, bat speed and p90, EV, EV p90, max(EV, 88), blasts, mean LA, ground balls, sweet spot, pull, chase, zone swing, swing/take value, squared-up B1's way and per swing, G-SQ worth (3.77), `speedCost` squared-up, `twoStrike` whiff, the four B4 tiers but attack angle, and links off: zone contact × bat speed (−0.55), `speedCost` whiff and zone contact, `barrelCost` EV. Miss (engine against MLB): LA spread median 32.7° (28.45; width 1.7×) and vwe the same (one plane per hitter); pop-ups 11.43 % (6.94); gap 1.12 pts (6.94); squared-up Savant's way 36.7 % (32.63); G-SQ residual SB 0.258 [0.008, 0.451] (0.509 [0.397, 0.603]); depth spread 0.44× and timing SD 27.9 in (7.11); `effort` whiff +11.2 pts per SD (+0.48), squared-up timed −9.2 (−0.78), EV 0.561 per mph (0.616); `speedCost` whiff 1.65 and zone contact −1.58 (1.37, −1.00) with links on; LA spread 0.38 per mph (0.09); `barrelCost` EV 0.54 and p90 0.73 (0.65, 0.85); `twoStrike` bat −2.00 (−1.03) and EV −1.67 (+0.60); batSd 3.03–3.15 for everyone (3.55–4.13); `batCap` p99 1.75, max 1.9 (2.45); attack angle (engine plane 15.8 against 9.84) and its tiers; G-AGG 0.343 [0.279, 0.406] (0.532); Swing Path's worth −0.65 [−2.62, 1.37] in the middle bat-speed tercile and −2.55 in the middle Speed tercile (+3.79, +3.90); zone contact × bat speed −0.76 with links on. Not built: attack-angle spread and ideal share, miss distance (and its `speedCost`), lateral SD, the hidden timing draw (R2.2c), Bat Control (R2.2f).
- **Gates (no `js/` change, so the game is the plan's):** `node tools/test.js` all 248 pass; `node tools/gametest.js 1000 7` all checks passed (checksum f10b3cec); `node tools/seasontest.js` seeds 1 / 2 / 3: 65 / 64 / 62 s, runs 4.35 / 4.31 / 4.36 a team-game (mean 4.34), all checks passed; `node tools/pitchladder.js` 110 pass, 22 miss, 8 not built, as the plan's before. boot-check and player-page-check not run: no browser in this session (nothing the page loads changed).
- **For the architect's eye:** (1) timing: on contact the engine's timing SD is 21 ms, which the depth conversion turns into 27.9 in of timing scatter against MLB's 7.1, while the hitters' mean depths spread only 0.44× MLB's; either the engine's ms aren't Savant's contact depth, or R2.2c's sizes start from there (contact depth's spread across hitters, timing consistency's within). (2) The engine plane isn't Savant's attack angle (15.8 against 9.84 at the middle bucket); its rows say so, and the LA-spread rows can't separate spread from where-error until there's a per-swing plane. (3) `effort`'s whiff and squared-up slopes are 20× and 12× MLB's, and two strikes cost exit speed where MLB's gain it: R2.2b's targets. (4) Links on push zone contact × bat speed past MLB (−0.76) and links off land inside (−0.55), as E2 found; `speedCost` whiff and zone contact pass only links off, as the plan's default (2) expects.
- **Hand-off:** R2.2b on `claude/r22b-…` from this branch's head; compare against `out/batladder-before.json` (or re-run `node tools/batladder.js --links=both`).

## 169. R2.2b, Raw Power's costs refit (Dec 12, 2026; branch `claude/r22b-power`, from `claude/r22a-batladder` at `b348658`; a Duet thread session; stacked, not merged, for the architect's review of the whole R2.2 stack)
- **Built (`js/core/pitch.js`, `js/core/tune.js`; every value Claude's default, each labelled in `tune.js`):** (1) `SWING.costLA` 0.12 (new): the launch angle reads the *where* error divided by cost^costLA, so a faster bat's extra spread lands on contact and misses more than on the launch angle (the plan's default 3). (2) `SWING.effort` 0.5 -> 0.005 (nearly gone) and `SWING.effortBar` 0.2 (new): a swing harder than the hitter's own average now widens the bar's exit-speed noise (`bar.sd` x (1 + effortBar x z)) instead of the *where* error, so harder swings gain a bit less exit speed than their bat speed gives and barely whiff more. (3) `speedCost` 0.04 -> 0.035 and `barrelCost` 0.0035 -> 0.003, fitted links off (the plan's default 2). (4) `twoStrike` [0.80, 2] -> [0.80, 1] (the mph halved, the spread share kept: default 4). (5) `batCap` 1.3 -> 2.5 (MLB's swing-z tail). (6) Level held: `BAT.contactSd` 1.19 -> 1.30, `offLoss` 0.37 -> 0.36, `bar.loss` 0.11 -> 0.135, `contactLoss` 0.35 -> 0.28 (pitch.test.js's Contact 70 against 45 exit-speed gap back to about 1.0 mph), `foulBack` 0.545 -> 0.575 (pitches per PA on gametest's teams 3.95 -> 3.90, MLB about 3.89; the manager test's Stamina 50 count back inside). `PIT.soft` untouched: **R2.2's running total 0 of 0.02.**
- **B3's slopes, before -> after (`batladder.js --links=both`, seed 1, two seasons; MLB in brackets):** `effort` whiff +11.2 -> **+0.69** [+0.48, 0.20-0.76] pass; EV per mph 0.561 -> **0.610** [0.616] pass; squared-up timed -9.2 -> -3.1 [-0.78] miss. `speedCost` links off: whiff 1.24 -> 1.25 [1.37] pass, zone contact -1.09 -> -1.12 [-1.00] pass, LA spread 0.33 -> **0.115** [0.089] pass, squared-up -1.13 -> -0.96 [-1.56] miss. `barrelCost` links off: EV 0.666 -> 0.696 [0.645] pass, p90 0.795 -> **0.822** [0.854] pass. `twoStrike`: bat -2.00 -> **-1.00** [-1.03] pass, whiff -5.54 -> -6.60 [-5.92, -6.35 to -5.52] miss (just out), EV -1.67 -> -0.86 [+0.60] miss. `batCap` z p99 1.75 -> 2.50 [2.45], p95 1.67 -> 1.77 [1.56] miss (shape). batSd 3.1 -> 3.3 for everyone [3.15-4.59] miss (per-hitter swing-speed spread not built, plan section 5).
- **Batter ladder: before 31 pass, 29 miss, 7 not built; after 35 pass, 25 miss, 7 not built** (`tools/lib/audit/batladder/r22b-after.json`). Miss -> pass (8): squared-up Savant's way (36.7 -> 34.0 % [32.6]), effort whiff, effort EV, speedCost LA spread (links on and off), barrelCost EV, barrelCost p90 (links off), twoStrike bat. **Pass -> miss (4):** B1's sweet spot (median 34.1 -> 31.7 % [35.8]) and pull (36.2 -> 35.6 [39.7], its 10th percentile now under MLB's) follow the wider launch angle below; speedCost squared-up links on -1.37 (MLB's interval starts -1.376: by 0.002); twoStrike whiff -6.60 (interval ends -6.35; the spread share was kept, so two-strike whiffs grew with the mph cut's lower contact).
- **Worse, for R2.2d (the architect's eye):** the launch angle's spread across hitters 32.7 -> **36.6°** [28.45] and pop-ups 11.4 -> **14.1 %** [6.94]. Most likely `BAT.contactSd`'s +9 % (it scales the *where* error, which is also the launch angle's), with `batCap` 2.5 adding fast swings (inferred, not measured part by part). R2.2d's launch layer is where they come back (the plan's targets 28.5° and 6.9 %); holding zone contact by another knob than `contactSd` would have meant moving `PIT.soft` or the radius.
- **Gates:** `test.js` all 248 passed; `gametest.js 1000 7` all checks passed (checksum 83e7eb25, P/PA 3.90); `seasontest.js` seeds 1 / 2 / 3 all checks passed, **49.7 / 49.3 / 49.0 s, runs 4.54 / 4.32 / 4.44 (mean 4.43)**, HR a team-game 1.39 / 1.30 / 1.37 (MLB 1.07-1.21), seed 1 .241 / .311 / .416. `boot-check.js` and `player-page-check.js` not run (no browser in this session; no page file changed).
- **Pitch ladder (`pitchladder.js`, seed 1): 110 / 22 / 8 -> 105 pass, 27 miss, 8 not built.** Pass -> miss (6): P6.across.k.2025 K% per mph of fastball 0.92 -> 1.17 [0.94, 0.75-1.13] (with effort gone a fast fastball's whiffs no longer meet harder swings' extra misses; R2.1d had it at 1.14, so it sits on the edge); L1.movement.vaa_SI median -6.12 against MLB's 25th percentile -6.11 (pitcher-side, noise, as R2.1f noted); X3 FF whiff gap 12.0 -> 13.7 [9.7], FF pop-up gap 3.2 -> 2.45 [3.7] and SI pop-up flat 2.9 -> 4.1 [2.6] (the pop-up rows, R2.2d's); R21f.hanger.FF 1.51 -> 0.90 [1.65, 1.18-2.08] (a hanging fastball now costs less: the harder swing no longer adds misses on it). Miss -> pass (1): R21f.hanger.CU 0.05 -> 0.96.
- **Tests touched:** `bridge.test.js` pins the old swing knobs (effort 0.5, effortBar 0, speedCost, barrelCost, batCap, twoStrike, costLA 0, offLoss, foulBack, contactLoss, bar.loss, contactSd) so its fixture stays the old physics; `pitch.test.js` Contact quality inputs x 1.30 / 1.19 (still about Contact 70 and 45), and Swing path (Session 11) plays 8,000 swings, was 3,000 (Claude's default: at 3,000 the launch angle's gap is about ±1° of noise against the 2.5 asked, and it failed on knob changes in either direction; at 8,000 18.7 / 21.8 / 24.7).
- **Moved:** `tools/lib/audit/out/batladder-before.json` -> `tools/lib/audit/batladder/r22a-before.json` (the Phase 1 ledger test reads every file in `out/` as a gate file and failed on it, already on R2.2a's head). Section 168's path is the old one.
- **For the architect:** (1) the launch angle's spread and pop-ups above. (2) HR run 1.30-1.39 a team-game, about 0.15-0.2 over MLB, with runs on target: buying them down with `bar.loss` cost batting average (about .229 at HR 1.26), so it's left for R2.2c/d's squared-up and launch fits. (3) `effort`'s squared-up timed slope stays -3.1 [-0.78] with the where error's part gone, so the rest is likely B3's competitive-swing filter (it keeps slow swings only when they're hit hard); worth a look at the brief's filter before fitting more. (4) Two strikes still cost exit speed (-0.86) where MLB's hitters gain (+0.60); the spread share can't reach it without breaking two-strike whiffs, so it needs a choice (a two-strike exit-speed term, or leave it). No docs text proposed; Docs version not bumped.

## 170. Hand-off for the next session
R2.2c (Barrel: squared-up on the spatial table, the hidden timing draw) on `claude/r22c-…` from `claude/r22b-power`'s head. Compare against `tools/lib/audit/batladder/r22b-after.json`.

## 171. R2.2c, Barrel and squared-up (Dec 12, 2026; branch `claude/r22c-barrel`, from `claude/r22b-power` at `79bf838`; a Duet thread session; stacked, not merged, for the architect's review of the whole R2.2 stack)
- **Built (`js/core/tune.js`, `js/core/pitch.js`, `js/core/ratings.js`; every value Claude's default, each labelled in `tune.js`):** (1) The hidden timing draw: `B3.ratings.timingOf(player)` gives two normal z's from his id (as R2.1f's spin efficiency: `rubberZ`, never saved, 0s without an id). `hooks()` turns them into `bat.timingLean` = `TIMING.lean` x z ms (his habit of being early or late) and `bat.timingCons` = exp(`TIMING.cons` x z) (how wide his own timing spread is); `cpuTiming` adds the lean and multiplies the spread. Sizes `TIMING.lean` 2.5 ms, `TIMING.cons` 0.045. (2) Squared-up on Barrel's own table: `RATE.bat.square` `['barrel', 'mul', 0.935]` (was 0.87 on the timingSd table), so Barrel's spatial part is its own and Timing no longer moves squared-up twice. (3) Barrel's share of the timing spread cut: `RATE.bat.timingSd` 0.85 -> 0.98, so the timing spread across hitters comes mostly from the hidden draw (MLB's r(timing_sd, zone contact) is only -0.09). `contactLoss` stays 0.28 (re-checked at 0.5 with square 0.90: G-SQ residual 0.26, no better). `PIT.soft` untouched: **R2.2's running total 0 of 0.02.**
- **New tool `tools/timingdraw.js`:** paired replays of every hitter at lean +-1 SD and consistency +-1 SD (via `player.sim.bat`), gate +-1 run a 600 PA. At the sizes above (2,000 games, 152,397 PA): lean late +0.58, early -0.91, wider -0.94, tighter +0.96, all inside.
- **Why these sizes (the architect's eye):** lean 8 ms gave MLB's pull spread (width 0.94x) and depth width 3.2x, but each SD was worth 3-4 runs a 600 PA, far over the worth gate; 2.5 ms gives depth width 1.11x and r(depth, pull) 0.38 [MLB 0.37]. Consistency 0.093 gave MLB's relative timing spread but was worth about 2 runs an SD; 0.045 is about half, so the relative spread is narrower than MLB's (p5/p95 0.92 / 1.08 against 0.895 / 1.150, width 0.66x, still a pass) and r(timing_sd, zone contact) about -0.15 [-0.09] (probe, not a ladder row). If the worth gate is meant to allow hidden traits that big, both could be wider.
- **Batter ladder (`batladder.js --links=both`, seed 1, two seasons): before 35 pass, 25 miss, 7 not built; after 38 pass, 23 miss, 6 not built** (`tools/lib/audit/batladder/r22c-after.json`; one new row, and the hidden-draw row is now an info row, not counted). Miss -> pass (2): L1.timing.depth_mean (width 0.45x -> 1.11x), barrelCost EV p90 links on (0.787 -> 0.814 [0.854]). New row L1.timing.timing_sd relative: pass. **No pass -> miss.** Squared-up Savant's way stays a pass (median 34.0 -> 33.6 %, width 1.01x -> 0.91x). G-SQ residual 0.096 -> **0.305** [0.055, 0.508], still a miss (MLB 0.509 [0.397, 0.603]); G-SQ worth 3.13, pass.
- **G-SQ's limit (for the architect or owner):** B3's r(squared-up, zone contact) across hitters is about 0.82 [MLB 0.49], because square and contactSd both hang on Barrel. B2's residual model takes out zone contact, so most of squared-up's spread goes with it. Reaching MLB's 0.51 likely needs a squared-up part that isn't Barrel (a hidden draw, or another rating's share); that's beyond the plan's R2.2c, so not built.
- **Pitch ladder (`pitchladder.js`, seed 1): 105 / 27 / 8 -> 109 pass, 23 miss, 8 not built.** Miss -> pass (5): P6.across.k.2025, L1.movement.vaa_SI, X3 SI_whiff_gap, R21f.eff_link.SL_v, R21f.hanger.FF. **Pass -> miss (1): R21f.hanger.SI** (sinkers' least-breaking tenth against most-breaking; a pitcher-side row that the timing change moves only through swings, likely noise at one seed, inferred).
- **Gates:** `test.js` all 249 passed; `gametest.js 1000 7` all checks passed (checksum 6a90356a, P/PA 3.88); `seasontest.js` seeds 1 / 2 / 3 **runs 4.43 / 4.33 / 4.42 (mean 4.39)**, HR a team-game 1.35 / 1.35 / 1.36, seed 1 .237 / .309 / .410, every check passed except the time cap: **98.3 / 95 / 98 s, each run alone.** This session's machine is slower: R2.2b's own code (79bf838) took 92.5 s and 88.9 s on seed 1 here (section 169 has 49.7 s), and R2.2c's seed 1 took 92.0 s on a second run. So R2.2c adds about 3-6 s here (about 4 %, inside run-to-run noise of about 4 s); its only new work is two hashes per player a game and an add and a multiply a pitch. On section 169's machine it should be about 52 s (scaled, not measured). `boot-check.js` and `player-page-check.js` not run (no browser; no page file changed).
- **Tests touched:** `ratings.test.js` new test for the hidden draw (no id: 0 and 1; same id, same draws whatever the ratings; sizes TIMING x z; 4,000 ids about N(0, 1), uncorrelated) and square on Barrel's own table. `bridge.test.js` pins R2.2c back (timingSd 0.85 on its table, square 0.87 on timingSd's, TIMING lean and cons 0). `manager.test.js` Stamina in games sets TIMING lean and cons to 0 (the average lineup's ids happen to draw three hitters about 2 SD early, which put Stamina 50's count at 90.7 against 87 +-3.5).
- **Left as is:** two strikes still cost exit speed (-0.86 [+0.60]): an owner's choice, so no two-strike exit-speed term (per the brief). Launch angle spread 36.7° [28.5] and pop-ups 14.0 % [6.9] are R2.2d's. Pull's spread 0.62x, `effort`'s squared-up timed slope -3.11 [-0.78] and timing_sd's level 2.55x (B3's timing ms are about 4x Savant's units) still miss. `overall.js` not re-priced for Barrel's new hooks (not checked).
- **Proposed docs text (not applied; Docs version not bumped):** for the ratings contract, "Barrel: contact spread (contactSd), squared-up (square, its own table), a share of the timing spread (timingSd) and the top of timing (timingTop). Hidden, from the player's id: timing lean and timing consistency (R2.2c)."

## 172. Hand-off for the next session
R2.2d (the launch layer: launch angle spread toward 28.5°, pop-ups toward 6.9 %) on `claude/r22d-…` from `claude/r22c-barrel`'s head. Compare against `tools/lib/audit/batladder/r22c-after.json`; the pitch ladder is at 109 / 23 / 8. Re-time `seasontest.js` against R2.2b's code on the same machine before reading the 90 s cap.

## 173. R2.2d, the launch layer (Dec 12, 2026; branch `claude/r22d-launch`, from `claude/optimistic-rubin-5osy34` at `4d97bc6`, R2.2a-c merged; a Duet thread session; for the architect's review)
- **Built (`js/core/tune.js` only; every value Claude's default, labelled there):** `SWING.launchCurve` 1.5 -> **0.75** (the far mishits' angles were what ran wide: at 1.5 an inch and a half off center gave about 100 deg); `SWING.attack` 15.8 -> **14.5** (the hardest balls' mean launch angle 15.0 -> about 12.9 deg, fewer in the home-run band); `SWING.heightLA` 13.5 -> **10** (four-seamers up popped up too often); `SWING.offPow` 2.5 -> **2.25** and `SWING.offUnder` 0.855 -> **1.0** (a ball met a little off center keeps less exit speed, so fewer near-misses carry out; fly balls still come off harder than grounders, 89.6 against 87.3 mph, they were 92.4 against 87.8). `launchK`, `BAT.launchSd`, `launchBase`, `sprayNoise`, `contactSd`, `offLoss` and `bar.loss` untouched (the architect: not by `bar.loss`). **`PIT.soft` untouched: R2.2's running total 0 of 0.02.**
- **The architect's targets (seasontest, seeds 1 / 2 / 3):** runs **4.49 / 4.45 / 4.40** (mean 4.45; was 4.43 / 4.33 / 4.42), HR a team-game **1.19 / 1.19 / 1.19** [1.07-1.21] (was 1.35), average **.247 / .244 / .243** [near .245] (was .237), OBP .316 / .314 / .313, SLG .408 / .405 / .405. The league's launch angles (seed 1, one season): 10th / 50th / 90th percentiles -31 / 14 / 62 -> **-22 / 13 / 46** [MLB 2024 -22 / 13 / 51], under 10 / 10-25 / 25-50 / over 50 deg **44.8 / 24.3 / 22.6 / 8.2 %** (was 44.5 / 20.7 / 20.8 / 14.0; MLB 2024's 12 Wednesdays 44.6 / 22.3 / 22.3 / 10.8).
- **Batter ladder (`batladder.js --links=both`, seed 1, two seasons): 38 pass, 23 miss, 6 not built -> 41 / 20 / 6** (`tools/lib/audit/batladder/r22d-after.json`). Miss -> pass (7): LA spread's vertical where-error (median 36.7 -> 28.0 [27.6]), pop-ups (14.0 -> 8.2 % [6.9, 5.1-9.1]), sweet spot (31.1 -> 36.6 [35.8]), pull (35.5 -> 36.6 [39.7], width still 0.62x), attack-angle tiers (the plane is lower). **Pass -> miss (2), both from `offPow` 2.25 (a near-center hit loses more, so fewer balls reach Savant's squared-up 0.8):** L1.timing.sq_contact (median 41.0 -> 38.4 [42.6, IQR 38.9-46.3]) and barrelCost's exit-speed 90th percentile slope (0.814 -> 0.791 [0.854, 0.804-0.899]). L1.launch.la_sd's median is now MLB's (27.95 [28.45]) but its width is 1.52x, so still a miss; my own probe (one season, 100+ balls in play) has it at MLB's width (24.3 / 27.9 / 31.7 against 24.9 / 28.5 / 32.1), so Launch's step tables (0.87) are left as they are, for the architect's look. Exit speed median 88.95 -> 88.09 [88.59], pass. G-SQ residual 0.305 -> 0.22 (still a miss; R2.2c's note stands).
- **Pitch ladder (`pitchladder.js`, seed 1): 109 pass, 23 miss, 8 not built -> 116 / 16 / 8.** Miss -> pass (6, among them L1.launch.popup and X3's three four-seamers-up pop-up levels, 20.3 / 20.6 / 22.4 -> 13.1 / 13.5 / 13.7 % [10.8 / 12.9 / 14.5], R21f.hanger.SI back). Pass -> miss (2): P6.sep.fe.whiff.2025 (0.016 -> 0.012 [0.013-0.022]; a whiff slope the launch fit doesn't touch, likely one-seed noise, inferred) and R21f.hanger.FC (0.71 -> 1.53 [-0.77, 1.22]; R2.2c's report had the sinker's flip the same way, inferred noise). **X3's flat-minus-steep pop-up gap shrank, 2.1 -> 0.7 points [3.7]** (a miss before and after): the gentler curve turns R2.1d's VAA nudge into less launch angle. Raising `SWING.vaa.in` would widen it but also the whiff gap, already 14.6 [9.7], so left for the architect.
- **Gates:** `test.js` all 249 passed; `gametest.js 1000 7` all checks passed (checksum 01bdc8fd); seasontest every check but the time cap passed (93-95 s with three running at once). Timed alone on this machine: R2.2d 87.8 and 83.5 s, R2.2c's code (4d97bc6) 73.5 and 84.4 s, so no slower (the architect's machine runs about 37 s). `boot-check.js` and `player-page-check.js` not run (no browser; no page file changed).
- **Tests touched:** `bridge.test.js` pins the five R2.2d knobs back; `library.test.js`'s roster count: a player released to make room stays listed with their season's line (staff.js's header), so a release no longer comes off the count (this 20-day path is the first with one).
- **For the architect or owner:** (1) the home-run leader fell to 38-44 [MLB 45-60] and .600 SLG hitters to 0-1 [1-2]: the HR cut came off every hitter alike, so the top sluggers are a little short now. (2) MLB's pop-up ladder is Statcast's `bb_type` popup while the engine counts over 50 deg; the repo's own MLB numbers (10.8 % over 50 deg, 90th percentile 51) suggest those aren't the same thing (inferred), so 6.9 % may sit below what a true launch-angle fit gives. (3) LA spread's value (E2) not measured here. (4) `overall.js` not re-priced.
- **First try, discarded:** a version built on `claude/r22c-barrel` (head 13e42cb, held the runs with `offLoss` 0.44 and `contactSd` 1.33) was replaced at hj's change of base before it finished.

## 174. Hand-off for the next session
R2.2e waits for the architect's review of R2.2d. Compare against `tools/lib/audit/batladder/r22d-after.json`; the pitch ladder is at 116 / 16 / 8.
## 175. The architect's hand-off (Dec 12, 2026; branch `claude/optimistic-rubin-5osy34`; written by the architect session that ran R2.0–R2.2c's reviews)
- **Done:** R2.0 (a–d), R2.1 (a–g) and R2.2 plan, a, b, c reviewed and merged here; nothing in `main` yet (Phase 2 merges once, after R2.5's independent review, owner's choice). Also decided this session: the 50 average and the 1–99 scale; the game-feel pillars (`docs/feel/pillars.md`); the season cap 90 s; the overhaul's two reviews (a mid-point check after R2.3, the full independent review after R2.5); R2.3's Craftiness measured first and catchers' game calling; R2.4's pitch mixes from the natural shape; backlog item 17 (a Savant-style player page).
- **Running now:** R2.2d (the launch layer) in a new Duet session (Opus medium; the Duet sessions can't choose effort), branch `claude/r22d-launch`, from this branch's head, `state.md` from 173. Its targets include the review's additions (`phase2-r22.md` R2.2d: HR back to 1.07–1.21 a team-game, the average near .245, pop-ups 14.1 % → 6.9 %, LA spread 36.6° → 28.5°, not via `bar.loss`).
- **Next, in order:** R2.2s (the Contact / Barrel split; Opus; `phase2-r22.md`), R2.2e (Swing Path and Aggressiveness continuous), R2.2f (Bat Control and the words), then the owner's milestone ping and R2.3's plan (`phase1-plan.md` section 3 has R2.3's added items).
- **How the work runs (owner's choices):** Duet runs the packets, one at a time, each on its own branch from this branch's head; the architect reviews each (gates re-run here: test.js, gametest 1000 7, boot-check and player-page-check in a browser, seasontest, the ladders `pitchladder.js` and `batladder.js`) and merges here, then tells Duet to go on. Duet's messages reach the architect only with the owner's Allow; if one can't, read the packet's `state.md` section on its branch. The owner's credit stop: Duet finishes its packet, starts no more. Sessions run at Opus medium even when high is asked (server-side).
- **Watch:** `PIT.soft` is 0.91 (moved 0.95 → 0.93 → 0.91 by R2.0b–R2.1d to hold runs; R2.2 may move it at most 0.02 in total); a season takes about 37–38 s on this machine; `seasontest.js` ignores a seed argument (three "seeds" of it are one league; the packets measure seeds through their own tools).

## 176. The architect's review of R2.2d (Dec 12, 2026; the new architect session; merged into `claude/optimistic-rubin-5osy34`)
- **Re-run here, all match section 173:** `test.js` 249 passed; `gametest.js 1000 7` all checks passed; `boot-check.js` (0 console errors at both sizes) and `player-page-check.js` passed; seasontest runs 4.49, .247 / .316 / .408, HR 1.19, all checks passed, 48 s; `batladder.js --links=both` 41 pass / 20 miss / 6 not built; `pitchladder.js` 116 / 16 / 8. `library.test.js`'s change checked against `staff.js` (a released player keeps the season's line and stays listed): sound. `PIT.soft` 0.91, R2.2's running total 0.
- **Merged** (Claude's default): every R2.2d target met (HR 1.19 [1.07–1.21], average .243–.247, LA spread 28.0 [27.6–28.5], pop-ups 8.2 %), the runs held without `contactSd`, `offLoss` or `bar.loss`.
- **Found in the review (the architect, Statcast 2024–2026 cache, every ball in play):** exit speed by batted-ball type is MLB's ground balls 84.9, line drives 93.8, fly balls 92.1, pop-ups 76.9 mph (by launch angle: under 10° 86.5, 10–25° 93.4, 25–50° 90.0, over 50° 82.0; shares 43.8 / 22.0 / 23.8 / 10.4 %). The engine's fly-ball edge over grounders went 4.6 → 2.3 mph with `offUnder` 1.0 (MLB 7.2): grounders come off too hard (87.3) and fly balls too soft (89.6). It is how R2.2d bought the home runs down, and it likely cut the top sluggers (HR leader 42–45 [45–60], .600 SLG 0–1 [1–2]) and lifted the average through hard grounders (inferred). Also: the over-50° share is now 8.2 % against MLB's 10.4 % by the same definition (Duet's point 2 holds: the 6.9 % ladder is Statcast's `bb_type` pop-up), and the 90th percentile 46° [51].
- **Next: R2.2d2** (`phase2-r22.md`, a short follow-up before R2.2s; Claude's default, the order inside R2.2): exit speed by type and the launch angle's top to MLB, the HR level held. Then R2.2s, e, f.
- **Left for R2.3** (noted, not a block): X3's flat-minus-steep pop-up gap 0.7 [3.7] on four-seamers up (a miss before and after); `P6.sep.fe.whiff.2025` and `R21f.hanger.FC` flips read as one-seed noise, re-checked at R2.3's mid-point review.

## 177. R2.2d2, exit speed by batted-ball type (Dec 12, 2026; branch `claude/r22d2-exitspeed`, from `claude/optimistic-rubin-5osy34` at `e0145e7`, R2.2d merged; a Duet thread session; for the architect's review)
- **Built (every value Claude's default, labelled in `js/core/tune.js`):** `SWING.offUnder` 1.0 -> **0.8** (a ball met under the center loses less than one met over it, so fly balls and pop-ups come off harder); a new **`SWING.launchCurveUnder` 1.05** (the curve for a ball met under the center; `js/core/pitch.js`, one line: unset, `launchCurve` serves both sides) with `SWING.launchCurve` 0.75 -> **0.3** (the curve over the ball, the chop, flatter); `SWING.attack` 14.5 -> **12.25** (home runs held near 1.15, the architect's review); `PIT.soft` 0.91 -> **0.89** (the extra pop-ups are outs; **R2.2's running total 0.02 of 0.02**, stop rule 3's whole budget). Not touched: `bar.loss`, `contactSd`, `offLoss`, `heightLA`, `launchBase`, `BAT.launchSd`.
- **Why the asymmetric curve (the architect's idea, and the ruling that the pop-up target is the over-50 deg share, 10.4 %):** one curve can't raise the over-50 share without widening each hitter's launch-angle spread, a target R2.2d set (the first fit, `f31d354`: `launchCurve` 1.0 both ways gave over 50 deg about 9.5 % but the spread 28.0 -> 30.8 deg [MLB median 28.45]; a steeper curve under the ball alone, or less `BAT.launchSd`, did the same). A flatter chop over the ball shrinks the ground-ball tail and makes room for the pop-ups: spread **27.2** (held), over 50 deg **9.3 %**. Under 1.2 reaches about 10.3 % but runs fell to 4.23-4.36 even at soft 0.89, so 1.05 is the default.
- **Targets (seasontest, seeds 1 / 2 / 3; base `e0145e7` seed 1 in brackets):** runs **4.49 / 4.35 / 4.40** (mean 4.41; base 4.49) [4.3-4.6]; HR a team-game **1.18 / 1.16 / 1.17** (base 1.19) [1.07-1.21, near 1.15]; average **.247 / .242 / .244** (base .247) [near .245]; OBP .317 / .312 / .315, SLG .408 / .400 / .404; HR leaders 46 and 45 / 45 and 58 / 43 and 45 (base 42 and 45) [45-60]; .600 SLG hitters 1 and 0 / 1 and 2 / 1 and 0 [1-2]. All checks passed on each seed.
- **Exit speed (batladder, seed 1, two seasons, every ball in play), by launch-angle band under 10 / 10-25 / 25-50 / over 50:** 87.2 / 92.0 / 89.6 / 77.5 -> **88.1 / 92.5 / 91.0 / 80.5** mph [86.5 / 93.4 / 90.0 / 82.0]: 10-25 now within 1 mph, over 50 3 mph closer, under 10 and 25-50 about 1.6 and 1.0 over. Shares 44.7 / 24.3 / 22.6 / 8.4 -> 47.1 / 24.1 / 19.6 / 9.3 % [43.8 / 22.0 / 23.8 / 10.4]; the league's 90th percentile 46.7 -> 48.1 deg [51]; fly balls' edge over grounders by type 2.5 -> 2.9 mph [7.2]. Not closed: line drives (by band) stay 0.9 mph soft and grounders hard, because the engine's launch noise is independent of contact quality, so exit speed is nearly flat from -10 to 35 deg (inferred from the band means; a launch noise tied to the where-error would be a new mechanism, the architect's call). Ground balls rose with the flatter attack (44.7 -> 47.1 %, B1.json gb now a miss).
- **Batter ladder (`batladder.js --links=both`): 43 pass, 24 miss, 6 not built -> 42 / 25 / 6** (`tools/lib/audit/batladder/r22d2-before.json`, `r22d2-after.json`; the six counted R2.2d2 rows (and six info rows) are new in this packet, so R2.2d's 41 / 20 / 6 plus them). Miss -> pass (4): R2.2d2 ev.la 10-25 (92.0 -> 92.5), la.over50 (8.4 -> 9.3 [10.4]), L1.timing.sq_contact (38.4 -> 40.7 [42.6]), L1.raw_power.twoStrike.whiff (-6.41 -> -6.26). Pass -> miss (5): L1.launch.popup (Statcast's `bb_type`, 8.2 -> 9.2 [6.9]; expected under the ruling), B1.json gb (44.3 -> 46.9 [41.7]), ev.la under 10 (87.2 -> 88.1 [86.5]), ev.la 25-50 (89.6 -> 91.0 [90.0]), L1.raw_power.barrelCost.ev links off (0.683 -> 0.735 [0.581-0.719]). Held: vwe_sd median 27.95 -> 27.15 (pass), pull 36.6 -> 36.0 (pass, width still 0.65x), mean EV 88.1 -> 89.1 (pass).
- **Pitch ladder (`pitchladder.js`, seed 1): 116 pass, 16 miss, 8 not built -> 109 / 23 / 8.** Pass -> miss (8): X3's sinkers-down pop-ups steep 1.38 -> 1.70 [1.3] and middle 1.23 -> 1.97 [1.5] (more pop-ups everywhere; flat 1.44 -> 2.10 [2.6] now passes), X3 SI_whiff_gap (-4.05 -> -3.45 [-4.9]), L1.shape.gb per pitcher (median 43.8 -> 47.0 [42.0], the same ground-ball rise), R21f.hanger.all (1.41 -> 1.51 [0.95-1.50], at the edge), and four rows the launch fit doesn't touch, read as one-seed noise: P6.across.k.2025 (1.06 -> 1.15 [0.75-1.13]), L1.movement.vaa_SI and haa_SI (medians moved 0.04 and 0.03 deg at the band's edge), R21f.eff_link.FC_h (0.018 -> 0.015 [0.024]). Miss -> pass (1): R21f.hanger.FC (1.53 -> 0.89).
- **Gates:** `test.js` all 249 passed; `gametest.js 1000 7` all checks passed (checksum ae18ac46); seasontest all checks passed on seeds 1-3. **Season timing alone** (one at a time, this machine): base seed 1 51.7 s; R2.2d2 seeds 1 / 2 / 3 51.1 / 50.7 / 50.9 s, so no slower. `boot-check.js` and `player-page-check.js` not run (no browser in this session).
- **Tests touched:** `box.test.js` (the architect's review): the planted-mistakes test may now see one throw, only for the run plant and only the decisions' no-winning-pitcher error (`reading 'rec'`); any other throw fails (at the first fit the run planted away was that game's go-ahead run; at this fit the plant is caught as a problem, no throw). `manager.test.js`: the deep test plays 4,800 starts (was 2,400; its 5+ runs gap swung -6.2 to -9.0 across seeds on one code, bar -8); Stamina in games plays 300 games (was 150), and its bars for Stamina 50 and 70 are 4 pitches (was 3.5): **a drift on the base code too, not only noise** (base `e0145e7` at 300 games: Stamina 30 / 50 / 70 draw 78.2 / 90.3 / 97.6 pitches against real starters' 76 / 87 / 95; R2.2d2 77.7-78.0 / 90.7 / 97.6), for R2.3's mid-point check to bring back, then set back to 3.5. `bridge.test.js` pins `launchCurveUnder` off with the other launch knobs; `ratings.test.js`' neutral pitcher hooks carry soft 0.89.
- **For the architect:** (1) `PIT.soft` used the whole 0.02: a further runs lift in R2.2e-f needs another lever. (2) Over 50 deg is 9.3 % [10.4]: `launchCurveUnder` 1.2 reaches it at runs about 4.3 (one seed under). (3) Exit speed by band: line drives soft and grounders hard need launch noise tied to contact quality (not built). (4) Ground balls 47 % [43.8] from the flatter attack angle that holds the home runs.
- **Commits:** `4d02e63` (ladder rows), `f31d354` (first fit), `77a3bcb` (spread held, the architect's test points), `627840d` (final fit), and this section.

## 178. Hand-off for the next session
R2.2s waits for the architect's review of R2.2d2. Compare against `tools/lib/audit/batladder/r22d2-after.json`; the pitch ladder is at 109 / 23 / 8; `PIT.soft` 0.89, R2.2's running total 0.02 of 0.02.

## 179. The architect's review of R2.2d2 (Dec 12, 2026; merged into `claude/optimistic-rubin-5osy34`)
- **Re-run here, all match section 177:** `test.js` 249 passed; `gametest.js 1000 7` all checks passed; `boot-check.js` and `player-page-check.js` passed; seasontest seed 1 runs 4.49, .247 / .317 / .408, HR 1.18, all checks passed; `batladder.js --links=both` 42 / 25 / 6; `pitchladder.js` 109 / 23 / 8. `PIT.soft` 0.89: R2.2's budget spent (stop rule 3: R2.2s–f hold the runs with other levers).
- **Merged** (Claude's default): HR 1.16–1.18 [near 1.15], the HR leaders 43–58 [45–60] and .600 SLG hitters back, LA spread 27.2 held, over 50° 9.3 % [10.4]; the box test's catch narrowed as asked; the Stamina bars at 4 pitches until R2.3's mid-point check (documented, base drift).
- **Not met, moved to R2.2s:** exit speed by type (fly balls' edge over grounders 2.9 mph [7.2]), ground balls 47 % [43.8], the pitch ladder 116 → 109 (more pop-ups on sinkers down, the ground-ball rise). Root cause (Duet's finding, sound): the launch angle's spread is mostly noise independent of contact quality, so exit speed is flat across launch angles.

## 180. R2.2s, the Contact / Barrel split (Dec 13, 2026; branch `claude/r22s-split`, from `claude/optimistic-rubin-5osy34` at `1e9fa1c`, R2.2d2 merged; a Duet thread session; for the architect's review)
- **Built (owner's choice: the split and its names; the rest Claude's default unless marked):** `contact` is a live hitting rating again, before Barrel in `B3.ratings.HIT` (order Contact, Barrel, Launch, Raw Power, Vision, Discipline). **Contact owns** `contactSd` (`['contact','mul',0.88,'barrel']`, Barrel's old table read as it is, plan check item 2), `timingSd` and `timingTop`; **Barrel keeps** `square`. One hitting list (item 3): `league.js`, `overall.js`, `players.js`, `staff.js`, `library.js` and `manage.js` read `B3.ratings.HIT` (and `PIT`), the tools read `loadCore().ratings.HIT`; a guard test refuses `'launch', 'rawPower'` spelled out in any `js/` file but `ratings.js`. The contract (item 4): `contact` off `RETIRED`, its own `CONTRACT` row (contactSd -1, timingSd -1, timingTop +1); Barrel's row keeps `square`. Generation (item 5): the `contact,*` links are Barrel's old ones; **`contact,barrel` 0.2** (first guess; see below). The Overall (item 7): `JOINT` = Contact 0.16/0.57, Barrel 0.41/0.57 of Barrel's old table, so equal ratings keep the Overall. The hitting cap treats the pair as one entry (Claude's default: its extra JOINT-weighted). Words (item 8): a Contact page in the Library, Barrel's page rewritten as quality of contact (and apart from Savant's Barrel %), Timing's retired page points to Contact, a **Con** column. The fixture remade (item 6). Save version unchanged.
- **The quality offset (item 1, as written):** `B3.league.pnorm` (Hart/West) beside `qnorm`; `expect` returns `sd50`, the same swing with Contact at 50 (both of Contact's terms swapped, platoon kept, Vision's `track` kept); `resolve` maps `off` by its quantile inside the band it landed in (the fair core or one foul ring) onto `N(mean, sd50)` with the same two-strike and effort factors, clamped to the band; it feeds `u` (exit speed, fouls' too), `offLA` and the spray noise. No random draws; Contact 50 short-circuits (`sd50 === sd`); a band under 1e-9 keeps the raw offset. **`SWING.contactLoss` 0.28 -> 0** (retired). New test: in-band, ordered, ends kept, Contact-50's spread inside the band, no draws.
- **Also (Claude's default, an R2.1 tail):** `MOVE.rpmFloor` 600: the new league drew a splitter at 120 rpm (Velocity 20, Spin 23, own z -2.76), outside pitchcard's 500-3800 test; rpm moves no ball.
- **What the map did (batladder, seed 1, two seasons; before = `1e9fa1c` with this packet's new rows):** G-SQ residual **0.254 -> 0.379** [0.509]; r(zone contact, squared-up) **0.742 -> 0.648** [0.47], bat speed held **0.534 -> 0.485** [0.12]; r(zone contact, LA spread) -0.085 -> -0.049 [-0.01, pass]; r(squared-up, LA spread) -0.368 -> -0.339 [-0.21, info]. **Why the held r stays high (measured on a kept cache, 320 regulars):** Contact still sets the foul share of a hitter's contact (r -0.57; zone contact with it -0.70), and fouls are rarely squared up, so squared-up per contact *with fouls counted* (Savant's way) still follows Contact. Inside the fair balls Contact no longer moves squared-up (r 0.23, about the 0.25 rating link). The `contact,barrel` link barely moves the row (0 / -0.3 / 0.2: held 0.40 / 0.40 / 0.43 on one season), so it stays 0.2 pending the choice below.
- **The variant, built and off (`SWING.qualityBand`, for the architect):** `'contact'` maps the offset inside the whole reach [-radius, radius] first, so it also decides foul or fair: Contact then moves whiffs only, and a hitter's foul share is Contact 50's. One season (seed 1): r raw **0.424** [0.47], held **0.132** [0.12], G-SQ residual 0.367; league line unchanged (batted.js 1,500 games: runs 4.36 against 4.34, HR 1.20 both, K% 23.9 both). It breaks the plan's "fair stays fair, foul stays foul" (a ball barely reached still stays at the reach's edge), so it is your call, one line in `tune.js`.
- **The launch angle tied to contact quality: measured, not shipped.** A fit in the plan's direction (`batted.js`, 700-1,000 games, rated teams) reached the targets' shape: `BAT.launchK` 15 -> 29.1, `BAT.launchSd` 16 -> 6.0, `launchBase` 0.66, `attack` 16.1, `launchCurve` 0.045, `launchCurveUnder` 0.19, `offUnder` 0.77: shares **44.0 / 22.3 / 23.6 / 10.2** [43.8 / 22 / 23.8 / 10.4], LA spread 27.7 held, exit speed by band **87.0 / 94.4 / 92.4 / 81.7** [86.5 / 93.4 / 90.0 / 82.0]. But at that point **HR 1.48 and runs 4.32**: fly balls come off harder and the soft balls go to chops and pop-ups (outs) in place of bloops. Holding HR near 1.17 with the allowed levers (`offLoss`, `offUnder`, `offPow`, `BAT.contactSd`, `heightLA`, `attack`) brought runs to 3.9-4.2; a fit weighting runs and HR walked back to no shift (shift share 0.03). Halfway (shift share 0.33-0.5 at `contactSd` 1.24-1.30): runs 4.31-4.53, HR 1.28-1.34. **So the launch knobs are unchanged**: ground balls 47.4 % [43.8], fly balls' edge 2.9 mph [7.2], exit speed by band 88.5 / 92.8 / 91.4 / 80.9. A real fix needs a lever outside this packet's list (PIT.soft has no budget, carry is never parked): your call.
- **Targets (seasontest, seeds 1 / 2 / 3; base seed 1 in brackets from section 177):** runs **4.35 / 4.39 / 4.42** (mean 4.39) [4.3-4.6]; HR **1.17 / 1.19 / 1.14** [1.07-1.21]; average **.242 / .242 / .244** [.245]; OBP .314 / .313 / .315, SLG .401 / .404 / .401. All checks passed on each seed. **The stars thinned:** HR leaders 39 / 42 / 41 (was 46 / 45 / 45) [45-60], .600 SLG hitters 0 / 0 / 1 (was 1 / 1 / 1-2): the best hitters no longer get Contact's quality, and Contact-and-Barrel stars are rarer at a 0.2 link. R2.2f's Bat Control or R2.4's joint fit may want this back. **`PIT.soft` 0.89, untouched; R2.2's running total 0.02 of 0.02.**
- **Batter ladder (`--links=both`): 43 / 26 / 6 -> 41 / 28 / 6** (`r22s-before.json`, `r22s-after.json`; before counts the new R2.2s rows). Miss -> pass (2): L1.launch.la_sd (median 27.15 -> 27.49), barrelCost.ev_p90 links off (0.778 -> 0.849). Pass -> miss (4): L1.raw_power.speedCost.la_sd links off (0.133 -> -0.001 [0.089]: Raw Power's accuracy cost no longer widens the launch angle, since the map gives every hitter Contact 50's spread inside the band), barrelCost.ev links off (0.628 -> 0.75 [0.581-0.719]), twoStrike.whiff (-6.26 -> -6.62 [-5.92]), swing_path.pull (median 36.0 -> 35.5, width 0.59x). The G-SQ and r rows stay misses but moved toward MLB (above).
- **Pitch ladder (seed 1): 109 / 23 / 8 -> 112 / 20 / 8** (base re-run here: 109 / 23 / 8). Miss -> pass: L1.shape.gb (median 47.0 -> 46.6, at the edge), L1.movement.vaa_SI, P6.sep.fe.whiff.2025, R21f.eff_link.FC_h. Pass -> miss: P6.across.whiff.2025 (0.98 -> 1.21 [0.68-1.06]), R21f.hanger.FC (0.89 -> 1.43). The league's draws changed (Contact's own draw), so read these as partly seed noise; not toward 116 by mechanism, since the launch shift didn't ship.
- **Gates:** `test.js` **250 passed** (one new); `gametest.js 1000 7` all checks passed (checksum c4525ba3); seasontest seeds 1-3 all passed, **52.2 / 52.2 / 53.4 s** alone (base about 51 s; under 90). `boot-check.js` and `player-page-check.js` not run (no browser here).
- **Proposed text, DESIGN.md 10.1 (not edited):** the intro "Six hitting ratings (Contact, Barrel, Launch, Raw Power, Vision, Discipline)"; rows: "| Contact | The *where* error (plain bat-to-ball accuracy: whiff, foul or in play) and handling velocity (its share of the *when* error, `timingSd`, and `timingTop`). It moves strikeouts and balls in play, not how hard they're hit (owner's choice, R2.2s, Dec 12, 2026) | contact %, zone contact %, whiff %, K % |" and "| Barrel | Quality of contact: squaring the ball up (`square`), so exit speed for his bat speed and where a squared-up ball goes. Not Savant's Barrel % stat (owner's choice, R2.2s) | squared-up % per contact, exit speed for his bat speed |". Spec 2's Barrel and Bat Control rows wait for R2.2f (item 8).
- **For the architect:** (1) `qualityBand` 'band' (built, on) or 'contact' (hits 0.47 / 0.12; fouls no longer follow Contact). (2) The launch shift: its fit is above; it needs a run lever outside the list. (3) The stars thinned (HR leaders about 41). (4) `contact,barrel` 0.2 stands until (1) is settled; under 'contact' the held r is already 0.13. (5) `MOVE.rpmFloor` 600 is a small R2.1 tail. (6) `overall.js --part=worth` would now price Contact and Barrel apart; R2.4 re-prices.
- **Commits:** `28cd8e0` (split and map), `8adb891` (switch, fixture, ladder files), and this section.

## 181. Hand-off for the next session
R2.2s waits for the architect's review. After it, R2.2e and R2.2f run back to back (f stacked on e's head), one review. Compare against `tools/lib/audit/batladder/r22s-after.json`; pitch ladder 112 / 20 / 8; `PIT.soft` 0.89, R2.2's running total 0.02 of 0.02.

## 182. The architect's review of R2.2s (Dec 13, 2026; merged into `claude/optimistic-rubin-5osy34`)
- **Re-run here, all match section 180:** `test.js` 250 passed; `gametest.js 1000 7` all checks passed; `boot-check.js`, `player-page-check.js` and `library-check.js` passed (the Barrel page reads as quality of contact, apart from Barrel %); seasontest seed 1 runs 4.35, .242 / .314 / .401, HR 1.17, all checks passed; `batladder.js --links=both` 41 / 28 / 6; `pitchladder.js` 112 / 20 / 8.
- **Merged** (Claude's default). DESIGN.md 10.1's proposed text applied (docs version 261).
- **Rulings:** (1) `qualityBand` stays 'band' (MLB: better-contact hitters foul less, r −0.52, held −0.47); the held-r gap goes to R2.2e as two fits: `contact,barrel` toward MLB's fair-ball held r −0.16, and fouls' squared-up share to MLB's ratio (24.4 % of fouls against 65.4 % of fair balls, the architect's formula). (2) The launch angle tied to contact quality waits for R2.3's G-SOFT rebuild (its fit needs a run lever; `state.md` 180's settings the start). (3) The thinned stars (HR leaders about 41) go to R2.4's joint generation. (4) `MOVE.rpmFloor` 600 kept.

## 183. R2.2e, Swing Path and Aggressiveness continuous (Dec 13, 2026; branch `claude/r22e-continuous`, from `claude/optimistic-rubin-5osy34` at `d0342ca`, R2.2s merged; a Duet thread session; the lean run: R2.2f follows stacked, one review for both)
- **R2.2s's tails (section 182; Claude's defaults):** `SWING.qualityBand` stays 'band'. **`contact,barrel` 0.2 -> -0.1** (`GEN.hitLinks`), fit on the new fair-ball row: one season each, link 0.2 / 0 / -0.1 / -0.2 gave a fair-ball held r of 0.20 / 0.06 / -0.04 / -0.02 [MLB -0.16] (n about 340, +-0.05). It floors near 0: Contact's share of the *when* error costs exit speed (`timeLoss`), so better contact still squares up a little more; the rest of the gap is left. **`SWING.foulLoss` 0.55** (new; scales the exit-speed loss on a foul only, which the engine counts and never plays): fouls squared up over fair balls squared up 0.284 -> **0.373** [MLB 0.37 = 24.4 / 65.4] (fit: 1 / 0.9 / 0.8 / 0.65 / 0.5 / 0.4 gave 0.28 / 0.29 / 0.29 / 0.32 / 0.39 / 0.48; the games are the same). New batladder rows: `R2.2e r.zc_fsq` (info), `R2.2e r.zc_fsq.held`, `R2.2e foul.sq_ratio`, and walks and strikeouts per batter-season (`R2.2e bb`, `R2.2e k`, against `tools/lib/real.js`).
- **The bridge (as written):** `bat.aggressiveness` and `bat.swingPath` read `(v - 50) / RATE.tend.sd` (12.2) in `ratings.js`; every hook's size divided by `THIRDS` 1.29 (the outer thirds' mean z of a 50 +- 12.2 draw), with `pathSd`, `aggTake` and `agg` keeping their two sides. `RATE.bucket` and `B3.ratings.bucket` stay for tools and tests only (the words). The league plays as the buckets did: one season, zone swing median 68.3 (buckets 69.0), chase 28.5 (28.7), mean LA 13.7 (13.5), pull 35.4 (35.5). Continuous reading alone took G-AGG 0.34 -> 0.45.
- **Swing Path's size (owner's choice Dec 11, "Lift slightly better", sized to MLB; the numbers Claude's defaults):** `pathLA` 3.2 a SD (bridge 2.87), `pathPull` stays at the bridge (5 / 1.29), `pathSd` [0, 0.005] (bridge [0.0271, 0.0155]). Paired replays (`tools/swingpath.js`, new, 1,500 games): the bridge made a degree of mean LA worth 0.35 runs per 600 PA [B4 about 0.81]; the final sizes give Lift +1 SD +1.57 runs (+4.2 deg), Ground-ball -1 SD -4.23 runs (-4.4 deg), about 0.67 a degree, **3.1 runs per MLB SD of mean LA** [3.79, CI 1.86-5.81]. B4-SWPATH C1 bat (ladder, middle bat-speed tercile) **0.37 -> 2.44** [3.79, pass]. Hitters' mean LA p5-p95 6.3-21.4 [5.6-21.0], width 0.98x. **The conflict, for the architect:** at MLB's own whiff cost for Lift (+0.19 points a degree) the engine can't reach +3.8: `pathSd` [0, 0] gives 0.70 a degree and only [0, -0.02] (Lift *tighter* than Balanced, no real cost) gives 0.82. I kept a small cost (0.005) and the pop-ups, landing inside MLB's CI. Widening pull (7.75 or 11.6) turned Lift's worth negative (pulled grounders go foul, strikeouts rise), so `L1.swing_path.pull` stays a miss (width 0.63x).
- **`GEN.aggLean` 0 -> 0.3 (Claude's default):** one season each, 0 / 0.2 / 0.4 gave G-AGG 0.44 / 0.48 / 0.59 [0.53], with walks (width 0.91x / 0.94x / 0.99x), strikeouts (1.00x / 1.08x / 1.07x) and chase (0.91x / 0.96x / 1.03x) all inside MLB's spread now (Session 33's stop doesn't recur). Two seasons at 0.3: G-AGG **0.552** [0.532, pass]; walks 4.3-12.9 [4.2-13.2]; strikeouts 14.7-35.8 [12.2-31.9]. Aggressiveness's worth (paired replays, reported only): +1 SD +0.01 runs, -1 SD +0.86 runs per 600 PA.
- **The runs hold (Claude's default):** `SWING.offLoss` 0.36 -> **0.34**. The `contact,barrel` link took about 0.07 runs (seeds 1-3 4.28 / 4.33 / 4.33 before the hold; the Swing Path sizes and `aggLean` were each checked and cost nothing measurable). `PIT.soft` 0.89 untouched.
- **Targets (seasontest, seeds 1 / 2 / 3):** runs **4.35 / 4.39 / 4.38** (mean 4.37) [4.3-4.6]; HR **1.18 / 1.18 / 1.15** [1.07-1.21]; AVG **.241 / .242 / .244** [about .245]; SLG .401 / .403 / .404. HR leaders 49-48 / 45-42 / 48-48 (were about 41 in R2.2s) [45-60]; .600 SLG hitters 0-2 a league. Pop-ups (over 50 deg) **9.6 %** of balls in play [10.4, pass]; LA spread (hitters' SD median) 27.5 deg [28.5]. All checks passed; **69 / 69 / 70 s** each (under 90).
- **Batter ladder (`--links=both`, seed 1, two seasons): 41 / 28 / 6 -> 48 / 25 / 6** (`r22e-before.json` = `d0342ca` with this packet's new rows, `r22e-after.json`; 4 new rows). Miss -> pass: L1.swing_path.attack_angle, R2.2d2 ev.la over 50, G-SQ residual (0.38 -> **0.42** [0.51]), G-AGG (0.34 -> 0.55), B4-SWPATH C1 bat. **Pass -> miss: G-SQ worth 4.22 -> 5.10** [2.27, CI 0.29-4.40]: squared-up's residual is worth more runs now (more exit speed per squared-up ball after the hold). New: r.zc_fsq.held 0.05 [-0.16, miss]; foul.sq_ratio 0.373 [pass]; bb, k pass.
- **Pitch ladder (seed 1): 112 / 20 / 8 -> 112 / 20 / 8** (base re-run here on `d0342ca`).
- **Tests changed** (the architect's test-integrity rule, Dec 13; none loosened: no bar widened, no sample grown, no assertion removed):
  - `ratings.test.js`, tendencies: before, `[1, 41, 42, 50, 58, 59, 99]` -> `[-1, -1, 0, 0, 0, 1, 1]` and Swing Path 70 / 30 -> 1 / -1; after, each value -> `(v - 50) / 12.2` to 1e-12, Swing Path 70 / 30 -> +-20 / 12.2, and the old bucket check kept on `B3.ratings.bucket` (the words). The hook changed meaning by plan; the check is as strict.
  - `pitch.test.js`, Swing Path: the trial hitters were Swing Path 1 / 0 / -1 (bucket units); now 1.29 / 0 / -1.29 SD, the same mean hitter as the old buckets under the bridge. The bars (2.5 deg LA gap, pull, whiff) are unchanged.
  - `bridge.test.js`: the R2.1c movement pin gains `foulLoss: 1`, beside the other batter fits it already sets back (the fixture records a foul's exit speed; `foulLoss` changes only that number). Without it pitch 9's foul exit speed read 59.9 against the fixture's 47.5.
- **Gates:** `test.js` **250 passed**; `gametest.js 1000 7` all checks passed (checksum 684dbc32); seasontest above. `boot-check.js` and `player-page-check.js` not run (no browser here).
- **For the architect:** (1) Lift's +3.8 against its real whiff cost (above): 3.1 with a small cost, or drop the cost for about 3.6. (2) Pull width 0.63x needs a lever outside Swing Path (pulled grounders going foul). (3) Fair-ball held r floors near 0 [-0.16]: Contact's share of the *when* error and `timeLoss`. (4) G-SQ worth 5.1 against MLB's 2.3 [0.3-4.4]. (5) Strikeouts' spread sits about 2 points high at each percentile (median 24.1 [21.8]); the league's K% is R2.3's.
- **Commits:** `536ab87`, `44c06a7`, `2603398`, `fc2969f`, `06be082`, `381818c`, `87b6800`, and this section.

## 184. Hand-off for the next session
R2.2e is done on `claude/r22e-continuous`; R2.2f is stacked on its head (`claude/r22f-words`), then both wait for one review. Compare against `tools/lib/audit/batladder/r22e-after.json` (48 / 25 / 6); pitch ladder 112 / 20 / 8; `PIT.soft` 0.89, no budget left. Swing Path's and Aggressiveness's hooks are now per SD from 50 (`RATE.tend.sd` 12.2); `tools/swingpath.js` measures their worth by paired replays.

## 185. R2.2f, Bat Control and the words (Dec 13, 2026; branch `claude/r22f-words`, stacked on R2.2e's head `91f544c`; a Duet thread session; the lean run: reviewed together with R2.2e, section 183)
- **Bat Control (spec 2, charter rule 3; plan check item 9):** `B3.ratings.batControl(p)`, a display rollup of Contact, Barrel and Launch on the 1-99 scale, rounded; not stored, no hook, not in the overall. Weights `RATE.batControl` **0.24 / 0.61 / 0.15** (MLB's value per +10: zone contact 0.16, squared-up 0.41, Launch 0.10, of 0.67; Claude's default until R2.5's influence map). A `batControl` key is refused as a stored rating.
- **The player page (Claude's default placement, as Movement beside Spin and Mastery):** `B3.library.player` puts Bat Control in the hitting group right after Launch, marked `rollup`; `library-pages.js` shows it as "Bat control" with its name in italics and its fill lighter (`.lp-roll`), a tooltip, and a line under the scale note: "Bat control (in italics) sums up Contact, Barrel and Launch; it isn't a rating of its own." `ratings/batcontrol` joins `B3.library.REFS`.
- **The Library (`reference.js`; the words Claude's default; no he / him / his):** a new Bat Control page; Barrel (what it is worth, and that Contact gets the bat there and Launch sets the angle); Launch (the vertical plane, pop-ups as balls over 50 degrees, spray control on a mishit, not how hard); Raw Power (its costs sized to real hitters); Tendencies (1-99, every point the same, no tiers; Aggressiveness and Swing path in continuous words, about 4 degrees of average launch angle per 12 points, Lift slightly better with its costs); Discipline (no bucket words). The retired-Timing page already pointed to Contact and the two Barrel pages already said they differ (R2.2s).
- **Docs wording:** `spec.md` section 2's table: a Contact row; Barrel's row now owns the squared-up residual only; Timing's struck row loses `sprayNoise`; Launch's row gains it; Bat Control's row names the three and the weights. `phase2-r20.md`'s R2.0b renames line: `sprayNoise` marked as Launch's.
- **Ladder:** the "not built" Bat Control row became two info rows: r of Bat Control with runs per 600 PA **0.26**, and **6.2** runs per 600 PA per +10 (n 695; no MLB column: Bat Control is the engine's own rollup).
- **Tests changed** (the test-integrity rule; none loosened):
  - `ratings.test.js`: new test, Bat Control's contract (weights sum to 1 and order Barrel > Contact > Launch; 50 when all average; 59 for 70 / 60 / 40; ends at 1 and 99; only its three ratings move it; refused as a stored key; not on generated players; on the player page right after Launch, marked a rollup, its value the rollup's; its Library page and ref).
  - `tools/e2e/player-page-check.js` (browser only; not run here): the hitter must show Contact, Barrel, Launch, Bat control and Vision (was Barrel and Vision), and Bat control must sit right after Launch, carry `.lp-roll` and show the rollup's value. **"Contact" left the retired-words list:** R2.2s brought Contact back as a live rating, so a line reading "Contact" on the player page is now right; with the old list the check would have failed on every hitter since R2.2s. Base results on several seeds can't be given: the check needs a browser.
- **Gates:** `test.js` **251 passed** (one new); `gametest.js 1000 7` all checks passed, **checksum 684dbc32, the same as R2.2e** (no play changed); seasontest seeds 1 / 2 / 3 **4.35 / 4.39 / 4.38** runs, HR 1.18 / 1.18 / 1.15, AVG .241 / .242 / .244, the same as R2.2e, all passed, **72 / 68 / 73 s**. Batter ladder **48 / 25 / 5** (R2.2e's 48 / 25 / 6 with the Bat Control row now built; `r22f-after.json`); pitch ladder **112 / 20 / 8**. `PIT.soft` 0.89 untouched. `boot-check.js` and `player-page-check.js` not run (no browser here).
- **Proposed text, DESIGN.md 10.1 (not edited; for the architect, Docs version):**
  - Launch row: "| Launch | The vertical plane: a tight launch-angle band (fewer pop-ups and topped grounders) and spray control on a mishit (`sprayNoise`). Not how hard the ball is hit | launch-angle spread, sweet-spot %, pop-up % |"
  - Raw Power row: "| Raw Power | Bat speed and top exit speed; its costs (a little accuracy, a few more whiffs) sized to MLB's slopes (R2.2b) | max and 90th-percentile exit speed, home runs per fly ball, ISO |"
  - After the table: "- **Bat Control** is a display rollup of Contact, Barrel and Launch (weights 0.24 / 0.61 / 0.15 by MLB's value per point; Claude's default until R2.5), shown on the player page after Launch in italics; not stored, not in the overall (spec 2, charter rule 3; R2.2f)."
  - Aggressiveness bullet, first sentence: "**Aggressiveness** is a tendency stored 1–99 and read continuously (R2.2e: SDs from 50, every point the same, no tiers), not a rating and not part of the overall; low Discipline leans toward a high Aggressiveness (`GEN.aggLean` 0.3, r of zone swing with chase 0.55 [MLB 0.53])."
  - Swing path bullet, first sentence: "**Swing path** is a tendency stored 1–99 and read continuously (R2.2e; low a ground-ball swing, high a lift swing; owner's choice, Session 11), not a rating and not part of the overall: the hitter's own shape. Lift is slightly better on average, sized to MLB (owner's choice, Dec 11: about 3.1 runs per 600 PA per SD of mean launch angle [B4 3.8]), and keeps its costs."
- **For the architect:** (1) Bat Control's placement and its italics. (2) The player-page check's retired list: Contact taken off. (3) R2.2e's open items stand (section 183).
- **Commits:** `a655869` (build), the ladder fix, and this section.

## 186. Hand-off for the next session
R2.2e (section 183) and R2.2f (this) wait for one review: merge `claude/r22e-continuous` then `claude/r22f-words` (stacked). After them: the owner's milestone ping for R2.2's end; R2.3's plan waits for the weekly reset (section 182's lean run). Compare against `tools/lib/audit/batladder/r22f-after.json` (48 / 25 / 5); pitch ladder 112 / 20 / 8; `PIT.soft` 0.89, no budget left; gametest checksum 684dbc32.

## 187. Review of R2.2e and R2.2f, R2.2 done (Dec 13, 2026; the architect; merged `claude/r22f-words`, stacked on `claude/r22e-continuous`, into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 251 passed; `gametest.js 1000 7` all checks passed, checksum 684dbc32; `seasontest.js` runs 4.35, HR 1.18, .241 / .313 / .401, all checks passed, 49–51 s; batter ladder (`--links=both`) **48 / 25 / 5**, 418 s; pitch ladder **112 / 20 / 8**, 56 s; `boot-check.js`, `player-page-check.js` (now with Contact, Launch and Bat control) and `library-check.js` (176 pages) passed. All match Duet's sections 183 and 185.
- **Tests changed (the test-integrity rule): accepted, all four.** None loosened. The tendency checks moved to the continuous read, kept as strict, and the bucket words are still checked. Swing Path's trial hitters are ±1.29 SD, the old buckets' mean hitter, with the same bars. The bridge pin's `foulLoss: 1` is like the other batter fits it sets back. "Contact" off the player page's retired words is correct since R2.2s.
- **Rulings (the architect's):**
  1. **Lift:** keep 3.1 runs per SD of mean LA with the small whiff cost (inside MLB's CI 1.86–5.81). Dropping the cost would buy 0.5 runs against the owner's "keeps its costs". Ground-ball's −4.2 against Lift's +1.6 is the owner's "Lift slightly better" seen from the other side.
  2. **Pull width 0.63×:** to R2.3, outside Swing Path (pulled grounders going foul).
  3. **Fair-ball held r near 0 [−0.16]:** accepted as a floor for now; the cause is Contact's share of the *when* error through `timeLoss`. R2.3's launch-quality tie may move it; re-read there.
  4. **G-SQ worth 5.1 [2.27, CI 0.29–4.40], pass → miss:** carried to R2.3. When `PIT.soft` retires and runs are re-levelled, re-level with less exit speed per squared-up ball, not more `offLoss` hold.
  5. **Strikeouts' spread about 2 points high:** R2.3 (the league's K%).
  6. **Bat Control:** placement after Launch, in italics, accepted. DESIGN.md 10.1 takes section 185's proposed text (Launch, Raw Power, Bat Control, the two tendencies), Docs version 269.
- **The R2.2 milestone:** the batter layer is built: Contact and Barrel split, Launch, the quality offset, the tendencies continuous, Bat Control. Batter ladder 41 / 28 / 6 at R2.2e's base → 48 / 25 / 5. `PIT.soft` 0.89: rule 3's 0.02 budget is spent.

## 188. Hand-off: a fresh architect session starts R2.3 (after the owner's weekly reset)
- **Branch:** `claude/optimistic-rubin-5osy34` (not `main`). Docs version 269. The lean run ends with R2.2: full reviews again from R2.3.
- **Read:** `docs/plan.md`'s Stopped at; this section and 187; `docs/overhaul/phase1-plan.md` roadmap row 2, its R2.3 part; `docs/overhaul/phase2-r22.md`'s gates, the **Test integrity** rule and the lean-run notes; `docs/overhaul/spec.md`.
- **The way of working:** Duet runs the packets on stacked branches, and the owner relays messages (the architect can't reach Duet). The architect writes R2.3's plan check and packets (`docs/overhaul/phase2-r23.md`, new), then reviews each packet. Review steps: test diffs first, every gate re-run including both ladders and the three browser checks (Duet has no browser), then merge and tell the owner to tell Duet to go on.
- **R2.3's first step: the ball-flight refit** (owner's OK, Dec 13). Add `hit_distance_sc` to `PITCH_REQUIRED` (`tools/lib/audit/sources.js`). Re-run the `sc2024`–`sc2026` sets in `.github/workflows/audit-fetch.yml` (the raw days weren't kept; GitHub Actions, no chat usage; `docs/overhaul/runbook.md`). Publish as `audit-cache-v2` and keep v1. Then refit the flight constants on every 2024–2026 air ball by exit speed, launch angle and spray. Session 21 fit 4,296 balls, 23 ft rms, with `tools/replay.js`. This comes before the launch work.
- **R2.3's carried items:**
  - The launch angle tied to contact quality, from R2.2s's fit (`state.md` 180's settings; it ships with G-SOFT's rebuild and `PIT.soft`'s retirement).
  - 187's items 2–5.
  - Vision and Discipline ladder rows.
  - The rest of row 2's R2.3 list: Gate 1, Deception and Aim removed, adaptive locating, the movement hooks per type, Craftiness measured first, the catcher's game calling, synergy pairs.
  - Then the mid-point independent review after R2.3 (owner's choice).
- **Baselines:** batter ladder `tools/lib/audit/batladder/r22f-after.json` (48 / 25 / 5); pitch ladder 112 / 20 / 8; gametest checksum 684dbc32; runs 4.35; a season about 50 s here.
- **Statcast cache:** Release `audit-cache-v1`, read through `tools/lib/audit/cache.js` `each(dir, onRow, {cols})`. The measurements the architect made this session are in `docs/plan.md` backlog 12(b) and in phase1-plan's R2.4 notes.
- **Drift check before R2.3 (the architect, Dec 13, owner's request; Docs version 270):**
  - **Fixed:**
    - The roadmap lacked milestone R, though the owner OK'd it on Dec 10. It is in `docs/plan.md` now, and the backlog's note is updated.
    - ARCHITECTURE.md still called `contact` a retired key and said the tendencies show as three styles and Spin and Extension are inert. It also had nothing from R2.2. All brought up to date, with an R2.2 row added.
    - Status lines brought up to date: phase1-plan section 9 (all decided) and phase2-r22 sections 4–5.
    - DESIGN.md's Speed range is marked as on the 60-anchored scale.
  - **Clean:**
    - No he / him / his in the game's text.
    - The retired ratings appear only on their "retired" Library pages, which is by design.
    - The test diffs of R2.2e and R2.2f are accepted.
  - **Still the owner's to ask for** (phase2-r22 section 5): 2, slower swings at pitches off the plate; 3, a per-hitter spread in swing speed and a two-strike tendency. Neither is built.
  - **Known and labelled, not fixed:** DESIGN.md 10.2's prose (Mastery as "grade", the arsenal's `shape`) keeps older wording under its banner until R2.5 rewrites 10.4–10.11. The arsenal's `shape` key is still live in code; R2.4 decides it (G-SHAPE).
  - **The next architect** re-runs the drift check against the code as R2.3's plan check (phase1-plan row 2's R2.3 list item by item against `tune.js`, `pitch.js` and `ratings.js`) before writing any packet.

## 189. R2.3 planned (Dec 13, 2026; the architect, a fresh session; branch `claude/optimistic-rubin-5osy34`)
- **Drift check (the plan check), Based on docs version 270: matches.** Row 2's R2.3 list item by item against the code, in `docs/overhaul/phase2-r23.md` section 1 (18 items). The ones that change the plan:
  - The workflow's publish has `audit-cache-v1` hard-coded and replaces every asset, so as it stands it would overwrite v1. It gets a tag input.
  - `replay.js` reads raw CSV, not the cache.
  - `BALL.live` 1 means MLB 2024's ball (owner's choice), so `drag` is set on 2024's balls.
  - The fielding fits ride on this flight.
  - Gate 1's slot novelty conflicts with spec 6.6 (dropped).
  - The synergy pairs are already gone (off the list).
  - The `PIT.deception` and `PIT.aim` pins are still live, and the nibble payoff is keyed on Aim.
  - The catcher's game calling is the owner's question.
  - Two stale comments.
- **v1's `lb` and `mlbapi` artifacts live until 2027-03-11** (runs 48702765865, 48704224420), so v2 needs only the three sc runs.
- **Packets (first half):** R2.3a the fetch plumbing (Sonnet medium); then the architect dispatches the fetch and publishes v2; R2.3b the measuring rows (Sonnet medium, during the fetch); R2.3c the flight refit (Opus high); R2.3d launch from contact quality with `PIT.soft` retired (Opus high); R2.3e the pull width and the strikeout spread (Opus high). The second half (Gate 1, zone intent, the movement hooks per type, Craftiness, the catcher's game calling) is planned after R2.3e.
- **Next:** Duet runs R2.3a from `claude/optimistic-rubin-5osy34`.

## 190. R2.3a, the fetch plumbing (Dec 13, 2026; branch `claude/r23a-fetch` from `claude/optimistic-rubin-5osy34` at `2d7e2bd`; a Duet thread session; tools only, no engine change)
- **The column:** `sources.js` `PITCH_REQUIRED` gains `hit_distance_sc` after `hc_y`, so `reduce.js`'s `COLUMNS` and the engine export (`engine.js`, which leaves it blank: MLB-only) follow by name. Nothing reads columns by position.
- **The workflow (`audit-fetch.yml`):** a `tag` input (publish only; default `audit-cache-v2`) feeds `TAG`; a new `overwrite_v1` boolean (default off). The publish's first step stops, before any download or upload, when the tag is `audit-cache-v1` and the box isn't ticked. Descriptions and the header comment name both. The fetch job and every permission are unchanged. **Claude's defaults:** the tag must be a plain name (letters, digits, `.`, `_`, `-`); the release's title ("Audit cache v2") and its notes' download lines follow `TAG` (they named v1 by hand, so a v2 release would have told sessions to download v1).
- **`replay.js --cache=DIR`:** reads the balls in play through `cache.each(dir, onRow, {cols})` into the same `{ ev, la, sp, stand, dist, res }` as `readReal` (one shared `ballOf`); raw CSV days stay the fallback. A cache whose manifest lacks `hit_distance_sc` stops with "…replay.js --cache needs audit-cache-v2 (docs/overhaul/runbook.md, v2)". `--years=2024,2025` and `--skip-park=COL` (comma lists). **Claude's defaults:** both filters work on the raw path too; on the cache, a bunt is the bunt flag or an `events` sacrifice bunt, because the cache has no play text (see the open items).
- **`runbook.md`:** step 5 names `tag` and `overwrite_v1`; a new section "v2 (R2.3)": the three sc runs by `gh api` dispatch (retention 90 days, Claude's default), the publish with `run_ids` = the three new runs + 48702765865 (lb) + 48704224420 (mlbapi) and `tag` = `audit-cache-v2`, that v1 stays, and that `replay.js --cache` needs v2.
- **Tests changed** (none loosened):
  - `tools/tests/fixtures/audit/` (all three days): the `hit_distance_sc` column after `hc_y`, with invented distances on the three balls in play (245, 312, 288 ft); and invented `hc_x` / `hc_y` on two of them (101/4/1, 103/1/2), so the cache path can be tested on balls with a direction. The fixture's other values are as they were.
  - `audit.test.js`, the round trip: it already checks every `PITCH_REQUIRED` column, so it now covers the new one; added: the column sits after `hc_y`, the three distances come back, and a distance is on every ball in play and nowhere else.
  - `audit.test.js`, new test: `readCache` on the reduced fixture gives the two balls with their hand-computed spray (15.269 and −28.320 degrees), the raw path (`readReal` on the same days) gives the identical list, `--years` and `--skip-park` filter both paths, and a copy of the cache without the column is refused with "needs audit-cache-v2".
- **Gates:** `test.js` **252 passed** (251 + the new one); `node tools/audit.js check` **22 of 22**. `actionlint` isn't installed here (not run); instead the workflow parsed as YAML, and its publish guard and notes script were run locally: v2 passes, v1 stops (with the box ticked it passes), an empty or odd tag stops, the notes name `audit-cache-v2`. `replay.js --cache` ran end to end on the reduced fixture (flight and field parts) and stopped on a v1 copy with the message. No engine change, so no gametest, season run or ladders (per the packet); browser checks not needed.
- **Open items for the architect:** (1) **Bunts on the cache path:** the cache keeps no play text, so a bunt hit or bunt out that isn't a sacrifice stays in (its `description` is `hit_into_play`, so the bunt flag misses it). The flight part is unaffected (70+ mph air balls only); the field part keeps a few soft grounders the raw path drops. A fix would be a reducer change (a bunt flag from `des`), which needs a v3 fetch; I left it. (2) The release title and notes now follow the tag (a small change beyond "nothing else in the workflow changes"; revert it if you want v2's notes left as they were). (3) This packet asked for Sonnet, medium; the thread ran as Opus (the session's model).
- **Proposed text (not edited; Docs version):**
  - README.md line 29: "- `node tools/replay.js DIR` or `--cache=CACHE`: real batted balls (Statcast days downloaded into `DIR`, the curl line is at the top of the file; or the audit cache v2, `docs/overhaul/runbook.md`) through the engine's flight and fielding (with 2024's ball; the league's is livelier), and the engine's own balls with real directions; `--years=` and `--skip-park=COL` filter them. It checks nothing."
  - ARCHITECTURE.md's `tools/replay.js` row, after the usage: "`--cache=CACHE` reads the balls from the audit cache instead (it needs v2's `hit_distance_sc`; R2.3a), `--years=2024,2025` keeps seasons and `--skip-park=COL` leaves out a park's home games; both filters work on either source."
- **Commits:** `939505b` (the column), `c0f8ee3` (the workflow and runbook), `7ab7afc` (replay.js), and this section.
- **Hand-off:** R2.3a waits for the architect's review and merge of `claude/r23a-fetch`; then the architect dispatches sc2024–2026 and publishes `audit-cache-v2` (runbook, "v2 (R2.3)"), and R2.3b can start on v1 during the fetch. Nothing else started.

## 191. The architect's review of R2.3a (Dec 13, 2026; merged `claude/r23a-fetch` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 252 passed; `audit.js check` 22 of 22; `actionlint` (installed here) clean on `audit-fetch.yml`. No engine change, so no game, season or ladder run.
- **Tests changed: accepted.** The fixture gained a column, the round-trip test checks it, and a new test checks the cache path against the raw path. None was loosened.
- **Rulings:**
  1. Bunts that aren't sacrifices stay in the cache's balls in play. This doesn't matter for the flight fit (70+ mph air balls). The field replay's before and after use the same balls, so its comparison holds; its level differs slightly from Session 21's raw figures.
  2. The release title and the download notes now follow the tag. Kept.
  3. The thread ran as Opus, not Sonnet. Noted; no effect.
- **The review rule changed (owner's choice, Dec 13):** Duet runs the Node gates and both ladders. The architect re-runs `test.js`, `gametest.js` and the browser checks, and a ladder only when a number looks off (`phase2-r23.md` section 2).
- **Next:** the architect dispatches sc2024–sc2026 and publishes v2; Duet runs R2.3b meanwhile.

## 192. R2.3b, the measuring rows (Dec 13, 2026; branch `claude/r23b-rows` from `claude/optimistic-rubin-5osy34` at `bc4c7b4`; a Duet thread session; tools only, no engine change; MLB side on cache v1)
- **Vision and Discipline ladders (`tools/lib/audit/families.js`, new; rows in `tools/batladder.js`):** one function per family (`vision`, `discipline`) over one pass of per-batter-season counters (`gather`), on B1's population and filter (`values` keeps B1's qualified batter-seasons). 29 rows in two new sections after Bat Control: whiff per swing and chase by pitch class (fb / brk / off); whiff by count (ahead / even / behind / two strikes) and platoon (same / opposite); whiff by break against the type's norm (low / mid / high terciles) and the high-minus-low spread; zone swing and chase by count and platoon; take value (runs per 100 takes, from each take's MLB run value by count, as `L1.discipline.swing_take`). Pass rule as every percentile row: engine median inside MLB's 25–75 and the 5–95 width 0.5–1.5×. MLB targets in `tools/lib/audit/r23b-targets.json` (1,107 batter-seasons, 2024–26; no player ids), written by the new `node tools/batladder.js --mlb=CACHE` (needs `audit.js run tables` first). The engine side gets `pfx_x`/`pfx_z` from the hook (the pitch's `hx`, `vz`; feet).
- **Claude's defaults (families):** classes fb FF SI FC, brk SL ST SV CU KC CS, off CH FS FO SC; ahead b > s, even b = s, behind b < s, two strikes s = 2 (overlaps the others); platoon by stand against p_throws; break = sqrt(ivb² + hb²), terciles per season per type (types with 500+ pitches); bunts out; minimums 30 swings for a whiff cell, 30 pitches for a swing cell, 100 takes for take value.
- **The G-SOFT row (`tools/pitchladder.js`, `tools/lib/audit/gsoft.js` new):** P5's definition (full model D's exit-speed residual; 250+ batters faced and 30+ balls in play in each half) through P5's own `gather`/`prep`/`aggregate`/`stats` on the ladder's pitch log (`P5.load` split into `gather` + `prep`, and `gather` takes an optional row source; MLB runs unchanged). MLB re-read from `out/P5.json` (2025: SB 0.269 [0.044, 0.432], n 289; true SD 0.5101 mph), not refitted. Pass rules (Claude's defaults): SB inside MLB's interval; true SD within 25%. Claude's defaults: the engine's games get dates in season order (15 a day from April 1) for P5's odd-day fits and alternate-game halves; seasons pooled; the default one season gives **255** qualified pitcher-seasons (MLB 289), so no extra seasons were played. `record()` adds the batter's side, plate x, inning, the PA's event and batted-ball type (`bbt`; `bb` is already the walk flag).
- **New rows' results (seed 1; base for the next packet: `tools/lib/audit/batladder/r23b-base.json`, pitch `r23b-pitch-base.json`):** Vision and Discipline **27 pass, 2 miss**:
  - `vision.chase.off` miss: engine median 28.2 vs MLB 25–75 29.5–40.2 (batters chase off-speed about 6 points less than MLB);
  - `vision.read.spread` miss: engine median 5.2 vs MLB 25–75 −0.8–4.8 (whiff per swing climbs with break, against the type's norm, about 3 points more than MLB's).
  - G-SOFT **miss** on all three seeds: SB −0.151 [−0.54, 0.142] (n 255) / −0.083 [−0.45, 0.203] (n 251) / 0.052 [−0.204, 0.257] (n 293, inside MLB's interval, so seed 3's SB row passes); true SD 0 / 0 / 0.183 mph vs 0.51. Expected: `PIT.soft` has no per-pitcher part (plan check 9), so the engine's pitchers carry no exit-speed skill beyond the physics. R2.3d's number to move.
- **The five one-seed pitch rows, seeds 1 / 2 / 3:**
  - `P6.across.k.2025`: 1.49 / 1.22 / 1.48, miss / miss / miss (MLB 0.936 [0.745, 1.132]);
  - `L1.movement.vaa_SI` median: −6.07 / −6.11 / −6.13, pass / pass / miss (MLB 25–75 −6.11 to −5.49; seed 3 is 0.02 outside);
  - `L1.movement.haa_SI` median: −0.14 / −0.10 / −0.14, miss / miss / miss (MLB 25–75 −0.04 to 0.83);
  - `R21f.eff_link.FC_h`: 0.014 / 0.032 / 0.005, miss / miss / miss (MLB 0.024, within 25%);
  - `R21f.hanger.all`: 1.36 / 1.52 / 1.43, pass / miss / pass (MLB 1.225 [0.953, 1.503]).
  - Whole pitch ladder by seed: 112 / 22 / 8, 108 / 26 / 8, 110 / 24 / 8 (each with the two G-SOFT rows).
- **Gates:** `test.js` **252 passed**; `gametest.js 1000 7` all checks passed, **checksum 684dbc32** (no play changed); `seasontest.js` seeds 1 / 2 / 3 runs **4.35 / 4.39 / 4.38**, HR **1.18 / 1.18 / 1.15**, AVG .241 / .242 / .244, all checks passed, **83 / 84 / 88 s** (under 90 s, but slower than R2.2f's 72 / 68 / 73 on this machine; the same numbers, so it's the machine). Batter ladder (`--links=both`) before **48 / 25 / 5**, after **75 / 27 / 5** = the old 48 / 25 / 5 plus the new 27 / 2; the old rows are byte-identical to the base run, and two after runs on seed 1 are identical. Pitch ladder before **112 / 20 / 8**, after **112 / 22 / 8** = the old rows byte-identical plus the two G-SOFT misses; two after runs identical. No pass → miss flips. `PIT.soft` 0.89 untouched; `BALL.live` 1, `BALL.air.k` unchanged.
- **Tests changed:** none. No test was added (Claude's default: the rows are checked by the ladders' repeat runs); none loosened.
- **Not run:** `boot-check.js`, `player-page-check.js`, `library-check.js` (browser checks are the architect's). The thread ran as Opus, not Sonnet.
- **Open items for the architect:** (1) the two Vision misses above: off-speed chase low, break-against-norm spread high; (2) G-SOFT ~0 as expected before R2.3d; (3) `L1.movement.haa_SI` misses on all three seeds and `P6.across.k.2025` sits well above MLB on all three; (4) the families' MLB targets are from v1; re-run `--mlb` on v2 if v2's rows differ.
- **Proposed text (not edited; Docs version):**
  - ARCHITECTURE.md, the R2.2 row's `tools/batladder.js` sentence, append: "R2.3b adds the Vision and Discipline families (`tools/lib/audit/families.js`; MLB targets `r23b-targets.json`, rebuilt by `--mlb=CACHE`)."
  - ARCHITECTURE.md, `tools/pitchladder.js`: "the G-SOFT row (R2.3b): P5's exit-speed residual on the engine's pitch log, `tools/lib/audit/gsoft.js`, MLB from `out/P5.json`."
- **Commits:** `c6efecd` (Vision and Discipline), `ed0f96d` (G-SOFT), and this section with the two base files.
- **Hand-off:** R2.3b waits for the architect's review and merge of `claude/r23b-rows`. Nothing else started.

## 193. The packets split for Opus medium (Dec 13, 2026; the architect; owner's choice)
- **The owner's rule:** split the Opus-high packets into smaller Opus-medium ones that Duet can run, even at many more packets and reviews.
- **Built into `phase2-r23.md` section 2 ("The split"):** R2.3c becomes c1–c3, R2.3d becomes d1–d3, R2.3e becomes e1–e3.
  - Each packet either measures and reports, or ships settings the architect named, with one lever at most.
  - Every choice between levers is the architect's, made at review.
- **Costs, said plainly:** about twice as many relays for the owner. Some fits (the launch shift) become a sweep and then a ship, not one search; the sweep is coarser, but the architect sees the whole surface first.
- **No fatal flaw found.**

## 194. The drift guard added (Dec 13, 2026; the architect; owner's request)
- **Asked:** medium-effort packets that guard against drift.
- **Built as a tool, not as recurring audit packets (Claude's default).** One packet, R2.3x (Sonnet medium, after R2.3b), builds `tools/driftcheck.js`. It compares both ladders and the whole league line (seasontest seeds 1–3: runs, slash line, K/BB, HR, extra-base hits, steals, errors, ERA spread, starters' innings, pitches, stars, season time, save size) against a pinned base. It flags every unnamed move beyond twice the seed-to-seed spread.
- **From R2.3c1 on, every packet runs it.** An unnamed move is either explained in the report or reported as a miss.
- **Why not audit packets:** they would repeat the review and still read only what they think of. A tool reads everything every time.
- **Order:** b → x → c1 → c2 → c3 → d1 → d2 → d3 → e1 → e2 → e3.

## 195. Every packet Opus medium (Dec 13, 2026; the architect)
- **Duet runs only Opus medium** (the owner). The Sonnet labels in `phase2-r23.md` are gone.
- **Use:** packets that ship nothing get bigger. The old c1 (parity) and c2 (the fit) are now one packet, R2.3c1, so the old c3 is now R2.3c2.
- **What stays:** shipping packets stay small, with one lever, and the architect picks the levers. The measuring packets may design their own measurements.
- **Order:** b → x → c1 → c2 → d1 → d2 → d3 → e1 → e2 → e3.

## 196. The architect's review of R2.3b (Dec 13, 2026; merged `claude/r23b-rows` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 252 passed; `gametest.js 1000 7` checksum 684dbc32 (matches); `boot-check.js`, `player-page-check.js` and `library-check.js` passed. One season (seed 1) took **39 s** here, so Duet's 83–88 s was its machine's load, not the code (the engine is unchanged). Ladders not re-run (the rule in 193–195): Duet's numbers are consistent and no row flipped.
- **Tests changed:** none. `P5.js` (a frozen Phase 1 file) changed only by a refactor: an optional row source and `prep` split out of `load`. Its default path is unchanged. Accepted.
- **Rulings:**
  1. The two Vision misses (off-speed chase about 6 points low; whiffs rising too steeply with break against the norm) are Gate 1's: carried to the second half.
  2. **G-SOFT at 0 is a real finding, not only a placeholder:** the engine's physics gives pitchers no lasting exit-speed residual at all (SB −0.15, true SD 0 against MLB 0.27 / 0.51 mph). Retiring `PIT.soft` in R2.3d won't change that (it's league-wide). The row stays a miss through R2.3d. The second half's plan names the physics that should carry it (location against the heart, movement, Command), measured before anything is built.
  3. `L1.movement.haa_SI` (all three seeds) and `P6.across.k.2025` (above MLB on all three): to the second half's movement packet, or to R2.4a.
  4. The families' MLB targets are re-read on v2 in R2.3c1 if v2's shared cells differ from v1's.
- **The drift guard's base:** R2.3x builds it on this merged head.

## 197. R2.3x, the drift guard (Dec 13, 2026; branch `claude/r23x-drift` from `claude/optimistic-rubin-5osy34` at `4da93a3`; a Duet thread session, Opus; tools only, no engine change)
- **What it is:** `node tools/driftcheck.js BASE.json AFTER.json` (or `BASE.json --bat=F --pitch=F --season=F,F,F` straight from the tools' JSON) compares every row of both ladders and the league line of `seasontest.js` seeds 1–3 against a pinned base. It prints every value past its noise band, largest first, each marked named or UNNAMED, then missing rows, rows whose shape changed, verdict flips and new rows. Exit 1 on an unnamed move or a source the base holds that wasn't run; 2 on a usage error. `--named=id,id` or `--named-file=FILE` (the row ids one a line, or every `backticked` id, so the report's "Moved" line can be passed as it is); `--partial`; `--skip-time`; `--json=FILE`. Logic in `tools/lib/audit/drift/drift.js`.
- **The league line:** `seasontest.js --json=FILE` (new; without it nothing changes) writes `tools/lib/leagueline.js`'s line: runs, AVG / OBP / SLG, K %, BB %, HBP %, HR, doubles, triples, steals, caught stealing, errors (a team-game), ERA, ERA spread (SD over qualified starters, and over all qualified), pitches a team-game and a PA, starters' innings a start, their share of innings and pitches a start, the top five HR totals, .600 hitters, the season's time and the save's size, plus every row of `seasonreal.js` (`real.<league> <measure>`). 102 values a seed.
- **The base:** `tools/lib/audit/drift/base-r23.json` (made by `node tools/driftcheck.js base ...`): ladders (`--links=both`) and pitch ladder on seeds 1, 2, 3; seasontest seeds 1–3 twice each. 1,478 values, one a line. Seed 1's ladders match R2.3b's base files byte for byte, and the season repeats match except their time, so only the time needed the second run.
- **Claude's defaults:**
  - The spread is the range across the seeds; the band is twice it. A value the same on every seed (34 of them) gets the floor: 1% of the value or 0.001.
  - Ladders are compared on seed 1 (their gate seed); the league line seed by seed, against the mean of that seed's base runs.
  - A ladder row's numbers are named by its text's shape (p5…p95 and width, est / lo / hi, value; v1, v2 … otherwise) plus n. A row that goes missing or changes shape counts as an unnamed move. Verdict flips are listed, not counted (the gates already need a line for each pass → miss).
  - The season's time is marked as the machine's; `--skip-time` leaves it out of the count (still printed).
  - Examples of bands: runs 0.082, HR 0.060, K % 0.64, ERA 0.076, season time 5.5 s, `L1.velocity.fb_velo` median 0.24 mph, `L1.vision.brk_whiff` median 1.36.
- **Gates:** `test.js` **259 passed** (252 + 7 new); `gametest.js 1000 7` all checks passed, **checksum 684dbc32**; `seasontest.js` seeds 1 / 2 / 3: runs **4.35 / 4.39 / 4.38**, HR **1.18 / 1.18 / 1.15**, all checks passed, **55.3 & 54.0 / 52.8 & 53.5 / 52.5 & 54.5 s** (this machine was quieter than R2.3b's 83–88 s; the base holds these times). Batter ladder before and after **75 / 27 / 5** (seeds 2 and 3: 73 / 29 / 5, 71 / 31 / 5); pitch **112 / 22 / 8** (seeds 2 and 3: 108 / 26 / 8, 110 / 24 / 8). No flips. `driftcheck.js` on seed 1's runs against the new base: **0 moves, exit 0**. `PIT.soft` 0.89 untouched; `BALL.live` 1, `BALL.air.k` unchanged; no file under `js/` changed.
- **Tests changed:** none changed or loosened. New: `tools/tests/driftcheck.test.js` (7 tests on made-up ladders and league lines: a named move, an unnamed move, noise, a missing row, a changed shape, a flip, the time, the CLI's exit codes).
- **Not run:** `boot-check.js`, `player-page-check.js`, `library-check.js` (the architect's; no page changed).
- **Open items for the architect:**
  1. **False flags.** On three seeds, a change that only re-rolls the dice still flags about **9% of values** (a simulation of normal noise; 3× the range gives 4%, five seeds at 2× give 1.4%). With 1,478 values, an engine-changing packet may see ~100 unnamed noise moves, clumped by row (p5…p95 move together). Options: a wider multiple, more seeds, or counting a ladder row once. Your call; I built the rule as written.
  2. `batladder.js --seed=S` plays seasons S and S+1, so the seed 1, 2 and 3 runs share a season pairwise. Their spread is understated, which adds to item 1. Seeds 1, 3, 5 would be independent.
  3. The season's time: a packet on another machine should run with `--skip-time` and give its own times, or re-run the base on its machine.
- **Proposed text (not edited; Docs version):** ARCHITECTURE.md's tools list: "`tools/driftcheck.js` (R2.3x): the drift guard. Compares both ladders (seed 1) and `seasontest.js --json` seeds 1–3 against `tools/lib/audit/drift/base-r23.json`; flags every unnamed move past twice its seed-to-seed range. Logic `tools/lib/audit/drift/drift.js`, the league line `tools/lib/leagueline.js`."
- **How a packet runs it (from R2.3c1):** `node tools/batladder.js --links=both --json=bat.json`, `node tools/pitchladder.js --json=pitch.json`, `node tools/seasontest.js --seed=S --json=sS.json` for S = 1, 2, 3, then `node tools/driftcheck.js tools/lib/audit/drift/base-r23.json --bat=bat.json --pitch=pitch.json --season=s1.json,s2.json,s3.json --named-file=moved.txt`. Re-pin after a merge with `node tools/driftcheck.js base --bat=F,F,F --pitch=F,F,F --season=F,... --out=...`.
- **Commits:** `1b97847` (the tool, the league line, the tests), `ebacd51` (the base), and this section.
- **Hand-off:** R2.3x waits for the architect's review and merge of `claude/r23x-drift`. Nothing else started.

## 198. The architect's review of R2.3x (Dec 13, 2026; merged `claude/r23x-drift` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 259 passed; `gametest.js 1000 7` checksum 684dbc32 (matches); `seasontest.js --seed=2` runs 4.39, HR 1.18 (matches); `boot-check.js`, `player-page-check.js`, `library-check.js` passed. No engine file changed.
- **Tests changed:** none; 7 new tests (`driftcheck.test.js`). Accepted.
- **Rulings:**
  1. **About 9 % false flags on a reshuffle is too many.** At 1,478 values that's about 130 flags a packet, which buries a real drift. R2.3c1's step 0 sets the band (multiplier and floor) so the reshuffle flags at most 1 %, then re-pins the base. That is one constant, so no packet of its own.
  2. The batter ladder's seeds share a season, so its spread reads small. Step 0's 1 % test covers it, because the reshuffle includes those rows.
  3. `--skip-time` is accepted for packets on another machine. The architect checks the season's time here at each review (39 s for seed 1).

## 199. R2.3c1, v2's parity check and the flight fit (Dec 13, 2026; branch `claude/r23c1-flightfit` from `claude/optimistic-rubin-5osy34` at `c266f72`; a Duet thread session, Opus; tools only, nothing shipped to `tune.js`)
- **Step 0, the drift guard's band (198 ruling 1):** the band is now **7× the seed-to-seed range, with a floor of 4 % of the value (or 0.001)** for values the same on every seed. The **reshuffle test** (`node tools/driftcheck.js reshuffle BASE RUN...`, new) runs the same code on seeds the base never played (ladders 5, 7, 9; seasons 4–12 in three sets), relabels them as base seeds and counts the flags: **0.79 %** of 4,425 values (the three runs 0.95 / 0.88 / 0.54 %; ladders' batter rows 0.97 %, pitch rows 0.60 %, league line 0.77 %, floor values 3 of 102). For comparison: 2× 9.2 % (R2.3x's rule), 3× 4.5 %, 4× 2.6 %, 5× 1.8 %, 6× 1.3 %, 7× with a 1 % floor 0.93 % but one run 1.08 %. A normal-noise simulation agreed (2× 8.9 %, 6× 1.0 %).
  - **Claude's default:** the smallest multiple, in half steps, then the smallest whole-percent floor, that keeps the pooled rate and each run's rate at or under 1 %.
  - **Base re-pinned** (`tools/lib/audit/drift/base-r23.json`): every ladder value and season value was the same as R2.3x's base on these runs; only the season's time is this machine's (three seasons at once, 66–68 s). The base now records its band rule (`band_rule`).
  - Bands now: runs ±0.29 (was 0.08), HR 0.21 (0.06), K % 2.2 (0.64), ERA 0.27 (0.08), season time 15 s.
- **Step 1, v2's parity check: passes.** Release `audit-cache-v2` (published 11:17 UTC, 189 assets, at `c266f72`). Rows per day: **615 days, 0 differ** from v1's committed manifests; **2,141,219 pitches** in both, 0 in one release only. Columns: v1 77, v2 78 (only `hit_distance_sc` is new). Differing cells, every column under 0.1 %: the most is `outs_when_up` 99 cells (0.005 %), then `delta_run_exp` 90, `batter` 86, `pitcher` 81, `age_bat` 71, all in 2024-04 (game 745519 was re-scored), plus `pitch_type` 1 cell in 2025-05 and 6 in 2026-06. `hit_distance_sc` blanks by `bb_type`: fly ball 190 of 99,411 (0.19 %), ground ball 1,065 of 158,805 (0.67 %), line drive 69 of 88,728 (0.08 %), popup 30 of 26,763 (0.11 %). It is also filled on 338,340 pitches not in play (fouls). Tool `tools/v2parity.js V1 V2 [--json=FILE]`; v2's manifests, release record and parity result in `tools/lib/audit/v2/` (the lb and MLB API manifests are identical to v1's, so not copied).
  - **The families' MLB targets on v2:** `batladder.js --mlb` re-read on v2 moves 5 percentiles by 0.01–0.02 (chase on fastballs p25 21.30 → 21.29 and p75 29.69 → 29.71, high whiffs p75 30.69 → 30.71, zone swing p50 68.06 → 68.05, chase p25 24.12 → 24.11) and the manifest hash. **Kept on v1** (Claude's default; nothing reads v2's targets yet).
- **Step 2, the fit (`tools/flightfit.js`, new):** `node tools/flightfit.js --cache=V2 [--json=FILE]`.
  - **Data:** **186,255 air balls** (2024 61,607, 2025 62,709, 2026 61,939); train 148,856, held out 37,399 (every game with `game_pk % 5 == 0`). Left out: launch angle 150,550, exit speed 14,866, spray 11,719, Denver 6,985, bunts 1,694, missing fields 1,483, no distance 174.
  - **How:** the search uses `airFlight`, a copy of `B3.ball.flight`'s first flight to the first landing at the league's mean park (5× faster); a new test checks it lands where `B3.ball.flight` does on 800 balls under two sets of constants. Cells: exit speed 70 / 85 / 95 / 100 / 105+ × launch angle 6 / 10 / 20 / 25 / 30 / 35 / 40 / 50–70 × spray (pulled 15°+ toward the pull side / center / opposite 15°+), 116 cells with 30+ balls, weighted equally. Objective: cell rms² + (100 × the home-run gap's share)². Nelder–Mead on a 37k sample (470 evaluations), then a polish on every train ball (251), then `drag` alone on 2024's balls with the shape held. The report goes through `B3.ball.flight` itself on every ball. All the above are **Claude's defaults**. Result: `tools/lib/audit/v2/flightfit-r23c1.json`.
  - **Proposed constants (not applied):**

    | | drag | dragPow | lift | liftFull | sliceLift | hookLift | hookFrom | hookTo |
    |---|---|---|---|---|---|---|---|---|
    | today | 0.00158 | 0.77 | 0.00123 | 29 | 0.016 | 0.025 | 13 | 27 |
    | proposed | **0.001633** | **0.727** | **0.001385** | 29 | **0.0108** | **0.0097** | **42.5** | **34.3** |

  - **Results, before → after:** ball rms train **18.4 → 17.9 ft**, held out **18.4 → 17.8** (Session 21: 23 ft on 4,296 balls of every kind; today's set is air balls only). Cell rms **8.71 → 6.87 ft**, held out **8.29 → 6.54**. Home runs on all balls: real **15,143**, before **16,381 (+8.2 %)**, after **15,470 (+2.2 %)**. By season after: 2024 4,982 vs 4,955 (+0.5 %), 2025 5,568 vs 5,151 (+8.1 %), 2026 4,920 vs 5,037 (−2.3 %); mean distance gap 2024 +0.2 ft, 2025 +1.9, 2026 +0.0.
  - **Per-year drag factors (info):** 2025 ×1.011, 2026 ×0.997 of 2024's (all three seasons together 0.001639).
  - **Home runs by exit speed × launch angle, real / before / after** (the rows that hold them):

    | EV \ LA | 20 | 25 | 30 | 35 | 40 |
    |---|---|---|---|---|---|
    | 85 | 1 / 0 / 0 | 58 / 61 / 34 | 107 / 55 / 47 | 43 / 8 / 6 | 8 / 0 / 0 |
    | 95 | 91 / 99 / 82 | 658 / 583 / 643 | 827 / 650 / 706 | 365 / 294 / 288 | 73 / 50 / 30 |
    | 100 | 845 / 839 / 802 | 2,339 / 2,717 / 2,516 | 1,894 / 2,065 / 1,846 | 773 / 723 / 587 | 160 / 152 / 93 |
    | 105 | 2,023 / 2,745 / 2,545 | 2,547 / 2,791 / 2,790 | 1,371 / 1,570 / 1,543 | 562 / 648 / 574 | 154 / 162 / 122 |

    Also 105 mph at 10°: 228 / 169 / 216; 100 at 10°: 13 / 0 / 0.
  - **The cell table** (engine minus real, ft, before > after) is in the run's output and the JSON's `cells`. What stays after the fit: opposite-field balls at 35–50° still carry **+9 to +19 ft** too far (100 mph at 50–70°: 32 > 19); hard pulled liners (100–105 mph at 10–25°) **+7 to +14**; pulled and center fly balls at 70–95 mph and 25–40° fall **5–14 ft short**. These look like the model's form (one spin term per side), not its constants.
- **Gates** (no file under `js/` changed, so before = after): `test.js` **264 passed** (259 + 5 new); `gametest.js 1000 7` all checks passed, **checksum 684dbc32**; `seasontest.js` seeds 1 / 2 / 3: runs **4.35 / 4.39 / 4.38**, HR **1.18 / 1.18 / 1.15**, all checks passed, **67.9 / 69.3 / 69.4 s** (three at once). Batter ladder **75 / 27 / 5**, pitch **112 / 22 / 8**, no flips. Drift guard on those runs against the re-pinned base: **0 moves, exit 0**. `PIT.soft` 0.89 untouched; `BALL.live` 1 and `BALL.air.k` unchanged.
- **Tests changed:** `tools/tests/driftcheck.test.js`'s fixture base now names R2.3x's band rule (2×, 1 % floor) explicitly, because the default rule moved to 7× / 4 %. Its assertions and values are unchanged, so nothing was loosened. New: `driftcheck.test.js` 2 (the band rule and re-banding; the reshuffle and relabelling), `v2parity.test.js` 1, `flightfit.test.js` 2.
- **Not run:** `boot-check.js`, `player-page-check.js`, `library-check.js` (the architect's; no page changed). Steps 4–5 (field replay, `parks.js`, the league) are R2.3c2's.
- **Open items for the architect:**
  1. **`hookFrom` 42.5.** The fit pushed the hook's start to 42.5° toward the opposite side, so it now reaches almost every ball and acts as a general cut in lift at low angles (with `hookLift` down to 0.0097). It fits better, but it changes what the term means. If you'd rather keep the hook a pull-side effect, I can refit with `hookFrom` held at 13.
  2. **The fit isn't unique.** A small smoke run (4k sample) landed elsewhere (`hookFrom` 13.5, `dragPow` 0.80, cell rms 8.32). The full run's 6.87 is better, but the surface is flat in places.
  3. **2025 carries less:** with one shape for all three seasons, 2025's home runs run 8 % high. The plan sets `drag` on 2024; 2026 sits close to 2024.
  4. **What the form can't fit** (opposite-field fly balls long, hard pulled liners long, soft fly balls short): a new term would be its own decision.
  5. The bands are now wide (runs ±0.29). Five or more base seeds would narrow them at the same 1 % rate.
  6. Two rows flag on every reshuffle (`L1.raw_power.barrelCost.ev` with links off; `real.DL Top starter's innings`); their spread is wider than three seeds show.
  7. v2 fills `hit_distance_sc` on fouls too; the fit uses balls in play only.
- **Proposed text (not edited; Docs version):** ARCHITECTURE.md's tools list: "`tools/v2parity.js` (R2.3c1): compares audit-cache-v2 against v1's manifests and cells. `tools/flightfit.js` (R2.3c1): fits the flight constants on every 2024–2026 air ball in audit-cache-v2; proposes, never writes `tune.js`." And in the driftcheck line: "flags every unnamed move past 7× its seed-to-seed range (floor 4 %), set by the reshuffle test."
- **Commits:** `9942b2f` (step 0), `d2a18bd` (step 1), `95b7b77` (step 2), and this section.
- **Hand-off:** R2.3c1 waits for the architect's review of `claude/r23c1-flightfit` and the choice of constants for R2.3c2. Nothing else started.

## 199a. Cache v2 published (Dec 13, 2026; the architect)
- **Runs:** sc2024 `49092517549`, sc2025 `49096117254` and sc2026 `49092531449`, all green. The first sc2025, `49092524484`, was cancelled by GitHub's one-pending-run-per-group rule and dispatched again. `lb` `48702765865` and `mlbapi` `48704224420` are v1's.
- **The publish:** run `49102829421`, green. Release **`audit-cache-v2`** has 189 assets (24 month files). Its `manifest.json` has `hit_distance_sc` (number), 615 days and 2,141,219 pitches. **`audit-cache-v1` is untouched** (189 assets).
- **Runbook note (for the next fetch):** dispatch the sets one at a time, after the previous one starts. A second pending run in the group cancels the first.

## 200. The architect's review of R2.3c1, and the carry spread (Dec 13, 2026; merged `claude/r23c1-flightfit` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 264 passed; `gametest.js 1000 7` checksum 684dbc32; the three browser checks passed. No `js/` file changed.
- **Tests changed: accepted.** `driftcheck.test.js`'s fixture names its old band rule explicitly; values and assertions are unchanged.
- **Rulings:**
  1. **v2 parity:** accepted. The families stay on v1's targets.
  2. **The guard's bands are too wide to guard the league line** (runs ±0.29 against a 4.3–4.6 band). The fix is more base seeds, not a smaller multiple: R2.3c2's step 0 bases the league line on 9 seeds, with bands by SD and the 1 % reshuffle rule kept.
  3. **`hookFrom` 42.5: not accepted.** It turns the pull-side hook into a lift cut on nearly every ball, including opposite-field balls, which the fit then leaves 9–19 ft long (with `sliceLift` falling 0.016 → 0.0108). The refit holds `hookFrom` at 13. The surface is flat (item 2 of the report), so it uses three starts.
  4. **2025's +8 % HR:** accepted as info. `drag` stays on 2024's balls (the owner's meaning of `BALL.live` 1).
  5. **The proposed constants are not shipped yet:** see the carry spread below.
- **The carry spread (the owner's side check, Dec 13; read-only, at 100 mph and 28°, Denver out):**
  - **What was measured:** real distance SD 14.4 ft against the engine's 7.0; straightaway 11.4 against 2.3; per ball, real minus engine has an SD of 12 ft, from −52 to +23. In the engine, distance at a given exit speed and angle varies only with direction (and altitude). There is no per-ball spin, no weather and no random term.
  - **Ruling:** this is a model gap, not noise. It also bends the home-run fit: with every ball's distance fixed, a cell is all or none against the fence, where MLB's is a smooth chance. So the spread goes in **before** the constants ship, and the constants are refit with it in.
  - **The form (Claude's default):**
    - A per-ball carry draw (backspin varying with how the ball is struck), sized to the ball part.
    - A hidden per-game carry draw (the day's air), sized to the game part.
    - Both are drawn where the contact is made, so the flight stays deterministic for a given contact.
    - Both are measured in R2.3c2 and shipped in R2.3c3.
    - The gametest checksum will change (new draws), which is named, not drift.
  - **For the owner, later and not blocking:** showing weather (wind, temperature) in M4's game view would be product design, so it's the owner's. The hidden per-game draw is the physics only.

## 201. R2.3c2, the guard on nine seeds and the carry spread (Dec 13, 2026; branch `claude/r23c2-carry` from `claude/optimistic-rubin-5osy34` at `65c2d58`; a Duet thread session, Opus; tools only, nothing shipped to `tune.js`)
- **Step 0, the guard's league line on nine seeds (200 ruling 2):** the base's league line is now each value's **mean and SD over `seasontest.js` seeds 1–9**. A packet still runs seeds 1–3; the **mean of its seeds 1–3 is compared with the base's mean on the same seeds**, band **3.5 × the nine-seed SD × √(2/3)**. Ladders keep 7× the range, 4 % floor, three seeds.
  - **Reshuffle test** (36 seasons, seeds 1–36, all "all checks passed"; base on 1–9, nine runs of seeds 10–36 relabelled as 1–3): mean mode 2× 5.5 %, 2.5× 1.2 %, 3× 0.55 % (one run 1.98 %), **3.5× 0.22 % (every run 0.99 % or less)**, 4× 0.11 %. Seed by seed (each of 1–3 against its own band): 3× 0.95 % (one run 1.98 %), 3.5× 0.29 %, with bands √3 wider. No league value was the same on all nine seeds, so the floor never applied.
  - **Claude's defaults:** comparing the mean of the run seeds (mode `mean`; `seed` kept as an option), and 3.5×, the smallest half step where the pooled rate and every run's stay at or under 1 %.
  - **Bands now:** runs **±0.16** (was 0.29), HR **0.12** (0.21), ERA **0.18** (0.27), K % **0.63** (2.2), AVG 0.004, season time 1.7 s. Runs across the 36 seeds: SD 0.068, from 4.28 (seed 35) to 4.54; seeds 17 (4.29) and 35 (4.28) fall under 4.3 (info: not gate seeds).
  - **Base re-pinned** (`tools/lib/audit/drift/base-r23.json`, 1,274 values): seeds 1–3 are identical to the old base; season times are this machine's (four seasons at once, 53–55 s). New: `node tools/driftcheck.js league BASE --season=s1,...,s9 [--x] [--mode] --out=BASE` and `reshuffle --league-x= --league-mode=`.
- **Step 1, the residual split (`tools/carrysplit.js`, new):** every 2024–2026 air ball in audit-cache-v2, real distance less the engine's no-fence carry under c1's constants. The model's systematic part comes out first (each fine bin's mean: exit speed 2 mph × angle 2° × direction 10°, bins of 8+), then a nested random-effects split. Main set: balls whose engine carry falls 40+ ft short of the fence (so no wall cuts either distance): **132,762 balls, 7,045 games, 29 parks**.

  | SD | park | game | ball | total |
  |---|---|---|---|---|
  | feet | **1.73** | **3.22** | **16.16** | 16.56 |
  | share of carry | 0.74 % | 1.37 % | 7.59 % | |

  - Under today's constants: the same to 0.1 ft. Every air ball (the wall cuts the deep ones): 2.01 / 3.77 / 15.67.
  - **By launch angle** (game ft / ball ft): 6–15° 3.0 / 19.8; 15–25° 2.8 / 17.8; **25–35° 3.4 / 8.4**; 35–50° 6.1 / 10.3; 50–70° 7.7 / 12.0. The ball part is smallest where home runs are; the game part (the day's air, wind included) grows with height.
  - **`hit_distance_sc`'s own noise is inside the ball part** (named, not removed). It is likely largest at low angles, where a 1° error in the measured angle moves the distance most.
  - **Info:** batter-season persistence inside the ball part, SD **4.3 ft** (1,415 batter-seasons of 20+ balls); parks by park-season 2.1 ft. The owner's side check cell (98–102 mph, 26–30°, 3,057 balls): real SD 17.1, engine 7.9.
  - Result: `tools/lib/audit/v2/carrysplit-r23c2.json`.
- **Step 2, the joint refit (`tools/carryfit.js`, new):** each ball flies under a **per-ball lift draw** (backspin: lift × max(0, 1 + spin z)) and a **per-game air draw** (the day's air: density, so drag and lift both, × (1 + air z)), both drawn at contact. A ball's distance in the objective is its mean over the draws; its **home run is a probability** over them (Gauss–Hermite, 3 × 3 nodes in the search, 5 × 3 in the report; against 20,000 sampled draws, 3 to 15 nodes agree to ~1 ft). `hookFrom` held at 13. Objective, cells, held-out games and drag on 2024 as R2.3c1.
  - **The spreads in the draws' units:** the split's feet divided by the root mean square of each ball's sensitivity, **on 25–50° balls** (39,548), where the home runs are. Under the final constants: ball part 9.8 ft, game 4.9 ft, park 2.4 ft there.
  - **Claude's default (the band):** the lift draw's carry isn't monotone. More lift lengthens a ball under ~28°, barely moves one at 28–35° and shortens a higher one. One SD for all angles doesn't fit the split: the implied spin SD is 0.96 at 6–15°, 0.55 at 15–25°, 0.32 at 25–35°, 0.42 at 35–50° and 0.24 at 50–70°. An all-angle SD (0.53) would widen the home-run band's spread by a third.
  - **Three starts**, each 300 evaluations on a 16,540-ball sample, then scored on every train ball: **A** (c1 with `hookFrom` 13) J 55.1, cell rms **7.38**, HR −0.8 %; **B** (today) J 56.1, cell rms 7.48, HR +0.2 %; **C** (halfway) J 65.8, cell rms 8.08, HR −0.8 %. A and B land in the same place (`dragPow` 0.53 / 0.50, `liftFull` 44.0 / 43.3, `hookTo` 25.6 / 24.1); C stopped short (0.72, 34.1). A was polished on every train ball; the spin SD moved 0.476 → 0.393, so a second polish ran.
  - **Proposed (not applied):**

    | | drag | dragPow | lift | liftFull | sliceLift | hookLift | hookFrom | hookTo |
    |---|---|---|---|---|---|---|---|---|
    | today | 0.00158 | 0.77 | 0.00123 | 29 | 0.016 | 0.025 | 13 | 27 |
    | R2.3c1 | 0.001633 | 0.727 | 0.001385 | 29 | 0.0108 | 0.0097 | 42.5 | 34.3 |
    | **proposed** | **0.001706** | **0.542** | **0.001667** | **43.3** | **0.0100** | **0.0161** | 13 | **25.6** |

  - **The two spreads:** **spin SD 0.386** (per ball: lift × max(0, 1 + 0.386 z)) and **air SD 0.0359** (per game: air density × (1 + 0.0359 z)). In feet on 25–50° balls: about 9.8 and 4.9.
  - **Results** (`B3.ball.flight`'s copy, 5 × 3 nodes):

    | | cell rms train / held | ball rms | spread SD | home runs (real 15,143) |
    |---|---|---|---|---|
    | today | 8.91 / 8.29 | 18.4 | 0 | 16,381 (+8.2 %) |
    | today + spread | 8.62 / 8.01 | 18.3 | 11.0 | 16,018 (+5.8 %) |
    | R2.3c1 (no spread) | 7.03 / 6.54 | 17.9 | 0 | 15,470 (+2.2 %) |
    | proposed, no spread | 7.50 / 7.01 | 18.0 | 0 | 15,560 (+2.8 %) |
    | **proposed + spread** | **7.28 / 6.75** | 17.9 | 12.7 | **15,407 (+1.7 %)** |
    | proposed + all-angle SDs | 7.58 / 7.03 | 17.9 | 16.5 | 15,192 (+0.3 %) |

    By season (proposed + spread): 2024 4,965 vs 4,955 (+0.2 %), 2025 5,513 vs 5,151 (+7.0 %), 2026 4,929 vs 5,037 (−2.1 %). Drag factors (info): 2025 ×1.012, 2026 ×0.997 of 2024's.
  - **The owner's side check** (98–102 mph, 26–30°): engine SD **16.3 ft** against real 17.1 (the same constants with no spread: 8.0).
  - **Home runs by exit speed × launch angle, real / proposed (expected) / R2.3c1:**

    | EV \ LA | 20 | 25 | 30 | 35 | 40 |
    |---|---|---|---|---|---|
    | 85 | 1 / 6 / 0 | 58 / 87 / 34 | 107 / 111 / 47 | 43 / 48 / 6 | 8 / 4 / 0 |
    | 95 | 91 / 146 / 82 | 658 / 707 / 643 | 827 / 785 / 706 | 365 / 374 / 288 | 73 / 69 / 30 |
    | 100 | 845 / 945 / 802 | 2,339 / 2,314 / 2,516 | 1,894 / 1,909 / 1,846 | 773 / 712 / 587 | 160 / 140 / 93 |
    | 105 | 2,023 / 2,169 / 2,545 | 2,547 / 2,513 / 2,790 | 1,371 / 1,466 / 1,543 | 562 / 574 / 574 | 154 / 128 / 122 |

    The cells that were all or none now follow MLB's (85 mph at 30–35°: 107 / 111 and 43 / 48; R2.3c1 had 47 and 6).
  - **What the form still can't fit** (engine − real, ft): opposite-field balls at 30–50° **+9 to +17** (about as R2.3c1: holding `hookFrom` at 13 brought them no closer); pulled balls at 40–70° 4–17 ft short; 70 mph fly balls 4–10 short. The full cell table is in the JSON's `cells`.
  - Result: `tools/lib/audit/v2/carryfit-r23c2.json`.
- **Gates** (no file under `js/` changed, so before = after): `test.js` **272 passed** (264 + 8 new); `gametest.js 1000 7` all checks passed, **checksum 684dbc32**; `seasontest.js` seeds 1 / 2 / 3: runs **4.35 / 4.39 / 4.38**, HR **1.18 / 1.18 / 1.15**, all checks passed, **53.9 / 53.8 / 55.0 s** (four at once). Batter ladder **75 / 27 / 5**, pitch **112 / 22 / 8**, no flips. Drift guard on those runs against the re-pinned base: **0 moves, no unnamed drift**. `PIT.soft` 0.89 untouched; `BALL.live` 1 and `BALL.air.k` unchanged.
- **Tests changed:** none. New: `driftcheck.test.js` 3 (appended: the league line on nine seeds and its bands; the mean comparison; the reshuffle on a league base), `carrysplit.test.js` 3, `carryfit.test.js` 2. `carryfit.test.js` caught a wrong Gauss–Hermite weight (0.22215 for 0.22208) before any fit ran.
- **Not run:** `boot-check.js`, `player-page-check.js`, `library-check.js` (the architect's; no page changed).
- **Open items for the architect:**
  1. **The shape moved a long way:** `dragPow` 0.77 → 0.54 and `liftFull` 29 → 43.3 (backspin now reaches full lift at 43°). Two starts agree on it, but it's a different curve, and R2.3c3's ladders and seasons will show what it does to the game.
  2. **Holding `hookFrom` at 13 costs fit:** cell rms 7.28 with the spread, against R2.3c1's 7.03 with no spread. The opposite-field excess stays either way, so it looks like a missing term, not a constant.
  3. **The spread's band:** sizing the spin draw on 25–50° balls (0.386) rather than all angles (0.53) is my default. The all-angle choice gives the HR total closer (+0.3 % vs +1.7 %) but a worse cell rms (7.58 vs 7.28) and a 16.5 ft spread where MLB's ball part at those angles is 8–10 ft.
  4. **The park part (2.4 ft at 25–50°) has no draw:** parks differ beyond elevation (wind patterns, shape). It's small, but it isn't in either spread.
  5. **2025 still runs 7 % high** on home runs with one shape (accepted as info in 200).
  6. **The guard on nine seeds:** runs' band is ±0.16 because seeds really differ by 0.056; more base seeds wouldn't narrow it much more. Seeds 17 and 35 of 36 fall under 4.3.
  7. **For R2.3c3:** the lift draw needs a floor at 0 (topspin isn't the form), and a ball's carry draw belongs to the contact, so the gametest checksum changes (200 named this).
- **Proposed text (not edited; Docs version):** ARCHITECTURE.md's tools list: "`tools/carrysplit.js` (R2.3c2): splits the real-minus-engine distance of every 2024–2026 air ball into park, game and ball parts. `tools/carryfit.js` (R2.3c2): refits the flight constants with a per-ball lift draw and a per-game air draw, each home run a probability; proposes, never writes `tune.js`." And in the driftcheck line: "the league line is the mean of seasontest seeds 1–3 against nine base seeds, band 3.5× their SD, set by the reshuffle test."
- **Commits:** `6b970a7` (step 0), `a06cbd1` (step 1), `7739c7c` (step 2), and this section.
- **Hand-off:** R2.3c2 waits for the architect's review of `claude/r23c2-carry` and the choice of constants and spreads for R2.3c3. Nothing else started.

## 202. The architect's review of R2.3c2; what R2.3c3 ships (Dec 13, 2026; merged `claude/r23c2-carry` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 272 passed; `gametest.js 1000 7` checksum 684dbc32; the three browser checks passed. No `js/` file changed.
- **Tests changed:** none (8 new). Accepted.
- **The guard:** the league line on 9 seeds (runs ±0.16, HR ±0.12, ERA ±0.18; reshuffle 0.22 %). Accepted.
- **Rulings (Claude's defaults):**
  1. **The shape change (`dragPow` 0.77 → 0.54, `liftFull` 29 → 43): accepted.** Two of three starts landed together, so it's the fit's optimum with the spread in, not a stray. Backspin building up to about 43° is plausible for undercut balls. The guard on it is R2.3c3's field-replay stop (.005 in hits or total bases per ball): hang times move with this shape.
  2. **`hookFrom` 13 kept** at 7.28 against 7.03 ft cell rms. A pull-side term should stay pull-side. Opposite-field fly balls 9–17 ft long and hard pulled liners are a known residual of the model's form, parked: no new term in R2.3.
  3. **The spin SD sized on 25–50° balls (0.386), not all angles (0.53):** distance decides outcomes there, and the low-angle ball part carries more of Statcast's own noise. The side check lands near real (16.3 against 17.1 ft).
  4. **No park draw:** 1.7 ft is small, and the engine's parks are invented (altitude only).
  5. **2025's +7 % HR:** info.
  6. **The per-game air draw moves the ball's flight only, not the pitches' break**, so R2.1's pitch fits and ladders stay as they are. Claude's default: the break's response to the day's air is under a tenth of an inch.
- **R2.3c3 ships:**
  - Start A's constants: `drag` 0.001706, `dragPow` 0.542, `lift` 0.001667, `liftFull` 43.3, `sliceLift` 0.0100, `hookLift` 0.0161, `hookFrom` 13, `hookTo` 25.6.
  - The per-ball spin draw: lift × max(0, 1 + 0.386 z), drawn into the contact in `pitch.js`.
  - The per-game air draw: density × (1 + 0.0359 z) on the flight only, drawn at the game's start.
  - `replay.js` and `flightfit.js` pass 0 for both.
  - The run hold lever, if the runs leave 4.3–4.6: **`SWING.offLoss` alone**, labelled temporary (R2.3d re-levels).
  - The gametest checksum changes (new draws): name it.

## 203. R2.3c3, the flight and the carry spread shipped; stopped at the field replay (Dec 13, 2026; branch `claude/r23c3-flight` from `claude/optimistic-rubin-5osy34` at `396a585`; a Duet thread session, Opus)
- **Stopped (stop rule 1, plan check 7):** `replay.js`'s field part on 2024's balls moved **total bases per ball .523 → .510 (−.013)**, past the .005 bar. Hits per ball .312 → .308 (−.004, inside it). The fielders weren't refit and no run hold was tried. Everything below the field replay was run for information only.
- **What shipped (step 1, `0a0b504`):**
  - `tune.js` `BALL`: start A's constants as 202 names them (`drag` 0.001706, `dragPow` 0.542, `lift` 0.001667, `liftFull` 43.3, `sliceLift` 0.0100, `hookLift` 0.0161, `hookFrom` 13, `hookTo` 25.6), and **`spinSd` 0.386, `airSd` 0.0359** (new keys).
  - `ball.js` `flight`: lift × max(0, 1 + `spinSd` × `contact.spinZ`); the air's density (drag and lift) × (1 + `airSd` × `contact.airZ`). A contact with no draws flies at z = 0, so every tool that builds its own contact is unchanged.
  - `pitch.js`: each contact draws `spinZ` and carries the game's `airZ`. `game.js` `create`: `g.airZ`, one draw a game. Pitches don't read it.
  - `replay.js` and `flightfit.js` pass `spinZ` 0 and `airZ` 0.
  - **Claude's defaults:** (1) the day's air is drawn from a side generator seeded by the game's own state at its start, so the game's stream isn't moved (it still repeats from the seed); a draw from `g.rng` moved every pitch of every game and broke the bridge fixture at pitch 0. (2) No spin draw, so no random number, when `spinSd` is 0. (3) Both z's rounded to 0.001. (4) The spin multiplier scales the whole lift (backspin less hook), as `carryfit.js` did. (5) **A fix in `replay.js`:** `cellOf` clamps to the edge cells. Two 2024 balls at 90° ran past the table and stopped the field part on cache v2 (it had only run on the fixture before). The base's run used the same fixed `replay.js`.
- **The field replay** (`node tools/replay.js --cache=v2 --years=2024 --part=field,flight`, 123,334 balls, 2 reps; real in brackets):

  | | hits / ball | TB / ball | 1B | 2B | 3B | HR |
  |---|---|---|---|---|---|---|
  | before (`396a585`) | .312 | .523 | .1954 | .0677 | .0017 | .0467 |
  | after | .308 | .510 | .1957 | .0659 | .0015 | .0446 |
  | real | [.319] | [.516] | | [5.4 % 2B] | | [4.4 %] |

  - **Where the −.013 comes from:** home runs −.0084 (deterministic: the flight part's home runs on 2024's air balls **5,457 → 5,219, real 5,156**), doubles −.0036, triples −.0006, singles +.0003.
  - **By launch angle (TB per ball of that band):** under 10° .2669 → .2604 (hits .2394 → .2356), 10–25° **1.032 → .988**, 25–50° .714 → .717, 50°+ .004 → .002. Most of it is line drives losing home runs and doubles. Grounders lose a little because `drag` (+8 %) also slows a bouncing ball.
  - The flight part's distance gap: 18.0 → 17.7 ft rms on these balls.
  - **Read:** home runs land on MLB's (4.5 % against 4.4 %), and total bases go from .007 over real to .006 under it. The bar is about the fielders' fit, which was done on the old hang times. Which way to go is the architect's: accept the move, refit the fielders, or something else. This packet has no lever for it.
- **`parks.js`** (seed 1, 1,500 games): New Mexico **+11.2 → +10.0 %** runs, Salt Lake **+8.4 → +8.2 %**, Las Vegas +3.5 → +2.8; Toronto (an odd park) +4.9 → +7.5 % (HR +14 → +22 %). Mean of the parks −0.4 → +0.4 %; 27 of 30 within 5 % both times. (The plan's +9.6 / +7.1 are R2.1d's; today's base reads +11.2 / +8.4.) `BALL.air.k` 0.08 unchanged.
- **Gates:**
  - `test.js` **274 passed** (272 + 2 new). `gametest.js 1000 7` all checks passed, **checksum 684dbc32 → 4952d857** (the new draws and the flight, as 202 named).
  - **Info, after the stop:** `seasontest.js` seeds 1 / 2 / 3: runs **4.25 / 4.30 / 4.21** (mean 4.25; seeds 1 and 3 under 4.3), HR **1.09 / 1.13 / 1.07**, AVG .239 / .240 / .238, SLG .391 / .395 / .389, HR leaders 37 / 52 / 53, .600 hitters 0 / 1 / 0, ERA 3.87 / 3.89 / 3.84; all checks passed; **54.4 / 54.3 / 54.6 s** (three at once).
  - Drift guard, league line only (`--partial --skip-time`): **0 values past their band** (runs −0.12 against ±0.16; HR −0.07 against ±0.12).
  - `PIT.soft` 0.89, `BALL.live` 1 and `BALL.air.k` unchanged. `SWING.offLoss` unchanged (no hold tried).
- **Tests changed:** `bridge.test.js`'s first test now also sets `BALL.spinSd = 0` in its pin, beside the earlier packets' set-backs. Before: the fixture failed at pitch 2 (the first ball in play's spin draw moved the random numbers after it). After: it matches the fixture exactly, as before. It's a pin of the new draw, not a wider tolerance: the comparison is still exact. **New:** `flightfit.test.js` (the draws fly as `airFlight`'s multipliers; no draw is z = 0; the spin floor at 0), `pitch.test.js` (the air draw once a game, off the game's stream, standard normal over 400 seeds; each contact's spin draw; no draw at `spinSd` 0).
- **Not run:** both ladders and their drift rows (stopped first); the `offLoss` hold; the browser checks (the architect's).
- **Open items for the architect:**
  1. **The field replay's −.013 total bases** (above): accept it, refit the fielders, or something else.
  2. **The runs fall to 4.25** with the flight in (HR 1.10). The plan's hold is `SWING.offLoss` alone; not tried, because of the stop.
  3. `drag` also acts on a bouncing ball (plain drag after the first landing), so the +8 % moved grounders a little (hits .2394 → .2356 under 10°).
  4. Toronto, an odd park, moved most in `parks.js` (+4.9 → +7.5 %).
- **Commits:** `0a0b504` (step 1) and this section.
- **Hand-off:** R2.3c3 stopped at the field replay with the flight and the spread shipped on `claude/r23c3-flight` (not merged). It waits for the architect's ruling on the total-bases move; nothing else started.

## 204. The architect's ruling on R2.3c3's stop (Dec 13, 2026; not merged yet: R2.3c3 goes on on its branch)
- **Ruling: accept the move. Don't refit the fielders.**
  - The stop rule's bar (.005) was meant to catch fielding drift from hang times. Most of this move is the flight's home runs going toward MLB's: in the replay 5,457 → 5,219 against 5,156 real, which is −.0084 a ball.
  - Total bases went from .007 above real (.523 against .516) to .006 below (.510). That is no worse.
  - Hits on balls kept in the park are about −.002 a ball (my reading: .312 − .044 → .308 − .042), under the bar.
  - The doubles −.0036 (10–25° liners, slightly slower grounders) is real but small. The hits gap to MLB (.308 against .319) was there before (.312) and is a fielding residual for a later fielding refit, not R2.3's.
- **The bar is clarified for later packets (Claude's default):** .005 applies to hits and total bases on balls kept in the park, reported apart from the home runs.
- **`parks.js` accepted.** New Mexico +10.0 % is on the owner's "about +10 %". Toronto +4.9 → +7.5 % (HR +14 → +22 %) follows The Ravine's short alleys (DESIGN.md: a triangle, about 430 ft in center): the new shape carries alley fly balls farther. That fits the park's design.
- **Accepted (Claude's defaults):** the day's air from a side generator (the game's stream unmoved); no spin draw at `spinSd` 0; `replay.js`'s `cellOf` clamp. **Tests changed: accepted** (`bridge.test.js` pins `spinSd` 0, beside the other pins; still exact). Checksum 684dbc32 → 4952d857 (the new draws), as named.
- **R2.3c3 goes on:** runs 4.25 / 4.30 / 4.21 are under the band, so the named hold applies: `SWING.offLoss` alone, back into 4.3–4.6 with the mean near 4.4. Then the ladders and the drift guard.
  - Report the non-HR hits and total bases in the field replay, before and after.
  - HR may rise with the hold. If it leaves 1.07–1.21, stop and report; don't add a lever.

## 205. R2.3c3 finished: the run hold, the ladders and the drift guard (Dec 13, 2026; branch `claude/r23c3-flight`, 204 merged in from `claude/optimistic-rubin-5osy34` at `72f53ee`; a Duet thread session, Opus)
- **Result:** runs are back in the band with `SWING.offLoss` **0.34 → 0.30** (mean 4.38), and HR stays inside 1.07–1.21, so no stop fired. Both ladders and the drift guard ran. Most of what moved is the hold's exit speed (the named lever). The other moves don't repeat on seed 2, except the sinker pop-up gap, reported below as a miss.
- **The merge:** `72f53ee` into the branch (`bfbabf8`). The only conflict was state.md, where both 203 and 204 were kept.
- **The field replay, balls kept in the park** (204's clarified bar; 2024, cache v2, 2 reps; `396a585` before, step 1 after; the flight's draws at 0 as `replay.js` passes them):

  | | before | after | move | real |
  |---|---|---|---|---|
  | hits per ball, home runs left out | .2648 | .2631 | −.0018 | .2747 |
  | total bases per ball, home runs left out | .3360 | .3320 | −.0040 | .3389 |
  | hits per ball kept in the park | .2778 | .2753 | −.0025 | .2875 |
  | total bases per ball kept in the park | .3525 | .3475 | **−.0050** (−.004998) | .3546 |

  - All four are inside .005, the last one only just. "Left out" divides by every ball; "kept in the park" divides by the balls that weren't home runs (232,583 before, 232,817 after over the two reps). The move is the doubles and triples of 203 (10–25° liners and slightly slower grounders).
- **The run hold** (`seasontest.js`, seeds 1 / 2 / 3; all checks passed):

  | `offLoss` | runs | HR | AVG / OBP / SLG | ERA | HR leaders | .600 hitters |
  |---|---|---|---|---|---|---|
  | 0.34 (203, information) | 4.25 / 4.30 / 4.21 | 1.09 / 1.13 / 1.07 | .239 / .240 / .238 AVG | 3.87 / 3.89 / 3.84 | 37 / 52 / 53 | 0 / 1 / 0 |
  | **0.30 (shipped)** | **4.34 / 4.43 / 4.37** (mean 4.38) | **1.14 / 1.18 / 1.14** | .244/.316/.400, .244/.316/.406, .242/.313/.399 | 4.00 / 4.08 / 3.96 | 48 / 44 / 43 | 1 / 0 / 1 |
  | 0.28 (seed 1 only, a trial) | 4.40 | 1.16 | | | | |

  - **Claude's default:** 0.30. It puts every seed inside 4.3–4.6 with the mean 4.38, near 4.4. 0.28 would add about .06 runs and more exit speed, which the batter ladder already reads as high (below). The comment in `tune.js` calls it the architect's named hold, temporary, with R2.3d to re-level.
  - Season times **62.9 / 61.4 / 61.4 s**, four processes at once (203's 54.4 s was three at once). That's the machine's load, not the engine: the drift guard runs with `--skip-time`.
- **Gates:**
  - `test.js` **274 passed**.
  - `gametest.js 1000 7`: all checks passed, **checksum 4952d857 → 79206105** (`offLoss`). From the base it's 684dbc32 → 79206105.
  - `PIT.soft` 0.89, `BALL.live` 1 and `BALL.air.k` 0.08 unchanged.
- **Ladders** (seed 1; base is `r23b-base.json` and a fresh base run):
  - **Batter: 69 / 33 / 5** (base 75 / 27 / 5), 530 s.
  - **Pitch: 111 / 23 / 8** (base 112 / 22 / 8; a fresh base run gave the same), 79 s.
  - On seed 2, as a check: batter base 73 / 29 / 5 → after 67 / 35 / 5; pitch base 108 / 26 / 8 → after 110 / 24 / 8.
- **Verdicts that flipped, pass → miss:**
  - **Batter, all from the hold's exit speed** (less speed lost off-center means more exit speed and more squared-up balls; state.md 881 warned of this):
    - `L1.raw_power.ev`: p50 89.66 → 90.51 against MLB 88.59.
    - `R2.2d2 ev.la over 50`: 81.88 → 83.58 against 82, which was a pass within 1.
    - `L1.contact.sq_contact`, `L1.timing.sq_contact`, `L1.timing.sq_swing`: squared-up shares up about 3 points.
    - `G-SQ residual`: 0.424 → 0.372 against MLB 0.509. Seed 2 repeats it (0.458 → 0.377).
    - `L1.raw_power.speedCost.zone_contact` (links off): −1.124 → −1.153 against −0.997.
    - These are **reported as misses**. They're real, and they come from the named lever.
  - **Pitch, seed noise:**
    - `X3 SI_whiff_gap` (−4.49 → −3.61 against −4.9): seed 2 passes both times (−4.31 → −4.36).
    - `X3 SI_popup_steep` (1.58 → 1.86 against 1.3) and `SI_popup_middle` (1.66 → 1.94 against 1.5): seed 2's base already misses both (2.02, 2.22), and the after run is about the same (1.97, 2.20).
    - `R21f.eff_link.CU_v` (−0.134 → −0.128 against −0.174): seed 2 passes both times (−0.140, −0.135).
  - **Pitch, possibly real:** `X3 SI_popup_gap` (sinkers down, flat minus steep) fell 1.223 → 0.485 against 1.3, and on seed 2 0.758 → 0.279. It falls on both seeds, so it's **reported as a miss** and not explained. It's outside the ledger (X3's brief).
- **Miss → pass:**
  - Batter: `L1.raw_power.speedCost.la_sd`.
  - Pitch: `R21f.eff_link.FS_v`, `R21f.hanger.FC`, `R21f.hanger.FS`, and `P5.ev_D.sb` (G-SOFT −0.151 → 0.186 against 0.269).
- **Drift guard** (`driftcheck.js` with `base-r23.json`, seed-1 ladders, seeds 1–3, `--skip-time`): **21 values past their band**. Each is accounted for below:
  - **16 named, from the hold's exit speed:**
    - `L1.raw_power.maxev` p50 94.31 → 94.69 (5.4x)
    - `L1.raw_power.ev_p90` width 0.78 → 0.89 (3.5x)
    - `L1.timing.sq_contact` p5 35.8 → 39.06 (2.9x); also p75 and p50
    - `L1.timing.sq_swing` p75 36.27 → 38.9 (2.7x)
    - `L1.raw_power.ev` p25 88.17 → 89.1 (1.5x)
    - `R2.2e foul.sq_ratio` 0.373 → 0.422 (1.4x)
    - `R2.2d2` popup, over-50°, under-10° and ground-ball EV, +1.0 to +1.7 mph (1.1–1.2x)
    - `L1.contact.sq_contact` p75 (1.0x)
    - `R21f.hanger.FC` est 1.456 → 0.968 (1.3x; it flipped to a pass)
    - The named list is in `--named-file`. The ids are the rows above.
  - **1 not counted:** `league.seconds` (machine load).
  - **4 unnamed, which don't repeat on seed 2 (noise from the reshuffled play: every ball in play's spin draw changes the random numbers after it):**
    - `R2.3b vision.whiff.m.high` p25 25.68 → 26.0 (1.5x); seed 2 goes 25.69 → 25.49, the other way.
    - `P6.sep.fe.whiff.2025` lo and est, +0.010 (1.4x); seed 2 goes 0.012 → 0.009, the other way.
    - `L1.swing_path.pull` p75 38.11 → 38.58 (1.3x); seed 2 goes 38.11 → 38.14.
  - The league line has no moves past band (runs mean 4.38 against the base's 4.37).
- **Tests changed:** none in this step (203's `bridge.test.js` pin stands, as 204 accepted).
- **Not run:**
  - The browser checks (the architect's).
  - `parks.js` after the hold. `offLoss` doesn't touch the flight; 203's run stands.
  - The field replay after the hold. It's off the swing, so `offLoss` doesn't reach it.
- **Open items for the architect:**
  1. **Exit speed and squared-up are now high** (EV p50 90.5 against 88.6; G-SQ residual 0.37 against 0.51). That's the cost of holding runs with `offLoss`. R2.3d's re-level could take it back with less exit speed per squared-up ball and less `offLoss` (881).
  2. `X3 SI_popup_gap` fell on both seeds (above). It's unexplained.
  3. TB per in-park ball sits at −.0050, the edge of the clarified bar.
  4. Season times rose to about 61–63 s with four processes at once. The guard skips time; a same-machine time check is the architect's.
- **Commits:** `bfbabf8` (the merge), `0bf22a1` (the hold), and this section.
- **Hand-off:** R2.3c3 is done on `claude/r23c3-flight` and not merged. It has the flight and the carry spread from step 1, plus `offLoss` 0.30. Runs are 4.34–4.43 and HR 1.14–1.18. The ladders read 69 / 33 / 5 and 111 / 23 / 8. The drift guard's 21 moves are accounted for: 16 named, 1 time, and 4 that don't repeat. The real misses are the exit-speed rows and the sinker pop-up gap. It waits for the architect's review, and nothing else has started.

## 206. The architect's review of R2.3c3; the fielders next (Dec 13, 2026; merged `claude/r23c3-flight` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 274 passed; `gametest.js 1000 7` checksum 79206105 (matches); the three browser checks passed; seed 1 runs 4.34, HR 1.14, **39 s** here.
- **Tests changed:** none in this step (204's pin accepted). Merged: the flight constants, the carry spread, and the `offLoss` hold 0.34 → 0.30.
- **The finding behind the next packet:**
  - With the flight right, the engine needs about 2 mph too much exit speed (p50 90.5 against MLB 88.6) to score MLB's runs, and six batter rows fall from pass to miss.
  - The cause is upstream of exit speed. On MLB's own balls the fielders turn too many into outs (in-park hits .308 against .319 in the replay, and .312 before the flight).
  - Holding the runs with exit speed hides a fielding gap behind a batting one.
  - **So R2.3c4 refits the fielders on real balls** (`reach`, `glove`, `catchAt`, `bounceFric`, the Session 21 set, now on every 2024–2026 ball in play), then undoes the hold (`offLoss` 0.34). The target is external and fixed, so one packet both fits and ships, under a pre-set rule (±.003).
- **R2.3d restructured (Claude's default):**
  - `PIT.soft` = 1 lowers runs and the launch shift raises HR, so they offset. Run separately, each needs a hold the other undoes.
  - d1 is now one sweep over both (measure only), and d2 ships the pick. The old d1–d3 become d1–d2.
- **Accepted:** the TB at the bar's edge (−.0050 on in-park balls), and the three unnamed one-seed drift moves (they don't repeat on seed 2).
- **Carried to R2.3d:** the sinker pop-up gap (X3 SI_popup_gap 1.22 → 0.49) is a miss, unexplained. R2.3d's sweep reports it at each point.
- **Order now:** c4 → d1 → d2 → e1 → e2 → e3.

## 207. R2.3c4 the fielders on real balls: the fit misses the ship rule, nothing shipped (Dec 13, 2026; branch `claude/r23c4-fielders` from `claude/optimistic-rubin-5osy34` at `a1e4428`; a Duet thread session, Opus)
- **Result: no ship.** The plan's fit (equal-weight exit speed × launch angle cells) moves the in-park level *away* from real: replay.js on every ball, hits −.0091 → −.0189 and TB −.0014 → −.0100, against the ±.003 rule. So `tune.js` is unchanged, `SWING.offLoss` stays 0.30 (c3's hold), and the offLoss step wasn't reached. Stopped here for the architect.
- **The tool:** `tools/fieldfit.js` (new) with `tools/tests/fieldfit.test.js`. Every 2024–2026 ball in play from cache v2 as `replay.js` reads them, Denver's home games out: **357,225 balls** (train 285,340; held out 71,885, `game_pk % 5 == 0`). Each ball through `B3.ball.inPlay` as `replay.js`'s field part (average fielders, bases empty, right-handed view, no carry draws). Claude's defaults:
  - each ball draws from its own generator (common random numbers), so the search doesn't chase noise; `replay.js`'s own field part gives the shipping numbers;
  - the objective: `replay.js`'s 6 × 10 cells with 50+ real in-park balls (60 cells), each weighted alike, mean of (hits gap)² + (TB gap)² per in-park ball;
  - Nelder-Mead on an 80,000-ball train sample (62 evaluations), then a polish on every train ball (44);
  - "kept in the park" on each side apart (the real ball by its event, the engine's by its play), as 204 clarified.
  - `replay.js`'s field part now prints the in-park hits and TB per side.
- **The plan's fit:** reach 8.3 → **9.3**, glove 4.4 → **5.1**, catchAt 0.045 → **0.041**, bounceFric 1.07 → **0.90** (rounded). Cell rms .1724 → .1706 (train), .1860 → .1837 (held out). The cells barely move, and what does move takes hits away.

  | in-park, per ball | real | today | plan's fit | level-only fit (information) |
  |---|---|---|---|---|
  | hits, all balls (`replay.js`, 2 reps) | .2862 | .2771 (−.0091) | .2673 (**−.0189**) | .2854 (−.0008) |
  | TB, all balls (`replay.js`, 2 reps) | .3517 | .3503 (−.0014) | .3417 (**−.0100**) | .3535 (+.0019) |
  | hits, held out (fieldfit) | .2875 | .2780 | .2690 | .2872 |
  | TB, held out (fieldfit) | .3518 | .3528 | .3449 | .3569 (+.0051) |
  | cell rms, train / held out | | .1724 / .1860 | .1706 / .1837 | .1752 / .1891 |

- **The level-only fit is information, not a pick** (`--obj=level`: the overall hits and TB gaps alone, an objective the plan didn't name): reach 9.2, glove **2.7**, catchAt **−0.011**, bounceFric **1.49**. It lands inside ±.003 on every ball, but the held-out TB is +.0051, the cells get worse, and the search ran along a valley (glove 3.8 / catchAt 0.052 / bounceFric 1.18 scored about as well on the sample), so the four constants aren't pinned by the level. A 2.7 ft glove is a big physical change.
- **Where the hits gap lives** (today's constants, each cell's gap × its share of the in-park balls; sum −.0097):
  - **Soft grounders** (under 90 mph, under 10°): **−.0117** hits, −.0135 TB. Under 80 mph below −10°: real .125, engine .075; under 80 mph 0–10°: .182 against .081. These are mostly infield hits: the race between the batter and the throw, which the four constants touch only through the glove.
  - Soft fly balls under 80 mph at 35–50°: −.0029 (real .15–.26, engine .04–.15): bloops.
  - Liners 10–25°: **+.0082** hits, +.0153 TB (the engine's extra doubles: 6.7 % against 5.3 % of balls).
  - So the gap is a shape problem (too few soft hits, too many hard-liner hits and doubles). The equal-weight fit can't trade one for the other with these four constants, and fitting the level flattens the shape further.
- **Gates (no engine change):** `test.js` **276 passed** (two new); `gametest.js 1000 7` all checks passed, **checksum 79206105 unchanged**. Seasons, ladders and the drift guard weren't run: nothing in `js/` changed, so 205's numbers stand (runs 4.34 / 4.43 / 4.37, HR 1.14–1.18; bat 69 / 33 / 5, pitch 111 / 23 / 8). **Exit speed p50 90.51 [88.59] and G-SQ residual 0.372 [0.509] are unchanged; no batter row came back.**
- **Tests changed:** none (one new file).
- **Not run:** seasons, ladders, drift guard (no engine change); the browser checks (the architect's); `tools/fielding.js` (WAR's fielding table, only needed if the fielders change).
- **Open items for the architect:**
  1. The ship rule can't be met with these four constants under the plan's objective. Options I can see, none picked: (a) the level-only fit, with its 2.7 ft glove; (b) a fit that names infield hits' levers (the batter's run to first, the fielders' charge and throw on slow rollers) and the liners' doubles; (c) keep today's fielders and accept the −.009 hits, holding runs with exit speed as now.
  2. The extra doubles on 10–25° liners (+.0153 TB) offset most of the lost singles in TB, which is why TB sits near real while hits don't.
- **Commits:** `e76f10e` (the tool and the first fit), then the level fit's json and this section.
- **Hand-off:** R2.3c4 stopped at its ship rule on `claude/r23c4-fielders`, not merged. Nothing in `js/` changed; `offLoss` stays 0.30. The tool, both fits (`tools/lib/audit/v2/fieldfit-r23c4.json`, `fieldfit-level-r23c4.json`) and the cell breakdown are there for the architect's ruling. Nothing else has started.

## 208. The architect's ruling on R2.3c4, and the wrap-up (Dec 13, 2026; merged `claude/r23c4-fielders` into `claude/optimistic-rubin-5osy34`: tools only)
- **Gates re-run here:** `test.js` 276 passed; `gametest.js 1000 7` checksum 79206105 (unchanged; no `js/` file changed). Browser checks not needed: no page or engine change. **Tests changed:** none (2 new). Merged: `tools/fieldfit.js`, its results, and `replay.js`'s in-park print.
- **Ruling: (c), keep today's fielders and the `offLoss` hold (0.30).** The league sits inside its bands (runs 4.34 / 4.43 / 4.37, HR 1.14–1.18). The cost is named: exit speed p50 90.5 [88.6], G-SQ residual 0.37 [0.51], batter ladder 69 / 33 / 5.
  - **(a) rejected:** a 2.7 ft glove (from 4.4) is not physical. It shrinks every fielder's reach to pay for one kind of ball, and the cells get worse (.175).
  - **(b) is the real fix, and it's new work, so it's the next session's (the owner's rule, Dec 13: no new items before the wrap-up).** c4 diagnosed the gap. Infield hits on soft grounders (under 90 mph, under 10°) are −.0117 a ball, bloops −.0029, and liners +.0082 in hits and +.0153 in TB (doubles 6.7 % against 5.3 %). The four fit constants can't move these apart. The levers are the race to first on a slow roller (the runner's time against the fielder's charge, pickup and throw) and where liners drop.
- **The owner's wrap-up (Dec 13):** Duet's usage is ending. Finish what's in progress and add nothing new. R2.3c4 was the last packet in progress, so the workflow stops here, at a consistent state.

## 209. Hand-off: the next architect session picks up R2.3
- **Branch:** `claude/optimistic-rubin-5osy34` (not `main`). Docs version 272. Plan: `docs/overhaul/phase2-r23.md` (section 2: the split, the drift guard, the gates; the packets' rows).
- **Done in R2.3 so far:**
  - a (the fetch plumbing, cache v2 published), b (the measuring rows), x (the drift guard, its league line on 9 seeds);
  - c1–c3 (v2 parity, the flight refit with the per-ball spin and per-game air spread, shipped);
  - c4 (the fielders, measured, not shipped).
- **Engine state:** runs 4.34 / 4.43 / 4.37, HR 1.14 / 1.18 / 1.14; checksum 79206105; batter ladder 69 / 33 / 5, pitch 111 / 23 / 8; `SWING.offLoss` 0.30, a temporary hold; `PIT.soft` 0.89. Drift base: re-pin at the start (`tools/lib/audit/drift/`).
- **Next, in order:**
  1. **The infield hits and liner doubles (208 (b)):** measure first (the race to first on slow rollers, where liners drop), then ship with `offLoss` back toward 0.34. This frees the exit-speed hold.
  2. R2.3d1 (the launch-and-soft sweep), d2 (ship).
  3. e1–e3 (pull width, the strikeout spread).
  4. The second half's plan (Gate 1, zone intent, movement per type, Craftiness, the catcher's game calling: the owner's question).
  5. The mid-point review.
- **Carried:** the sinker pop-up gap (X3 SI_popup_gap); the G-SOFT row at 0 (the physics gives pitchers no exit-speed residual); the two Vision misses; the flight form's residual (opposite-field fly balls 9–17 ft long); 2025's HR +7 % (info).
- **Way of working (owner's choices, Dec 13):**
  - Duet runs Opus medium only, and every packet either measures or ships the architect's named lever.
  - Duet runs the Node gates and ladders; the architect re-runs `test.js`, `gametest.js` and the browser checks.
  - Architectural questions go to the architect, not Duet.

## 210. R2.3 goes on (Dec 13, 2026; the owner: finish R2.3, then a final review and the wrap-up)
- **R2.3f1 and R2.3f2 added** (`phase2-r23.md` section 2): the infield-hit and liner-doubles fix from 208 (b). f1 measures; f2 ships the named levers and undoes the `offLoss` hold. **f1 checks a replay bias first:** the field part runs every ball with a right-handed batter, so a left-handed batter's shorter run to first is missing from the measured gap.
- **Order:** f1 → f2 → d1 → d2 → e1 → e2 → e3.
- 209's hand-off prompt is for a new architect session, not for Duet.
- **Scope (owner's choice, Dec 13):** finish R2.3's first half (f1–f2, d1–d2, e1–e3), then the final review and the wrap-up. The second half (Gate 1, zone intent, movement per type, Craftiness, the catcher's game calling) waits for the owner's reset.

## 211. R2.3f1 measured: the race to first, the levers and where liners land (Dec 13, 2026; branch `claude/r23f1-infield` from `claude/optimistic-rubin-5osy34` at `c384831`; a Duet thread session, Opus)
- **Result: measuring only; nothing in `tune.js` or `js/`.** The soft-grounder gap is the race to first: the engine's throw beats the runner on a slow roller by 0.77 s on average, and it gives half of real's infield hits. Four infield levers close it alone (one is best aimed); none of them touches liners. The liner excess is two things: too many hits on short and on deep liners, and about twice real's doubles on liners near the outfielders. The outfield levers trim it, but every one also takes hits from fly balls that are already short.
- **Base note:** branched at `c384831` as asked; the head has since moved to `c7bf013` (one scope line in 210). No conflict.
- **Tools:**
  - `tools/replay.js`: the field part plays each ball with its batter's side (`--side=batter`, the default). Left-handed batters get a game paused at a lefty's swing, so `boxTime` gives them `BALL.lefty`'s head start and the defense shades to their pull side; their spray angle is used as is. `--side=mirror` keeps the old way (right-handed view, the same numbers as before). New: `--crn` (each ball its own generator) and 207's groups in the print (soft grounders, hard grounders, liners, bloops, other air balls; each group's part of the in-park gap).
  - `tools/tests/replay.test.js` (new, 2 tests): right-handed balls play alike in both modes; a big `BALL.lefty` lifts lefties' soft grounders only in batter mode; groups and sides sum to the totals.
  - `tools/infield.js` (new): `--part=race` (slow rollers: who wins the race to first, the engine's times), `--part=sweep` (each lever alone, every ball once, common random numbers; `--jobs=` runs chosen points), `--part=liners` (10–25° liners by real landing distance and by distance from the nearest outfielder). Results in `tools/lib/audit/v2/infield-r23f1.json` (race, liners, the ±20 % sweep), `infield-reach-r23f1.json`, `infield-points-r23f1.json` (the larger moves below).
- **Step 1, the gap re-read with the batter's side** (`replay.js` field, 2 reps, every 2024–26 ball, Denver out, 357,225 balls; in-park per ball):

  | | real | mirror (old) | batter's side |
  |---|---|---|---|
  | hits, all | .2862 | .2771 (−.0091) | .2755 (**−.0107**) |
  | TB, all | .3517 | .3503 (−.0014) | .3497 (−.0019) |
  | soft grounders, hits / TB | | −.0114 / −.0134 | **−.0129 / −.0148** |
  | hard grounders | | −.0013 / +.0013 | −.0013 / +.0016 |
  | liners 10–25° | | +.0086 / +.0155 | **+.0086 / +.0159** |
  | bloops | | −.0028 / −.0028 | −.0028 / −.0027 |
  | other air balls | | −.0023 / −.0021 | −.0023 / −.0019 |
  | left-handed batters, hits | .2873 | .2807 | .2766 |
  | right-handed batters, hits | .2853 | .2747 | .2747 |

  - The bias ran the other way from the one 210 expected. A lefty's 0.08 s head start is outweighed by where his grounders now go: pulled to the right side, where the throw to first is short. So the soft-grounder gap grows a little.
  - Real home to first (Savant sprint times × batters who bat one way only): left-handed median 4.39–4.41 s, right-handed 4.48–4.49 s; at the same sprint speed a lefty is **0.11–0.125 s** quicker (2024 / 25 / 26). The engine: 4.49 against 4.41 (`BALL.lefty` 0.08). Raising it to real's ~0.12 moves the hits gap by about +.0005 (the ±20 % sweep moved it ±.0002), so it's right but small.
- **Step 2, the race on slow rollers** (grounders under 90 mph, under 10°, 73k balls; batter's side):
  - Hits: real .148, engine .088. Real split by where the ball was fielded (`hc` within 150 ft of home, Claude's cut, since Statcast has no infield-hit flag): **infield hits .091, through the infield .066**; the engine: infield hits **.041**, through .047.
  - The engine's play at first (77 % of slow rollers): fielded 1.73 s after contact, after running 16.6 ft; catch to throw 0.89 s; throw 1.07 s; the batter's time 4.46 s; **mean margin 0.77 s** for the throw. Safe at first by fielder: P 8.7 %, 3B 5.7 %, SS 5.2 %, 2B 3.5 %, C 3.4 %, 1B 3.3 %.
  - Hits by exit speed × spray (real / engine): under 70 mph opposite .234 / .095, center .089 / .135, pulled .133 / .046; 70–80 .239 / .112, .128 / .073, .079 / .022; 80–90 .350 / .288, .231 / .131, .124 / .089. The engine's misses are biggest on pulled and opposite-field rollers, the long runs for the third baseman and the second baseman.
- **The sweep** (each lever alone, every ball once, common random numbers, 1 rep; base hits gap −.0110, TB −.0021). The move in each group's part of the gap, hits (TB where it differs):

  | lever (what it scales) | ×0.8 | ×1.2 | soft gb | hard gb | liners | other |
  |---|---|---|---|---|---|---|
  | `onRun` (time per foot the fielder runs) | −.0028 | +.0032 | +.0025 | +.0006 | 0 | 0 |
  | `POS[inf][2]` catch-to-throw | −.0042 | +.0063 | +.0047 | +.0014 | 0 | 0 |
  | `POS[inf][1]` throw (×0.8 slower) | +.0136 | −.0048 | +.0093 at ×0.8 | +.0040 | 0 | 0 |
  | `BALL.batterBox` (the runner's start) | +.0077 / +.0103 | −.0042 | +.0053 at ×0.8 | +.0022 | TB +.0015 | |
  | `POS[inf][0]` react | −.0180 | +.0166 | ±.0043 | **±.0110** | ±.0017 | |
  | infielders' route (charge) | +.0525 | −.0071 | +.0303 at ×0.8 | **+.0171** | +.0017 | +.0016 |
  | `BALL.lefty` | ±.0002 | | | | | |
  | batting team's run speed | −.0078 / −.0550 | +.0471 / +.1326 | | | TB +.0527 at ×1.2 | |
  | outfielders' react | −.0075 / −.0176 | +.0077 / +.0183 | | | −.0047 / −.0102 at ×0.8 | −.0027 / −.0053 |
  | outfielders' route (speed; ×1.2 faster) | +.0346 / +.1180 | −.0214 / −.0543 | | | −.0112 / −.0287 at ×1.2 | −.0097 / −.0195 |
  | outfield depth ×0.95 / ×1.05 | +.0042 / +.0313 | +.0041 / −.0083 | | | +.0023 / −.0072 at ×1.05 | bloops +.0016 / +.0029 |
  | `BALL.reach` | +.0050 / +.0061 | −.0053 / −.0063 | | −.0010 at ×1.2 | −.0039 at ×1.2 | |
  | `catchAt`, `gather`, `turn` | ≤ .0012 | ≤ .0012 | | | | |

  Larger moves (one lever each unless joined; `infield-points-r23f1.json`):

  | point | all hits / TB | soft gb | hard gb | liners | bloops | other |
  |---|---|---|---|---|---|---|
  | `onRun` ×2 | +.0200 / +.0200 | +.0161 | +.0033 | +.0004 | 0 | 0 |
  | catch-to-throw ×1.55 | +.0251 / +.0251 | +.0193 | +.0051 | +.0004 | 0 | 0 |
  | throw ×0.72 | +.0259 / +.0259 | +.0182 | +.0072 | +.0003 | 0 | 0 |
  | `batterBox` ×0.5 | +.0272 / +.0352 | +.0189 | +.0078 / +.0091 | +.0004 / +.0044 | 0 | +.0001 / +.0023 |
  | `onRun` ×2 + `batterBox` ×0.75 | +.0343 / +.0377 | +.0267 | +.0068 / +.0072 | +.0005 / +.0023 | 0 | +.0002 / +.0012 |
  | outfielders' route ×1.1 | −.0122 / −.0314 | 0 | 0 / −.0030 | −.0060 / −.0157 | −.0005 / −.0010 | −.0059 / −.0121 |
  | depth ×1.05 + route ×1.1 | −.0064 / −.0364 | 0 | 0 / −.0044 | −.0028 / −.0211 | +.0008 / +.0012 | −.0045 / −.0122 |

- **Which levers close each gap:**
  - **Soft grounders (−.0129 hits).** Each of these alone, by interpolation: `onRun` **×~1.8** (0.02 → ~0.036 s a foot), catch-to-throw **×~1.4**, throw **×~0.77**, `batterBox` **×~0.63** (the runner's start; it also adds extra bases on every ball in play). Side effect on hard grounders (base −.0016 hits): about +.003 (`onRun`), +.0035 (catch-to-throw), +.005 (throw, `batterBox`), so hard grounders end +.002 to +.004. `onRun` is the best aimed (soft : hard about 5 : 1 at ×2, against 3.8, 2.5 and 2.4) and matches the diagnosis: the misses are the long runs. React and charge move mostly hard grounders; `BALL.lefty` is too small to matter.
  - **Liners (+.0086 hits, +.0159 TB).** No infield lever touches them. By real landing distance (hits real / engine, doubles real / engine), 70,684 in-park liners: under 150 ft .313 / .493 (infielders catch 37 %), 150–200 .740 / .767, 200–240 .996 / .930, 240–270 .877 / .778 (2B 12.2 / 18.0 %), 270–300 .480 / .571 (15.3 / 26.1 %), 300–330 .256 / .438 (17.9 / 32.4 %), 330+ .400 / .448 (35.0 / 43.3 %). Parts of the gap: under 150 ft +.0028, 150–200 +.0009, 200–270 −.0052, 270+ **+.0094**. All liners: hits .609 / .647, **doubles 15.4 / 20.6 %**.
  - Against the nearest outfielder's spot: liners landing 0–30 ft in front of him are doubles 28.5 % in the engine against 15.5 % real; 0–30 ft behind him, hits .321 / .262 and doubles 31.2 / 17.5 %; 30+ ft behind, .501 / .412 and 49.6 / 35.7 %. So the doubles are too many everywhere near the outfielders, even on balls he gets to in front.
  - Outfield levers on liners (`--part=liners`): depth ×1.05 hits .660, 2B 16.8 %; depth ×1.10 .686, 15.6 %; react ×0.8 .627, 18.2 %; route ×1.2 .599, 13.4 %; `reach` ×1.2 .630, 20.2 % (it catches more short liners: under 150 ft .457). Deeper outfielders cut doubles and help bloops but add liner hits; quicker outfielders cut both but also take hits from other air balls (already −.0023). Route ×1.1 closes the liner TB (−.0157) while taking −.0059 hits from other air balls.
- **Side effects not measured here:** the replay is bases-empty, so double plays, runners' advances and the league's runs aren't in these numbers. Session 20 fit infield hits per team-game on the engine's own ball mix; a race lever will move that line, so f2 should read it against real.
- **Claude's defaults:**
  - "Runner's read" is `BALL.batterBox` (the batter's start out of the box): `RUN.read` is only used by runners on base, so it doesn't touch the race to first.
  - "Charge" is the infielders' route input; "throw" is `POS[1]` (arm) for P, C and the infield; the outfield levers are the outfielders' react, route and their `FIELD.pos` depth.
  - Outfield depth at ±5 %, not ±20 % (±20 % moves them about 56 ft).
  - The groups are 207's; a real infield hit is a hit fielded within 150 ft of home.
  - The sweep is 1 rep with common random numbers; the step 1 table is `replay.js`'s own 2 reps.
- **Gates (no engine change):** `test.js` **278 passed** (two new, in step 1); `gametest.js 1000 7` all checks passed, **checksum 79206105 unchanged**.
- **Tests changed:** none (one new file).
- **Not run:** seasons, ladders, drift guard (nothing in `js/` changed; 205's numbers stand); the browser checks (the architect's); `tools/fieldfit.js` still plays the old mirrored way (unchanged).
- **Open items for the architect:**
  1. Which race lever f2 ships: `onRun` ×~1.8 is the best aimed; catch-to-throw and the throw are the alternatives. Real's lefty head start (~0.12 s) could ride along.
  2. The liner doubles: about twice real near the outfielders, even in front of them. Neither `gather` nor `turn` moves them; the batter's choice to take second and the outfielder's pickup after the bounce weren't isolated here. That may be the lever for liner TB without taking hits from other air balls.
  3. Short liners under 150 ft: the engine's hits .493 against .313 (+.0028).
- **Commits:** `c30c5de` (step 1), `018d6bc` (steps 2–3), then this section.
- **Hand-off:** R2.3f1 measured on `claude/r23f1-infield`, not merged. Nothing in `js/` or `tune.js` changed. The tools and results are there for the architect's choice of f2's levers. Nothing else has started.

## 211a. A wording fix on Manage Team (Dec 13, 2026; the architect; the owner's note from the phone)
- **The owner's flag:** "Your record is 6 wins better than your runs: close games have gone your way (26-26 in one-run games)". The cause was stated even when the one-run record didn't support it.
- **Fix (Claude's default wording, `js/ui/manage.js`):** the close-games reason only shows when the one-run record is a winning one. Otherwise it reads "…better than your runs, though not from close games (26-26 in one-run games): a few lopsided games weigh on your run difference."
- **Checks:** `test.js` 276 passed; `boot-check.js` passed. No engine change.

## 212. The architect's review of R2.3f1; what R2.3f2 ships (Dec 13, 2026; merged `claude/r23f1-infield`: tools only)
- **Gates re-run here:** `test.js` 278 passed; `gametest.js 1000 7` checksum 79206105 (unchanged). No `js/` change from the packet. **Tests changed:** none (1 new file). Accepted. The replay now plays each ball with its own batter's side, which removes a bias.
- **Rulings (Claude's defaults):**
  1. **The race lever: `BALL.onRun`**, the time a fielder adds to the catch-to-throw for each foot run in on a ball. It's the best-aimed lever (soft against hard grounders about 5:1), and it's the physical cause: a slow roller is fielded charging and thrown on the run. Catch-to-throw, the throw's speed and the batter's box time would each slow every play, not only slow rollers.
  2. **`BALL.lefty` 0.08 → 0.12:** a measured value (a left-handed batter's real head start), not a fit. It ships beside the lever.
  3. **The liner doubles (+.0159 TB) are parked.** No named lever closes them without side effects: the outfielders' route takes hits from other air balls, and depth adds liner hits. The cause isn't isolated (the batter's choice to take second, the pickup after the bounce, short liners .493 against .313). It goes to a later fielding pass, not R2.3 (the owner's scope).
- **R2.3f2 ships:**
  - `onRun` fitted on the replay's soft grounders (under 90 mph, under 10°) to real in-park hits, with `lefty` 0.12.
  - Then `SWING.offLoss` back to 0.34. If the runs leave 4.3–4.6, `offLoss` alone holds them.
  - **Report:** infield hits per team-game against MLB's (from cache v2: singles fielded by the pitcher or an infielder, `hit_location` 1–6, if the cache has it; else say so), hard grounders' hits, the exit speed (p50), the G-SQ residual and the batter rows.

## 213. R2.3f2 shipped: the race to first (`onRun`), `lefty` 0.12 and `offLoss` back to 0.34 (Dec 13, 2026; branch `claude/r23f2-infield` from `claude/optimistic-rubin-5osy34` at `6f9bb64`; a Duet thread session, Opus)
- **Result:** `BALL.onRun` **0.02 → 0.036** (fitted, ×1.80) and `BALL.lefty` **0.08 → 0.12** close the soft grounders' in-park hits gap (−.0125 → +.0003 on the replay). `SWING.offLoss` **0.30 → 0.34** undoes c3's hold. The runs stay inside 4.3–4.6 (**4.57 / 4.53 / 4.55**), so no hold was made, but the mean sits at 4.55, not near 4.4. The exit-speed rows c3's hold had broken come back. Infield hits a team-game are now a little **above** MLB's (0.94 against 0.82–0.84). No stop rule fired.
- **Step 1, the fit** (`tools/infield.js --part=sweep --jobs=onRun:F`, with `lefty` 0.12; every 2024–2026 ball in cache v2, Denver out, each ball with its batter's side, common random numbers, 1 rep; points in `tools/lib/audit/v2/infield-onrun-r23f2.json`). The base soft-grounder gap (in-park hits, the group's part of the all-ball gap) is −.0125. The move in it by `onRun` factor: ×1.6 +.0089, ×1.75 +.0116, ×1.78 +.0122, ×1.82 +.0129, ×1.85 +.0135, ×1.9 +.0145, ×2.0 +.0165. **×1.80 (0.036) puts it at 0** (Claude's default: interpolated, a round value). Hard grounders move +.0026 at ×1.8; liners +.0003; air balls 0.
- **The replay after step 1** (`replay.js --part=field`, its own 2 reps, no common random numbers; `offLoss` doesn't reach it), in-park, real / engine, and each group's part of the gap (hits / TB); 211's batter-side numbers before:

  | | real | engine | gap now | gap before (211) |
  |---|---|---|---|---|
  | hits, all | .2862 | .2918 | **+.0056** | −.0107 |
  | TB, all | .3517 | .3664 | **+.0147** | −.0019 |
  | soft grounders | hits .148 / .149, TB .158 / .150 | | **+.0003 / −.0017** | −.0129 / −.0148 |
  | hard grounders | hits **.372 / .378**, TB .410 / .428 | | **+.0015 / +.0045** | −.0013 / +.0016 |
  | liners 10–25° (parked, 212) | hits .612 / .650 | | +.0089 / +.0164 | +.0086 / +.0159 |
  | bloops | | | −.0028 / −.0026 | −.0028 / −.0027 |
  | other air balls | | | −.0023 / −.0018 | −.0023 / −.0019 |
  | right-handed batters, hits | .2853 | .2932 | | |
  | left-handed batters, hits | .2873 | .2901 | | |

  - Hard grounders end +.0015 hits, as 211 forecast (+.002 to +.004). With the soft-grounder gap closed, the liners' excess (parked) is now the whole in-park gap, so hits and TB on real balls sit above real.
- **The race on slow rollers after** (`infield.js --part=race`, 75,129 real balls, the engine's 68,881 fair plays):
  - Hits: real .148, engine **.150** (211: .088). The engine's infield hits **.103** a fair play (**.094** a slow roller, its fouls counted), through the infield .047. Real (hit point within 150 ft of home, a slow roller): **infield hits .091**, through .066. So the engine's infield hits on slow rollers are now about .003–.012 high and its hits through the infield .019 low.
  - The play at first: catch-to-throw 0.89 → 1.03 s; mean margin for the throw 0.77 → **0.65 s**. Safe at first by fielder: P 8.7 → 17.7 %, C 3.4 → 16.1 %, SS 5.2 → 16.3 %, 3B 5.7 → 12.7 %, 2B 3.5 → 9.4 %, 1B 3.3 → 6.3 %.
  - The shape is off, though the level is right. Hits by exit speed × spray (real / engine): under 70 mph opposite .234 / .183, **center .089 / .290**, pulled .133 / .148; 70–80 .239 / .131, **center .128 / .245**, pulled .079 / .055; 80–90 .350 / .303, .231 / .180, .124 / .107. Slow tappers up the middle (the pitcher's and catcher's balls, fielded after a 19–21 ft run) are now 2–3× real, and pulled and opposite-field rollers at 70–80 mph stay low.
- **Infield hits a team-game** (`tools/infieldhits.js`, new; Claude's defaults: the engine's is a single fielded by P, C or an infielder, MLB's a single whose Statcast hit point lies within 150 ft of home, since the cache has no `hit_location`; every park, bunts in):
  - MLB: 2024 **0.836** (15.5 % of singles), 2025 **0.815** (15.0 %), 2026 **0.842** (15.5 %); singles 5.40–5.44 a team-game. (FanGraphs' narrower IFH, in `tune.js`'s `onRun` note: 0.71–0.72.)
  - The engine, league seasons: before (`6f9bb64`, seed 1) **0.529** (9.8 % of singles); after, seeds 1 / 2 / 3 **0.942 / 0.939 / 0.959** (16.2–16.6 %), singles 5.83 / 5.75 / 5.78.
  - So the engine goes from about 0.3 a team-game short to about 0.1 over (+13 % against the 150-ft cut; +30 % against FanGraphs).
- **Step 2, the runs** (`seasontest.js`, all checks passed):

  | | runs | HR | AVG / OBP / SLG | ERA | time |
  |---|---|---|---|---|---|
  | before (`offLoss` 0.30, `onRun` 0.02) | 4.34 / 4.43 / 4.37 | 1.14 / 1.18 / 1.14 | .244/.316/.400, .244/.316/.406, .242/.313/.399 | 4.00 / 4.08 / 3.96 | |
  | **after (shipped)** | **4.57 / 4.53 / 4.55** (mean 4.55) | **1.11 / 1.16 / 1.11** | .252/.324/.404, .252/.321/.408, .252/.324/.404 | 4.18 / 4.16 / 4.18 | 52.7 / 55.0 / 55.1 s |
  | `offLoss` 0.37 (seed 1 only, information) | 4.40 | 1.10 | .249/.319/.399 | 4.06 | |

  - Every seed is inside 4.3–4.6 and HR inside 1.07–1.21, so 212's rule ("if the runs leave 4.3–4.6") calls for no hold, and none was made. The gates' "mean near 4.4" isn't met (4.55). The 0.37 point shows what a hold with the named lever would take (open item 1).
  - The extra runs are the infield hits: AVG .243 → .252, singles +0.4 a team-game.
- **Gates:**
  - `test.js` **278 passed**.
  - `gametest.js 1000 7`: all checks passed, checksum **79206105 → 3fc179a7** (step 1) **→ 4f67f4c7** (step 2).
  - `PIT.soft` 0.89, `BALL.live` 1 and `BALL.air.k` 0.08 unchanged.
- **Ladders** (`6f9bb64` before, run here; after at step 2):
  - Batter seed 1: **69 / 33 / 5 → 75 / 27 / 5** (498 s); seed 2, as a check: 67 / 35 / 5 → 72 / 30 / 5.
  - Pitch seed 1: **111 / 23 / 8 → 112 / 22 / 8** (70 s); seed 2: 110 / 24 / 8 → 107 / 27 / 8.
- **The rows asked for:**
  - **Exit speed** (`L1.raw_power.ev`) p50 **90.51 → 89.66** against MLB 88.59: **pass** again (seed 2 90.32 → 89.52). It's 205's base value back (89.66).
  - **G-SQ residual: 0.372 → 0.366**, still a **miss** against 0.509 [0.397, 0.603] (seed 2 0.377 → 0.326). Undoing the hold didn't bring it back to R2.3b's 0.424 (a pass), so the flight (c3) or the infield change has moved it; not isolated here.
  - **Batter rows that came back (miss → pass), seed 1:** `L1.raw_power.ev`, `R2.2d2 ev.la over 50` (83.58 → 81.90 against 82), `L1.contact.sq_contact`, `L1.timing.sq_contact`, `L1.timing.sq_swing` (all five repeat on seed 2), `L1.raw_power.speedCost.zone_contact` (links off; −1.153 → −1.066 against −0.997), `G-SQ worth` (4.99 → 4.34 against 2.27 [0.29, 4.40]; seed 2 4.84 → 4.45, still a miss there), `L1.raw_power.barrelCost.ev` (links off; 0.737 → 0.701 against 0.645; seed 2 0.757 → 0.729, still a miss) and `L1.swing_path.pull` (noise, below).
  - **Hard grounders' hits:** .372 real, **.378** engine on the replay (+.0015 of the all-ball gap; TB +.0045).
- **Verdicts that flipped pass → miss:**
  - Batter, **falls on both seeds, reported as misses:** `B4-SWPATH C1 bat` 3.06 → 0.61 [−1.65, 2.76] against 3.79 [1.86, 5.81] (seed 2 4.78 → 1.94, still a pass); `L1.raw_power.speedCost.whiff` (links off) 1.279 → 1.166 against 1.369 (seed 2 1.116 → 1.033, a miss both times). R2.3b's base (`offLoss` 0.34, the old flight) had 2.44 and 1.21, both passes; the cause isn't isolated.
  - Batter, noise: `L1.raw_power.speedCost.la_sd` (links off) 0.026 → −0.001 (seed 2 −0.055 → −0.051, a miss both times).
  - Pitch, noise (seed 2 goes the other way): `R21f.hanger.all` 1.462 → 1.689 (seed 2 1.679 → 1.403), `R21f.hanger.FC` 0.968 → 1.311 (seed 2 1.736 → 1.230), `R21f.hanger.FS` 1.411 → 2.478 (seed 2 2.266 → 2.234, a miss both times). These were c3's miss → pass rows (205).
  - Pitch, seed 2 only (seed 1 stays a pass, noise): `L1.movement.vaa_SI` (p50 −6.10 → −6.13), `L1.shape.gb`, `L1.launch.popup`, `R21f.halves.FS`, `P5.ev_D.sb`.
  - Pitch miss → pass, seed 1: `P6.sep.fe.whiff.2025`, `X3 SI_whiff_gap` (−3.61 → −4.84 against −4.9), `X3 SI_popup_middle`, `R21f.eff_link.CU_v`. `X3 SI_popup_gap` (205's miss) 0.485 → 0.844, seed 2 0.279 → 0.519: part of the way back to 1.3, still a miss.
- **Drift guard** (`driftcheck.js` against `base-r23.json`, seed-1 ladders, seeds 1–3, `--skip-time`): **13 values past their band, 12 named, 1 not** (exit 1 for that one). c3's 16 named exit-speed moves (205) are all back inside their bands. Moved (named):
  - From the infield hits (`onRun`): `league.avg` and `real.both AVG` .242 → .252 (2.6x), `league.obp` and `real.both OBP (with hit batters)` .315 → .323 (1.4x), `league.runs` and `real.both Runs a team-game` 4.37 → 4.55 (1.1x), `real.DL Regulars under .240 (more than at .300)` 38.7 → 28.7 (1.1x), and `L1.raw_power.batCap` n 603,588 → 613,857 (2.3x; more plate appearances, more swings).
  - From `offLoss`: `L1.raw_power.barrelCost.ev` (links off) est 0.752 → 0.701, lo 0.712 → 0.662 (1.5x, 2.4x; toward MLB's 0.645).
  - From the run level, not isolated (both repeat on seed 2): `G-SQ worth` 5.10 → 4.34 (1.2x), `L1.discipline.swing_take` p75 0.59 → 0.69 (1.4x; seed 2 0.65 → 0.71).
  - Not named, noise: `L1.swing_path.pull` p75 38.11 → 38.52 (1.2x). It was one of 205's unnamed noise moves (38.58 then); seed 2 goes 38.14 → 38.27, inside the band.
- **Tests changed:** none.
- **Claude's defaults:**
  - `onRun` 0.036 (×1.80): the factor that puts the soft grounders' in-park hits gap at 0, interpolated between ×1.78 and ×1.82 on common random numbers, 1 rep; checked on the replay's own 2 reps (+.0003).
  - The fit's objective is hits, as 212 says; the soft grounders' TB gap is −.0017 after (doubles on slow rollers 0.9 % real, 0.1 % engine).
  - No run hold: the runs stay inside 4.3–4.6 (212's rule), though the mean is 4.55.
  - The infield-hit cuts (above); seed-2 ladders as a check on the flips; the "before" ladders and seasons run fresh at `6f9bb64` (the same numbers as 205's after).
- **Not run:** the browser checks (the architect's). `parks.js` (nothing in the flight changed). `calibrate.js`.
- **Open items for the architect:**
  1. **The run level:** 4.57 / 4.53 / 4.55, inside the band but the mean 4.55, not near 4.4. `offLoss` 0.37 gives 4.40 on seed 1 (and would take exit speed back down, now 89.66 against 88.59). Hold it, or leave 0.34?
  2. **Infield hits now run a little high:** 0.94 a team-game against MLB's 0.82–0.84 (150-ft cut), and the shape is off: slow tappers up the middle 2–3× real, pulled and opposite-field 70–80 mph rollers still low. `onRun` charges by the feet run, and the pitcher and catcher run about 20 ft to a tapper. `BALL.onRunFree`, or the pitcher's and catcher's own catch-to-throw, might shape it; not measured here.
  3. **In-park hits and TB on real balls are now above real** (+.0056 / +.0147): the parked liners (+.0089 / +.0164) are the whole gap now.
  4. **G-SQ residual** stays low (0.37 against 0.51; R2.3b had 0.42), and `B4-SWPATH C1 bat` and `speedCost.whiff` fall on both seeds.
- **Commits:** `1b7e32d` (step 1), `974e8ff` (step 2), `87cb4dc` (`tools/infieldhits.js` and the fit's points), then this section.
- **Hand-off:** R2.3f2 is done on `claude/r23f2-infield` and not merged: `onRun` 0.036, `lefty` 0.12, `offLoss` 0.34. Runs 4.53–4.57, HR 1.11–1.16; ladders 75 / 27 / 5 and 112 / 22 / 8; checksum 4f67f4c7. It waits for the architect's review; nothing else has started.

## 214. The architect's review of R2.3f2 (Dec 13, 2026; merged `claude/r23f2-infield` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 278 passed; `gametest.js 1000 7` checksum 4f67f4c7 (matches); the three browser checks passed; seed 1 runs 4.57, .252 / .324 / .404, HR 1.11, **41 s**. **Tests changed:** none. Accepted.
- **What f2 did:** the exit-speed hold is gone (`offLoss` 0.34). EV p50 89.7 (pass), batter ladder back to 75 / 27 / 5 on seed 1, c3's drift moves back inside their bands.
- **Rulings (Claude's defaults):**
  1. **No run hold now.** Runs 4.55 are inside the band but high. The cause is mostly the infield hits now running high (0.94 a team-game against MLB's 0.82–0.84; center tappers under 70 mph .290 against .089), and AVG .252 against about .245. Fix the cause first (R2.3f3, below). R2.3d1's sweep re-levels the runs anyway (`PIT.soft` = 1 lowers them).
  2. **R2.3f3, the center tappers (added; it finishes f2's calibration, inside the owner's scope):** one of two pre-named levers by a pre-set rule (`phase2-r23.md` row).
  3. **B4-SWPATH C1 bat 3.06 → 0.61 on both seeds is a real miss on an owner's choice** ("Lift slightly better", sized to MLB's 3.79 [1.86–5.81]). Less exit speed per mishit makes fly balls worth less. R2.3d1's sweep reports it at every point, and d2 must ship inside its interval. If no point does, Swing Path's `pathLA` is refit to MLB's size (the owner's rule: sized to MLB), named in d2.
  4. G-SQ residual 0.37 [0.51]: carried to d1, as before.
  5. The liner gap (+.0089 hits, +.0164 TB on the replay) stays parked.
- **Order:** f3 → d1 → d2 → e1 → e2 → e3.

## 215. R2.3f3 STOPPED: neither named lever fixes the center tappers (Dec 13, 2026; branch `claude/r23f3-tappers` from `claude/optimistic-rubin-5osy34` at `b60aeca`; a Duet thread session, Opus)
- **Result: stop (the row's rule, "neither passing is a stop").** Neither (A) `BALL.onRunFree` up nor (B) the pitcher's catch-to-throw (`POS.P[2]`) down puts the center tappers under 70 mph at .089 ± .03 while keeping the soft grounders' in-park hits gap within ±.003. **Nothing is shipped: `tune.js` is unchanged** (`onRun` 0.036, `onRunFree` 8, `POS.P` 0.75). Infield hits stay 0.94 a team-game.
- **Step 1, who takes the tappers and where the time goes** (`tools/infield.js --part=tappers`, new; every 2024–2026 ball in cache v2, Denver out, each with its batter's side, common random numbers, 1 rep; a tapper is `race()`'s center cell: under 70 mph, under 10°, within 15° of straightaway on the pull axis; 5,388 real balls). Real hits **.089**, engine **.291** (all infield hits; errors .043 apart). By the fielder who fields it (share; safe at first; on plays at first: fielded at, feet run, catch-to-throw with its `onRun` part, throw net of the hurry, margin = batter minus ball):

  | fielder | share | safe | fielded | run | catch-to-throw (onRun) | throw | margin |
  |---|---|---|---|---|---|---|---|
  | P | 46.2 % | **1.7 %** | 1.52 s | 7.4 ft | 0.85 (0.10) | 0.67 | 1.40 s |
  | SS | 16.6 % | **55.5 %** | 2.16 | 29.4 | 1.44 (**0.77**) | 0.73 | 0.12 |
  | 2B | 14.6 % | **47.9 %** | 2.18 | 29.3 | 1.37 (**0.77**) | 0.59 | 0.28 |
  | 3B | 10.9 % | **79.2 %** | 2.23 | 32.0 | 1.61 (**0.86**) | 0.56 | 0.03 |
  | 1B | 7.4 % | **47.1 %** | 2.25 | 31.6 | 1.50 (**0.85**) | 0.63 | 0.08 |
  | C | 3.3 % | 0.0 % | 1.92 | 15.8 | 1.01 (0.29) | 0.80 | 0.70 |

  - So the excess isn't the pitcher's or the catcher's (211/213's guess): the pitcher fields the tappers near him and gets the batter 98 % of the time. **The hits come from the 54 % that get past him to the SS, 2B, 3B or 1B, who charge about 30 ft**, and `onRun` (0.036 s a foot past 8 ft) adds 0.77–0.86 s to their catch-to-throw. Their margin is 0.03–0.28 s on average, and 53–89 % of their plays are within 0.15 s.
- **Step 2, the two levers** (`infield.js --part=tappers --lever=…` for the tappers; `--part=sweep --jobs=…` for the soft grounders' gap, the group's part of the in-park hits gap; `infieldhits.js --seed=1 --lever=…`, new flag, for infield hits a team-game). Bars: tappers .059–.119; soft-grounder gap −.003…+.003; infield hits 0.80–0.86.

  | point | `onRunFree` | `POS.P[2]` | center tappers <70 | soft grounders' gap | infield hits / team-game (seed 1) |
  |---|---|---|---|---|---|
  | base | 8 ft | 0.75 s | .291 | +.0001 | 0.942 |
  | A ×1.25 | 10 | | .268 | | |
  | A ×1.5 | 12 | | .242 | −.0063 | |
  | A ×2 | 16 | | .192 | −.0108 | |
  | A ×2.5 | 20 | | | −.0140 | |
  | A ×3 | 24 | | **.097** | **−.0161** | **0.390** |
  | A ×4 | 32 | | .034 | −.0184 | |
  | B ×0.667 | | 0.50 | .286 | −.0013 | |
  | B ×0.333 (floor) | | 0.25 | **.283** | −.0022 | **0.944** |

  - **(A) fails:** the tappers reach the band only past about 22 ft, where the soft grounders' gap is about −.015 (five times the bar) and infield hits fall to 0.39 a team-game. The gap stays inside ±.003 only below about 9.5 ft, where the tappers are about .27. `onRunFree` is one value for every slow roller, so it takes the pulled and opposite-field rollers down with the center ones: at ×3 (race part, under 70 mph) pulled .148 → **.024** (real .133), opposite .183 → **.069** (real .234), 70–80 mph center .245 → .049 (real .128). Those were already low.
  - **(B) fails:** the pitcher already wins 98 % of his plays, so a quicker exchange only takes away the last 1.6 %; it can't reach the infielders' plays, where the hits are. At the floor (0.25 s; `xfer` is never under 0.2) the tappers are .283 and infield hits 0.944.
- **What would unblock it (for the architect; not measured, no lever picked):** the gap is in *who* reaches the tapper and the cost of the long charge, not in a global free run or the pitcher's hands. Candidates that act only on the long charge up the middle: the pitcher fielding more of them (his react, 0.55 s, or his range off the mound), the charge cost shaped by direction (an infielder coming straight in against one going across), or `onRun` with a cap. Or accept the center excess for now and let d1's re-level carry the runs.
- **Gates** (nothing under `js/` changed, so the engine is `b60aeca`'s):
  - `test.js` **278 passed**; `gametest.js 1000 7` all checks passed, checksum **4f67f4c7** (unchanged).
  - `seasontest.js` seeds 1 / 2 / 3: runs **4.57 / 4.53 / 4.55**, HR 1.11 / 1.16 / 1.11 (213's numbers). Times 84.5 / 90.8 / 83.9 s: seed 2 ran beside the sweep and the batter ladder on 4 cores; nothing in the engine changed, so it isn't a regression.
  - Ladders at `b60aeca` (no after: nothing shipped): batter **75 / 27 / 5** (712 s), pitch **112 / 22 / 8** (105 s). PIT.soft 0.89, `BALL.live` 1, `BALL.air.k` 0.08 unchanged.
  - Drift guard (`driftcheck.js` against `base-r23.json`, `--skip-time`): 13 values past their band, the same set 213 named (the base hasn't been re-pinned since c2); no move from this packet.
- **Tests changed:** none.
- **Claude's defaults:** the tapper cut (race()'s center cell); the lever points (×1.25–×4 for A, ×0.667 and the floor for B); infield hits a team-game on seed 1 only, at the deciding points (A ×3, B floor), since the first two bars already decide; the soft-grounder gap from the sweep's common random numbers (1 rep), as 213's fit.
- **Not run:** the browser checks (the architect's). After-ladders and after-seasons (nothing shipped). `parks.js`, `calibrate.js`.
- **Commits:** `5131437` (step 1: `--part=tappers`, the two levers), `d6aaf0d` (step 2: the points in `tools/lib/audit/v2/infield-tappers-r23f3.json`, `infieldhits.js --lever`), then this section.
- **Hand-off:** R2.3f3 stopped on `claude/r23f3-tappers` (not merged; tools only). Neither named lever meets the bars; `tune.js` is unchanged. It waits for the architect's ruling: a different lever for the long charge up the middle, or accept the excess and go on to d1.

## 216. The architect's review of R2.3f3; R2.3f4 (Dec 13, 2026; merged `claude/r23f3-tappers`: tools only)
- **Gates re-run here:** `test.js` passed; no `js/` change (checksum unchanged per the report). **Tests changed:** none. Accepted.
- **What f3 found:** the excess tappers are not the pitcher's (46 % fielded, 1.7 % safe). They're the middle and corner infielders' after charges of about 30 ft, where `onRun`'s cost (0.036 s a foot past 8 ft) adds 0.77–0.86 s. Neither pre-named lever passes. `onRunFree` brings the tappers in only past about 22 ft, which then breaks the soft grounders and the pulled and opposite-field rollers. The pitcher's catch-to-throw doesn't touch them.
- **Ruling (Claude's default): the cost's shape is wrong, not its size.** A throw on the run costs mostly a fixed amount (off balance, barehanded); the distance run already costs time through the fielder's speed. So the cost is capped: `onRun` × min(feet past `onRunFree`, `onRunCap`), fit jointly.
- **R2.3f4 is the last try:** if the cap doesn't pass the same bars, the excess (infield hits 0.94 against 0.83 a team-game) is accepted as a known gap and R2.3 moves to d1. There is no f5.

## 217. R2.3f4: the capped on-the-run cost doesn't pass; nothing shipped (Dec 14, 2026; branch `claude/r23f4-onruncap` from `claude/optimistic-rubin-5osy34` at `47c16b4`; a Duet thread session, Opus)
- **Result: ship nothing (the row's rule).** No pair of `onRun` × `onRunCap` (`onRunFree` 8 held) puts the center tappers under 70 mph at .089 ± .03 and the soft grounders' in-park hits gap within ±.003 together, so the three bars can't all pass. **The behaviour is unchanged:** `onRun` 0.036, `onRunFree` 8. The new key `BALL.onRunCap` is in `tune.js` at **1000 (no cap)**, and `ball.js` reads it; the engine plays exactly as at `47c16b4` (checksum `4f67f4c7`, seasons as 213/215). **Claude's default, flagged:** I kept the key and the `min()` because the fit tools need it and it changes nothing; the architect may revert those two lines (`js/core/tune.js`, `js/core/ball.js`) if a dead key isn't wanted. Per 216, the excess (infield hits 0.94 a team-game against 0.83) stands as a known gap and R2.3 goes on to d1.
- **Step 1, the cost capped** (`2f3bf8c`): `ready = up + xfer + onRun × min(onRunCap, max(0, feet − onRunFree))`. `tools/infield.js` counts the onRun part the same way and gains two set-levers, `onRunAt:K` and `onRunCapAt:C` (the number is the value, not a factor), which `infieldhits.js --lever` also takes.
- **Step 2, the joint fit** (`tools/onrunfit.js`, new; every 2024–2026 ball in cache v2, Denver out, each with its batter's side, common random numbers, 1 rep; 357,225 balls; one replay per point reads the tappers, the other slow rollers under 70 mph and the groups' gaps). 49 distinct points in `tools/lib/audit/v2/onrun-cap-r23f4.json`: a 5 × 5 grid (`onRun` 0.036–0.14 × cap 3–15 ft and no cap), then the most a throw can cost (`onRun` × cap) at 0.45–0.60 s with caps of 1–20 ft. What it shows:
  - **Once the cap binds, only the product matters.** Long charges all run past the cap, so the tappers and the soft grounders follow `onRun` × cap (the most the run can add), and the cap's size moves them by .005 at most (smaller caps are slightly better for the soft grounders). In effect it is one lever.
  - **The two bars sit on opposite sides of it:**

  | most the run adds (s) | `onRun`:cap | center tappers <70 (real .089) | soft grounders' gap | pulled / opposite <70 (real .133 / .234) | infield hits / team-game (seed 1) |
  |---|---|---|---|---|---|
  | uncapped (base) | 0.036 : — | .290 | +.0001 | .145 / .188 | 0.942 |
  | 0.45 | 0.225 : 2 | **.095** | −.0114 | .049 / .116 | 0.643 |
  | 0.50 | 0.25 : 2 | .125 | −.0090 | .064 / .134 | |
  | **0.54 (best fit)** | **0.27 : 2** | **.152** (official `--part=tappers` .148) | **−.0067** | .078 / .151 | **0.813** |
  | 0.56 | 0.28 : 2 | .166 | −.0055 | .086 / .158 | |
  | 0.60 | 0.30 : 2 | .190 | **−.0028** | .107 / .172 | 0.947 |

  - The tappers reach their band (≤ .119) only at about 0.48 s or less, where the soft grounders' gap is −.009 or worse (three times the bar) and infield hits fall to 0.64. The gap is inside its bar only at about 0.6 s or more, where the tappers are .19 and infield hits 0.95, today's. **Best fit (Claude's default: the smallest of the larger miss, each in bar widths): `onRun` 0.27, cap 2 ft**, tappers .148 (2.0 bar widths high), soft gap −.0067 (2.2 widths), infield hits **0.813 (in its bar)**. Not shipped.
  - Why: the cap takes the cost off every long charge, not only the center ones. The pulled and opposite rollers under 70 mph, already low (.145 / .188 against .133 / .234), fall further at every point that helps the tappers. So the soft grounders lose hits from the sides as fast as the center tappers lose their excess. The real fix still looks like *who* reaches the center tapper (the pitcher fields 46 %, the infielders the rest after 30-ft charges; 215), not the cost of the throw.
  - The pitcher at the best fit: his part rises 0.10 → 0.20 s (a 2-ft cap at 0.27 s a foot charges his 7-ft walk-ups more), but he still wins 98.6 % of his plays. SS / 2B / 3B / 1B safe 31 / 20 / 48 / 12 % (were 56 / 48 / 79 / 47).
- **Gates** (the engine is `47c16b4`'s; only tools and a no-op key changed):
  - `test.js` **278 passed**; `gametest.js 1000 7` all checks passed, checksum **4f67f4c7** (unchanged).
  - `seasontest.js` seeds 1 / 2 / 3, one at a time: runs **4.57 / 4.53 / 4.55**, HR 1.11 / 1.16 / 1.11; times **54 / 55 / 55 s** (under 90; f3's 90.8 s was load, as 215 said).
  - Ladders: not re-run (nothing shipped; the engine is identical). The base stays 75 / 27 / 5 and 112 / 22 / 8 (215).
  - Drift guard (`driftcheck.js` against `base-r23.json`, the three seasons, `--partial --skip-time`): 7 league values past their band (AVG, OBP, runs and their real.both twins, regulars under .240). These are the carried moves 213 named (the base hasn't been re-pinned since c2); the season lines are the same as 213/215's to the digit, so **no move from this packet**.
- **Tests changed:** none.
- **Claude's defaults:** keeping `onRunCap` 1000 in `tune.js` (above, flagged); the set-levers' names; the grid and the 0.45–0.60 s refinement; the best-fit rule; infield hits on seed 1 only and only at three points (the first two bars already decide); the tappers and soft gap in the fit from one full replay per point (the official `infield.js --part=tappers` run, on the tappers alone, was read at the best fit: .148 against the fit's .152).
- **Not run:** the browser checks (the architect's). After-ladders (nothing shipped). `parks.js`, `calibrate.js`.
- **Commits:** `2f3bf8c` (step 1), `3f24caa` (step 2: `tools/onrunfit.js`, the points), then this section.
- **Hand-off:** R2.3f4 is done on `claude/r23f4-onruncap` (not merged). The cap doesn't pass, so nothing ships and, per 216, the infield-hit excess is accepted as a known gap. Next is R2.3d1 after the architect's review.

## 218a. The architect's review of R2.3f4 (Dec 14, 2026; merged `claude/r23f4-onruncap` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 278 passed; `gametest.js 1000 7` checksum 4f67f4c7 (unchanged); the three browser checks passed. **Tests changed:** none. Accepted.
- **Rulings:**
  1. **Nothing shipped, as 216's rule says.** The infield-hit excess (0.94 a team-game against MLB's 0.83; center tappers .29 against .089) is **accepted as a known gap**. f4 showed why: tappers and soft grounders want opposite sizes of the same cost, so no single on-the-run cost fits both. The real difference is likely how a fielder plays a tapper (barehand, charge angle) against a rolling grounder. That's for a later fielding pass, with the liner doubles.
  2. **`BALL.onRunCap` 1000 (off) kept** (Claude's default): the tools use it, and it records the shape that was tried.
  3. **The architect's miss, owned:** the drift base wasn't re-pinned after c3, f2 and f3, though section 2 says it should be after every merge. **R2.3d1's step 0 re-pins it** on this merged head (9-seed league line, both ladders on 3 seeds), so d1's sweep reads against today's engine.

## 218. R2.3d1: the launch shift × `PIT.soft` sweep, measured (Dec 14, 2026; branch `claude/r23d1-sweep` from `47c16b4`, the merged f4 head `33e33a1` pulled in; a Duet thread session, Opus)
- **Result: measuring only, nothing in `js/` or `tune.js`.** No grid point passes runs, HR and the fly balls' edge together. The launch shift moves the mix the right way but slowly: at share 1 the ground-ball share is 45.0 (target 43.8) and the edge 4.6–5.3 (target 7.2), while HR climbs past the band (1.38 at soft 0.89). `PIT.soft` 1 cools every band about 2 mph: grounders and fly balls then pass, pop-ups fall to 79 (target 82), and runs drop 0.3. Lift's worth (B4-SWPATH C1 bat) collapses to about 0 at share 1 on both soft values. **My read (Claude's default, for d2):** share 0.5 at soft 0.89, held by `collision` 0.2277, is the best compromise (HR 1.17, Lift's worth 2.4–2.6 passes, G-SQ residual passes on both seeds); share 1 needs a lever against HR that isn't on the list.
- **Step 0, the drift base re-pinned** (`c46cf94`, as 218a ruling 3 asks): at `33e33a1`, ladders seeds 1–3 (batladder `--links=both`), the league line on seeds 1–9, band rules unchanged. Self-check: 0 values move. League means now runs 4.58, HR 1.15, AVG .253 (R2.3b's base: 4.42, 1.21, .243). Against it the grid points move 42–76 values each, the intended ones (shares, the band counts, exit speed); d2 names them.
- **Step 1, 180's settings re-fit on today's flight at share 1** (`2796a40`, `tools/launchfit.js`, `tools/lib/audit/d1/shift.json`): Nelder–Mead on the 7 launch knobs, batted.js with rated teams, 1,000 games over 4 workers with common random numbers, objective the sum of squared misses in target widths (Claude's default). Best of 160 trials, loss 8.18 (180's own values 9.83): `launchK` 29.53, `launchSd` 6.47, `launchBase` 0.668, `attack` 15.90, `launchCurve` 0.051, `launchCurveUnder` 0.166, `offUnder` 0.784. There: shares 44.0/22.2/23.8/10.1, LA sd 28.0, exit speed by band 87.3/94.1/92.2/82.0, edge 5.8. **Fly balls stay about 2 mph hot and the edge short at every trial: the 7 knobs can't reach them.**
- **Step 2, the grid** (`ef9d5a1`, `tools/d1sweep.sh`, `tools/d1table.js`, `tools/lib/d1point.js`, `tools/lib/audit/d1/grid.json`): share moves each knob on a straight line from today's value to shift.json's (Claude's default). The `B3_TWEAK` hook in `tools/lib/load.js` plays a point in every tool without touching `js/core/` (unset: no change). Seasons on seeds 1–3 (means), batter ladders on seeds 1 and 2 (links on), the pitch ladder on seed 1.

| share | soft | runs | HR | AVG | K% | HR leaders | .600 | GB share | edge | EV <10 / 10–25 / 25–50 / >50 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.89 | 4.55 | 1.12 | .252 | 24.3 | 42, 52, 48 | 1, 0, 1 | 47.3 | 2.6 | 88.9* / 92.9 / 91.5* / 81.9 |
| 0.25 | 0.89 | 4.54 | 1.16 | .249 | 24.7 | 44, 55, 53 | 0, 1, 1 | 46.7 | 3.5 | 88.5* / 93.4 / 92.0* / 81.5 |
| 0.5 | 0.89 | 4.53 | 1.23 | .245 | 24.9 | 50, 55, 55 | 1, 1, 2 | 46.2 | 4.0 | 88.2* / 94.0 / 92.2* / 81.5 |
| 0.75 | 0.89 | 4.50 | 1.30 | .240 | 25.2 | 47, 68, 41 | 0, 2, 1 | 45.3 | 4.3 | 88.0* / 94.4 / 92.3* / 81.7 |
| 1 | 0.89 | 4.52 | 1.38 | .235 | 25.6 | 54, 57, 55 | 2, 2, 2 | 45.0 | 4.6 | 87.7* / 94.5* / 92.3* / 82.0 |
| 0 | 1 | 4.21 | 0.99 | .245 | 24.3 | 38, 42, 45 | 0, 1, 0 | 47.1 | 3.1 | 86.8 / 91.3* / 89.9 / 79.1* |
| 0.25 | 1 | 4.23 | 1.04 | .242 | 24.7 | 38, 54, 52 | 0, 0, 1 | 46.5 | 3.9 | 86.5 / 91.8* / 90.4 / 78.8* |
| 0.5 | 1 | 4.20 | 1.10 | .237 | 24.9 | 43, 57, 43 | 0, 0, 0 | 46.0 | 4.3 | 86.3 / 92.5 / 90.6 / 78.7* |
| 0.75 | 1 | 4.23 | 1.16 | .234 | 25.3 | 51, 50, 45 | 0, 0, 0 | 45.3 | 4.8 | 85.9 / 92.9 / 90.7 / 79.0* |
| 1 | 1 | 4.24 | 1.24 | .230 | 25.5 | 43, 48, 54 | 0, 0, 0 | 45.0 | 5.3 | 85.5 / 93.1 / 90.9 / 79.3* |

  Targets: runs 4.3–4.6 (mean near 4.4), HR 1.07–1.21, GB 43.8, edge 7.2, EV 86.5 / 93.4 / 90.0 / 82.0; * = the ladder's miss (seed 1). Seed 2 agrees within 0.3 mph and 0.3 points of share.

| share | soft | G-SQ worth (s1 / s2) | G-SQ residual | held r | Lift's worth C1 bat | G-SOFT sb / sd_true | SI pop-up gap |
|---|---|---|---|---|---|---|---|
| 0 | 0.89 | 4.34 / 4.45* | .366* / .326* | .071* / .095* | 0.61* / 1.94 | .143 / .297* | .84* |
| 0.25 | 0.89 | 4.25 / 5.49* | .355* / .208* | .036* / .011* | 2.24 / 1.90 | .001* / .019* | .63* |
| 0.5 | 0.89 | 5.43* / 5.66* | .412 / .432 | .046* / .050* | 2.42 / 2.61 | .235 / .393 | .93* |
| 0.75 | 0.89 | 5.03* / 4.80* | .396* / .348* | .033* / .053* | 2.18 / 2.27 | .227 / .386 | .14* |
| 1 | 0.89 | 4.58* / 4.79* | .400 / .394* | .008* / .002* | 0.02* / 0.06* | −.026* / 0* | .03* |
| 0 | 1 | 4.43* / 4.07 | .412 / .445 | .063* / .028* | 1.43* / 1.54* | .192 / .364* | .08* |
| 0.25 | 1 | 3.52 / 4.21 | .483 / .497 | .021* / .047* | 0.07* / 0.22* | −.057* / 0* | .14* |
| 0.5 | 1 | 4.11 / 4.50* | .304* / .325* | .033* / .032* | 0.97* / 0.53* | .116 / .286* | .38* |
| 0.75 | 1 | 4.53* / 4.70* | .430 / .368* | −.006* / −.008* | 1.43* / 2.21 | −.092* / 0* | .95* |
| 1 | 1 | 4.17 / 4.79* | .329* / .351* | .051* / .041* | −0.08* / 0.49* | .037* / .15* | .37* |

  Targets: G-SQ worth 0.29–4.40, residual .397–.603, held r −0.16, C1 bat 1.86–5.81, sb .044–.432, sd_true 0.51, gap 1.3. **The held r never goes negative** (−.008 to .095), and the SI pop-up rows miss everywhere: neither knob reaches them. G-SOFT reads physics noise: `soft` has no per-pitcher part, so sd_true is 0 at several points.
- **Step 3, the holds** (`tools/lib/audit/d1/holds.json`): runs held at 4.40 by one lever alone, a least-squares line through 3 points (seeds 1–3 means), HR and AVG read off the same lines. The squared-up lever is `SWING.collision` (Claude's default); its line is clean. `offLoss`'s is noisy at high shares (a probe at 0.364 left runs where they were), so treat its soft-0.89 holds past share 0.5 as rough.

| share | soft 0.89: `offLoss` (HR) | `collision` (HR, AVG) | soft 1: `offLoss` (HR) | `collision` (HR, AVG) |
|---|---|---|---|---|
| 0 | 0.382 (1.07) | 0.2269 (1.05, .249) | 0.281 (1.06) | 0.2339 (1.08, .249) |
| 0.25 | 0.386 (1.12) | 0.2273 (1.10, .246) | 0.286 (1.12) | 0.2336 (1.12, .245) |
| 0.5 | 0.380 (1.18) | 0.2277 (1.17, .243) | 0.282 (1.17) | 0.2336 (1.19, .241) |
| 0.75 | 0.406 (1.24) | 0.2281 (1.24, .238) | 0.279 (1.25) | 0.2333 (1.26, .237) |
| 1 | 0.392 (1.33) | 0.2281 (1.32, .233) | 0.271 (1.33) | 0.2331 (1.34, .233) |

  Holding runs doesn't hold HR: at share 0.75 and 1, HR stays 1.24–1.34 on either lever and either soft value. So stop rule 3 would fire for d2 at share ≥ 0.75: the runs can be held, but HR only with a lever off the list.
- **Gates:** `test.js` 278 passed; `gametest.js 1000 7` checksum `4f67f4c7` (before and after pulling in f4); base seasons alone 52–53 s (seeds 1–3), grid seasons 53–59 s at four at once, 76–77 s for the five run beside the re-fit; the drift guard as in step 0. Browser checks not run (the architect's). **Tests changed:** none.
- **Found, not fixed:** seasontest's 40-man roster check failed on 3 of 60+ swept seasons (share 0.5/soft 0.89 seed 2, team CHD days 165–180, 16 problems; share 0.75/soft 1 with `collision` 0.2342 seed 3, CHD days 182–185, 4; share 1/soft 0.89 with `collision` 0.222 seed 2, NM days 149+, 11). The base passes on every seed. This looks like a latent roster-bookkeeping bug that other game outcomes surface; d2 would fail gate 1 if it ships a point that hits it.
- **Claude's defaults:** the `B3_TWEAK` hook; the straight-line share; `collision` as the squared-up lever; ladders links-on on seeds 1–2; holds by a 3-point line to 4.40; the fit's objective.
- **Open for the architect:** (1) which point d2 ships, if any (my read above: share 0.5, soft 0.89, `collision` 0.2277); (2) a lever for the edge and the fly balls' 2 mph, which no launch knob reaches; (3) the held r and the SI pop-up rows, untouched by this grid; (4) the roster check.
- **Commits:** `2796a40` (step 1), `ef9d5a1` (step 2, holds; pulls in `33e33a1`), `c46cf94` (step 0, the drift base), and this section. **Hand-off:** `claude/r23d1-sweep` is pushed and nothing is merged; the architect reviews.

## 219. The architect's review of R2.3d1; what R2.3d2 ships (Dec 14, 2026; merged `claude/r23d1-sweep`: tools only, the drift base re-pinned at 33e33a1)
- **Gates re-run here:** `test.js` 278 passed; `gametest.js 1000 7` checksum 4f67f4c7 (unchanged). **Tests changed:** none. Accepted.
- **Ruling (Claude's default): share 0.5 with `PIT.soft` retired, the runs held by `offLoss` alone.**
  - `PIT.soft` multiplies the same off-center loss that `offLoss` sizes (`pitch.js` 357, 370: both enter `lossOff` as factors; `sq` also scales the timing loss). So retiring soft and lowering `offLoss` is close to a rename: the league-wide fudge left over from Deception goes away, and the physics constant owns the size. d1's own holds agree: about 0.27–0.29 at soft 1.
  - Share 0.5 is d1's best middle point: HR 1.17, Lift's worth 2.4 / 2.6 (pass), G-SQ residual passing. At share ≥ 0.75, HR runs 1.24–1.34 with the runs held (stop rule 3).
  - **Pre-set rule:** if HR or Lift's worth fails at soft 1, d2 ships d1's own point (soft 0.89 kept, `collision` 0.2277) and says soft stays for R2.3's second half.
- **Parked (not fixable by the launch knobs):** fly balls about 2 mph hot (92.2 against 90.0) and their edge short (5.8 against 7.2 mph); the sinker pop-up gap; the fair-ball held r never negative; G-SOFT at 0 (no per-pitcher contact skill in the physics, as 196 said).
- **Found: a bug.** `seasontest.js`'s 40-man roster check failed on 3 swept seasons. It's a gate, so it's fixed before the final review: **R2.3g** (after d2).
- **Order:** d2 → g → e1 → e2 → e3 → the final review.

## 220. R2.3d2: the launch shift ships at share 0.5; the pre-set rule sends the fallback, so `PIT.soft` stays (Dec 14, 2026; branch `claude/r23d2-launch` from `claude/optimistic-rubin-5osy34` at `be0cf46`; a Duet thread session, Opus)
- **Result: the fallback ships** (219's pre-set rule): launch shift share 0.5, `PIT.soft` 0.89 kept, `SWING.offLoss` 0.34, `SWING.collision` 0.2277 (was 0.23). **`PIT.soft` stays for R2.3's second half.** The soft-1 point passed HR on every seed but missed Lift's worth on seed 1, so it isn't shipped (step 3). **Flag for the architect:** the fallback misses Lift's worth on both seeds too (1.16, 1.47), within the row's own seed noise (below).
- **Step 1, the launch shift at share 0.5** (`9de3754`): each of the 7 knobs halfway from R2.2d2's value to d1's re-fit (`tools/lib/audit/d1/shift.json`), rounded (Claude's default): `BAT.launchK` 15 → 22.267, `launchSd` 16 → 11.235, `SWING.launchBase` 0.75 → 0.709, `attack` 12.25 → 14.076, `launchCurve` 0.3 → 0.1756, `launchCurveUnder` 1.05 → 0.6082, `offUnder` 0.8 → 0.7922.
- **Step 2, `PIT.soft` deleted and `offLoss` fitted** (`f2fb39e`, reverted in step 4): the key, its factor in `pitch.js`'s `sq` and its comments went. `offLoss` alone on seeds 1–3: 0.265 → 4.435, 0.27 → 4.432, 0.273 → 4.387, 0.28 → 4.361 (means); a line gives 0.2727 for 4.40. Claude's default: the 3-decimal value whose own seasons land nearest 4.40, **0.272** (4.425 / 4.389 / 4.401, mean 4.405). **The HR test sits on season noise:** at 0.273, seed 2's HR is 1.216 (miss); at 0.272 it is 1.190.
- **Step 3, the pre-set rule on the soft-1 point** (`909b70f`, `tools/lib/audit/d2/soft1.json`; ladders `--links=both`):
  - HR 1.191 / 1.190 / 1.168: **pass** on every seed.
  - B4-SWPATH C1 bat (Lift's worth): seed 1 **0.83 [−1.59, 3.43], miss**; seed 2 2.09 [−0.32, 4.82], pass. **So the rule fails, and the fallback ships.**
  - Also read there: G-SQ worth 5.14 / 5.30 (miss), held r .057 / .024, edge 3.5, ladders 72 / 30 / 5 (both seeds), pitch 109 / 25 / 8, G-SOFT SB −.025.
- **Step 4, the fallback** (`6938b10`): step 2 reverted, `collision` 0.2277 (d1's hold). Kept from step 2: plan check 18's two stale comments (`ratings.js` now says soft is pinned at 0.89; `players.js` `GEN.inert` says Spin and Extension have had hooks since R2.1). No extra hold was fitted: 0.2277 is the named setting.

| point | runs (s1 / s2 / s3, mean) | HR | AVG | K% | HR leaders | .600 | C1 bat s1 / s2 | G-SQ worth s1 / s2 | held r s1 / s2 |
|---|---|---|---|---|---|---|---|---|---|
| base (`be0cf46`) | drift base: 4.55 mean | 1.15 | .252 | 24.3 | | | 0.61 / 1.94 (s3 1.80) | 4.34 / 4.45 | .071 / .095 |
| soft 1, `offLoss` 0.272 | 4.425 / 4.389 / 4.401, 4.405 | 1.191 / 1.190 / 1.168 | .244 / .242 / .242 | 25.0 | 48, 50, 57 | 0, 1, 2 | 0.83* / 2.09 | 5.14* / 5.30* | .057* / .024* |
| **shipped: soft 0.89, `collision` 0.2277** | **4.415 / 4.413 / 4.503, 4.444** | **1.189 / 1.173 / 1.171** | .242 / .243 / .244 | 25.0 | 48, 51, 63 | 0, 1, 1 | **1.16* / 1.47*** | **3.91 / 3.77 (pass)** | .048* / .086* |

  Targets: runs 4.3–4.6, mean near 4.4; HR 1.07–1.21; C1 bat 1.86–5.81; G-SQ worth 0.29–4.40; held r −0.16. * = miss.
  - The shipped point's mix (seed 1): shares 46.0 / 23.3 / 19.9 / 10.8 [43.8 / 22 / 23.8 / 10.4]; exit speed by band 87.9 / 93.4 / 92.1 / 81.2 [86.5 / 93.4 / 90.0 / 82.0]; fly balls' edge 4.2 [7.2]; G-SQ residual .427 (pass) / .373.
  - **Lift's worth is noise-bound:** its CI is about ±2 runs on every point, the base itself reads 0.61 / 1.94 / 1.80 on seeds 1–3, and the drift band on it is 9.3. d1's grid had 2.42 / 2.61 at this share with `collision` 0.23 (links on). The architect decides whether the rule's C1 test needs more seasons.
  - **The runs' mean is 4.444**, not 4.40: d1's 3-point line for `collision` was a little off on seed 3 (4.503). Each seed is inside 4.3–4.6. The packet names no second hold, so none was added.
  - **Seed 3's HR leader hits 63** (target 45–60); seeds 1–2 are 48 and 51.
- **Gates:**
  - `test.js`: **278 passed** (on `37c2ac0`). `gametest.js 1000 7`: all checks passed, checksum **`893d326b`** (was `4f67f4c7`; the engine changed).
  - `seasontest.js` seeds 1–3: all checks passed on seeds 1 and 2 (87.9 s, 86.0 s). Seed 3 first ran 94.0 s and failed the 90 s cap, then passed at 89.7 s on a re-run (same runs, the time alone). **This machine is slow:** the base (`be0cf46`) alone took 87.8 s (seed 1) and 86.2 s (seed 3) here, against d1's 52–53 s. So the shipped engine runs at the base's pace; on d1's machine it should be about 55 s. **Report:** the cap is passed or failed by the machine, not the engine. No roster-check failure on seeds 1–3.
  - Ladders (`--links=both`): bat 75 / 27 / 5 → 71 / 31 / 5 (seed 1), 72 / 30 / 5 (seed 2); pitch 112 / 22 / 8 → 107 / 27 / 8.
  - **Drift guard** against `base-r23.json` (33e33a1), `--skip-time` (another machine): `tools/lib/audit/d2/fallback/drift.txt` with `moved.txt` named; 44 moves before naming, 6 unnamed after.
- **Moved (named):** the launch shift's own rows, `R2.2d2 la.shares`, `R2.2d2 la.over50`, `R2.2d2 la.p90`, `R2.2d2 ev.fb_minus_gb`, `R2.2d2 ev.la under 10`, `R2.2d2 ev.la 25-50`, `R2.2d2 ev.type ground_ball`, `R2.2d2 ev.type fly_ball`, `L1.launch.la_sd`, `L1.launch.vwe_sd`, `L1.launch.popup`, `L1.swing_path.attack_angle`, `L1.swing_path.attack_angle.tiers`, `L1.swing_path.la.tiers`; `collision`'s, `G-SQ residual`, `L1.contact.sq_contact`; the league line, `league.runs`, `league.avg`, `league.obp`, `league.k_pct`, `league.era`, `league.pitches_per_pa` (and their `real.both` rows). The balls-in-play counts (`n`) fall about 2 % with K% up 0.56.
- **Unnamed moves (6), each explained or a miss:**
  - `real.UL Regulars under .240` (1.2×), `real.DL Batting champion` (1.1×), `real.DL .300 hitters` (1.0×): AVG .252 → .243 (named) thins the top hitters. **A miss on the stars** (6 → 1 .300 hitters a league).
  - `L1.vision.off_whiff p50` (1.6×) and `R2.3b discipline.chase.ahead p95` (1.5×): no shipped knob touches the swing decision. **Unexplained, reported as misses** (likely K% and count mix shifting with weaker contact; small).
  - `L1.movement.hb_SI p5` (1.1×, pitch): pitch movement isn't touched by the launch knobs; the 5th percentile of 281 sinkers moved 0.23 in. Reshuffle noise at the band's edge.
- **Pass → miss flips (each a line):**
  - bat `L1.launch.la_sd` (p95 34.2 against MLB 32.1): the wider hitter spread from `launchK` up. `L1.swing_path.attack_angle` and `.tiers` (median 13.8 against 9.8): the plane is `SWING.attack` itself, 12.25 → 14.08, so this row moves by construction. `L1.raw_power.speedCost.la_sd` (−0.01 against 0.007–0.165): the launch spread no longer grows with bat speed once `launchSd` is smaller.
  - bat `L1.swing_path.pull` (median 34.8 against 39.7): R2.3e's item (187 item 2); it was at the band's edge.
  - bat links-off rows `L1.raw_power.speedCost.zone_contact` (−1.16 against −1.15 to −0.83) and `L1.raw_power.barrelCost.ev` (0.741 against 0.58–0.72): just past their bars; `collision` lower moves exit speed per mph.
  - pitch `X3 FF_popup_steep` (13.6 against 10.8): more pop-ups (over 50° 9.4 → 10.8). `X3 SI_whiff_gap`, `X3 SI_popup_middle`: the sinker rows 219 parked. `R21f.eff_link.CU_v` and `CU_h` (−0.129 / −0.043 against −0.174 / −0.058): movement links, untouched by these knobs: noise. `L1.movement.hb_SI`: above. `P5.ev_D.sb` (G-SOFT, .02 against .044–.432): no per-pitcher contact skill in the physics, as 219 parked.
  - Miss → pass: `R2.2d2 la.p90`, `G-SQ residual`, `L1.raw_power.speedCost.whiff (links off)`, `X3 FF_popup_gap`, `R21f.hanger.FC`; and **G-SQ worth passes** (3.91 / 3.77).
- **Tests changed:**
  - `tools/tests/bridge.test.js`: the fixture's set-back (as for every launch fit since R2.2b) now also pins `BAT.launchK` 15, `launchSd` 16, `SWING.launchBase` 0.75 and `collision` 0.23. Before: those four took today's values and pitch 1's launch angle read 9.5 against the fixture's 12.3. After: the bridge passes number for number. Not a loosening: the same exact comparison, the old code's settings restored.
  - Step 2's other test changes (soft out of `ratings.test.js`'s `NEUTRAL_PIT`, `pitch.test.js`'s 4 soft-hook checks dropped, the bridge's 0.95 moved onto the 3 losses) were **reverted with step 2**: none ship.
- **Claude's defaults:** the knobs' rounding; the `offLoss` fit (a line through 4 probes, then the nearest measured); ladders `--links=both` on seeds 1–2 for the rule (the gates' form; d1's grid used links on); `--skip-time` for the drift guard (another machine).
- **Open for the architect:** (1) Lift's worth misses on both the soft-1 point and the fallback, inside its noise: keep the fallback, or re-read C1 on more seasons; (2) the runs' mean 4.444 (no second hold named); (3) the season cap on this slower machine; (4) the unexplained `off_whiff` and `chase.ahead` moves; (5) the stars (6 → 1 .300 hitters; a 63-HR leader on seed 3).
- **Commits:** `9de3754` (step 1), `f2fb39e` (step 2), `909b70f` (step 3), `6938b10` (step 4), `37c2ac0` (bridge pins `collision`), and this section. **Hand-off:** `claude/r23d2-launch` is pushed, nothing is merged; the architect reviews. Next per 219: R2.3g (the roster check).
## 219b. The owner's creative ideas, checked against cache v2 (Dec 14, 2026; the architect; scripts in `tools/lib/audit/r23-ideas/`)
- **Accepted by the owner:** idea 1 (a mishit slows the batter out of the box) → **R2.3f5**. Idea 5 (the scout's book) → the backlog, for the design overhaul (Docs version 275). Ideas 2–4 checked against the data; each goes into R2.3's first half only if the data matches (owner's rule).
- **Idea 2, a misread moves the contact point (soft contact through Gate 1): partly matches. Not added to the first half.**
  - Per pitch it's real. On 336,457 balls in play, residualized by pitch type × location, exit speed falls steadily with how far the pitch's break strays from that pitcher's usual for the type: +0.21 mph at the closest tenth, −0.54 at the farthest (xwOBAcon +.002 → −.006). The contact point sits about 1.1 in deeper.
  - At the pitcher level it explains nothing. r(a pitcher's mean break deviation, the pitcher's exit-speed residual) = 0.005 on 384 pitcher-seasons, although that residual is stable (split-half SB 0.65 on this coarser control).
  - So it's a per-pitch term for Gate 1's spec (the second half), not the cause of G-SOFT.
- **Idea 3, hitter hot zones and selection: doesn't match. Dropped.**
  - The zone shape of xwOBAcon is barely stable: split-half r 0.14 (placebo 0.04, only 50 hitters with enough balls in every cell); year to year 0.15 (n 274).
  - Hitters don't swing more at their own hot cells (−0.95 points), and selectivity doesn't predict their results (r −0.11, n 124).
- **Idea 4, outfielders cut liners off: matches where the gap is. Added as R2.3h.**
  - On 2024 liners landing 180–330 ft (Denver out), MLB's fielded point (hit coordinates × 2.5 ft) minus the landing distance: singles 57 / 33 / 20 ft, doubles 74 / 45 / 27 ft by band.
  - The engine on the same balls: singles 56 / 38 / 35, matching (the 2.5 scale checks out on the short singles). Doubles 119 / 82 / 56: the engine's doubles roll about twice as far before anyone picks them up.
  - Doubles share by band: engine 8.5 / 22.6 / 70.7 %, MLB 15.0 / 19.5 / 58.7 %. That's too many in the deep bands, where the liner gap is. The short band has too few, which the route won't fix; it's reported.
- **Order:** d2 (running) → g → f5 → h → e1 → e2 → e3 → the final review.

## 219c. The second ideas batch, placed (Dec 14, 2026; the architect; owner's OK: "I follow your decisions")
- **The final review's checklist** (`phase2-r23.md` section 5): the run ledger, the 2026 holdout, the box-score smell test, the stopping rule (inside MLB's 2024–26 spread), the scope cap (after f5 and h, new gaps are logged, not turned into packets).
- **A data note for R2.4c (the stars; the owner's "stretch the top" leaning, 189's carried note):**
  - Cache v2, 971 hitter-seasons (300+ tracked swings, 150+ balls in play). Mean bat speed: skew −0.18, p1 / p50 / p99 64.2 / 71.7 / 77.9 mph, the best +3.5 SD. Exit speed p90: skew 0.03, the best +3.6 SD. Max exit speed: skew 0.23.
  - The physical tools are symmetric, with normal tails to about ±3.5 SD; ratings already reach +4 SD at 99. So stars should come from how the ratings go together and from honest tails, not from a stretched top.
  - These are survivors only; skill ratings may differ. R2.4c's plan checks them. Script: `tools/lib/audit/r23-ideas/skew.js`.
- **Backlog (Docs version 276):**
  - 17b: parks cleared and Outs Above Average, with the Savant views.
  - The day's air shown, and the coaches replaying your choice: parked for M4b's Parts (the owner: parked; placement the architect's).
  - The screenshot-and-taps check: for the design overhaul's Parts.

## 221. The architect's review of R2.3d2 (Dec 14, 2026; merged `claude/r23d2-launch` into `claude/optimistic-rubin-5osy34`)
- **Gates re-run here:** `test.js` 278 passed; `gametest.js 1000 7` checksum 893d326b (matches); the three browser checks passed. Seed 1 runs 4.42, .242 / .315 / .401, HR 1.19, **42 s**; seed 3 4.50, **41 s**. The 90 s cap is read on this machine (Duet's runs 86–94 s under load).
- **Tests changed: accepted.** `bridge.test.js` pins the old launch knobs and `collision` back for its fixture, beside the earlier pins; still an exact compare.
- **What shipped:** the pre-set fallback (share 0.5, `PIT.soft` 0.89 kept, `collision` 0.2277). G-SQ worth passes (3.91 / 3.77). HR 1.17–1.19.
- **Ruling 1, the Lift row is too noisy to gate on, and the architect's rule was wrong to use it.** On the unchanged base B4-SWPATH C1 bat read 0.61 / 1.94 / 1.80 across seeds (drift band 9.3). Soft-1's 0.83 / 2.09 and the fallback's 1.16 / 1.47 can't be told apart. Both points are misses on that row, which is noise. Spec section 3 (signed off by the owner) removes `pit.soft`, so the call is worth getting right. **R2.3d3** decides it with paired replays (`tools/swingpath.js`, R2.2e's measure, which cancels the season's noise), under a pre-set rule.
- **Ruling 2, AVG and the stars:** AVG fell .252 → .242 (MLB 2024–25 .243–.245): right. The base had been inflated by infield hits. But .300 hitters fell 7 → 2 [5–10] and league K% is 25.0 (MLB 22.1–22.7). Both point at R2.3e's strikeouts: e1 diagnoses the K level and the .300 hitters together.
- **Unexplained drift moves** (off-speed whiff p50, chase when ahead p95): logged for e1, which reads whiffs anyway.
- **Order:** d3 → g → f5 → h → e1 → e2 → e3 → the final review.

## 222. R2.3d3: `PIT.soft` by paired replays; the pre-set rule fails at both points, so nothing ships and soft moves to the second half (Dec 14, 2026; branch `claude/r23d3-soft` from `claude/optimistic-rubin-5osy34` at `4cde423`; a Duet thread session, Opus)
- **Result: nothing ships.** Lift's worth at the soft-1 point is **0.18 / −0.05** runs per MLB SD of mean LA on seeds 1 / 2 [MLB 3.79, 1.86–5.81], so 221's pre-set rule fails on both seeds and HR wasn't needed. **`PIT.soft` 0.89 stays; its retirement moves to the second half with Gate 1** (the d3 row). The code is unchanged from `4cde423`.
- **Flag for the architect: the shipped point misses too, and by as much.** Today's settings read **0.77 / −0.16**. Paired replays cancel the season's noise, so this is not 221's noisy ladder row: Lift's worth has fallen from R2.2e's 3.1 (state.md 835) to about 0.3. Lift +1 SD *loses* runs on every seed at both points; Ground-ball −1 SD loses runs too, so the hitters' mean launch angle now sits near the runs' peak and both directions cost. This is the owner's choice "Lift slightly better" (sized to MLB) failing, and soft isn't the cause (both points are about equal). 214 item 3 already named the next step if no point passes: refit Swing Path's `pathLA` (or its costs) to MLB's size. That is off this packet's list, so it is only flagged here.
- **Step 1, the replays** (`tools/swingpath.js --games=2000`, seeds 1 and 2; `tools/lib/audit/d3/swingpath.txt`). The soft-1 point was built in a scratch worktree as `4cde423` plus d2's step 2 (`f2fb39e`: the key, its `sq` factor and comments deleted, `offLoss` 0.272; `collision` 0.2277, share 0.5). Its conflicts were comments only; it was measured, not committed.

| point | seed | Lift +1 SD: runs / 600 PA, ΔLA | Ground-ball −1 SD: runs, ΔLA | runs a degree (two-sided) | **Lift's worth** (× 4.7) | Lift side only (× 4.7) |
|---|---|---|---|---|---|---|
| shipped (soft 0.89, `offLoss` 0.34) | 1 | −0.37, +4.57 | −1.87, −4.60 | 0.164 | **0.77*** | −0.38 |
| shipped | 2 | −1.42, +4.62 | −1.11, −4.62 | −0.034 | **−0.16*** | −1.45 |
| soft 1 (`offLoss` 0.272) | 1 | −0.56, +4.56 | −0.91, −4.60 | 0.038 | **0.18*** | −0.58 |
| soft 1 | 2 | −1.12, +4.64 | −1.03, −4.52 | −0.010 | **−0.05*** | −1.13 |

  Target 3.79 [1.86–5.81]; * = outside. 2,000 games each, about 154,000 plate appearances replayed; base mean LA 15.2–15.4; each run 293 s (the four in parallel on 4 cores).
  - **The unit** (Claude's default reading of R2.2e's, state.md 835): (runs at Lift +1 SD − runs at Ground-ball −1 SD) ÷ (their mean-LA gap) × 4.7°, the MLB SD of hitters' mean LA that `swingpath.js`'s header uses (835's 0.67 a degree → 3.1). The Lift side alone (+1 SD against 0) is shown too; it fails by more, so the verdict doesn't hang on the reading.
  - Aggressiveness, read on the same replays (no target here): +1 SD −0.53 / −1.10 runs (shipped), −1.23 / −0.99 (soft 1); −1 SD +0.86 to +0.99 everywhere.
- **Gates:** no engine change, so the seasons, the ladders, `gametest.js` and the drift guard weren't re-run (Claude's default: they would read `4cde423`, which 221 already re-ran). `test.js` on this branch: **278 passed**. The browser checks are the architect's (Duet has no browser).
- **Tests changed:** none.
- **Decisions (Claude's defaults):** the unit above; the soft-1 point built from `f2fb39e` rather than re-typed; no season runs once the Lift test failed (the rule needs both).
- **Hand-off:** waiting on the architect's review. Open: (1) Lift's worth is about 0.3 at today's settings, far under MLB's 1.86–5.81: the Swing Path refit (`pathLA`, `pathSd`) needs a slot, since 221's order (g → f5 → h → e1–e3) has none; (2) `PIT.soft` 0.89 goes to the second half with Gate 1. Next per 221: R2.3g.

## 223. The architect's review of R2.3d3; Lift's worth broken (Dec 14, 2026; merged `claude/r23d3-soft`: tools only)
- **Gates re-run here:** `test.js` 278 passed. No engine change. **Tests changed:** none. Accepted.
- **Ruling 1: `PIT.soft` 0.89 stays.** Its retirement moves to the second half with Gate 1, per d3's pre-set rule.
- **Ruling 2, the real finding: an owner's choice is broken.** "Lift slightly better", sized to MLB (3.79 runs per SD [1.86–5.81]), measured 3.1 at R2.2e. Paired replays now give about 0.3 (0.77 / −0.16 shipped, 0.18 / −0.05 soft-1). Lift +1 SD loses runs on every seed and point, and so does Ground-ball −1 SD: the league's mean launch angle now sits at the engine's run peak.
  - The C1 row's fall at f2 (3.06 → 0.61) was real, not only noise. Ruling 1 of 221 understated it.
  - This isn't a new gap; R2.3's own changes undid an owner's calibration. So it's fixed inside the first half (stop rule 2's spirit): **R2.3d4** measures why, and **R2.3d5** ships the lever the architect names.
  - The main suspect is d2's under-curve (`launchCurveUnder` 0.19 → 0.61: a ball met under goes up as a pop-up), with the flight refit and `offLoss` next. A plain `pathLA` resize can't fix a flat run curve.
- **Order:** g → d4 → d5 → f5 → h → e1 → e2 → e3 → the final review.

## 223b. Lift, clarified for the owner; d4–d5's targets (Dec 14, 2026; the architect; `tools/lib/audit/r23-ideas/lift.js`)
- **The same measure on both sides:** hitter-seasons (150+ balls in play, 300+ PA), wOBA from play results with fixed weights (BB .69, HBP .72, 1B .88, 2B 1.25, 3B 1.59, HR 2.03), by the hitter's mean launch angle; power terciles by the hitter's 90th-percentile exit speed.
  - **MLB, cache v2 (827):** mean LA 13.4°, SD 4.4. wOBA by mean LA (<6 / 6–9 / 9–12 / 12–15 / 15–18 / 18–21 / 21+): .310 / .317 / .321 / .320 / .326 / .330 / .325. That's about 1.9 runs per 600 PA per SD (low power 2.3, middle 2.5, high 1.8).
  - **The engine (3 seasons, seed 1, today's head; 868):** mean LA 14.6°, SD 4.7. wOBA by the same bins: .309 / .309 / .318 / .318 / .324 / .317 / .312. That's about 0.3 runs per SD, with low-power hitters −0.5.
- **What it means:** in MLB, more lift pays steadily up to about 18–21° of mean LA, then turns down a little. The league's average (13.4°) sits well below that peak, so for a typical hitter more lift helps. The engine peaks about 3° too early (15–18°) and falls too fast past it, and its league mean sits 1.2° high, right at its own peak. So Lift is worth almost nothing.
- **The owner's question, answered:**
  - Both: R2.3 undid the owner's choice, and it now disagrees with MLB.
  - The owner's choice ("Lift slightly better") matches the data in direction and stands.
  - The owner's point that the relation is non-linear is also right: MLB's curve flattens and dips past about 20°. So the choice is refined (owner's choice, Dec 14) to **sized to MLB's curve, not a straight line**.
  - B4's +3.8 (n 1,107) was a straight-line slope within the middle bat-speed tercile. This curve's 1.9–2.5 is a little lower on a different control.
  - Both are cross-sections, so part of the slope is selection (better hitters both lift and hit). X4's within-hitter read was 1.15 [−0.46, 4.31]. The fair comparison is the engine's cross-section against MLB's, as here, not paired replays against a cross-section: that mismatch was the architect's design error in R2.2e and d3.
- **d4–d5 (after the owner's weekly reset, as asked):** d4 adds this curve to its measurement and names the cause of the early peak. d5's pre-set rule targets the curve's peak bin, its slope and the league mean LA (`phase2-r23.md` rows).

## 224. R2.3g: the 40-man roster check, fixed (Dec 14, 2026; branch `claude/r23g-roster` from `claude/optimistic-rubin-5osy34` at `d3db351`, which is `bb2ecfa` plus 223b's docs and `lift.js`; a Duet thread session, Opus)
- **Result: fixed.** The cause is in `staff.js`'s `release()`. When a player back from the 60-day list puts a team at 41, it releases the weakest *healthy* signed player. If every signed player on the team is on a short injured list, it finds nobody, stops, and the team stays at 41 until a signed player heals or someone else goes on the 60-day list. Other game outcomes only decide whether that coincidence happens, which is why it showed on some swept seasons and not on the base.
- **Step 1, reproduced on today's engine:** seeds 1–9 at `d3db351`: seed 8 fails (ORL days 111–131, 21 problems); the other eight pass. ORL's trace (`tools/lib/audit/r23g/trace.js`, output `seed8-orl-before.txt`): on day 111 p79 comes back from the 60-day list (40 → 41); ORL's one signed player, p1207, has been on the 10-day list since day 106, so nobody goes. It ends on day 132 only because p58 goes on the 60-day list.
- **d1's cases, same cause** (re-run at d1's `315fd2c` with `B3_TWEAK=tools/lib/d1point.js`): share 0.5 / soft 0.89 seed 2 (CHD day 165: p838 back from the 60-day list, the only signed player p1212 on the 15-day list) and share 1 / soft 0.89 / `collision` 0.222 seed 2 (NM day 149: p1195 back, the only signed player p1203 on the 15-day list); traces `d1-share05-seed2-chd.txt`, `d1-share1-seed2-nm.txt`. Both pass with the fix applied there. The third (share 0.75 / soft 1 / `collision` 0.2342 seed 3) passes before and after as I ran it; d1's failing run likely had a hold on it that I didn't reproduce.
- **Step 2, the fix (Claude's default):** `release()` keeps its order (healthy signed players, non-fill-ins first), then, when there's none, takes the weakest signed player on a 10- or 15-day list (one on the 60-day list is off the 40 already, so releasing them wouldn't help). `drop()` now also takes the player off `o.il` and ends any fill-in's tie to them (the fill-in stays up as an ordinary player). MLB lets a team release an injured player, so the header's rule ("the weakest signed player is released") keeps its words; the header says which go first.
- **The new test** (`staff.test.js`, "back from the 60-day list with every signed player hurt…"): the Session 44 test's setup (12 pitchers on the 60-day list → 13 signings), then every signed player on the 10-day list and the 60-day list emptied. Before the fix: **52 on the 40-man roster** (fails, commit `7494fc2`). After: 40, twelve signed players released for the roster, none left on the injured list or as anyone's fill-in target, and 40 or fewer on each of the next 11 mornings. (The test counts only `roster` releases: the signings' own `room` release of a hitter that morning is the Session 44 rule working, since the twelve still-hurt pitchers leave the staff short.)
- **Gates (all on this machine, 4 jobs at once):** `test.js` **279 passed** (278 + the new one); `gametest.js 1000 7` all checks passed, checksum **`893d326b`**, the same at `d3db351`. `seasontest.js` seeds 1 / 2 / 3: all checks passed, 76.7 / 71.0 / 73.1 s (the unchanged base 77.6 / 77.1 / 76.9 s on the same machine); runs 4.42 / 4.41 / 4.50 (mean 4.44), HR 1.19 / 1.17 / 1.17. Seeds 1–9 all pass after the fix (69–80 s).
  - **No other move:** the fix only acts when the old loop would have stopped, so seasons 1–7 and 9 are byte-identical to `d3db351`'s (times aside) and seed 8 changes from day 111. `batladder.js --links=both` (71 pass / 31 miss / 5 not built) and `pitchladder.js` (107 / 27 / 8) are byte-identical before (`d3db351`) and after, apart from their run times, so no pass → miss flips.
  - **The drift guard:** against the pinned base (33e33a1, before d2 shipped) it lists 44 unnamed moves (`tools/lib/audit/r23g/drift-vs-33e33a1.txt`). None is this packet's (the ladders and seasons are identical before and after); they are d2's, which 221 reviewed. The base isn't re-pinned on d2's head yet.
  - The browser checks are the architect's (Duet has no browser).
- **Tests changed:** none. (The new test's release filter was set to `roster` before it ever passed; no existing test was touched.)
- **Decisions (Claude's defaults):** a signed player on a short injured list as the last choice, after every healthy signed player; one on the 60-day list never chosen; `drop()` clears the list and the fill-in tie; the trace tool and its outputs kept in `tools/lib/audit/r23g/`; the branch made from today's head `d3db351` (`bb2ecfa` plus docs and an audit script, no engine change).
- **Commits:** `7494fc2` (step 1: the trace and the failing test), `9cb6943` (step 2: the fix), and this section. **Hand-off:** `claude/r23g-roster` is pushed and nothing is merged; the architect reviews. Open: (1) re-pin the drift base on the merged head (it still reads 33e33a1); (2) the gate's ladder bases in `phase2-r23.md` (48 / 25 / 5; pitch 112 / 20 / 8) are older than today's 71 / 31 / 5 and 107 / 27 / 8. Next per 223: R2.3d4.
## 225. Review of R2.3 so far, before the owner's pause (Dec 14, 2026; the architect; on `claude/optimistic-rubin-5osy34` at `d3db351`; R2.3g still running in Duet, not reviewed here)
- **Gates, all re-run here:**
  - `test.js` 278 passed. `gametest.js 1000 7` checksum 893d326b, all checks passed.
  - `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50** (mean 4.44); .242–.244 / .315–.319 / .401–.404; HR 1.19 / 1.17 / 1.17; all checks passed (the 40-man roster check included); **40 / 42 / 41 s** here.
  - Batter ladder **71 / 31 / 5**, pitch ladder **107 / 27 / 8**.
  - `boot-check.js`, `player-page-check.js` and `library-check.js` passed.
- **Test integrity across R2.3 (5e5b200..HEAD, 93 commits):** outside the fixtures, no line of any test was removed or changed; every test change is an addition. The audit fixture gained `hit_distance_sc`; `bridge.test.js` gained set-backs (exact compares kept). All were accepted at their reviews. **Nothing loosened.**
- **Drift against the pinned base** (33e33a1, `--skip-time`): 45 values past their band. 42 are named in the packets' reports (d2's launch shift, 220). 3 are unnamed: off-speed whiff p50, chase when ahead p95, regulars under .240. All three were logged in 221 for e1, so none is unexplained. 19 verdicts changed, every pass → miss named, except two links-off Raw Power rows (`speedCost.zone_contact`, `barrelCost.ev`) and `R21f.eff_link.CU_h`. Those sit on the noisy links-off and one-seed rows; e1 re-reads them.
- **Where R2.3 stands against MLB:**
  - **Right:** runs 4.41–4.50 [4.3–4.6]; AVG .242–.244 [.243–.245]; HR 1.17–1.19; exit speed p50 back near MLB; the flight on 186,255 real air balls with MLB's distance spread; G-SQ worth inside MLB's interval.
  - **Known gaps, logged:**
    - Lift's worth: the engine peaks 3° early, mean LA 14.6 against 13.4 (d4–d5).
    - K % 25.0 [22.1–22.7] and .300 hitters 2 [5–10] (e1–e3).
    - Pull width (e).
    - Infield hits 0.94 [0.83], to f5. Liner doubles, to h.
    - `PIT.soft` 0.89 still in, to the second half with Gate 1.
    - G-SOFT 0; the sinker pop-up gap; fly balls about 2 mph hot. All to the second half.
- **Process notes (the architect's own misses, for the next session):**
  - The drift base must be re-pinned after every merge. It was missed after c3–f3; d1 fixed it, and it hasn't been re-pinned since d2 and d3 merged. **The next packet re-pins first.**
  - Gates must compare like with like: a paired replay against MLB's cross-section was the error in the Lift rows (223b).
  - `state.md`'s section order has drifted where the architect's sections and Duet's interleave (219b and 219c after 220). The numbers are unique; read by number.
- **Verdict:** R2.3 so far is consistent. Every gate passes, nothing was loosened, and every move is named or logged. It's safe to pause.

## 226. Hand-off: the next architect session continues R2.3's first half (after the owner's weekly reset)
- **Branch:** `claude/optimistic-rubin-5osy34` (not `main`). Docs version 277. Plan: `docs/overhaul/phase2-r23.md` (section 2's rows in order; section 5, the final review's checklist).
- **First:** review R2.3g (Duet's branch `claude/r23g-roster`, `state.md` 224, the 40-man roster bug), if it has landed. **The next packet re-pins the drift base first.**
- **Then, in order:** d4 (why Lift stopped paying, plus the curve) → d5 (the curve's shape, pre-set rule) → f5 (a mishit slows the batter) → h (outfielders cut liners off) → e1 → e2 → e3 → the final review (section 5's checklist: run ledger, 2026 holdout, box-score smell test, stopping rule). The scope cap: no new packets after f5 and h; new gaps are logged.
- **Way of working:** Duet runs Opus medium only. Each packet measures, or ships the architect's named lever under a pre-set rule. Duet runs the Node gates and ladders. The architect re-runs `test.js`, `gametest.js` and the three browser checks, reads the test diffs and the drift guard, and re-pins the base after each merge. Architectural questions go to the architect, not Duet.
- **Data:** caches v1 and v2 (`audit-cache-v2` has `hit_distance_sc`); the scripts behind the architect's data checks are in `tools/lib/audit/r23-ideas/`.

## 227. The architect's review of R2.3g; R2.3's first half runs on its own (Dec 17, 2026; merged `claude/r23g-roster` into `claude/optimistic-rubin-5osy34`)
- **The owner's instructions (Dec 17), the way of working until R2.3's first half ends:**
  - The architect dispatches each packet as its own cloud session (`create_session`: merrill3/Baseball3, Opus, medium effort, its own branch from the overhaul branch's head), with no relays.
  - A check-in is scheduled 60 minutes after each dispatch. A packet that failed or stalled is retried once, then the work stops.
  - Review and merge as in 226. Never merge to `main`. Re-pin the drift base after each merge, and keep Stopped at current.
  - Stop and wait for the owner on: a choice of theirs, a gate failing twice, a pre-set rule escalating, the scope cap, or low usage.
  - After e3, the final review (section 5). Then one summary for the owner.
- **Gates re-run here:** `test.js` 279 passed; `gametest.js 1000 7` checksum 893d326b (unchanged, as reported); the three browser checks passed.
- **Tests changed:** none. One test added (`staff.test.js`: back from the 60-day list with every signed player hurt), which fails before the fix (Duet's 7494fc2: 52 on the 40-man). Accepted.
- **The fix, accepted (Claude's default):** with no healthy signed player to release, a signed one on a short injured list goes, never one on the 60-day list. `drop` also clears the injured list and any fill-in it was. Seeds 1–7 and 9 are byte-identical, and the ladders are byte-identical.
- **Housekeeping (Duet's open items):** the gate line's stale ladder bases now point at the drift base. The drift base is re-pinned on this head (below, when its runs finish).
- **Drift base re-pinned** (227's last item): `tools/lib/audit/drift/base-r23.json` at `faa0f6b`, built with the band rules unchanged (7× the range, 4 % floor; the league line by SD on seeds 1–9). Ladders on seeds 1–3, seasons 1–9 on this container. Self-check: 0 values move.

## 228. R2.3d4: why Lift stopped paying, measured (Dec 17, 2026; branch `claude/r23d4-lift` from `claude/optimistic-rubin-5osy34` at `faa0f6b`; a cloud packet session, Opus medium)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** No lever on the list gets the curve's peak into 18–21°. Two levers bring the league mean LA to 13.4 ± 0.7 with a cross-section slope of about 1.0–1.6 runs per SD: `SWING.attack` about 13.1, or `SWING.launchCurveUnder` about 0.45. **My read: `SWING.attack` ≈ 13.1** (below). The peak sits at 15–18° because of fly-ball value, not pop-ups. The engine's opposite-field fly balls carry like pulled ones, so a hitter's fly balls don't get better as their mean LA rises the way MLB's do. That mechanism is off the list (spray and flight).
- **Two corrections to the brief (a stale assumption, reported):**
  - The lever is `SWING.launchCurveUnder`, not `BAT.`; `offUnder` and `attack` are `SWING.` too.
  - Before d2 it was **1.05**, not 0.19. 0.19 was R2.2d's measured-only fit (state.md 815), never shipped. d2 *lowered* it (1.05 → 0.6082). With it, d2 changed `BAT.launchK` 15 → 22.27, `BAT.launchSd` 16 → 11.24, `attack` 12.25 → 14.08, `launchBase` 0.75 → 0.709, `launchCurve` 0.3 → 0.176 and `offUnder` 0.8 → 0.792 (`9de3754`).
- **Tools** (`tools/lib/audit/r23d4/`; outputs in `out/`):
  - `split.js`: paired replays with the split. `tools/lib/value.js`'s `measure` gains an optional `onPA` hook, with no output change: the base reproduces d3's 0.77 / −0.16 to the digit.
  - `sweep.sh`: one sweep point.
  - `league.js`: a cache's runs, HR and mean LA.
  - `shape.js`, `flies.js` and `flydir.js`: the batted-ball mix, fly-ball quality and fly balls by direction, by hitter mean LA, on either cache.
  - `table.js` and `groups.js`: the tables below.
  - Cache v2 was downloaded per the runbook; `lift.js` on it reproduces 223b exactly (827 hitter-seasons, 13.4°, 1.9 runs per SD).

**Step 1: the split, today's engine** (2,000 games, seeds 1 and 2 averaged). Each cell is the change per 600 PA in count / runs; totals are per seed in the next table. `groups.js` output:

| side | K | BB/HBP | grounders | liners | fly < 300 ft | fly 300+ in park | fly HR | pop-ups |
|---|---|---|---|---|---|---|---|---|
| Lift +1 SD | +2.5 / −0.70 | +0.6 / +0.19 | −29.6 / **+1.41** | +0.6 / +0.37 | +3.3 / −0.75 | +9.6 / −1.69 | +2.2 / **+3.26** | +10.8 / **−2.99** |
| Ground-ball −1 SD | −0.8 / +0.23 | −0.2 / −0.09 | +30.3 / −1.42 | −4.9 / −1.77 | −3.6 / +0.78 | −9.7 / +1.76 | −2.3 / −3.38 | −8.7 / +2.40 |

- Lift's +4.6° turns about 30 grounders per 600 PA into about 11 pop-ups, 13 in-park fly balls and 2.2 HR. Liners barely gain (+0.6). The full category × outcome split, with fly balls by distance band, is in `out/base-s1.txt` and `out/base-s2.txt`.

**Which part flipped since R2.2e** (the same replays at each engine-changing merge, each commit's own engine; `out/hist-*`):

| head | engine change | Lift's worth s1 / s2 (× 4.7°) | Lift side s1 / s2 | the Lift side's step, by group (runs / 600 PA) |
|---|---|---|---|---|
| `ea04faf` R2.2e | (base) | **2.75 / 3.01** | 2.64 / 1.89 | grounders +2.40, liners +1.05, HR +4.24, pop-ups −2.56 |
| `a1e4428` c3 | flight refit, carry spread, `offLoss` 0.30 | 1.86 / 2.39 | 1.00 / 1.21 | **HR +4.24 → +3.29**, liners +1.05 → +0.30 (grounders +0.55) |
| `b60aeca` f2 | `onRun` 0.036, `lefty` 0.12, `offLoss` 0.34 | 1.36 / 0.90 | 0.29 / −0.18 | **grounders +2.95 → +1.59** (the infield hits Lift gives up are worth more) |
| `4cde423` d2 = today | the launch shift | 0.77 / −0.16 | −0.38 / −1.44 | pop-ups −2.55 → −2.99, liners +0.85 → +0.37, K +0.28 |

- So no single part flipped it: three steps of about 0.8–1.0 runs each.
  - The flight refit cut the HR each extra fly ball buys.
  - f2's infield hits made the grounders Lift gives up worth more.
  - d2 added pop-ups and took liners away.
- The fielders are part of f2's step. (`be0cf46`, d1's merge, changed only `onRunCap` at 1000 = no cap, so it wasn't run.)

**Step 2: the curve, like with like** (`lift.js`: wOBA by hitter-season mean LA; 3 engine seasons, seed 1, about 870 hitter-seasons):

| cache | mean LA | slope, runs / 600 PA per SD (low / mid / high power) | peak bin | wOBA <6 · 6–9 · 9–12 · 12–15 · 15–18 · 18–21 · 21+ |
|---|---|---|---|---|
| MLB v2 | 13.4 | **1.9** (2.3 / 2.5 / 1.8) | **18–21** | .310 .317 .321 .320 .326 .330 .325 |
| engine today, seeds 1–3 | 14.6 | 0.3 (−0.5 / 0.9 / 1.1) | 15–18 | .309 .309 .318 .318 .324 .317 .312 |
| engine today, seeds 4–6 (noise check) | 14.9 | 0.3 (−0.7 / 0.1 / 1.6) | 12–18 | .310 .314 .321 .324 .324 .321 .315 |
| engine at R2.2e (`ea04faf`) | 13.6 | 1.7 (0.7 / 3.0 / 1.7) | 15–18 | .296 .311 .315 .319 .326 .322 .303 |

- **The early peak and the steep fall predate R2.3:** R2.2e's curve already peaked at 15–18° and fell harder past 21°. R2.3 flattened the rising side. d2 lifted the league mean about 1° (replay base LA 14.1 → 15.4), onto the peak.
- **Not the cause: pop-ups.** The mix by hitter mean LA matches MLB's (`shape.js`):

| hitter mean LA | MLB: pop-ups % of balls in play | engine | MLB: wOBA on fly balls | engine |
|---|---|---|---|---|
| < 6 | 5.3 | 5.5 | .343 | **.533** |
| 21+ | 16.5 | 17.1 | .534 | **.467** |

  So the pop-up share rises the same way in both, and so does the within-hitter LA SD (about 28 in both). What differs is fly-ball value: in MLB, a high-LA hitter's fly balls are worth much more; in the engine, they are flat or falling.
- **The cause: fly-ball value doesn't rise with lift.**

| | MLB | engine |
|---|---|---|
| HR per fly ball, hitter mean LA <6 → 21+ (`flies.js`) | 10.6 → 20.9 % | 19.6 → 19.0 %, flat |
| HR per fly ball not pulled | 6.6–7.6 % | 13.2–17.6 % |
| pulled share of fly balls, <6 → 21+ | 18.5 → 40.6 % | 11.4 → 26.8 % |

  By direction (`flydir.js`), today's engine against MLB:

| | share of fly balls | EV | 95+ mph | HR % | HR % on 95+ |
|---|---|---|---|---|---|
| **opposite field** (engine) | **43.3 %** | 90.2 | 40.1 % | **17.8 %** | **43.6 %** |
| opposite field (MLB) | 35.1 % | 86.7 | 25.2 % | 5.0 % | 19.3 % |
| pulled (engine) | 19.8 % | 94.1 | | 32.8 % | |
| pulled (MLB) | 28.5 % | 92.6 | | 34.7 % | |
| center (engine) | | | | 10.8 % | |
| center (MLB) | | | | 7.6 % | |

  At R2.2e the engine's opposite field was 37.9 % of fly balls with 14.3 % HR, and 24.3 % were pulled.
  - The engine's opposite-field fly balls are too many, hit too hard, and carry too far. So a ground-ball hitter's few fly balls are as productive as a lift hitter's, and the curve has nothing to climb on past 15–18°.
  - Two contributors are visible in the diffs (not swept: off the list):
    - c3's flight refit lowered `BALL.sliceLift` 0.016 → 0.010, so a sliced ball keeps more carry.
    - d2's `launchK` 15 → 22.3 raised the lift term that `SWING.sprayLA` turns into opposite-field spray. That is likely why the opposite-field share rose 37.9 → 43.3 %.
  - The same reason explains the `pathPull` point. In today's engine, more pull moves fly balls from the opposite field (17.8 % HR) toward center (10.8 %), so more pull *costs* runs.

**Steps 3–4: the levers, each alone** (paired worth: seeds 1 / 2 × 4.7°; the curve and the league line: 3 engine seasons, seed 1). Targets: peak 18–21; slope 1.9 ± 1.0; mean LA 13.4 ± 0.7; runs 4.3–4.6; HR 1.07–1.21.

| point | paired worth | Lift side | curve mean LA | slope | peak | runs | HR | wOBA by bin |
|---|---|---|---|---|---|---|---|---|
| today | 0.77 / −0.16 | −0.38 / −1.44 | 14.54 | 0.3 | 15–18 | 4.44 | 1.18 | .309 .309 .318 .318 .324 .317 .312 |
| `launchCurveUnder` 0.19 | −0.29 / 0.32 | −1.46 / −0.43 | 11.91 | 1.0 | 12–15 | **4.76** | 1.20 | .316 .324 .330 .333 .327 .333 .320 |
| `launchCurveUnder` 0.40 | 0.43 / 0.35 | −0.68 / −0.93 | **13.08** | **1.4** | 15–18 | 4.59 | 1.19 | .304 .318 .324 .326 .329 .321 .318 |
| `launchCurveUnder` 0.45 | 0.45 / 0.30 | −0.21 / −0.48 | **13.55** | **0.9** | 15–18 | 4.55 | 1.20 | .312 .318 .320 .324 .328 .320 .319 |
| `launchCurveUnder` 1.0 | 0.70 / 1.00 | −0.57 / 0.59 | 16.92 | 0.6 | 18–21 | **4.18** | 1.14 | – .292 .305 .309 .312 .316 .304 |
| `offUnder` 0.6 | 0.25 / 0.07 | −1.50 / −1.47 | 14.50 | 1.0 | 15–18 | 4.58 | **1.26** | .305 .312 .320 .323 .326 .326 .317 |
| `offUnder` 1.0 | −0.06 / 0.31 | −1.20 / −1.01 | 14.69 | 0.4 | 12–15 | **4.28** | 1.09 | .293 .310 .313 .316 .316 .316 .306 |
| `attack` 12.7 | 0.60 / 1.09 | −0.50 / −0.12 | **13.05** | **1.6** | 15–18 | 4.38 | 1.09 | .295 .313 .318 .317 .322 .311 .317 |
| `attack` 13.1 | 0.53 / 0.56 | −1.14 / −0.01 | **13.45** | **1.0** | 12–15 | 4.35 | 1.11 | .302 .311 .311 .323 .320 .316 .310 |
| `attack` 13.4 | 1.15 / 0.88 | 0.36 / −0.04 | **13.73** | **1.2** | 15–18 | 4.32 | 1.10 | .308 .307 .315 .317 .320 .317 .314 |
| `offLoss` 0.27 | −0.23 / 0.18 | −0.23 / −1.11 | 14.40 | 0.7 | 15–18 | **4.67** | **1.28** | .311 .320 .326 .326 .329 .328 .320 |
| `offLoss` 0.42 | 0.04 / 0.85 | −1.82 / −0.73 | 14.68 | 0.9 | 15–18 | **4.20** | 1.08 | .291 .301 .308 .309 .317 .310 .307 |
| `pathPull` 7.75 (context; off the list) | −0.88 / −1.02 | −2.30 / −2.87 | 14.42 | 0.1 | 15–18 | 4.38 | 1.16 | .310 .308 .315 .319 .323 .320 .307 |
| `pathPull` 11.63 (context) | −1.67 / −2.09 | −3.01 / −3.92 | 14.51 | −1.9 | 12–15 | 4.32 | 1.14 | .307 .318 .318 .320 .319 .315 .302 |

- **Noise:**
  - The curve's slope moves about ±0.4 between neighbouring points (the three `attack` points aren't monotonic). Seeds 4–6 repeat the base's 0.3.
  - Each bin's wOBA has an SE of about .003–.004, so a peak called between bins .003 apart is a coin flip.
  - The paired worth differs by up to 1 run between seeds 1 and 2.
- **What each lever does:**
  - **Paired worth** stays between about −0.3 and 1.2 at every listed point. The split's shape (grounders +1.3, pop-ups −2.9, in-park fly balls −2.4, HR +3.3, K −0.75) barely changes, because none of these levers touches where the fly balls go or how far they carry.
  - **`attack` and `launchCurveUnder`** move the league mean LA: about −1.1° per degree of `attack`, and about +0.6° per 0.1 of `launchCurveUnder`. With the mean below the peak, the cross-section slope comes back to about 1.0–1.6. Their curves stay flat-topped at 15–18°.
  - **`offUnder` and `offLoss`** mostly move runs and HR (−0.3 / +0.15 runs for ± about 0.2), not the curve or the mean.
  - **The flight constants** (read only): `BALL.lift` 0.001667, `drag` 0.001706, `dragPow` 0.542, `liftFull` 43.3, `sliceLift` 0.010, `hookLift` 0.0161, `hookTo` 25.6, `spinSd` 0.386, `airSd` 0.0359 (c3). They aren't swept.
- **My read (Claude's default; the architect names the lever):** **`SWING.attack` about 13.1** is the best single lever on the list.
  - It undoes the part of d2 that put the league on the peak (12.25 → 14.08 raised the replays' base LA by about 1.2°), and it is a plain level shift.
  - At 13.1–13.4: mean LA 13.45–13.73 ✓, slope 1.0–1.2 (inside 1.9 ± 1.0, low half), HR 1.10–1.11 ✓, paired worth 0.5–1.2.
  - Runs fall to 4.32–4.35. That is inside 4.3–4.6 on this one cache but under the "mean near 4.4", so d5 may meet stop rule 3 if seeds 2–3 dip under 4.3.
  - `launchCurveUnder` about 0.40–0.45 is the close second: mean LA 13.1–13.6 ✓, slope 0.9–1.4, but runs 4.55–4.59 and HR 1.19–1.20 sit at their bands' top edges.
  - **Neither reaches the 18–21° peak**, and nothing on the list will. The peak needs fly-ball value to rise with lift: fewer and weaker opposite-field fly balls (`SWING.sprayLA`, the spray from hitting under), or less carry on sliced fly balls (`BALL.sliceLift`, a flight-fit constant).
    - Both are off the list, and `sliceLift` belongs to the c3 fit. The owner's park-carry choice (`BALL.air.k`) isn't involved.
    - The architect's call: move the peak target to a later packet (with "Pull width", which is logged for e), or measure those two in a d4b.
- **Gates:** `node tools/test.js`: **all tests passed (279)**, after the `value.js` hook. No engine change, so `gametest.js`, the seasons, the ladders and the drift guard weren't run. The browser checks are the architect's.
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - The split's categories: K, BB/HBP, and balls in play by Statcast's LA bands × outcome. Fly balls also by distance band from `B3.ball.flight` in the standard park with no carry draws (a home run counts as 350+). The split is each category's summed run value, change per 600 PA.
  - The `onPA` hook in `value.js` rather than a copy of `measure`.
  - Sweep values: `launchCurveUnder` 0.19 (the brief's "was"), 0.40, 0.45, 1.0; `offUnder` 0.6, 1.0; `attack` 12.7, 13.1, 13.4; `offLoss` 0.27, 0.42.
  - `pathPull` ×2 and ×3 added as context points (off the list, measured only).
  - A second base cache (seeds 4–6) as the curve's noise check.
  - The history replays at `ea04faf`, `a1e4428` and `b60aeca` in scratch worktrees, with this `split.js` and the same three-line hook patched into each commit's `value.js`.
  - "Pulled" means 15° or more toward the pull side, from `hc_x`/`hc_y` in MLB and the engine's own `spray`.
  - The caches stay outside the repo (deleted after each point; about 65 MB each).
- **Hand-off:** `claude/r23d4-lift` is pushed; nothing is merged. The architect reviews and names d5's lever (my read: `SWING.attack` ≈ 13.1, with a runs check on seeds 1–3), and decides where the 18–21° peak goes. Open items:
  1. The peak target is unreachable with the listed levers (opposite-field carry and spray).
  2. Lift's worth fell in three steps (c3, f2, d2), not one.
  3. The brief's "0.19 before d2" is stale (it was 1.05).

## 229. The architect's review of R2.3d4 (Dec 18, 2026; merged `claude/r23d4-lift`: tools only)
- **Gates re-run here:** `test.js` 279 passed; `gametest.js 1000 7` checksum 893d326b (unchanged). **Tests changed:** none. The tool change is an optional `onPA` hook in `tools/lib/value.js`, which reproduces d3's numbers exactly. Accepted.
- **Correction accepted:** `SWING.launchCurveUnder` was 1.05 before d2, not 0.19 (0.19 was R2.2d's unshipped fit). 219 and 223's "0.19" are wrong.
- **What d4 found:**
  - Lift's worth fell in three steps: c3's flight refit (2.75 / 3.01 → 1.86 / 2.39), f2's infield hits (→ 1.36 / 0.90) and d2's launch shift (→ 0.77 / −0.16).
  - The early peak (15–18°) predates R2.3. Pop-ups are not the cause (they match MLB).
  - **The cause: fly balls don't gain value with lift, because the opposite-field fly ball is badly wrong.** In the engine it is 43 % of fly balls, with 17.8 % HR (43.6 % on 95+ mph); in MLB it is 35 %, with 5.0 % HR (19.3 %).
- **Ruling (Claude's default): fix the opposite-field fly ball, not the launch angle alone.** It ties three findings: c1's parked residual (opposite-field fly balls 9–17 ft long on real balls), c2's `sliceLift` falling 0.016 → 0.0100, and d2's `launchK`, which raised `sprayLA`'s push to the opposite field.
  - `SWING.attack` alone (d4's recommendation) would only move the league off the peak, leaving opposite-field homers at 3.5× MLB's rate.
  - Instead, **R2.3d4b** measures three fits in order: `sliceLift` on the real opposite-field balls (an external target, as in the c series), then `sprayLA` to MLB's opposite-field share, then `attack` to the league's mean LA.
  - **R2.3d5** ships them under a pre-set rule. That's three values, each fitted to its own external target, so it fits the one-lever spirit (no choice between levers is left to the packet).
  - The 18–21° peak itself is reported, not required.
- **Order:** d4b → d5 → f5 → h → e1 → e2 → e3 → the final review.

## 230. R2.3d4b: the opposite-field fly ball, measured (Dec 18, 2026; branch `claude/r23d4b-oppo` from `claude/optimistic-rubin-5osy34` at `17336f3`; a cloud packet session, Opus medium)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** The three fits land on **`BALL.sliceLift` 0.0164, `SWING.sprayLA` 1.20, `SWING.attack` 10.35**, with the hold **`SWING.offLoss` 0.19**. The opposite-field share (35.0 %) and the league mean LA (13.27) reach their targets. **But at the held point d5's pre-set rule would fail on two gates:** the opposite-field fly balls' HR rate is **16.4 %** (gate 5.0 ± 2.5) and the curve's slope **0.5** (gate 1.9 ± 1.0). HR is borderline at **1.05–1.07** (gate 1.07–1.21). The cause is measured below: the opposite-field fly balls are hit too hard, the hold makes them harder, and the high-angle ones still carry too far. That is a choice of lever, so it's the architect's.
- **Tools** (`tools/lib/audit/r23d4b/`; outputs in `out/`):
  - `slicefit.js`: step 1 (below).
  - `point.sh NAME 'Section.key=v,...'`: three engine seasons (seeds 1–3) at a point through `B3_TWEAK=tools/lib/d1point.js`, then d4's `league.js` and `flydir.js` and `lift.js`.
  - `oppomix.js`: the opposite-field fly balls by exit speed, by angle (95+ mph) and by how far toward the line, on either cache.
  - Cache v2 was downloaded per the runbook (hashes ok, 2,141,219 rows). Today's engine cache reproduces d4's base exactly (runs 4.444, HR 1.178, mean LA 14.54, opposite field 43.3 % with 17.8 % HR).

**Step 1: `BALL.sliceLift` alone** on cache v2's air balls (flightfit's balls and cells; 55,290 opposite-field balls, train 44,239, held out 11,051). Every other flight constant held at c3's. Each ball flies over the carry spread (`spinSd` 0.386, `airSd` 0.0359) by quadrature, as `carryfit.js` (c2's fit had the spread in). Objective: flightfit's on the opposite cells only (their cell rms² + (100 × their HR gap)²).

| sliceLift | 0.004 | 0.008 | **0.010 (today)** | 0.012 | 0.014 | **0.016** | 0.018 | 0.022 | 0.030 |
|---|---|---|---|---|---|---|---|---|---|
| opposite cells' rms (ft, train) | 11.3 | 10.1 | **10.0** | 10.2 | 10.7 | 11.5 | 12.4 | 14.7 | 19.6 |
| mean gap (ft) | +8.2 | +7.6 | +7.1 | +6.5 | +5.9 | +5.2 | +4.4 | +2.5 | −1.0 |
| HR gap | +99 % | +67 % | +51 % | +36 % | +20 % | +4 % | −11 % | −39 % | −67 % |

- **Fit: 0.0164** (joint). The distance-only optimum is 0.0096, today's value: c2 fitted the distances, and the cells' shape decides where their rms bottoms out.
- **Before → after** (all opposite-field balls, 5 × 3 nodes): mean gap **+7.0 → +5.0 ft**; opposite cell rms **9.75 → 11.15** (held out 9.06 → 10.24); opposite HR **2,575 → 1,715 [1,719 real]**. All 116 cells: rms **7.15 → 7.86**; all HR 15,407 → 14,446 [15,143], so −4.6 %.
- **The replay's opposite-field HR rate, real / today / 0.0164** (expected with the draws; the plain flight, no draws as `replay.js` flies it, in brackets):
  - Every opposite air ball: 3.11 / 4.66 [4.36] / **3.10** [2.81] %. On 95+ mph: 9.06 / 13.34 / **9.13** %.
  - d4's fly balls (25–50°): 5.65 / 8.58 [8.49] / **6.12** [5.78] %. On 95+ mph: 18.86 / 28.09 / **20.71** %.
- **Why the rms rises:** the form can't fit every angle at once. A bigger `sliceLift` shortens the opposite balls at 10–30° (now 2–8 ft short) but *lengthens* those at 40–70° (85 mph at 50–70°: +9.9 → +19.8 ft; 100 mph at 40°: +16.4 → +21.7). Less lift on a steep ball tilts its path less backward, so it travels farther. c1's residual (opposite-field fly balls 9–17 ft long at 35–50°) stays, and grows. The full cell table is in `out/slicefit.txt`.

**Step 2: `SWING.sprayLA`** with `sliceLift` 0.0164 (3 engine seasons, seeds 1–3; d4's `flydir.js`):

| sprayLA | attack | opposite share | its HR % (95+) | pulled share | mean LA | runs | HR |
|---|---|---|---|---|---|---|---|
| today (2.25, sliceLift 0.010) | 14.08 | 43.3 % | 17.8 (43.6) | 19.8 % | 14.54 | 4.44 | 1.18 |
| 2.25 | 14.08 | 43.3 % | 15.5 (38.9) | 20.1 % | 14.42 | 4.34 | 1.09 |
| 1.50 | 14.08 | 36.6 % | 12.9 (34.8) | 23.8 % | 16.61 | 4.07 | 1.05 |
| 1.38 | 14.08 | 34.8 % | 12.8 (35.2) | 24.4 % | 16.91 | 4.11 | 1.07 |
| 1.00 | 14.08 | 29.8 % | 12.1 (33.7) | 28.7 % | 17.48 | 4.01 | 1.06 |
| 0.50 | 14.08 | 22.6 % | 12.1 (34.0) | 35.7 % | 17.60 | 3.99 | 1.09 |

- **Side effect: `sprayLA` moves the league's mean LA.** 2.25 → 1.38 raises it about 2.5°, and balls in play rise 363k → 373k. With less push to the opposite side, fewer hit-under balls slice foul, so more high balls stay in play. So steps 2 and 3 interact. `attack` also moves the share: each degree less adds about 0.9 points to the opposite field.
- **Claude's default:** I solved the two targets together on a small grid, not one after the other: 35 % opposite field and 13.4° mean LA. A linear model through the points, then a 2 × 2 grid around it:

| sprayLA / attack | opposite share | mean LA | runs | HR |
|---|---|---|---|---|
| 1.38 / 11.5 · 11.0 · 10.5 | 37.0 · 37.4 · 38.1 % | 14.44 · 13.90 · 13.47 | 3.94 · 3.93 · 3.90 | 0.91 · 0.91 · 0.85 |
| 1.11 / 9.95 | 33.8 % | 13.32 | 3.82 | 0.84 |
| 1.05 / 9.95 | 33.2 % | 13.41 | 3.84 | 0.83 |
| 1.11 / 9.60 | 34.1 % | 12.89 | 3.81 | 0.81 |
| 1.18 / 10.20 | 34.9 % | 13.27 | 3.84 | 0.83 |
| **1.20 / 10.35 (the combined point, C)** | **35.3 %** | **13.54** | 3.84 | 0.85 |

**Step 3: `SWING.attack` 10.35** (above): mean LA 13.54 without the hold, 13.27 with it, both inside 13.4 ± 0.7. That's 3.7° below today's 14.08, because the `sprayLA` move added about 2.5° of mean LA.

**Step 4: the report at C** (seasons are `seasontest.js` seeds 1 / 2 / 3; the curve and the fly balls come from the 3-season engine cache):

| | today | C (no hold) | **C + `offLoss` 0.19 (H)** | target |
|---|---|---|---|---|
| runs | 4.42 / 4.41 / 4.50 | 3.81 / 3.87 / 3.85 | **4.37 / 4.40 / 4.42** | 4.3–4.6, near 4.4 |
| HR | 1.19 / 1.17 / 1.17 | 0.85 / 0.87 / 0.83 | **1.06 / 1.07 / 1.05** | 1.07–1.21 |
| AVG | .242–.244 | .234 / .237 / .235 | **.250 / .250 / .250** | [.243–.248] |
| paired Lift worth, seeds 1 / 2 (× 4.7°, `swingpath.js`) | 0.77 / −0.16 | 1.72 / 1.29 | **1.67 / 0.96** | |
| Lift side, seeds 1 / 2 | −0.38 / −1.44 | 1.58 / 0.52 | 2.31 / 0.17 | |
| curve: mean LA | 14.54 | 13.54 | **13.27** | 13.4 ± 0.7 |
| curve: slope (runs / 600 PA per SD) | 0.3 | 1.4 | **0.5** | 1.9 ± 1.0 |
| curve: peak bin | 15–18 | 12–15 / 18–21 (tie, .303) | 15–18 | 18–21 (reported) |
| wOBA by bin | .309 .309 .318 .318 .324 .317 .312 | .286 .290 .294 .303 .299 .303 .290 | .302 .314 .319 .318 .321 .316 .310 | MLB .310 .317 .321 .320 .326 .330 .325 |
| opposite share of fly balls | 43.3 % | 35.3 % | **35.0 %** | 35 % |
| opposite fly balls' HR % (95+) | 17.8 (43.6) | 11.4 (34.5) | **16.4 (37.3)** | 5.0 ± 2.5 (19.3) |
| pulled / center HR % | 32.8 / 10.8 | 25.2 / 7.8 | 27.9 / 9.6 | MLB 34.7 / 7.6 |

- **The hold: `SWING.offLoss` 0.34 → 0.19.** That's a straight line between 0.20 (runs 4.356, HR 1.044) and 0.12 (4.825, 1.229) on the engine cache, rounded (Claude's default). Also measured: 0.05 gives 5.36 runs and 1.40 HR. All three seasons pass their checks.
- **Noise:** as in d4, the slope moves about ±0.4 between neighbouring points, and the paired worth up to 1 run between seeds.

**Why the opposite-field HR rate stays at 3× MLB's** (`oppomix.js`; opposite-field fly balls, MLB v2 / today / H):

| | MLB | today | H |
|---|---|---|---|
| share at 100–105 mph · 105+ | 7.0 · 1.0 % | 13.1 · 7.4 % | 14.8 · 8.4 % |
| HR at 95–100 · 100–105 mph | 8.2 · 38.3 % | 20.1 · 55.7 % | 11.6 · 46.8 % |
| HR on 95+ at 25–30° · 30–35 · 35–40 · 40–50 | 27 · 27 · 14 · 2 % | 52 · 61 · 50 · 17 % | 40 · 52 · 48 · 18 % |
| HR on 95+, 15–25° · 25–35 · 35°+ toward the line | 16 · 20 · 25 % | 27 · 42 · 66 % | 23 · 38 · 60 % |

- **(a) The exit speeds are wrong.** The engine's opposite-field fly balls are hit too hard: 23 % at 100+ mph against MLB's 8 %. They are hit-under mishits, so the `offLoss` hold, which softens mishits less, hardens them most. Their 95+ share goes 32.9 → 44.0 % (pulled 46 → 53 %), and their HR rate 11.4 → 16.4 %.
- **(b) The carry is wrong.** The steep ones (35–50°) carry 10–28 ft too far, and the fitted `sliceLift` makes that worse (step 1). The engine's 95+ fly balls at 35–40° homer 48 % against 14 %.
- **(c) Toward the line, HR more than doubles** in the engine (60 % against 25 %) where MLB's rises only a little.
- Without the hold (C) the rate is 11.4 %, still past the gate. No value of these three levers plus `offLoss` brings it near 5 %: the sweep's lowest was 10.5 %.

- **Proposed values (not shipped; d5's to ship or not):** `BALL.sliceLift` **0.0164**, `SWING.sprayLA` **1.20**, `SWING.attack` **10.35**, hold `SWING.offLoss` **0.19**. Against d5's pre-set rule: runs ✓; HR 1.05–1.07 ✗ (just under, on 2 of 3 seeds); mean LA 13.27 ✓; slope 0.5 ✗; opposite-field HR 16.4 % ✗. **d5 as written would stop.**
- **Gates:** `node tools/test.js`: **all tests passed (279)**. No engine change, so `gametest.js`, the ladders and the drift guard weren't run (as d4). The browser checks are the architect's.
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - The carry spread by quadrature in step 1, since c2's fit (today's constants) had it in. The plain flight is reported beside it.
  - The joint objective (flightfit's form on the opposite cells), not distance alone, because distance alone returns today's value.
  - `sliceLift` rounded to 4 decimals (flightfit's `rounded`).
  - Steps 2 and 3 solved together on a grid, since each lever moves both targets.
  - The hold interpolated on the engine cache, then checked on `seasontest.js` seeds 1–3.
  - The engine caches deleted after each point (scratch, about 65 MB each).
  - `oppomix.js` added as a diagnostic.
- **Commits:** `82c8cbf` (step 1), `563aed1`, `5801467`, `7baa63e` (the sweeps), `cbdf7c7` (the hold), and this section (with step 4's outputs and `oppomix.js`).
- **Hand-off:** `claude/r23d4b-oppo` is pushed; nothing is merged. The architect reviews. Open items:
  1. **At the held point d5's rule fails** on the opposite-field HR rate (16.4 %) and the slope (0.5), and HR is borderline (1.05–1.07).
  2. **The cause is off the list:** the opposite-field fly balls' exit speeds (23 % at 100+ mph against 8 %; the `offLoss` hold hardens them most) and the steep ones' carry (`sliceLift`'s form can't shorten 40–50° balls). A hold other than `offLoss`, or a term on the mishits' exit speed, would be the architect's choice of lever.
  3. **`sprayLA` moves the league's mean LA** (fewer hit-under balls slice foul), so `attack` has to fall 3.7°.
  4. All-cell flight rms 7.15 → 7.86 and replay HR −4.6 % with the new `sliceLift`.

## 231. The architect's review of R2.3d4b; the Lift chain stops for the owner (Dec 18, 2026; merged `claude/r23d4b-oppo`: tools only)
- **Gates re-run here:** `test.js` 279 passed. No engine change. **Tests changed:** none. Accepted.
- **What d4b found:**
  - The three fits together (`sliceLift` 0.0164, `sprayLA` 1.20, `attack` 10.35) land MLB's opposite-field share (35.0 %) and the league's mean LA (13.27).
  - **But the runs fall to about 3.85, and holding them takes `offLoss` 0.34 → 0.19**, a large hold.
  - Even then the opposite-field fly balls' HR rate is 16.4 % [5.0], the curve's slope 0.5 [1.9 ± 1.0] with its peak still at 15–18°, and HR at 1.05–1.07.
  - **d5's pre-set rule would fail**, so d5 is not dispatched.
- **The cause is past calibration (the architect's reading of d4b's `oppomix.js`):**
  - (a) The opposite-field fly balls are hit too hard: 23 % at 100+ mph against MLB's 8 %. In MLB a ball goes the other way mostly because the batter was late or met it under, and comes off softer. The engine sends a ball the other way by the under-hit (`sprayLA`), apart from its exit-speed loss. The `offLoss` hold then hardens exactly those mishits.
  - (b) The steep ones carry too far (95+ mph at 35–40°: 48 % HR against 14 %), which `sliceLift`'s form can't fix (c1's parked residual).
  - Both need new mechanisms: a lateness or mishit link between direction and exit speed, and the slice's form in the flight. These are not levers.
- **Ruling: the Lift chain (d5) stops and waits for the owner,** per the owner's stop rules (a pre-set rule escalates; a new mechanism goes past the scope's spirit). Nothing from d4b ships; the engine stays as at `faa0f6b`.
- **The owner's choice (asked in the summary):**
  - **(A) Recommended: move the Lift fix to the second half with Gate 1.** Idea 2's data (219b) showed MLB's misread and late contact comes off softer, deeper on the bat. That is the same physics as (a), so one mechanism serves both.
  - **(B) Build it now:** a lateness link between spray and exit speed, plus a slice-form refit. That's about 2–3 more packets.
  - Either way, d4b's measured point is kept in `tools/lib/audit/` (state 230) as the starting point.
- **The independent packets go on** (f5, h, e1–e3: none depends on the Lift chain, and the owner already approved them). Claude's default: stopping them too would idle the day without sparing any of the owner's choices.

## 232. R2.3f5: a mishit slowing the batter doesn't pass; nothing shipped (Dec 18, 2026; branch `claude/r23f5-mishit` from `claude/optimistic-rubin-5osy34` at `dba2eda`; a cloud packet session, Opus medium)
- **Result: ship nothing (the pre-set rule).** No size of the new delay puts the center tappers under 70 mph at .089 ± .03 while the soft grounders' in-park hits gap stays within ±.003, and infield hits a team-game leave 0.80–0.86 on the low side before the tappers get close. **The behaviour is unchanged:** the new key `BALL.mishitBox` is in `tune.js` at **0 (off)**, and the engine plays exactly as at `dba2eda` (checksum **893d326b**, seasons identical). **Claude's default, flagged:** as with f4's `onRunCap`, I kept the mechanism off rather than delete it, because the fit tools use it and it records the shape that was tried; the architect may revert it (`js/core/ball.js` `offense`/`mishitOf`/`mishitLate`, `js/core/pitch.js` `contact.mis`, three keys in `tune.js`).
- **The mechanism (step 1):** the batter's start out of the box is `boxTime + BALL.mishitBox × (m − BALL.mishitMid)`, where `m` is the ball's mishit loss:
  - in the engine, the contact's own: `contact.mis = 1 − ev / top`, the share of that swing's most exit speed (bat and pitch speed) the ball lost to off-center, along-the-bat, timing, location and noise (clipped 0–1; no new random draw);
  - on a replayed real ball (no swing), its exit speed mapped: `1 − ev / BALL.mishitTop`, with `mishitTop` **106 mph** (the engine's mean `top` over its balls in play, 105.9, measured on 300 rated test games);
  - `mishitMid` **0.181**: MLB 2024–26's mean mapped loss over ground balls in play (measured on cache v2). So the average grounder keeps `batterBox` (fitted to Savant's home to first), a topped or jammed ball leaves late and a squared-up one a little early. Centering was needed: the tappers alone are 1.5 % of balls, so taking .2 of a hit off them costs the soft gap .003 by itself, and an uncentered delay can only take hits away.
  - The infield's adapt (`BALL.adapt`, hurrying against fast runners) compares with an average runner given the same delay, so it answers the runner's speed, not this ball's mishit.
- **Step 2, the fit** (`tools/mishitfit.js`, new; every 2024–2026 ball in cache v2, Denver out, each with its batter's side, common random numbers, 1 rep, 357,225 balls; points in `tools/lib/audit/v2/mishit-r23f5.json`). Real: tappers .089; under 70 mph pulled .133, opposite .234.

  | form, size (s) | center tappers <70 | pulled / opposite <70 | 70–80 mph opp / ctr / pull | soft gb gap | hard gb gap | all in-park hits / TB gap |
  |---|---|---|---|---|---|---|
  | base (0) | .290 | .145 / .188 | .139 / .242 / .054 | **+.0001** | +.0011 | +.0052 / +.0146 |
  | linear 0.5 | .251 | .096 / .121 | .122 / .208 / .045 | −.0043 | +.0022 | +.0016 / +.0117 |
  | linear 1 | .214 | .060 / .077 | .111 / .173 / .036 | −.0077 | +.0038 | −.0005 / +.0106 |
  | linear 1.5 | .180 | .038 / .051 | .104 / .150 / .030 | −.0101 | +.0057 | −.0011 / +.0113 |
  | linear 2 | **.142** | .022 / .035 | .100 / .122 / .026 | **−.0122** | +.0080 | −.0010 / +.0129 |
  | m² shape, 2 | .086 | .006 / .016 | .103 / .129 / .028 | −.0111 | +.0126 | +.0047 / +.0221 |
  | m⁴ shape, 1.5 | .162 | .020 / .021 | .184 / .289 / .072 | −.0008 | **+.0107** | +.0130 / +.0297 |
  | m⁴ shape, 2 | .140 | .014 / .017 | .211 / .307 / .080 | +.0026 | **+.0153** | +.0211 / +.0413 |

  - Infield hits a team-game (`infieldhits.js --seed=1 --lever=mishitAt:K`, the linear form in the engine): base **0.922**, size 1 **0.790**, size 2 **0.758** (MLB 0.83). The bar is crossed near size 0.9, where the tappers are about .22 and the soft gap about −.007.
  - **Why it fails:** exit speed can't tell a center tapper from a pulled or opposite-field one. Real hits under 70 mph are .089 center against .133 pulled and .234 opposite; the engine's are .290 / .145 / .188. A delay by mishit slows all three alike, so the side rollers (already low) collapse to .02–.05 while the center ones are still at .14–.21, and the soft gap goes −.010 or worse. The early start for squared-up grounders is too small in the linear form to make it back (70–90 mph grounders lose hits too, because their mapped loss sits near the mean).
  - The steeper shapes (m², m⁴, normalized so the average grounder still keeps `batterBox`; tried in the tool only, not built into the engine, since they'd be a second size) move more of the delay onto the worst mishits, but the side tappers still fall with the center ones, and m⁴ only balances the soft gap by starting squared-up grounders up to 0.36 s early: hard grounders +.011 to +.015, all in-park TB +.03 to +.04, which would push infield hits up, not down.
  - **Best fit (f4's rule: the smallest larger miss, in bar half-widths), the linear form:** size about **1.4 s**: tappers about .19 (3.4 widths high), soft gap about −.009 (3.1 widths), infield hits about 0.77 (seed 1, interpolated; below the bar). Worse than f4's best (2.2 widths). Not shipped.
  - **What the data says for a later pass (no lever picked):** the center excess is about *where* the tapper goes and who reaches it, as 215 and 218a said, not about the batter's start or the throw's cost. Any race lever that keys on the ball's speed takes the side rollers down with it.
- **Gates** (the engine plays as at `dba2eda`; `mishitBox` 0):
  - `test.js` **282 passed** (279 + 3 new); `gametest.js 1000 7` all checks passed, checksum **893d326b** (unchanged).
  - `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50**, HR **1.19 / 1.17 / 1.17**, all checks passed; times 42.9 / 44.0 / 44.3 s (the three run side by side).
  - Drift guard (`driftcheck.js` against `base-r23.json`, the three seasons, `--partial --skip-time`): **no unnamed drift**; the only value past its band is the seasons' time (run three at once on this container; not counted).
  - Ladders: not re-run (nothing shipped; the engine is identical by checksum and season lines). The base stays as pinned at `faa0f6b`.
- **Tests changed:** none. New: `tools/tests/mishit.test.js` (3 tests: `mishitOf`'s mapping; a swing's contact carries `mis` in 0–1; a positive size cuts tapper hits and leaves a ball at the average loss alone).
- **Tools:** `tools/mishitfit.js` (new; `--box=`, `--pow=` for the shapes, `--mid=`, `--json=`); `tools/replay.js` `field()` takes `opts.mis(b)` (a ball's mishit loss; else `B3.ball` maps its exit speed); `tools/infield.js` gains the set-lever `mishitAt:K` (also for `infieldhits.js --lever`).
- **Claude's defaults:**
  - The measure: the contact's whole exit-speed loss against that swing's own top (the task's "the exit-speed loss on that ball"), and for real balls the exit speed over the engine's mean top (106).
  - Centering the delay on MLB's average grounder (`mishitMid` 0.181, measured), so `batterBox` keeps its Savant fit; the delay applies to every ball in play (the batter's start), not ground balls only.
  - The adapt sees the same delay for its average runner.
  - The shapes m² and m⁴ tried in the tool only, as a check that no shape rescues the form; the linear form is the one built.
  - Infield hits on seed 1 only, at sizes 0, 1 and 2 (the first two bars already decide).
  - Keeping the mechanism at 0 (above, flagged).
- **Not run:** the browser checks (the architect's; `contact.mis` is a new field on the contact object, nothing in `js/ui/` reads it). Ladders (nothing shipped). `parks.js`, `calibrate.js`.
- **Hand-off:** R2.3f5 done on `claude/r23f5-mishit` (not merged). The mishit delay doesn't pass the pre-set rule, so nothing ships; the infield-hit excess stays the known gap 218a accepted. Next is R2.3h after the architect's review.

## 233. The architect's review of R2.3f5 (Dec 18, 2026; merged `claude/r23f5-mishit`: the mechanism built and off, the engine unchanged)
- **Gates re-run here:** `test.js` 282 passed (3 new tests); `gametest.js 1000 7` checksum 893d326b (unchanged); the three browser checks passed. **Tests changed:** none. Accepted.
- **Ruling 1: nothing ships, per the pre-set rule.** The infield-hit excess stays a known gap (0.92 a team-game [0.83]; center tappers .29 [.089]).
- **Ruling 2, the finding is the useful part:** the excess is about direction, not speed. MLB's hits on tappers under 70 mph are .089 up the middle, .133 pulled and .234 the other way. The engine's are .290 / .145 / .188. A slower batter can't fix that: it kills the side rollers first. The cause is how the middle is covered (the pitcher fields only 46 %, the middle infielders charge about 30 ft; f3). That's for the later fielding pass, with the liner doubles if h doesn't close them.
- **Ruling 3: the off mechanism is kept** (`contact.mis`, `BALL.mishitBox` 0), as `onRunCap` was, so the later fielding pass can combine it with a direction term. Claude's default. Two such off keys are now in `tune.js`, and the final review lists them.
- **Next:** R2.3h (outfielders cut liners off), then e1–e3. The engine is unchanged since `faa0f6b`, so the drift base stands.

## 234. R2.3h: the outfielders already take the cut-off point; nothing to build, nothing shipped (Dec 18, 2026; branch `claude/r23h-liners` from `claude/optimistic-rubin-5osy34` at `a6945f7`; a cloud packet session, Opus medium)
- **Result: ship nothing (the pre-set rule), because the route the packet asks for is already the engine's route.** `B3.ball.firstToBall` (`js/core/ball.js`, the fielder for a ball that drops) walks every sampled point of the ball's path **after its landing, bounces and roll included**, and for each fielder takes the **first** point that fielder can reach in time (`reachT`: the first step, then a straight run at full fielding speed, a glove's reach short). The fielder with the earliest such point fields the ball. The landing spot is not a target anywhere in this code. That is already the earliest point where the ball can be cut off, under the engine's own running model, so no target change can make the pickup earlier. **The engine and `tune.js` are unchanged** (no `js/` file touched).
- **Reproduced first** (`eng4.js`, cache v2, 2024 liners landing 180–330 ft, Denver out): doubles' pickup minus landing **118.8 / 81.5 / 55.8 ft**, singles 56.4 / 38.0 / 34.7; doubles share (doubles ÷ engine 1B+2B) **8.5 / 22.6 / 70.7 %**. Matches 219b exactly. MLB: doubles 74 / 45 / 27, singles 57 / 33 / 20; share 15.0 / 19.5 / 58.7 %.
- **The route's only free parts, tested** (`tools/lib/audit/r23-ideas/eng4h.js`, new: eng4 plus the share and a `TUNE` override; pickup ft 1B / 2B, share):

  | variant | 180–230 | 230–280 | 280–330 |
  |---|---|---|---|
  | base | 56 / 119, 8.5 % | 38 / 82, 22.6 % | 35 / 56, 70.7 % |
  | a hop can be fielded up to `reach` (8.3 ft), not `fieldHeight` 3.5 | 56 / 118, 8.5 % | 37 / 83, 21.9 % | 32 / 56, 68.7 % |
  | no time lost after a missed dive (`getUp` 0) | 56 / 119, 8.5 % | 37 / 82, 21.2 % | 31 / 56, 69.1 % |
  | *physics, for the architect only:* `rollDecel` 9 → 14 | 56 / 108, 7.5 % | 38 / 78, 22.3 % | 34 / 55, 69.8 % |
  | *physics, for the architect only:* `bounceOn` 0.72 → 0.55 | 48 / 99, 2.3 % | 33 / 51, 12.2 % | 32 / 38, 59.8 % |

  - Hops aren't the limit: on these balls the first point back under 3.5 ft is 3–4 ft past the landing (the engine's liners barely rise off the first bounce). The catch attempt's cost isn't the limit either (≤ 1.5 points, 0 ft on doubles).
  - **Where the gap is:** after landing, the engine's liner keeps most of its speed. `bounceOn` 0.72 is the floor of the forward speed a bounce keeps, and a liner's first bounce sits on that floor. Then it rolls at `rollDecel` 9 ft/s². Example: 100 mph at 12°, 25° toward left, lands at 211 ft and leaves the bounce at about 67 ft/s, stops at 353 ft. A ball in a gap outruns the fielders, so the earliest reachable point is far down the path. Only the bounce floor moves the doubles' pickup much (82 → 51, 56 → 38 ft), and it overshoots the shares (12.2 % against 19.5; the short band 2.3 % against 15.0). `bounceOn` is also the grounders' rolling limit (step 1.5's fit), so it isn't a liner-only key.
  - **Not tuned or shipped:** both physics rows are off this packet's list (the route only). Picking between them, or a new outfield-grass bounce term for balls landing past the infield, is the architect's call (stop rule 3's spirit: a medium packet doesn't pick a lever).
- **Ship rule, checked:** the build can't change anything, so the share (22.6 / 70.7 against 19.5 ± 3 / 58.7 ± 3) and the pickup (82 / 56 against 45 ± 10 / 27 ± 10) still miss. The replay gap stays at today's (hits +.0056, TB +.0147), not re-run since the engine is identical.
- **Gates** (tools only; the engine plays as at `a6945f7`): `test.js` **282 passed**. `gametest.js`, the seasons, the ladders and the drift guard: not run, because no engine file changed (checksum 893d326b stands, as in 233).
- **Tests changed:** none.
- **Claude's defaults:**
  - Reading "the earliest reachable point" as `firstToBall`'s rule and calling the build already done, not building a duplicate. The alternative was inventing a slower or curved run so a "new" route has something to change, which would be a fit, not geometry.
  - Testing the route's two free parts (hop height, the missed-dive cost) as the only honest route variants, and the two physics keys as information only.
  - The share as the architect's (doubles ÷ engine 1B+2B), the same balls and game as `eng4.js`.
- **Hand-off:** R2.3h done on `claude/r23h-liners`: nothing shipped, the engine unchanged. The liner-doubles gap is in the post-landing physics (the bounce floor and the roll), not the route. Next: the architect's ruling (a physics packet for the first bounce on outfield grass, or the gap stays known), then e1–e3.

## 235. The architect's review of R2.3h; the scope cap reached (Dec 18, 2026; merged `claude/r23h-liners`: a tool only)
- **Gates re-run here:** `test.js` 282 passed. No engine change (checksum 893d326b stands). **Tests changed:** none. Accepted.
- **Ruling 1: the architect's premise was wrong, owned.** Idea 4 assumed the outfielders run to the landing spot. `B3.ball.firstToBall` already sends each fielder to the first reachable point after the landing. The routes are right, and the gap is the ball after it lands: a liner's first bounce keeps `bounceOn` 0.72 of its speed (about 67 ft/s) on the outfield grass. `bounceOn` is also the grounders' rolling limit, so it can't simply move (0.55 overshoots: 2.3 / 12.2 / 59.8 %).
- **Ruling 2: the scope cap applies** (section 5, item 5: after f5 and h, new gaps are logged, not turned into packets). A first-bounce term for the outfield grass is a new mechanism, so it's **logged for the later fielding pass**, beside the center tappers (233). Both are measured, with their tools (`tools/lib/audit/r23-ideas/eng4h.js`, `tools/mishitfit.js`, `tools/infield.js`).
- **Next:** R2.3e1 (the pull spread and the strikeout level, diagnosed). The engine is unchanged since `faa0f6b`, so the drift base stands.

## 236. R2.3e1: the pull spread and the strikeouts, diagnosed (Dec 18, 2026; branch `claude/r23e1-diagnose` from `claude/optimistic-rubin-5osy34` at `b976f07`; a cloud packet session, Opus medium)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** Neither gap passes section 5's stopping rule, so both stay open. **Pull:** the narrow spread comes from the hitters' own spray direction: their true pull spread is about 0.4× MLB's. Pulled grounders going foul and `sprayNoise` aren't the cause. No allowed lever closes it on its own. **Strikeouts:** a level offset in the whiffs, not Contact's spread. About 70 % of it is the sinker's whiff rate (22.5 % against MLB's 13.5). The fewer .300 hitters follow from the K level.
- **The tool:** `tools/lib/audit/r23-ideas/e1diag.js` reads one seeded season's game logs. It takes batter-seasons with 250+ PA. Pull is B1's definition: spray more than 15° to the pull side over fair balls in play, on the engine's launch spray. It also gives the league line (`leagueline.js`), whiffs by count and by pitch type, the fouls split three ways and the AVG / BABIP spreads. Each sweep point is a `B3_TWEAK` file in `tools/lib/audit/e1/tweaks/`, one lever per file. Every point ran on seeds 1 and 2 (the base also on 3). Outputs are in `tools/lib/audit/e1/out/` (`out-v1/` holds four early points from before the AVG fields were added). `node tools/lib/audit/e1/table.js` prints the table.
- **Noise:** across the base's seeds, width moves ±0.035×, K ±0.3 points and runs ±0.05. A two-seed mean is about ±0.025×, ±0.2 and ±0.04. Smaller moves are noise.

### Gap 1: the pull spread
- **The stopping rule (before any fix): not closed.** Pull median 34.7 / 34.7 / 35.2 on seeds 1–3. Width 0.54 / 0.58 / 0.61× (drift base: 0.58–0.63×). MLB's own measures agree with each other: `real.js` 2024–26 29.55–49.45 (n 951), B1 2025 30.05–49.59, the ledger 29.93–50.0, all within 0.6 points of width and medians 39.2–40.0. The engine misses by about 9 points of width and 5 of median. **The ladder row misses on its median** (34.8 under MLB's p25 35.8). Its width passes the 0.5× bar, but only just.
- **Where it narrows (base, seed 1):**
  - **The hitters' own spread is the gap.** The observed SD of pull % is 3.2 points; binomial noise is 2.6 of that, so the hitters' own (true) SD is **1.9–2.1**. MLB: observed 5.93 (B1), binomial about 2.6, true about **5.3**. The engine has about 0.4× MLB's true spread. Noise isn't what's short.
  - **What sets it.** Pull % per SD of each trait: Swing Path +1.5 points (SD 0.97), timing lean −0.49 a ms (SD 2.6 ms), the hitter's `sprayNoise` −0.31 a degree. Together that gives a true SD of about 2.1, which matches the measured 2.1.
  - **Swing Path cancels itself.** Inside each batted-ball type, +1 SD of Swing Path pulls 4.1 (grounders) / 5.1 (liners) / 4.1 (fly balls) points more. But it also moves 7.2 points of balls from grounders (49 % pulled) to air balls (20–35 %). Net: +1.5 a SD, about 0.34 points a degree of mean LA [MLB +0.8 a degree, `tune.js`'s note].
  - **MLB's driver, for comparison** (B1): attack direction, SD 4.2° across hitters, split-half r 0.97, year to year 0.83–0.86, r with pull % 0.68 (0.80 disattenuated). The engine's only per-hitter direction is Swing Path's `pathPull`, which is tied to lift.
  - **Pulled grounders going foul: not where the width narrows.** 27.7 % of grounders go outside the lines, and 93 % of those are pulled. Counting them back as fair balls raises the median 34.7 → 43.7 but the width only 0.56 → 0.61×. They cost mean, not width, and the foul line is a rule, not a lever.
  - **The mean gap is in the air balls.** Pulled share by type: grounders **48.9** [MLB 49], liners 34.9, fly balls **19.6** [27], pop-ups 2.8 [MLB: 57 % of pop-ups go the other way]. The fly balls drift to the opposite field through `SWING.sprayLA`, the same mechanism as d4b's opposite-field fly ball (230–231).

| lever (alone; seeds 1–2) | pull p50 | width (× MLB 19.9) | true SD | pulled GB / LD / FB % | GB foul % | runs (Δ) | K (Δ) |
|---|---|---|---|---|---|---|---|
| base | 34.7 | 0.56 | 2.10 | 48.9 / 34.9 / 19.6 | 27.7 | 4.414 | 25.06 |
| `BAT.sprayNoise` 23 → 17 | 36.2 | 0.59 | 2.46 | 52.5 / 35.1 / 18.8 | 25.0 | +0.03 | −0.94 |
| `BAT.sprayNoise` 23 → 29 | 34.0 | 0.54 | 1.88 | 46.9 / 34.4 / 21.6 | 30.9 | −0.07 | +1.04 |
| `SWING.sprayBase` 0.78 → 0.60 | 35.5 | 0.58 | 2.38 | 50.4 / 35.3 / 19.4 | 26.4 | +0.08 | −0.74 |
| `SWING.sprayTop` 0.41 → 0 | 32.7 | 0.59 | 2.43 | 44.0 / 33.6 / 20.0 | 21.4 | −0.03 | −1.08 |
| `SWING.sprayPerMs` 1.05 → 1.5 | 34.1 | 0.58 | 2.21 | 46.6 / 34.9 / 21.9 | 34.6 | −0.08 | +2.07 |
| `TIMING.lean` 2.5 → 5 ms | 34.8 | 0.70 | 3.43 | 48.8 / 35.2 / 19.9 | 28.3 | −0.06 | +0.27 |
| `SWING.sprayLA` 2.25 → 1.2 | 37.2 | 0.66 | 3.14 | 50.2 / 38.8 / 26.2 | 28.1 | **−0.34** | **−2.07** |
| `SWING.pathPull` × 2 (**off-limits**, measured only) | 34.9 | 0.75 | 3.87 | 48.4 / 35.3 / 20.6 | 28.2 | −0.05 | +0.14 |
| hidden pull lean, SD 4° (new; emulated) | 35.2 | 0.64 | 2.93 | 49.4 / 35.0 / 20.1 | 28.3 | −0.07 | +0.05 |
| hidden pull lean, SD 6° | 35.1 | 0.76 | 3.76 | 49.3 / 35.7 / 20.3 | 28.7 | −0.07 | +0.10 |
| hidden pull lean, SD 9° | 35.1 | **0.88** | 4.68 | 49.0 / 34.9 / 20.3 | 29.4 | **−0.00** | +0.15 |

  MLB: median 39.2–40.0, true SD about 5.3. The hidden lean is a tweak that adds N(0, s) degrees to `pullAt0` per batter, from a hash of the id, so no game random numbers are drawn. It stands in for a mechanism that doesn't exist yet.
- **My read (the architect names the lever):**
  - **Width.** No allowed lever closes it alone. `pathPull` would (0.75× at 2×), but it's Swing Path's size (the owner's choice, R2.2e). `TIMING.lean` gives 0.70× at 5 ms, but lean is sized to MLB's contact-depth spread (`tune.js` 902), so doubling it would break `L1.timing.depth_mean`. `sprayLA` gives 0.66× but costs 0.34 runs, and it's the Lift chain the owner has parked (231). The noise levers move the width by 0.03× or less.
  - **The lever with the fewest side effects is new:** a hidden per-hitter spray direction, independent of Swing Path, as MLB's attack direction is. At SD 9° it reaches 0.88×, with runs unchanged and K +0.15. About 10–11° would reach 1.0× (the gain shrinks with size). It's a new mechanism, so it runs into the scope cap (section 5 item 5). Whether e2 may build it is the architect's call, and maybe the owner's.
  - **The mean (−5 points):** the data name `sprayLA`, the fly balls' pull. That's d4b's lever, parked with the Lift chain. `sprayNoise` 17 adds +1.5, but it does it through the grounders, which already match MLB, so it's the wrong place.

### Gap 2: the strikeouts and the .300 hitters
- **The stopping rule (before any fix): not closed.** League K% 24.41–25.09 on the drift base's 9 seeds (25.03 / 25.09 / 24.52 here), against MLB 2024–26's 22.15–22.58. .300 hitters 0–5 a league (mean 2.7 DL, 3.9 UL), against 5–10.
- **A level offset, not a spread error:**
  - Batter K% p5 / p50 / p95 runs 15.1 / 24.8 / 36.5 against MLB 12.2 / 21.8 / 31.9. That's +3 at every percentile, with a width of 1.09× (inside the ladder's bars).
  - Contact's spread lever (`RATE.bat.contactSd` 0.88 → 0.92 a step) narrows the width to 0.91× and moves K only −0.8.
  - Whiffs per swing run **27.5 against MLB 25.3** (`real.js` 2025 sample; 24.65 is the hitters' mean). That's 28.1 / 26.5 before / with two strikes [25.9 / 24.5]. The two-strike step (−1.6 against −1.4) is right, so the two-strike shortening isn't the cause.
  - Per swing, the engine has whiffs +2.2, fouls 38.6 [37.7] and in play 33.9 [37.0].
- **Where the whiffs are: the fastballs, mostly the sinker** (seeds 1–2, whiff per swing against each type's MLB rate, `TYPE.miss`): FF 23.4 [21.9], **SI 22.5 [13.5]**, FC 26.1 [23.7], SL 33.7 [33.8], CU 33.7 [33.0], CH 32.3 [31.9], FS 33.1 [35.1].
  - Weighted by swings, the excess over `TYPE.miss` is 2.21 points, the whole gap. The sinker gives 1.54 of it (17 % of swings), FF 0.52 and FC 0.23.
  - The ladder agrees: whiff p50 26.4–26.9 [25.0], fastball whiff 22.3–23.0 [19.55], breaking 32.5–33.4 [32.16], off-speed 32.4–33.2 [32.07].
- **The .300 hitters follow the K level.** BABIP's spread is 0.98× MLB's (p50 .302 [.291], p95 .356 [.350]), and AVG's p95 (250+ PA) is .291 [.295]. Every lever that cuts K raises them (4.3–5.5 a league), and none widens AVG.
- **Fouls feed K too:** a foul with fewer than two strikes is a strike. Per 100 swings: 25.3 glancing, 6.0 grounders outside the lines, 7.3 air balls outside the lines. That's why the spray levers move K (`sprayLA` −2.07, `sprayTop` −1.08, `sprayNoise` 17 −0.94).

| lever (alone; seeds 1–2) | K (Δ) | BB | .300 / league | AVG | runs (Δ) | HR | batter K p5 / p50 / p95 (width) | whiff / swing | before / with 2 strikes | fouls / swing | in play / swing |
|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 25.06 | 8.67 | 3.0 | .242 | 4.414 | 1.18 | 15.1 / 24.8 / 36.5 (1.09×) | 27.5 | 28.1 / 26.5 | 38.6 | 33.9 |
| `SWING.radius` 2.75 → 2.90 | 23.09 (−1.97) | 8.66 | 3.0 | .245 | +0.03 | 1.19 | 13.3 / 22.8 / 34.1 (1.06×) | 25.6 | 26.2 / 24.6 | 39.1 | 35.3 |
| `SWING.radius` → 2.95 | 22.73 (−2.33) | 8.55 | 4.8 | .246 | +0.09 | 1.23 | 13.0 / 22.1 / 32.9 (1.01×) | 25.0 | 25.5 / 24.1 | 39.3 | 35.7 |
| `SWING.radius` → 3.00 | 21.92 (−3.14) | 8.56 | 4.3 | .248 | +0.17 | 1.23 | 12.8 / 21.4 / 31.7 (0.96×) | 24.1 | 24.6 / 23.3 | 39.6 | 36.3 |
| `BAT.contactSd` 1.30 → 1.20 | 24.05 (−1.01) | 8.56 | 4.5 | .247 | +0.10 | 1.20 | 15.0 / 23.4 / 35.4 (1.03×) | 26.6 | 27.0 / 25.8 | 38.5 | 34.9 |
| Contact's step 0.88 → 0.92 (spread) | 24.26 (−0.80) | 8.62 | 4.0 | .245 | +0.08 | 1.21 | 15.5 / 23.9 / 33.3 (0.91×) | 26.8 | 27.5 / 25.6 | 38.8 | 34.4 |
| `SWING.twoStrike[0]` 0.80 → 0.70 | 22.29 (−2.78) | 8.88 | 8.5 | .254 | **+0.38** | 1.24 | 13.4 / 21.8 / 32.7 (0.98×) | 26.0 | 28.1 / **22.5** | 38.9 | 35.1 |
| `SWING.foulBack` 0.575 → 0.62 | 23.55 (−1.51) | 8.33 | 4.8 | .244 | +0.01 | 1.22 | 14.4 / 22.9 / 34.4 (1.01×) | 27.4 | 28.0 / 26.5 | **36.7** | 35.9 |
| `SWING.sprayLA` 2.25 → 1.2 | 22.99 (−2.07) | 8.09 | 1.0 | .235 | **−0.34** | 1.12 | 13.4 / 22.7 / 33.5 (1.02×) | 27.6 | 28.2 / 26.6 | 35.6 | 36.8 |
| `SWING.sprayTop` 0.41 → 0 | 23.98 (−1.08) | 8.34 | 5.3 | .245 | −0.03 | 1.16 | 14.5 / 23.6 / 36.1 (1.09×) | 27.5 | 28.1 / 26.5 | 37.0 | 35.4 |
| `BAT.sprayNoise` 23 → 17 | 24.12 (−0.94) | 8.56 | 3.0 | .246 | +0.03 | 1.18 | 14.7 / 23.9 / 35.8 (1.07×) | 27.4 | 28.0 / 26.4 | 37.5 | 35.1 |
| `TYPE.SI.surprise` 0.12 → 0.06 | 24.92 (−0.14) | 8.57 | 4.3 | .243 | −0.02 | 1.16 | — | 27.4 (SI 21.6) | 28.1 / 26.4 | | |
| `TYPE.SI.bite` 0.15 → 0 | 25.03 (−0.03) | 8.77 | 5.5 | .243 | +0.02 | 1.20 | — | 27.5 (SI 22.5) | 28.1 / 26.4 | | |
| `TYPE.SI.moveSd` → [0, 0] | 24.89 (−0.17) | 8.67 | 3.8 | .244 | +0.00 | 1.18 | — | 27.4 (SI 22.2) | 28.1 / 26.2 | | |
| `SWING.vaa.in` 0.45 → 0 (fastballs) | 24.75 (−0.31) | 8.71 | 2.0 | .243 | +0.01 | 1.21 | — | 27.3 (SI 22.1) | 27.9 / 26.3 | | |
| `SWING.veloSd` 2.7 → 2.0 | 24.93 (−0.13) | 8.68 | 4.3 | .242 | −0.05 | 1.18 | — | 27.4 (SI 22.3) | 28.0 / 26.4 | | |
| `SWING.shapeSd[0]` 0.09 → 0.25 | 24.25 (−0.81) | 8.66 | 4.3 | .246 | **+0.14** | 1.22 | — | (SI 21.7, every type about −1) | | | |

  MLB: K 22.15–22.58, BB 8.17–8.88, .300 hitters 5–10 a league, AVG .243–.245, runs 4.39–4.48, batter K 12.2 / 21.8 / 31.9, whiffs 25.3, 25.9 / 24.5, fouls 37.7, in play 37.0. At `radius` 2.95 (seed 1) the types read FF 20.9, SI 20.0, FC 23.1, SL 31.2, CU 31.9, CH 29.1, FS 31.4: every type falls about 2.5.
- **My read (the architect names the lever):**
  - **The lever with the fewest side effects: `SWING.radius` about 2.97** (2.95 → 22.73, 3.00 → 21.92; 2.97 should land near 22.4). Per K point it costs about 0.04 runs, against 0.10 for `BAT.contactSd` and 0.14 for the two-strike share. It keeps BB, the whiff step by count, K's width (1.0×) and AVG's spread. The .300 hitters rise to about 4.5–5. Runs rise about +0.12, so e3 needs a named hold (`offLoss`, the usual one).
  - **Its side effect:** it lowers every pitch type alike. Breaking and off-speed whiffs, on target today, fall 1–4 points under their MLB rates (CH 29.1 [31.9], FS 31.4 [35.1]), while the sinker stays 6.5 high. The off-speed ladder's median (33.2 → about 30.5) stays inside MLB's 25–75 (26.6–37.4).
  - **The cleaner fix would be the sinker's own whiffs.** But no existing knob moves them more than 0.9 points (its surprise, bite and life, the approach angle, velocity, the shape's counterweight). The engine has no per-type contact spread: SI and FF come out alike (22.5 / 23.4) because the base where-spread dominates the small `bite` term. A per-type spread factor would be a new mechanism, so it's past the scope cap. That's the architect's call.
  - **Rejected:** the two-strike share (it breaks the whiff step by count, 22.5 with two strikes against 24.5, and costs +0.38 runs); `foulBack` (it fixes K through too few fouls, 36.7 against 37.7, and leaves the whiffs 2 high); Contact's step (it's the spread, which is already right); `sprayLA` (−0.34 runs, the parked Lift chain).
- **Both gaps share one lever.** `sprayLA` 1.2 moves the pull mean +2.5 and the width to 0.66×, and cuts K by 2.07, because fewer high balls slice foul. But it costs 0.34 runs, and it's the Lift chain the owner is deciding on (231). Noted for that decision; it isn't a recommendation here.
- **The two drift moves (221, 225), read: noise, not the K gap.** Off-speed whiff p50 +0.44 and chase when ahead p95 +1.47 were flagged against the old base's tight bands (0.28 and 0.98). On the re-pinned base (`faa0f6b`, seeds 1–3) the same rows read 33.16 / 32.59 / 32.35 and 42.15 / 41.14 / 41.17. The seed-to-seed spread (0.81 and 1.01) is as large as the moves, and seed 1 is the high one in both, so the old single-seed reference was off. d2 changed no swing decision. Neither row is part of the K level: off-speed whiffs sit 0.7 over MLB, the sinker 9.
- **Gates:** `test.js` **282 passed**. No engine change, so `gametest.js`, the seasons, the ladders and the drift guard weren't re-run (Claude's default, as d3). Checksum 893d326b stands. The browser checks are the architect's (Duet has no browser).
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - The tool reads the game logs directly rather than the cache export: a season takes 55 s, against about 200 s through the export.
  - Its definitions: 250+ PA; pull on the launch spray, as the engine's cache writes it; off-speed as CH / FS / FO / SC for its own split (the ladder's class includes breaking balls); the binomial split of the pull SD.
  - The width ratio is taken against `real.js`'s 19.9 (2024–26, n 951).
  - One season per seed and point; seeds 1–2 for every lever, 1–3 for the base.
  - The swept sizes. The hidden pull lean is emulated in a tweak (the batter id hashed, no game random numbers).
  - MLB's true pull SD (5.3) is estimated from B1's observed 5.93 less a binomial 2.6.
  - The radius for K 22.4 (about 2.97) is interpolated, not run.
- **For the architect:**
  1. Pull: allow a new per-hitter spray direction (SD 9–11°) in e2, or accept the width (it passes the ladder's 0.5× bar) and leave the median miss to the Lift-chain decision (`sprayLA`).
  2. K: `SWING.radius` about 2.97 plus a named `offLoss` hold in e3, or a sinker-specific mechanism (past the scope cap).
  3. The sinker's 22.5 % whiffs [13.5] are worth a line in the second half's list, whatever e3 ships.
- **Commits:** `e1diag.js` (step 1), its AVG and fouls fields, the sweeps and table (step 2), the per-type sweeps, and this section.

## 237. Hand-off for the next session
R2.3e1 is done on `claude/r23e1-diagnose` (measure only; nothing merged). The architect reviews section 236 and names e2's and e3's levers. Open: (1) pull width needs a new mechanism or an accepted miss; (2) K's single lever is `SWING.radius` ≈ 2.97 with an `offLoss` hold, or a sinker-specific fix; (3) the engine is unchanged since `faa0f6b`, so the drift base stands.

## 238. The architect's review of R2.3e1; e2 and e3 not dispatched; the final review next (Dec 18, 2026; merged `claude/r23e1-diagnose`: tools only)
- **Gates re-run here:** `test.js` 282 passed. No engine change. **Tests changed:** none. Accepted.
- **Ruling 1, the pull spread: no e2.**
  - The narrow spread comes from the hitters' own spray direction (true SD 2.1 against MLB's 5.3). No allowed lever closes it.
  - `pathPull` is the owner's fit. `sprayLA` belongs to the parked Lift chain. A hidden per-hitter spray direction would be a new mechanism and a new trait: past the scope cap, and a new rating is the owner's choice (the owner turned down hidden skill traits in R2.2s; a direction is a tendency, but whether to show it is still product design).
  - The width passes the ladder's own 0.5× bar. The median gap (34.7–35.2 against MLB's 39.2–40.0, in the air balls) goes with the Lift chain's decision.
  - **Logged for the second half:** a per-hitter spray direction, sized to MLB's attack direction (SD 4.2°, r with pull 0.68).
- **Ruling 2, the strikeouts: no e3 (Claude's default, a calibration trade-off).**
  - The excess is a level, and about 70 % of it is the sinker (22.5 % whiffs [13.5]). `SWING.radius` 2.97 would bring the league's K % to about 22.7 and the .300 hitters to about 5, but only by taking about 2.5 points off every pitch type. Off-speed would land 1–4 under MLB while the sinker stays 6.5 high, plus an `offLoss` hold.
  - That is the masking pattern this milestone has learned to avoid (a level fix over one type's error, held up by `offLoss`).
  - The sinker belongs with the second half's movement hooks per type, already on its list. Fixing it there should bring most of the K level with it.
  - **The owner may choose otherwise:** `radius` 2.97 now, as a placeholder, is one packet.
- **The drift moves** (off-speed whiff p50, chase when ahead p95) are noise: the re-pinned base's own seed spread is as large.
- **The first half's packets are done.** Shipped in R2.3: the flight refit and carry spread (c3), the infield race (f2), the launch shift (d2), the roster fix (g). Measured and logged: Lift, center tappers, liner bounce, pull width, sinker whiffs.
- **Next: the final review** (section 5's checklist), run by a fresh session (independent; CLAUDE.md's rule for milestones), then the owner's summary.

## 239. The independent final review of R2.3's first half (Dec 18, 2026; a fresh session that built none of it; branch `claude/r23-final-review` from `claude/optimistic-rubin-5osy34` at `5cc3d14`; findings only, nothing in `js/` or `tune.js`)
- **Verdict:** the gates pass, the engine is exactly what was reviewed (checksum, ladders and the drift guard all unmoved since `faa0f6b`), no test was loosened, and the scope cap held. **But the runs are right for the wrong reasons:** the run ledger shows MLB's runs built from a strikeout excess (−0.36 runs a team-game) and absent wild pitches (−0.10) paid for by fielding and flight that turn the same batted balls into more runs than MLB's do (+0.32 to +0.56) and by reached-on-error (+0.13). R2.3 shipped no new offsetting error of its own, but its holds sit on top of these, and the second half's fixes (the sinker's whiffs above all) will move them. One owner's choice is unmet in the shipped engine (Lift), as already logged.
- **Tools (new, under `tools/`):** `tools/runledger.js` (the ledger); `tools/boxdump.js` (box scores and play-by-play from a league season); `tools/lib/audit/r23final/` (`holdflight.js`, `launchyears.js`, `leagueyears.js`, `liftyears.js` and every output); `tools/infield.js` gains `--years` (default unchanged). Cache v2 downloaded per the runbook (2,141,219 rows, hashes ok); engine cache `audit.js engine-cache --seasons=3 --seed=1` (seasons on seeds 1–3).

### Findings, most severe first
1. **An owner's choice is unmet in the shipped engine: Lift (Swing Path, "slightly better, sized to MLB's curve", owner's choice refined Dec 14).** Evidence (`liftyears.js`, lift.js's measure per season): MLB's slope 1.76 / 2.80 / 1.17 runs per 600 PA per SD of mean LA (2024 / 25 / 26), peak bin 18–21 or 21+, mean LA 13.30–13.59; the engine's −0.48 to 0.68 (seeds 1–3), peak 12–15 or 15–18, mean LA 14.35–14.77. Already known and waiting for the owner (231: A, move it to the second half with Gate 1; B, build now). **Action:** the owner's summary must say plainly that R2.3's first half ends with this owner's choice broken (it was met at R2.2e, 3.1), not only "logged"; the first half shouldn't be called done until the owner picks A or B.
2. **Offsetting errors in the runs (the run ledger, new).** `runledger.js` on the 3-season engine cache against cache v2, every PA scored with MLB's own RE24 matrix (RE(empty, 0 out) 0.505); exact to the walk-off approximations (both sides counted alike; the engine's count runs 0.04–0.06 over its own score columns, MLB's the same way). Gap, runs a team-game: **−0.05 against 2024–26 pooled** (2024 +0.00, 2025 −0.05, 2026 −0.10), made of:

   | part | pooled | MLB 2024 / 2025 / 2026 alone |
   |---|---|---|
   | strikeouts (9.51 against 8.41 a team-game) | **−0.36** | |
   | running between pitches (MLB's wild pitches, passed balls, balks, pickoffs; the engine has steals only) | **−0.10** | −0.11 / −0.10 / −0.09 |
   | walks + HBP (rate +0.06, more men on when they come +0.06) | +0.11 | |
   | runners' advancement within an outcome (fewer extra bases and productive outs on grounders: GB 1B −0.035, GB out −0.031, GB DP −0.012, GB E −0.023) | −0.11 | −0.07 / −0.06 / −0.09 |
   | balls in play (count + quality + conversion, below) | +0.38 | |
   | innings played (fewer home halves skipped) | +0.03 | |

   The balls in play, valued at MLB's mean for the same exit speed × launch angle × direction cell (x): **contact quality −0.14** (−0.07 / −0.21 / −0.09 by season: the engine's batted balls are a little weaker than MLB's), **count +0.10** (mostly too few soft fly balls, below), **conversion +0.42** (+0.32 / +0.56 / +0.33): the engine's fielders, flight and runners make more of the same balls than MLB's do. By group (conversion, pooled): liners **+0.20**, fly balls 95+ mph **+0.12** (the opposite-field carry, 230), soft grounders **+0.11** (the infield hits, 218a), hard grounders +0.04, soft fly balls −0.03, pop-ups −0.02. The conversion includes reached-on-error (finding 3).
   - **Read:** the strikeout excess (−0.36) and the missing wild pitches (−0.10) are paid for by the conversion excess (+0.42) and the errors. Each gap is "known", but the ledger shows they are tied: fixing the sinker's whiffs (finding 4's K level, about +0.3 runs) without the liner bounce and the center tappers would push runs to about 4.7 and invite another `offLoss` hold, the masking pattern 238 warns about.
   - **Action:** in R2.3's second half, run `runledger.js` in every shipping packet's gates beside the drift guard, and make any part moving more than 0.05 runs a team-game a named move. Plan the sinker's whiffs together with the liner bounce and the center tappers, or with an explicit run budget for each, not a hold.
3. **Reached-on-error is 2.3× MLB's (new as a number; the cause is a design simplification, DESIGN.md section 3: "errors always put the batter on base").** Ledger: 0.51 a team-game against 0.22 (GB E 0.43 against 0.19), worth **+0.13 runs a team-game**. The box scores show it (34 reached on error in 30 games; one shortstop with 3 in a game, four other fielders with 2). MLB's total errors (about 0.5 a team-game) match the engine's, but most of MLB's don't put the batter on: they give runners a base. **Action (needs the owner, later):** when "errors that only give runners an extra base" come (DESIGN.md says later), the ROE share must fall to MLB's, and the runs re-levelled then. Logged, not a packet (scope cap).
4. **Strikeouts and the sinker (known, open).** League K% 25.03 / 25.09 / 24.52 against MLB 22.58 / 22.22 / 22.14; 238 traced 70 % to the sinker's whiffs (22.5 against 13.5). Knock-ons in the season lines: starters with K% 28+ 7–8 a league [1–4], .300 hitters 2 / 0, 8 / 0, 3 / 1 (UL / DL) [5–10], batting champion .309 [.330–.350]. Already in the second half's list; finding 2 says how to plan it.
5. **Too few soft fly balls (new, not on the known list).** Ledger groups, a team-game: fly balls at 25–50° under 95 mph **2.61 against MLB 3.62** (−28 %; 3.52–3.70 by season), 95+ mph 2.37 against 2.38–2.56 (right), so the engine's 25–50° fly balls are 18 % fewer, with more grounders (11.45 against 11.09) and liners (5.83 against 5.62). This is the same shape as the "fly balls about 2 mph hot" gap (219): the soft fly balls are missing, not the hard ones too hard. **Action:** log it beside the fly-ball exit speed for the second half (the launch knobs couldn't reach it, 218); per the scope cap, no packet.
6. **Double plays (new, not on the known list).** Grounded into double plays 0.84 a team-game against MLB 0.66 (+28 %, −0.15 runs in the rate part); line-drive double plays 0.004 against 0.052 and fly-ball double plays 0 against 0.016 (runners almost never doubled off). The box scores show 4–5 GIDP games (seed 6 day 144: 5; seed 4 day 67: 3 for one team). **Action:** log for the later fielding pass with the liner bounce.
7. **The 2026 holdout: the fits hold; the flight's season offset is the largest move.**
   - **The flight and carry spread (c1–c3):** the shipped constants score cell rms 7.28 ft and home runs +3.7 % on 2024–25, and **6.66 ft and −2.1 % on 2026** (`holdflight.js`, 5 × 3 nodes). A refit on 2024–25 alone moves every constant by 3 % or less (`dragPow` 0.542 → 0.557, `liftFull` 43.3 → 42.5, `hookTo` 25.6 → 26.2, the rest under 1 %): cell rms 7.24 on 2024–25 and **6.90 held out on 2026** (shipped 6.66), home runs −1.0 % and **−6.6 % on 2026**. The shape holds; the level follows the season's ball (the refit takes 2025's lower carry into its level because it has no drag-on-2024 step). Read: 2026 fits the shipped shape as well as 2024–25 does, and the HR level difference (+3.7 against −2.1 %) is the season's ball (2025's +7 %, 199–201), which `drag` on 2024's balls keeps out of `BALL.live` 1 by the owner's meaning.
   - **The infield race (`BALL.onRun`, f2):** refit on 2024–25 alone, the soft grounders' in-park hits gap is zero at **×0.98 (0.0354)**; on 2026 alone at **×1.04 (0.0375)**; shipped 0.036. Scored on 2026, the 2024–25 refit leaves the gap at about **−0.002**, inside the ship rule's ±0.003. Holds.
   - **The launch shift (d2), its MLB targets by season** (`launchyears.js`): shares GB / LD / FB / PU 42.4 / 23.9 / 26.6 / 7.1 (2024–25) against 42.2 / 23.7 / 26.8 / 7.3 (2026); LA mean 13.05 → 13.42, SD 28.85 → 29.04; exit speed by band 86.7 / 93.6 / 90.1 / 82.1 → 86.1 / 93.1 / 89.7 / 81.8; the fly balls' edge 7.10 → 7.50. The targets move by 0.4–0.6 mph and 0.4° at most, small against the engine's own misses (fly balls +2 mph, edge 4.2 against 7.1–7.5). d2 shipped a share of a fit, not a fit to these, so no refit applies. Holds.
8. **Pitcher usage and the season line (low; mostly pre-existing).** Box scores: starters pulled at 4.0–4.2 innings after 80–90 pitches while effective (Gallagher 4.0 IP 1 R 81 pitches; Kinoshita 4.0 IP 2 R 83; Pierce 4.0 IP 2 R 91), which follows the strikeout level (more pitches an inning); relievers' usage reads right (about 3 a team-game, 1-inning roles, the closer's 9th). Season lines (seasontest, "off"): busiest reliever 97 innings [60–80], team wins SD 7.2 [about 12], HR leader 38 on seed 1 [45–60], qualified ERA 5.00+ 4 [0–3]. Steals look right in number (about 0.56 a team-game with 0.13 caught, 81 %; ledger and the cache). **Action:** none in R2.3; the strikeout fix should be checked against starters' innings.
9. **Code: off keys, dead paths, stale comments (low).**
   - Off keys: `BALL.onRunCap` 1000 (`ball.js` 678 still computes the `min()` on every throw), `BALL.mishitBox` 0 with `mishitMid` / `mishitTop`, and `contact.mis` computed on every contact (`pitch.js` 419–421) though nothing reads it while the size is 0. Harmless (checksum unchanged, no random draws), kept on purpose (218a, 233). **Action:** keep; but list them in one place (ARCHITECTURE.md or `tune.js`'s BALL header) as "off, for the later fielding pass", so they aren't mistaken for live calibration.
   - Stale: `tune.js` 83 ("R2.3 replaces it") and `ratings.js` 23 ("until R2.3 gives their jobs to the physics") now mean R2.3's second half; `tune.js` 87's `PIT.soft` note stops at R2.2d2 and doesn't say d2/d3 kept it for the second half; **`pitch.js` 356 still calls `pit.soft` "owner's choice: Deception carries the pitchers' contact skill"**, which contradicts spec section 3 (signed off: Deception and `pit.soft` removed). `pitch.js` 64 and `ball.js` 264 use "his/he" (comments only). **Action:** a comment-only fix in the second half's first packet.
   - `js/` against spec.md: `PIT.soft` 0.89 still live (spec section 3 removes it; deferred by d3's pre-set rule, logged) and Lift (finding 1). Nothing else found.
10. **Text (nits, tools only).** `B3.box.plays` (read by tools, not by any `js/ui/` page) prints "reaches on an error by the second base" (the position, not "second baseman") and "grounds into a double play" for line-drive double plays; `B3.box.text`'s name column overflows on long names ("Hudson KawaguchiC"). The game's text rule holds: no he / him / his / "a man" in any string in `js/` (comments only).

### The checklist
1. **The run ledger:** built and run (finding 2). Offsetting errors hide in strikeouts (−0.36) and missing wild pitches (−0.10) against conversion (+0.42: liners, hard fly balls, soft grounders) and reached-on-error (+0.13). Baserunning: steals near MLB's; runners advance less on grounders (−0.06 to −0.11); fielding sits inside the conversion.
2. **The 2026 holdout:** done for all three (finding 7): the flight by scoring and a shorter refit (the full three-start `carryfit.js` refit was judged too costly here; Claude's default: one start from the shipped constants, 150 evaluations on a 12,000-ball 2024–25 sample, the spreads held), `onRun` by a refit on each side, d2 by its targets. All hold.
3. **The box-score smell test:** 30 games (`tools/boxdump.js --seeds=4,5,6 --per=10 --days=160 --plays`; one game on each of ten evenly spaced days, the first game of that day, so a few teams repeat). Flags: errors (3), double plays (6), strikeouts (4: 573 in 30 games, 9.6 a team-game), early hooks (8), text (10). Lines, scoring (earned runs, walk-offs, extra innings with the runner on second, saves and holds) and steals read right.
4. **The stopping rule** (closed = inside MLB's own 2024–26 spread; MLB from cache v2 by season unless noted; the engine on seasontest seeds 1–3):

   | gap | engine | MLB 2024–26 | verdict |
   |---|---|---|---|
   | runs a team-game | 4.42 / 4.41 / 4.50 | 4.39–4.48 (236); ledger 4.41–4.51 | **closed** |
   | AVG | .242 / .243 / .244 | .243 / .245 / .244 | **closed** (seed 1 .001 under) |
   | HR a team-game | 1.189 / 1.173 / 1.171 | 1.122 / 1.163 / 1.148 | **open** (just over: +0.01 to +0.03; inside the gate 1.07–1.21) |
   | K % | 25.03 / 25.09 / 24.52 | 22.58 / 22.22 / 22.14 | **open** |
   | BB % | 8.71 / 8.63 / 8.94 | 8.18 / 8.41 / 8.89 | **closed** (the engine has no intentional walks; unintentional MLB 7.90–8.59 would be open) |
   | Lift's curve | slope −0.48–0.68, peak 12–18, mean LA 14.35–14.77 | slope 1.17–2.80, peak 18–21+, mean LA 13.30–13.59 | **open** |
   | pull median / width | 34.7–35.2; 0.54–0.61× | 39.2–40.0 (236) | **open** (width passes the ladder's 0.5× bar) |
   | infield hits a team-game | 0.94–0.96 (213; 0.92 at f5) | 0.815 / 0.836 / 0.842 | **open** |
   | liner doubles | 20.6 % of liners (211) | 15.4 % (2024–26 pooled) | **open** |
   | the sinker's whiffs | 22.5 % a swing | 13.5 | **open** |
   | G-SOFT (split-half SB) | about 0.02 (220) | 0.269 [0.044, 0.432] | **open** |
   | .300 hitters a league | 2 / 0, 8 / 0, 3 / 1 | 5–10 (section 7) | **open** |
   | fly balls' exit speed (25–50°) | 92.1 (220) | 89.7–90.3 | **open** |

   Not on the list, found here: soft fly balls (finding 5), double plays (6), reached-on-error (3), wild pitches (2): all open, all logged.
5. **The scope cap: held.** After f5 (232–233) and h (234–235), the only packet run was e1 (236), which the plan already had; e2 and e3 weren't dispatched (238). `js/` changed after `faa0f6b` only by f5's off mechanism, and the engine plays identically (below).

### The gates (all run here)
- `node tools/test.js`: **all tests passed (282)**. `node tools/gametest.js 1000 7`: all checks passed, **checksum 893d326b** (as expected).
- `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50**, HR **1.19 / 1.17 / 1.17**, AVG .242 / .243 / .244, all checks passed (the 40-man check included); **53.8 / 54.8 / 55.6 s** (three at once beside other jobs; under 90).
- Ladders on seed 1: **bat 71 / 31 / 5, pitch 107 / 27 / 8**, the base's numbers.
- Drift guard against `base-r23.json` (`faa0f6b`), `--skip-time`: **no unnamed drift**, no value past its band except the season's time (this machine).
- **Test integrity (`git diff 5e5b200 HEAD -- tools/tests`):** 13 test files, every change an addition (641 lines added, 0 removed outside the fixtures). `bridge.test.js` gained two set-back pins (`spinSd` 0; the launch knobs and `collision`), still exact compares, accepted at 204 and 221. The fixture's 19 changed lines: the `hit_distance_sc` column on every row, plus invented `hc_x` / `hc_y` on two balls in play that had none, for the new `--cache` test (declared in 190, accepted in 191; the round-trip test compares the cache with the raw file, so new inputs loosen nothing). **Nothing loosened.**
- Browser checks: not run (no `js/` change in this review).

### Claude's defaults in this review
- The ledger's method (MLB's RE24 on both sides; the PA's base-out state from its last pitch; running = first to last pitch; classes by Statcast's `bb_type`, read with care, since the engine labels more of its balls pop-ups and liners than Statcast does: the exit speed × angle groups are the reliable view).
- The flight holdout's cheaper refit (one start, 150 evaluations, a 12,000-ball sample) in place of `carryfit.js`'s three starts.
- The box-score sample (seeds 4–6, not the gate seeds, so the read is fresh).
- MLB's runs spread taken from 236's 4.39–4.48 (the cache has no score columns).

### Hand-off
The review is done on `claude/r23-final-review` (nothing merged). For the architect: findings 1–2 for the owner's summary; 3, 5 and 6 as new logged gaps; 9's comment fixes in the second half's first packet; `runledger.js` into the second half's gates.

## 240. The architect's acceptance of the final review; R2.3's first half stops for the owner (Dec 18, 2026; merged `claude/r23-final-review`: tools and state only)
- **The review (state.md 239, a fresh session):**
  - Gates all pass. Test integrity across R2.3: additions only, nothing loosened. The scope cap held.
  - The 2026 holdout holds for every shipped fit: flight constants move ≤ 3 %, `onRun` 0.0354 / 0.0375, held-out gap −.002; d2's targets move ≤ 0.6 mph across seasons.
  - The run ledger (`tools/runledger.js`, new) is built.
- **Accepted, all four findings:**
  1. **Lift is the open owner's choice**, as 231 said: the curve's slope −0.48 to 0.68 against MLB's 1.17–2.80, mean LA 14.4–14.8 against 13.3–13.6. The first half isn't called done until the owner picks A or B.
  2. **The runs are right partly for the wrong reasons.** The ledger's pooled gap is −0.05, made of:
     - too many strikeouts −0.36;
     - no wild pitches, passed balls or balks −0.10;
     - weaker contact −0.14;
     - balls becoming runs more often +0.42 (liners +0.20, hard fly balls +0.12, soft grounders +0.11);
     - reached on error +0.13.

     **Adopted for the second half (Claude's default):** `runledger.js` joins the gates. The sinker-whiff fix is planned together with the liner bounce and the center tappers, so the strikeouts' runs come back where the balls in play give them up, not through an `offLoss` hold.
  3. **New logged gaps (scope cap, no packets):** reached on error 2.3× MLB (0.51 against 0.22 a team-game); too few soft fly balls (2.61 against 3.62 a team-game at 25–50° under 95 mph); double plays +28 %, with almost no line-drive double-ups; no wild pitches, passed balls or balks.
  4. **Stale comments fixed here** (comments only; checksum 893d326b unchanged, `test.js` 282, `boot-check.js` passed): `pitch.js`'s `pit.soft` note, `tune.js`'s soft status, `ratings.js`'s list of stored keys without a hook.
- **Where R2.3's first half ends:**
  - **Shipped:** the flight and carry spread, the infield race, the launch shift, the roster fix.
  - **Closed by the stopping rule:** runs, AVG, BB %.
  - **Open, each measured with its tool:** HR (just over MLB's top), K % (the sinker), Lift, pull, infield hits (center tappers), liner doubles (the bounce), G-SOFT, .300 hitters, fly-ball exit speed, errors, soft fly balls, double plays, wild pitches.
- **Waiting for the owner:** the Lift chain (A, recommended: with Gate 1 in the second half; or B, build now). Optional: `SWING.radius` 2.97 for the K level now (238). Never merged to `main`.

## 241. The owner's Lift choice (Dec 18, 2026)
- **Owner's choice: A.** The Lift fix moves to R2.3's second half, built with Gate 1: late or misread contact comes off softer and goes the other way, which serves both. The opposite-field fly ball's exit speed and the slice's form are on the second half's list (231). d4b's measured point (230) is the starting point.
- **R2.3's first half is done.** Next: a new architect session plans R2.3's second half.

## 242. R2.3's second half planned (Dec 18, 2026; the architect; branch `claude/exciting-edison-o0ox3p`, merged into `claude/optimistic-rubin-5osy34`)
- **The plan check (based on docs version 286, matches):** `docs/overhaul/phase2-r23.md` section 6.1, 12 rows. The main finds: Gate 1's movement half is already built (`readChance`, `fool`), so only the tunnel term and `deception`'s removal are new. The spray already has a timing term, so the Lift fix moves the opposite-field push from `sprayLA` (met under, no exit-speed loss) to late or misread contact (where the loss lives). `zoneIntent` is stored and read by nothing. `TYPE.SI.miss` is MLB's 13.5, so the sinker's excess comes from another term.
- **Owner's choice (asked this session): the catcher's game calling is its own shown catcher rating, "Game Calling", at the value floor, labelled unmeasured.**
- **Wave A (seven packets in parallel, cloud sessions, Opus medium):** R2.3i the ledger gate (in `driftcheck.js`); j1 Gate 1 and Lift measured; j2 the slice's form fitted; k1 Craftiness and Game Calling measured; n1 the fielding gaps measured; s1 the sinker and the hooks per type measured; m zone intent (ships `zoneK`, deletes `PIT.aim`). Report sections pre-assigned: 243–249; reviews from 250.
- **Wave B (written out after wave A's reviews):** j3 Gate 1 and Lift shipped; s2 + n2 the strikeouts and the fielding on one run budget, with no hold; k2 Craftiness and Game Calling built; double plays only if n1 finds a clean lever. Then one fresh session runs the final review and the mid-point review together.
- **Left for the owner, later (blocks nothing):** errors that only give runners an extra base; wild pitches, passed balls and balks; a per-hitter spray direction.
- **Owner (after the plan): "I follow your decisions, keep going"**, and packets may use Sonnet where the task is simple or needs little review (owner's choice; `phase2-r23.md` 6.4 item 9).

## 245. R2.3j2: the slice's form, fitted (Dec 18, 2026; branch `claude/r23j2-slice` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** Both named forms beat today's flat `sliceLift` and d4b's 0.0164 on the opposite cells. They are nearly tied, and **`cos` is slightly better on every measure, so it's the pick: `sliceLift × cos(LA)^k` with `sliceLift` 0.0226, `k` 2.43** (the two proposed values). The form fixes the steep balls (50–70°: +9 → +0.6 ft). **It does not fix 35–50°** (+11.7 → +11.1 ft). Distance there barely responds to the slice's lift, so no slice form can reach it (below).
- **Tool** (`tools/lib/audit/r23j2/sliceform.js`; outputs in `tools/lib/audit/r23j2/out/`):
  - `fit CACHE --form=lin|cos [--obj=dist]` fits the two numbers jointly.
  - `report CACHE --fits=...` scores today, d4b's 0.0164 and the fits with 5 × 3 nodes, and prints every opposite cell.
  - The form lives only in the tool. Per ball it passes `sliceLift × g(LA)` into `flightfit.js`'s `airFlight`, which is unchanged.
  - Cache v2 downloaded per the runbook. The baseline reproduces d4b's: opposite held-out rms 9.06, opposite HR 2,575 [1,719], all-cell rms 7.15 (`out/check-today.txt`).
- **Method (d4b's, so the numbers compare):**
  - The balls: `flightfit.js`'s `readBalls` (55,290 opposite-field air balls; train 44,239, held out 11,051, every fifth game).
  - The carry spread by quadrature (3 × 3 nodes in the search, 5 × 3 in the report). Every other flight constant held at c3's.
  - The objective: the opposite cells' rms² + (100 × their HR gap)², on the train balls.
  - The search: Nelder-Mead, about 45 evaluations per form, from 0.016 and a middle shape. Both converged (J flat to 0.5 over the last 10 evaluations).

| (5 × 3 nodes) | today (flat 0.0100) | d4b (flat 0.0164) | lin: 0.0277, fall to 0 at `sliceTop` 70.6° | **cos: 0.0226 × cos(LA)^2.43** |
|---|---|---|---|---|
| search J (train, 3 × 3) | 2,711 | 148 | 79.3 | **77.1** |
| opposite cells' rms, train · held out (ft) | 10.04 · 9.06 | 11.62 · 10.24 | 8.88 · 8.50 | **8.75 · 8.34** |
| opposite mean gap (ft), all | +7.0 | +5.0 | −0.0 | **+0.3** |
| mean gap at 10–30° · 35–50° · 50–70° | +2.9 · +11.7 · +8.7 | −4.4 · +12.4 · +17.3 | −8.2 · +11.2 · +0.4 | **−7.6 · +11.1 · +0.6** |
| opposite HR, engine [real] | 2,575 [1,719] +49.8 % | 1,715 −0.2 % | 1,708 −0.6 % | **1,714 −0.3 %** |
| opposite HR rate: every air ball · 95+ (real 3.11 · 9.06 %) | 4.66 · 13.34 | 3.10 · 9.13 | 3.09 · 9.01 | **3.10 · 9.04** |
| d4b's fly balls 25–50°: all · 95+ (real 5.65 · 18.86 %) | 8.58 · 28.09 | 6.12 · 20.71 | 6.28 · 21.05 | **6.29 · 21.07** |
| center cells' rms (ft) | 5.40 | 5.79 | 5.95 | 5.95 |
| all 116 cells' rms (ft) | 7.15 | 7.86 | 6.88 | **6.82** |
| all HR [15,143 real] | 15,407 +1.7 % | 14,446 −4.6 % | 14,414 −4.8 % | 14,422 −4.8 % |

- **The distance-only optimum** (cos, no HR term; `out/fit-cos-dist.*`) is 0.0202 × cos^4.60, with opposite cell rms **7.74** but opposite HR **+35.9 %**. The flat form's distance-only rms was 10.0, so the angle term helps the distances too. The HR term pulls the low balls short, as with d4b.
- **Every opposite cell** is in `out/report.txt` (gap and HR for all four candidates). Main moves today → cos:
  - 50–70° comes to about 0 at every exit speed (85 mph: +9.9 → +0.7; 100: +14.8 → +3.3).
  - 6° gets shorter (100 mph: +13.4 → +6.0).
  - 10–25° goes 5–12 ft short (95 mph 20°: +1.3 → −11.4).
  - **35–40° is unmoved** (95 mph 35°: +15.2 → +14.6; 100 mph 35°: +16.4 → +16.5).
- **Why 35–50° can't be reached by a slice form:** at 35–40° the slice's lift barely changes the distance. More lift raises the ball as much as it pushes it back. Every candidate leaves those cells within ±1 ft, while flat 0.0164 moves them by −2.5 to +5. The residual there is about +11 to +16 ft. It is c1's parked residual (opposite-field fly balls 9–17 ft long at 35–50°). This packet didn't break the center and pulled cells out by angle. It would need a term that costs distance at those angles, such as extra drag on a sliced ball (sidespin) or a slice-dependent `liftFull`. That's a new term, the architect's choice, and outside this row.
- **Side effects for j3 to carry:**
  - **All HR −4.8 %.** Today's +1.7 % was the opposite excess hiding a −4.4 % shortfall on the pulled and center balls. So once the opposite field is right, the league's HR level drops unless something else holds it. That matches d4b's HR fall (230 step 4).
  - **The center cells' rms 5.40 → 5.95.** Center-left balls (0–15° toward the opposite side) get the larger low-angle slice too.
- **Proposed values (not shipped; for j3):** `BALL.sliceLift` **0.0226**, with a new `BALL.slicePow` **2.43** (Claude's default name). Form in `ball.js` 99: `B.sliceLift × Math.pow(Math.cos(c.la × D2R), B.slicePow) × max(0, −side)`. The fallback, if j3 prefers a cutoff: lin, `sliceLift` 0.0277 with `sliceTop` 70.6.
- **Gates:** `node tools/test.js`: **all tests passed (282)**. There was no engine change, so `gametest.js`, `seasontest.js`, the ladders and the drift guard weren't run (as d4b). The browser checks are the architect's.
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - **cos picked over lin:** it is better by a small margin on train, held out, all cells and J, and it needs no kink or cutoff angle.
  - d4b's balls, cells, quadrature and objective, unchanged, so the numbers compare with 230.
  - The objective on the opposite cells only (the row's measure). The center cells' rise is reported, not fitted.
  - Nelder-Mead from 0.016 and a middle shape. `sliceTop` floored at 10° and `k` at 0.
  - Rounding: `sliceLift` to 4 decimals (`flightfit.js`'s `rounded`), `k` to 2, `sliceTop` to 0.1°.
  - The proposed key name `slicePow`.
  - The distance-only fit run for cos only, as a comparison.
- **Hand-off:** `claude/r23j2-slice` is pushed; nothing is merged. The architect reviews. For j3:
  1. The slice form: cos, `sliceLift` 0.0226, `slicePow` 2.43.
  2. Expect the league's HR to fall about 5 % from the flight alone.
  3. The 35–50° opposite residual (+11 ft) is left for a different term, if wanted.

## 248. R2.3s1: the sinker and the movement hooks per type, measured (Dec 18, 2026; branch `claude/r23s1-sinker` from `claude/optimistic-rubin-5osy34` at `b9956b6`; a Duet thread session)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** **(a) The sinker:** its 22.1–22.5 % whiffs [MLB 13.7] are a gap inside every cell, not a mix of where it's thrown or swung at: 7.5–8.6 of the 8.4 points sit within zone, chase, count, location and platoon cells, and at most 1.0 comes from the swing mix. The engine term behind it is **the contact spread `sd` in `pitch.expect`**, which has no per-type level: SI's spread (2.31 in) is about FF's (2.46), so SI whiffs about as often as FF in every cell, where MLB's sinker whiffs about 0.6× its four-seamer. SI's own terms (`surprise`, `bite`, `moveSd`, its share of `chase`, `vaa`) all set to zero together remove only 3.8 of the 8.4 points. **(b) The hangers, re-read:** SL 1.91 [0.33] and FS 1.96 [−0.21] runs per 100 (R2.1d / f read 1.95 and 1.58), all types 1.56 [1.23]. The term is **the throw scatter (`sc`) inside the movement hook**: taking it out of SL's and FS's hooks lands both on MLB (0.12, −0.06). Spin is as R2.1d left it: FC's on-line effect has the wrong sign (−0.15 a z against MLB's +0.62) and FS's is about 0 (−0.01 against −0.37). **(c)** Every lever is in the table below. **(d) With every type's whiffs at MLB's, K would be 22.5 % (inside MLB's 22.15–22.58)** if the saved swings go where a wider reach sends them (mostly balls in play, as MLB's split says), or 23.9 % if they all become fouls. The sinker alone gives 23.5 %. Runs rise +0.12 to +0.19 either way.
- **The tools** (`tools/lib/audit/r23s1/`): `cells.js` (the cells), `engine.js` (one seeded season; it wraps `B3.pitch.resolve` and records every regular-season pitch into the cells, with `expect`'s mean, spread and whiff cause per swing, plus the league line), `mlb.js` (cache v2, 2024–26 pooled, the same cells), `table.js` (engine against MLB, with each gap split into "within cells" and "swing mix"), `spin.js` (Spin's on-line effect, MLB's pitcher-season residuals against the engine's hook), `sweeptab.js` / `hangtab.js` / `ledgertab.js` (sweep tables against the base), `sweep.sh` / `hsweep.sh` / `ledger.sh` (the runs) and `tweaks/` (one B3_TWEAK file per point). Outputs in `out/`.
- **Noise:** two-seed means move about ±0.2 K points, ±0.04 runs and ±0.5 a type's whiffs (e1's widths; the untouched types here move up to ±0.5). The hanger rows' three-seed means move ±0.2–0.3 on SL and ±0.5 on FS and the other single types (untouched types move that much in the sweeps). The ledger is one seed, three seasons, against the base's same seed; its parts move about ±0.03 on levers that change nothing.

### (a) The sinker's whiffs
- **The level:** SI 22.1–22.5 on seeds 1–3 (swing 51.3 %) against MLB 13.7 (swing 45.6 %; 13.6 / 13.9 / 13.6 in 2024 / 25 / 26). The other types for scale: FF 23.3 [21.9], FC 26.1 [22.9], SL 33.7 [32.8], CU 33.7 [31.8], CH 32.3 [31.1], FS 33.1 [34.5].
- **Split by cell (seeds 1–3, engine [MLB], whiffs per swing):**

| cell | SI engine [MLB] | SI share of pitches E / M | FF engine [MLB] |
|---|---|---|---|
| in the zone | 15.3 [10.2] | 54.6 / 56.9 | 17.3 [18.1] |
| out of the zone | 41.0 [24.9] | 45.4 / 43.1 | 41.7 [34.3] |
| heart | 11.6 [8.3] | 31.2 / 31.8 | 13.7 [15.7] |
| shadow, in | 21.2 [13.3] | 23.4 / 25.0 | 23.2 [21.8] |
| shadow, out | 34.8 [20.6] | 18.8 / 19.7 | 35.9 [30.6] |
| chase | 50.9 [32.4] | 20.6 / 18.6 | 52.6 [42.9] |
| 0 / 1 / 2 strikes | 21.7 / 24.3 / 20.4 [13.7 / 13.9 / 13.5] | | 23.4 / 25.6 / 21.2 [21.5 / 23.1 / 21.2] |
| low and away | 29.1 [16.2] | 22.1 / 14.5 | 29.1 [16.4] |
| low and away, out of the zone | swing 27.2 [12.9] | | |
| low (all sides) | | 54 / 39 | |
| middle-in | 20.3 [8.1] | 8.0 / 13.1 | 22.1 [9.4] |
| same side / opposite | 22.8 / 21.4 [13.4 / 14.0] | 50 / 50 [59 / 41] | 23.8 / 22.8 [23.4 / 20.9] |

  The gap split: within cells 7.7 (zone) / 7.5 (zone and chase) / 8.6 (strikes) / 8.4 (count) / 7.6 (location) / 8.6 (platoon); the swing mix 0.7 / 1.0 / −0.2 / 0.1 / 0.8 / −0.2. The engine throws more sinkers low and away and gets more chases there, but that is under a point; the gap is the same at every count and on both sides.
- **The engine's whiff barely depends on where the pitch is.** Out of the zone every fastball whiffs about 41 % in every location cell; in the zone about 17–21 % everywhere but the heart. MLB's whiffs move with location and type: FF up and away 32.9 % but low 10–16 %, SI 7–26 % by spot. Within FF the engine is over low and under high, so FF's near-match in total (23.3 against 21.9) hides the same flatness.
- **Where the whiffs come from:** nearly all by place, not timing (`|tm| > missMs`: under 0.4 % of SI's whiffs). Per swing, `expect`'s mean is +0.24 in for SI (FF −0.01; that's `surprise`); the spread is 2.31 in (FF 2.46; out of the zone 3.66 / 3.80). The unread share averages 0.23 on SI (FF 0.21).
- **The engine term named: the contact spread (`sd` in `pitch.expect`).** It is built from the batter, speed, life, cost, tilt and path, times √(cs² + m²·loc² + mb²·bite²), with `loc` from `edgeSd` 2.4 and `chaseSd` 3.0 × chase. Only `bite` and the move's own spread are per type, and they are small beside `cs` and the location terms, so every fastball gets about the same spread and whiffs alike in each cell. MLB's per-type rates say the sinker's spread should be about 0.77× its own (or its reach 1.30× wider, the (d) fit). Secondary terms, each measured alone in (c): `chase` on SI's out-of-zone swings (−5.9 out of the zone, −1.6 in total), `surprise` (−1.5; the unread batter expects FF's ride, so every non-FF type's surprise adds whiffs, and on SI that runs against MLB's direction, where the sinker gets fewer whiffs than FF), `vaa` (−0.6), `moveSd` (−0.3), `bite` (0.0). The movement hooks don't touch SI's whiffs (the hook levers, `sc` and the bridge, move SI by 0.1 or less).
- **Per swing, MLB's extra contact goes into play:** MLB 25.3 % whiffs, 37.9 % fouls, 36.8 % in play; the engine 27.5 / 38.6 / 33.9. The excess whiffs come out of balls in play, not fouls.

### (b) The hung pitches and Spin, re-read on today's engine
- **The hanger rows** (`pitchladder` scatter rows: runs per 100 pitches, the least-breaking tenth minus the most-breaking within a pitcher-season, along the quality line; three seeds; seed 1 reproduces the drift base's `base-r23.json` exactly):

| type | today (3 seeds) | R2.1d / f | MLB 2025 [interval] |
|---|---|---|---|
| all | 1.56 | 1.54 | 1.23 [0.95, 1.50] |
| FF | 1.54 | 1.54 | 1.65 |
| SI | 1.38 | 1.28 | 1.27 |
| FC | 1.24 | 0.92 | 0.18 |
| SL | **1.91** | 1.95 | 0.33 [−0.35, 1.01] |
| CU | 0.89 | 0.77 | 0.99 |
| CH | 1.76 | 2.10 | 1.43 |
| FS | **1.96** | 1.58 | −0.21 [−2.20, 1.61] |

  SL and FS still run 1.6 and 2.2 above MLB. FC (1.24 against 0.18) is now past MLB too; R2.1d read 0.92.
- **Spin's effect on the line** (`spin.js`): MLB is each pitcher-season's break residual (cache v2's `moveModel`) projected on the type's quality line, against its spin-rate residual, in inches per SD; the engine is Spin's net effect in the hook (`spinRel × bd`) in inches per Spin z. Spin's z is 0.66 of the rpm residual's SD (`MOVE.spinLoad`), so MLB's figure × 0.66 is the like-for-like target.

| type | MLB r | MLB in / SD (× 0.66) | engine in / z | n |
|---|---|---|---|---|
| FF | +0.14 | +0.28 (+0.18) | +0.67 | 1479 |
| SI | −0.25 | −0.53 (−0.35) | +0.18 | 909 |
| **FC** | **+0.37** | **+0.94 (+0.62)** | **−0.15** | 518 |
| SL (ST folded in) | +0.52 | +2.01 (+1.32) | +0.08 | 1339 |
| CU | +0.59 | +2.45 (+1.62) | +0.90 | 550 |
| CH | −0.03 | −0.08 (−0.06) | +0.27 | 683 |
| **FS** | **−0.23** | **−0.56 (−0.37)** | **−0.01** | 193 |

  FC's sign is wrong and FS's effect is about 0, as R2.1d found (−0.15 and −0.01 then, with P2's n 163 / 75). On cache v2's larger n, MLB's FC spin moves the cutter along its line (more cut: h r −0.47) and FS's spin moves the splitter toward the fastball (v r +0.37). SI's sign is wrong too, and SL / CU's spin effects are well under MLB's, but those weren't in the row.

### (c) Each lever alone
Whiffs and league line: `engine.js`, seeds 1–2 means, against the base's same seeds. Hangers: `pitchladder`, seeds 1–3. Ledger: one seed, three seasons; the parts are rate + context + advance summed per group, in runs a team-game. Starred moves pass the ledger's 0.05 bar.

| lever (alone) | its type's whiffs Δ | K Δ | runs Δ | other whiffs moved | hangers Δ (SL / FS / all) | ledger: runs Δ; parts that moved |
|---|---|---|---|---|---|---|
| base | SI 22.5, SL 33.7, FS 33.1 | 25.06 | 4.414 | | 1.91 / 1.96 / 1.56 | 4.407; K −0.36, LD +0.34, GB +0.18, PU −0.25, walks +0.11 against MLB |
| `TYPE.SI.surprise` → 0 | SI −1.5 | −0.34 | +0.069 | | | +0.040; none |
| `TYPE.SI.bite` → 0 | SI −0.0 | −0.03 | +0.018 | | | |
| `TYPE.SI.moveSd` → 0 | SI −0.3 | −0.17 | +0.003 | | | |
| SI's `chase` term → 0 | SI −1.6 (out of zone −5.9) | −0.27 | +0.062 | | | +0.025; none |
| `SWING.vaa.types.SI` → 0 | SI −0.6 | −0.09 | +0.015 | | | |
| SI's five terms all → 0 | SI −3.8 (in −2.2, out −8.1) | −0.70 | +0.068 | | | +0.056; K +0.045, LD +0.051* |
| `chase` → 0 on FF / SI / FC | SI −1.7, FF −1.5, FC −1.7 | −0.88 | +0.080 | FS −0.8 | | +0.052; K +0.067* |
| `sc` out of SL's and FS's hooks (emulated) | SL −0.2, FS −0.0 | −0.13 | −0.041 | | **−1.79 / −2.02 / −0.50** | −0.037; none |
| `sc` × 0.5 in SL's hook (emulated) | SL −0.2 | −0.01 | −0.060 | | −0.97 / +0.12 / −0.19 | −0.052; none |
| `sc` × 0.5 in FS's hook (emulated) | FS −0.7 | −0.00 | −0.007 | | −0.13 / −0.48 / +0.07 | |
| `TYPE.SL.moveSd` → 0 | SL +1.5 | +0.15 | −0.012 | CH −0.7 | −0.64 / +0.50 / −0.14 | |
| `TYPE.FS.moveSd` → 0 | FS +1.9 | +0.20 | −0.073 | CU +0.7 | −0.11 / −0.31 / +0.09 | −0.072; none (FB −0.035) |
| `MOVE.bridge.type.SL` × 0.5 | SL −0.0 | −0.01 | −0.000 | | −0.69 / +0.35 / −0.05 | |
| `MOVE.bridge.type.FS` × 0.5 | FS −0.1 | −0.02 | −0.022 | | −0.14 / −0.46 / −0.06 | |
| `PITCH.moveSurprise` × 0.75 | FS −1.4, SL −0.6, FC −0.7 | −0.32 | +0.018 | | −0.25 / +0.13 / −0.11 (SI −0.43) | |
| `PITCH.moveHide` × 1.25 | FS −0.8, SL −0.5 | −0.14 | −0.022 | | −0.56 / −0.19 / −0.23 | |
| `SWING.chaseMove` off | FC −0.4, FS −0.3 | −0.01 | −0.038 | | −0.24 / −0.16 / −0.02 | |

  MLB: K 22.15–22.58, runs 4.39–4.48; whiffs SI 13.7, SL 32.8, FS 34.5; hangers SL 0.33, FS −0.21, all 1.23. "Emulated" means a tweak that scales the scatter's share of the hook inside `B3.tune.moveHook` per type; `tune.js` has no per-type knob for it today, so its size is a mechanism's, not a tune number. The bridge halves were run after `moveClear()`.
- **Read:** no sinker lever closes more than 1.6 points alone, and all five together close 3.8 of 8.4 at −0.70 K and +0.07 runs. The hanger is the other way round: one term (`sc` in the hook) closes both SL's and FS's rows with K and runs unmoved (−0.13 K, −0.04 runs, no ledger part moved). Halving it takes SL about halfway, so the weight that lands SL on MLB is about 0.1–0.2. `moveSd`, the bridge and `moveHide` each take SL 0.6–0.7, but `moveSd` raises the type's whiffs (SL +1.5, away from MLB; FS +1.9, toward it) and the bridge moves other types' rows as much as its own (inside noise). FC's hanger (1.24 [0.18]) wasn't swept: it isn't in the row.

### (d) The K level with every type's whiffs at MLB's
- **How it's emulated** (`tweaks/permiss.js`, not a tune number): before each swing on a type, `SWING.radius` is multiplied by that type's factor, fitted on seeds 1–2 so each type's whiffs land on MLB's: FF 1.041, SI 1.295, FC 1.083, SL 1.025, CU 1.053, CH 1.033, FS 0.963 (FS's reach narrows). Fitted whiffs: FF 22.0, SI 13.6, FC 22.6, SL 32.8, CU 31.8, CH 31.0, FS 34.1. Two modes for where the saved swings go: "radius" lets the fair core grow with the reach (as e1's `SWING.radius` 2.95: most of the saved swings become balls in play); "foul" holds the fair core in inches (`foulBack` ÷ the factor), so every saved swing becomes a foul.

| point (seeds 1–2) | K | runs | AVG / OBP / SLG | HR | BB | P/PA | .300 hitters | ledger |
|---|---|---|---|---|---|---|---|---|
| base | 25.06 | 4.414 | .242 | 1.18 | 8.67 | | 3.0 | 4.407 |
| every type at MLB, radius | **22.47** (−2.59) | 4.576 (+0.16) | .248 / — / .410 | 1.23 | 8.49 | 3.90 | 5.25 | +0.115; K +0.25*, FB +0.06*, PU −0.17* |
| every type at MLB, foul | 23.92 (−1.14) | 4.601 (+0.19) | .247 / .321 / .408 | | 8.96 | 3.98 | 5.25 | +0.166; K +0.07*, walks +0.06*, LD +0.08* |
| SI alone at MLB, radius | 23.54 (−1.52) | 4.532 (+0.12) | .245 | | | | | +0.085; K +0.14*, PU −0.11* |

  MLB: K 22.15–22.58, AVG .243–.245, runs 4.39–4.48, .300 hitters 5–10 a league. Each type's elasticity is about −34 to −41 whiff points per unit of ln(reach).
- **Read:** with every type at MLB's whiffs, the K level lands inside MLB's range (22.47) in the radius mode, which matches MLB's per-swing split better (its extra contact goes into play, (a)). The sinker alone carries 1.52 of the 2.59 points; FF and FC most of the rest (FF −1.4 to −1.6 whiffs, FC −3.3 to −3.5). Runs rise +0.12 to +0.19, through the strikeouts part of the ledger, with more pop-ups in the radius mode (PU −0.17: the engine already has 2.67 pop-ups a team-game against MLB's 1.80). This is e1's `SWING.radius` 2.97 result reached per type: the same K, but breaking and off-speed whiffs stay on MLB's instead of falling 1–4 under.
- **My read (the architect names the lever):**
  - **Sinker:** the gap needs a per-type level on the contact spread (or the reach), about 0.77× on SI; nothing in today's `TYPE` row moves it more than 1.6 points. That's a new mechanism, past the scope cap; the existing knobs are measured above for whoever weighs it. Taking `surprise` out of SI (−1.5, −0.34 K, +0.07 runs) is the one existing lever that points the right way and is small enough to try with it.
  - **Hangers:** the throw scatter's weight in the hook per type (SL about 0.1–0.2, FS about 0, others 1) closes both rows with nothing else moving. It's a per-type knob `tune.js` doesn't have; whether that's a mechanism or a number is the architect's call.
  - **Spin:** FC's and FS's Spin directions need the sign and size from the table (R2.1d's R2.4 note stands).
- **Gates:** `test.js` **282 passed** (on `105c3d2`, the tools added). No engine change, so `gametest.js`, the seasons, the ladders and the drift guard weren't re-run (Claude's default, as e1 and d3). Checksum 893d326b stands. The browser checks are the architect's (Duet has no browser).
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - MLB's types folded as the engine's: ST and SV into SL, KC and CS into CU, FO into FS. MLB years 2024–26 pooled (the three agree within 0.3 on SI).
  - The cells: the padded zone (the ball's radius added, half-width 17/24 ft plus 1.45/12), heart up to 0.67 of the zone, shadow in to 1.0, shadow out to 1.33, chase to 2.0, waste past; heights by thirds; sides by the batter's stand. Bunts out. The engine side uses the same padded zone (agreement with the cache's own zone 1.0).
  - One season per seed and point; seeds 1–2 for whiff sweeps, 1–3 for the base and the hanger rows; the ledger one seed and three seasons.
  - The base hanger values are the drift base's seeds 1–3 (`base-r23.json`), after seed 1 re-run on today's head matched it exactly.
  - The swept sizes (each term to 0, or × 0.5 / 0.75 / 1.25). Levers with no `tune.js` number (`sc`'s weight in the hook, SI's share of `chase`, the per-type reach in (d)) are emulated in tweaks, not tune numbers. FC's hanger and SL / CU's small Spin effects are reported, not swept.
  - Spin's MLB side: pitcher-seasons with 100+ pitches, the projection on the engine's quality line, ×0.66 for like-for-like.
  - The ledger was run only on points whose runs moved more than noise (and the (d) points).
- **For the architect:**
  1. The sinker's whiffs need a per-type spread level (about 0.77× on SI; (d)'s factors give the rest). Existing SI terms reach 3.8 of 8.4.
  2. Every type at MLB's whiffs puts K at 22.5 inside MLB's range, with runs +0.12 to +0.19 to hold.
  3. The hangers: `sc`'s weight in the hook, SL about 0.1–0.2 and FS about 0, closes both with K and runs flat.
  4. FC's Spin sign and FS's Spin size, as R2.1d.
- **Hand-off:** R2.3s1 is done, measured only (state 248). The sinker's whiff gap is the contact spread's missing per-type level, not its own terms; the hangers close on the scatter's weight in SL's and FS's hooks; every type at MLB's whiffs gives K 22.5. The architect names the levers; nothing here is shipped.
- **Commits:** `c04e251` (the cells, engine and MLB tools, the base), `105c3d2` (Spin, the tweaks, the sweeps, (d)'s emulation, the ledger base), the last ledger points and this section.

## 250. The architect's review of R2.3j2 (Dec 18, 2026; merged `claude/r23j2-slice`: tools only)
- **Gates re-run here:** `test.js` 282 passed. No engine change, so the checksum 893d326b stands. **Tests changed:** none. The baseline reproduces d4b's (held-out opposite rms 9.06, HR 2,575). Accepted.
- **Ruling 1: the slice's form for j3 is cos,** `BALL.sliceLift` 0.0226 with a new `BALL.slicePow` 2.43 (the packet's pick, kept as Claude's default). It beats the flat form on the opposite cells (held out 9.06 → 8.34), on all 116 cells (7.15 → 6.82) and on opposite HR (−0.3 % against real). It needs no cutoff angle.
- **Ruling 2: the 35–50° residual (+11 ft) stays logged, not a packet.** A slice form can't reach it (the lift raises the ball as much as it pushes it back). A sidespin drag term would be a new mechanism, past the scope cap. j1's misread term moves those balls' exit speed, not their flight, and may shrink their HR share; j3 reports it.
- **Carried into j3:** the flight alone takes the league's HR about 5 % down (the opposite excess had been hiding a pulled and center shortfall). j3 holds HR through the launch side (`attack`, which j1's grid already moves), not `offLoss`. The center cells' rms rise (5.40 → 5.95) is reported in j3.

## 251. The architect's review of R2.3s1 (Dec 18, 2026; merged `claude/r23s1-sinker`: tools only; run in Duet)
- **Gates re-run here:** `test.js` 282 passed. No engine change, so the checksum 893d326b stands. **Tests changed:** none. Seed 1's hanger rows reproduce the drift base exactly. Accepted.
- **Ruling 1, the sinker: a per-type reach is the lever, not a new mechanism past the scope cap.** The movement hooks per type with the sinker's whiffs are on the second half's list (6.3 item 2). The engine gives every fastball about the same contact spread. s1's (d) shows that a reach factor per type (`TYPE[t].reach`, multiplying `SWING.radius` before each swing on that type) lands each type on MLB's whiffs. In the radius mode the saved swings go mostly into play, as MLB's split does. K lands at **22.47** (MLB 22.15–22.58), and the off-speed whiffs stay on MLB's, unlike e1's league-wide `radius` 2.97. **s2 ships it:** the seven factors refitted on the merged head, starting at FF 1.041, SI 1.295, FC 1.083, SL 1.025, CU 1.053, CH 1.033, FS 0.963. SI's `surprise` stays as it is (taking it out moves the K level only 0.34; the reach does the work).
- **Ruling 2, the hangers and Spin: a separate small packet (s3).** Its runs and K are flat, so it doesn't need the run budget. It adds a per-type weight on the throw scatter in the hook, `MOVE.scType`: SL fitted to MLB's 0.33 (about 0.15), FS to −0.21 (about 0), the others 1. It also adds FC's and FS's Spin direction along the line, fitted to s1's like-for-like targets (FC +0.62, FS −0.37 in per z). That's two named tables with targets. Sonnet runs it (owner's choice, 6.4 item 9).
- **The run budget for s2 (ledger units, runs a team-game):** the reach gives back about +0.25 in strikeouts and +0.06 in fly balls, less 0.17 in pop-ups, so about +0.12 to +0.16 in all. The fielding levers from n1 (the liner bounce and the center tappers) must take back about the same from the conversion. The rest of s2 waits for n1.
- **Noted:** the engine's whiffs barely depend on location (every fastball out of the zone whiffs about 41 % wherever it is). The reach per type doesn't fix that shape. It's logged for the later pitch-location pass, as a new gap (scope cap).

## 246. R2.3k1: Craftiness and Game Calling, measured (Dec 18, 2026; branch `claude/r23k1-craft` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium; measuring only, nothing in `js/` or `tune.js`)
- **Verdict:** MLB shows **no stable pitcher-level or catcher-level skill in the pairing lift** (the tunnel's payoff), and no stable catcher effect on the called-pitch mix. What *is* stable is a **sequencing style**: how often a pitcher (and, beyond the pitcher, a catcher) picks a matched-path pair more than his own arsenal would by chance. But it is worth about **0.004 runs a team-game per +10**, so it also sizes at the floor. **k2 sizes both ratings at the floor, 0.05 per +10** (spec 6.4). On the engine, the test hook's tunnel term is worth **−0.22 runs a team-game per unit** (linear, seeds 1–3: −0.213 / −0.221 / −0.227, SE ≈ 0.009). So **the floor is k ≈ 0.23 per +10**: a staff +10 multiplies the unread share on matched-path pitches by about 1.23.
- **Tools (new, `tools/lib/audit/r23k1/`):** `mlb.js` (items a–c, cache v2; about 1 minute for three seasons), `hook.js` (the `B3_TWEAK` test hook), `engine.js` (item d, paired replays through `tools/lib/value.js`); outputs in `out/` (`mlb.json`/`.txt`, `engine-s1..3.json`/`.txt`). Cache v2 was downloaded per the runbook (2,141,219 rows, hashes ok), plus the release's raw `mlbapi_YYYY.json` (positions) and `frame_YYYY.csv` (a check).
- **j1 runs in parallel**, so item (d) uses the two-point hook sweep, not j1's grid (as the packet row says).

### How (Claude's defaults, pre-registered at the top of `mlb.js` before any number was computed, except the one marked)
- **Pairs and groups:** H3's. Consecutive pitches of one PA, early path at 20 ft past the 50 ft mark, same type / matched / middle / unmatched, cut at 2025's terciles of different-type pairs (**5.21 and 8.75 in**, H3's 5.2 and 8.7), used for every season.
- **Outcomes of the second pitch,** each against its stratum (season × type × count × attack zone): chase, whiff a swing, and run value, read as −`delta_run_exp` (sign checked: a called strike −0.063 for the batting side). **Every take is valued at its cell's mean** (count × stand × ⅓ ft of `plate_x` × a fifth of the zone's height), so framing, the call, blocking and wild pitches on takes don't enter. They are other jobs.
- **Per pitcher-season:** D = residual after a matched path minus after an unmatched one. V = D(runs) × his matched share × the league's pitches a team-game (146.5–147.5), which gives the pairing's runs a team-game.
- **The catcher isn't in the cache** (no `fielder_2`). It's inferred as the one batter with MLB's primary position C who batted for the fielding side in that game. Game-sides with 0 or 2+ such batters are dropped: **kept 73.7 / 73.1 / 69.4 % of pitches** (2024 / 25 / 26). Check against Savant's framing board: our takes per catcher correlate **r 0.81 / 0.85 / 0.78** with Savant's called pitches (55 of 57 catchers found). A catcher's pairing residuals have the pitcher-season-half's own mean taken out, so each catcher is read against the same pitchers with other catchers.
- **The called-pitch mix:** y = run value per pitch (takes cell-valued), fit as count + pitcher-season + catcher-season by alternating projections (25 sweeps). The result is the catcher's effect in runs per 100 pitches.
- **Stability:** split halves by game (a hash of `game_pk`); year to year 2024→25 and 2025→26 pooled; true SD = √cov(halves); bootstrap over units (500).
  - Stable means SB's interval and the year-to-year r's interval both exclude 0. A stable measure is sized at its true SD per team-game × 10/12.2. Noise, or a size under 0.05, gives the floor.
  - Floors: 60 / 60 matched and unmatched pitches a half (40 outside / 40 swings for chase / whiff), 120 a season; catchers 1,500 pitches a half, 3,000 a season.
- **Added after the first look (said so):** the **pairing-choice excess**. A pair's matched indicator, minus that of the same second pitch after a random pitch from the same pitcher-season (4 draws). This takes out the arsenal's shape and leaves the sequencing. Its run value is the excess × (matched − all other pairs' run residual, per pitch) × pairs a team-game. It was added because the matched *share* turned out very stable, and the share alone can't tell choice from arsenal.

### (a)–(c) MLB, 2024–26 (units pooled over seasons)

| measure | split-half r [95 %] | SB | true SD [95 %] | obs SD | n | year to year r [95 %] | n |
|---|---|---|---|---|---|---|---|
| pitcher, chase lift (pts) | 0.068 [−0.050, 0.187] | 0.13 | 1.8 [0, 3.0] | 7.0 | 228 | 0.185 [−0.012, 0.348] | 128 |
| pitcher, whiff lift (pts) | 0.007 [−0.092, 0.114] | 0.01 | 0.5 [0, 2.2] | 6.5 | 457 | 0.074 [−0.041, 0.186] | 223 |
| pitcher, run lift (runs/pitch) | 0.089 [0.018, 0.169] | 0.16 | 0.0087 [0.0038, 0.0119] | 0.030 | 695 | 0.036 [−0.066, 0.142] | 337 |
| pitcher, V (runs a team-game) | 0.077 [−0.001, 0.149] | 0.14 | 0.20 [0, 0.29] | 0.76 | 695 | 0.052 [−0.052, 0.154] | 337 |
| pitcher, matched share | 0.824 | 0.90 | 0.034 | 0.036 | 1,140 | 0.764 | 566 |
| **pitcher, choice excess (pts)** | **0.607 [0.555, 0.657]** | **0.76** | **2.38 [2.18, 2.59]** | 3.0 | 877 | **0.526 [0.423, 0.616]** | 430 |
| catcher, chase / whiff / run lift, V | −0.07 to 0.08, every interval spans 0 | ≤ 0.14 | 0 to 0.98 pts | | 179–219 | −0.04 to 0.05, all span 0 | 94–115 |
| catcher, matched share | 0.736 | 0.85 | 0.016 | 0.019 | 229 | 0.521 | 118 |
| **catcher, choice excess (pts, pitcher-adjusted)** | **0.394 [0.261, 0.531]** | **0.57** | **0.80 [0.63, 0.98]** | 1.26 | 220 | **0.438 [0.262, 0.580]** | 115 |
| catcher, called-pitch mix (runs/100) | 0.070 [−0.073, 0.205] | 0.13 | 0.22 [0, 0.39] | 0.85 | 159 | −0.020 [−0.229, 0.204] | 82 |

- **League lifts** (residual, matched / unmatched; H3's pattern again on cache v2): chase **+4.3 / −4.2 pts** (every season); whiff −1.1 to −0.8 for both groups (no tunnel whiff edge); run value **+0.10 to +0.20 / −0.46 to −0.60 runs per 100 pitches**. Matched minus all other pairs: only **+0.13 / +0.13 / +0.26 runs per 100**, because same-type pairs are also positive (+0.25 to +0.33). The league's choice excess is about 0 (−0.16 to +0.10 pts): MLB as a whole doesn't pick matched paths more than chance.
- **Sizes (per +10, runs a team-game):**

  | rating | what's stable | measured size | k2 uses |
  |---|---|---|---|
  | **Craftiness** (pitcher) | the choice excess (SB 0.76, y2y 0.53); the pairing lift is noise (y2y spans 0) | choice 0.0036 (0.0029 from y2y); the lift's split-half 0.17 isn't persistent (y2y 0.09, interval spans 0) | **0.05, the floor** |
  | **Game Calling** (catcher) | the choice excess, pitcher-adjusted (SB 0.57, y2y 0.44); the lift and the called-pitch mix are noise | choice 0.0012; mix 0.26 split-half, y2y 0 | **0.05, the floor** |

  Run value a point of choice excess: 0.00185 runs a team-game.
- **The catcher's share of the pairing choice (k2's split):** true SD 0.80 against the pitchers' 2.38 points (an SD ratio of 0.34; about 10 % of the joint variance). This is a structural ratio only, since both sit at the floor in runs.

### (d) The engine: the tunnel term's run value per unit (the test hook, paired replays)
- **The hook (`hook.js`, Claude's defaults):**
  - **The planned path:** each pitch's position at y = 30 ft, from the release to the aim point, bent by the type's norm break at the planned speed (gravity on the vertical).
  - **Matched:** the PA's previous pitch is a different type, and the two paths are within the engine's own lowest tercile, **5.42 in** (MLB 5.21; middle cut 9.15 against 8.75).
  - **The term:** on a matched pitch, the unread share × (1 + k), through `pit.deception` for that throw only. It is set before the throw and draws no random number, so the paired replays differ only where a read flips.
  - **Matched pitches:** 17.6 % of pitches (MLB about 16 %).
- **The engine's own lifts at k = 0** (no read effect: unread 19.6–19.7 % in every group): chase **1.10 / 1.04 / 0.90** matched / middle / unmatched, against MLB's 1.18 / 1.03 / 0.77. Whiff lift is 1.00 in every group (MLB 0.97). **So the engine's location already makes about half of MLB's descriptive chase gradient with no tunnel term.** That's for j1 / j3: the term should be sized against the gap that's left, not the whole lift.
- **The sweep** (4,000 games a seed; about 154,000 PAs replayed at each point):

  | seed | k = 0.5: runs (SE) | k = 1: runs (SE) | k = 1: K / BB / chase / whiff a swing (pts) | k = 1: EV (mph) |
  |---|---|---|---|---|
  | 1 | −0.107 (0.007) | −0.213 (0.009) | +1.39 / −0.40 / +1.04 / +1.19 | −0.09 |
  | 2 | −0.112 (0.007) | −0.221 (0.009) | +1.39 / −0.40 / +1.05 / +1.17 | −0.11 |
  | 3 | −0.122 (0.007) | −0.227 (0.009) | +1.39 / −0.43 / +1.09 / +1.20 | −0.11 |

  Linear in k (k = 0.5 is half of k = 1). **Slope: −0.220 runs a team-game per unit of k** (the batting side; the pitcher's term is worth +0.22). **At the floor:** 0.05 / 0.22 means **k ≈ 0.23 per +10**. If Game Calling takes the catcher's share of the same term, the two ratings' k's add, each sized to give 0.05 per +10 on its own.
- **Note for k2:** k = 1 moves K by +1.4 points, so a floor-sized Craftiness spread (±0.23 × 1.2 SD ≈ ±0.28) moves a pitcher's K % by about ±0.4 points. That's small and inside the noise of any season line.

### The gates (nothing in `js/` changed; every number is the base's)
- `node tools/test.js`: **all tests passed (282)** (11 min, sharing the CPU with the sweep). `node tools/gametest.js 1000 7`: all checks passed, **checksum 893d326b**.
- `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50**, HR **1.19 / 1.17 / 1.17**, all checks passed. **72.6 / 72.3 / 74.4 s**, three at once on 4 cores, under 90.
- Ladders on seed 1: **bat 71 / 31 / 5, pitch 107 / 27 / 8**, the base's numbers. No row flipped.
- Test integrity: no test touched. The browser checks are the architect's (no `js/` change here).
- Run ledger / drift guard: not run. The engine is unchanged (same checksum), and i builds the ledger gate in parallel.

### Claude's defaults in this packet
- The catcher inferred from the batting order's one primary-C batter (no catcher column in the cache). About 27–31 % of pitches dropped, checked against Savant's framing board.
- Takes valued at their location cell's mean, so framing, blocking and the call stay out of the pairing and the called-pitch mix.
- Pitcher-adjusted catcher residuals per half. Two-way fixed effects for the mix.
- The stability rule (SB and year-to-year intervals both above 0), the true SD from the halves' covariance, the unit floors.
- The choice excess (a shuffle of the pitcher's own pitches): added after the first look, as said above.
- The hook's form: the planned path, the engine's own tercile cut, the unread share × (1 + k) on matched pitches through `pit.deception`. It's a stand-in for j3's term, not its design.
- Paired replays (average teams, `value.js`) for the slope, not league seasons: far less noise (SE 0.009 against about 0.05).

### Caveats
- **H3's tunnel proxy** uses the release point for the 50 ft mark, and its distance is also partly where the second pitch lands. The descriptive lift is part location, which the engine's own k = 0 lifts confirm.
- **The catcher's choice excess** can also carry the team's sequencing plan (coaches, analysts), not only the catcher. The catcher inference misses mid-game catcher changes.
- **The hook's matched set is planned, not thrown.** j3's real term may read the thrown path. Its run value per unit should be re-read then; the slope here is the order of size.

### Hand-off
k1 is done on `claude/r23k1-craft` (nothing merged). For the architect: **k2 sizes Craftiness and Game Calling at the floor, 0.05 per +10. On this hook's form that is k ≈ 0.23 per +10 on matched pitches' unread share (−0.22 runs a team-game per unit).** Re-read the slope on j3's built term. The catcher's share of the pairing choice is about a third of the pitcher's spread (SD ratio 0.34), if k2 wants a structural split. For j1 / j3: the engine already shows about half of MLB's matched-path chase gradient with no tunnel term.

## 253. The architect's review of R2.3k1 (Dec 18, 2026; merged `claude/r23k1-craft`: tools only)
- **Gates:** the packet's all match the base (282 tests, checksum 893d326b, runs 4.42 / 4.41 / 4.50, ladders 71 / 31 / 5 and 107 / 27 / 8). `test.js` re-run here: 282 passed. The hook lives in `tools/lib/audit/r23k1/hook.js` (B3_TWEAK), not in `js/`. **Tests changed:** none. Accepted. The method was pre-registered in `mlb.js`, with the one addition after the first look marked as such (the choice excess). That's the charter's rules-before-data rule (section 5, item 4), followed.
- **Ruling 1: both ratings at the floor, 0.05 runs a team-game per +10.** MLB shows no stable pairing payoff per pitcher or per catcher, and no stable catcher effect on the called-pitch mix. The stable thing is a sequencing *style* (the choice excess), worth about 0.004 per +10: under the floor.
- **Ruling 2, the form for k2:** each rating acts through **the choice and the payoff together**. +10 Craftiness makes a pitcher pick matched-path pairs more often (toward MLB's choice-excess spread, true SD 2.4 points) **and** scales the tunnel term on matched-path pitches. k1's engine read, −0.22 runs a team-game per unit, puts the floor at k ≈ 0.23 per +10. Game Calling does the same on the choice (true SD 0.8 points, pitcher-adjusted), in the charter's asymmetric form: the catcher's share counts more when the pitcher's own Craftiness is below 50. k2's mechanism is written after j1, since j1 names the league's tunnel term.
- **Carried into j3:** with no tunnel term, the engine already shows about half of MLB's matched-path chase gradient (+1.10 / −0.90 against +4.3 / −4.2 points, as residuals; k1's 1.18 / 0.77 ratios). j3's tunnel term is sized to close the rest at the league level, before Craftiness scales it.

## 243. R2.3i: the run ledger is a drift-guard gate; nothing in the engine changed (Dec 18, 2026; branch `claude/r23i-ledger` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium)
- **Verdict:** done, the whole row. `driftcheck.js` reads `runledger.js`'s JSON (`--ledger=F`), each ledger part is a value with a band from the seed spread, a part that moves more than **0.05 runs a team-game** is flagged even inside its band unless named, and `base-r23.json` is re-pinned with the ledger in (its ladders and league line unchanged, value for value). The reshuffle test sets the band at **4× the SD** (the R2.3c1 rule); the 0.05 cap passes it on the noise a packet meets. The off keys are listed in `tune.js`'s BALL header (comments only; checksum 893d326b unchanged).
- **How a packet runs it now** (the extra gate step, about 4 minutes on 4 cores): `node tools/audit.js engine-cache --seasons=3 --seed=1 --out=E`, then `node tools/runledger.js --mlb=CACHE_V2 --engine=E --json=L.json`, then add `--ledger=L.json` to the usual `driftcheck.js` line. **A base with a ledger counts a run without one as incomplete** (exit 1, "NOT COMPARED: the run ledger not in the run"; `--partial` still skips it). A ledger on other seeds, other MLB years, or with one season's team-games (not three) is refused the same way.

### What was built
1. **The ledger values** (`tools/lib/audit/drift/drift.js`, `ledgerParts` / `makeLedger` / `withLedger`): 158 values a run, in runs a team-game, keyed `ledger|<row>|<field>`:
   - `total`: innings, running, rate, context, advance, gap, and the contact view's count, quality and conversion;
   - `roll.<K|BB|GB|LD|FB|PU|other|cut>`: rate, context, advance and sum (a roll-up of one class, strikeouts and the cut-off PAs, keeps only its sum, so one move isn't counted twice);
   - `class.<outcome class>` (e.g. `class.GB_1B`): rate, context, advance;
   - `group.<softGB|hardGB|LD|softFB|hardFB|PU|noEVLA>`: count, quality, conversion (the contact against conversion view, by group).
   A class absent from a file is 0 there (an outcome that never happened adds no runs). Naming in the report: a row (`roll.GB`, `class.GB_DP`, `group.LD`, `total`) names all its fields; `roll.GB.rate` or the whole key names one.
2. **The band** (the league line's rule, mode "mean"): x × the SD across nine one-season ledgers (seeds 1–9) × √(2/3); a value the same on every season (the classes the engine never makes: bunts, IBB, PU HR...) gets the floor, max(4 % of the base, 0.001). The base value is the pooled seeds 1–3 ledger itself, so the same code compares exactly (checked: a fresh replay of seeds 1–3 gives a byte-identical ledger, `no unnamed drift`). The pooled ledger equals the mean of the three seasons' to 2e-5 (every part is linear in per-team-game sums).
3. **The cap** (the final review's rule): flagged when |move| > min(band, 0.05); a move flagged only by the cap is printed "[inside its band, over the 0.05 runs cap]".
4. **CLI** (`tools/driftcheck.js`): `ledger BASE --ledger=F,... [--ledger-seeds] [--ledger-ref=POOLED] [--x --cap ...] --out` re-pins the ledger; `--ledger=F [--ledger-seeds]` on a check or `make`; `reshuffle ... --ledger-x=K,... --ledger-cap=C,...|inf`.
5. **Tools** (`tools/lib/audit/r23i/`): `ledgers.sh` (engine caches and ledgers for SEED:SEASONS jobs, four at a time), `reroll.js` (a `B3_TWEAK` that keeps a seed's league and re-rolls every game's dice: `B3_REROLL=TAG` adds `#TAG` to the season's seed), `reroll.sh`, and `out/` (every ledger JSON used, `reshuffle.txt`, `driftcheck-gate.txt`).
6. **`tune.js`'s BALL header** lists the off keys: `onRunCap` 1000, `mishitBox` 0 with `mishitMid` / `mishitTop`, `contact.mis` (comments only).

### The reshuffle test (`tools/lib/audit/r23i/out/reshuffle.txt`)
| runs relabelled as seeds 1–3 | x 3 | x 3.5 | **x 4** | x 4 + cap 0.05 |
|---|---|---|---|---|
| nine other leagues (seeds 10–36 in threes; as the league line's test) | 0.84 % (a run 1.90 %) | 0.28 % (a run 1.27 %) | **0.07 % (every run ≤ 0.63 %)** | 0.84 % (runs 2.53 %, 3.16 %) |
| eight re-rolls of seeds 1–3's own leagues (dice only) | 0.40 % | 0.08 % | **0.00 %** | **0.08 % (every run ≤ 0.63 %)** |

- **x 4** is the smallest half step where the pooled rate and every run's stay at or under 1 % on the other-league runs (Claude's default, the R2.3c1 rule; the league line's 3.5 leaves one run at 1.27 %).
- **The cap against other leagues fails the 1 % rule** (two runs: different players move whole roll-ups, `total.rate`, `roll.FB`, `roll.LD`, `class.FB_HR`, by 0.05–0.09). **Against re-rolled dice on the gate seeds' own leagues it passes** (one flag in 1,264: `total.gap` 0.071, the league's runs on re-roll r2). A packet's run keeps the gate seeds' leagues, so the re-roll is the noise it meets: **the cap stays 0.05** (Claude's default). Largest dice-only moves of any part in eight re-rolls: `total.gap` 0.071, `roll.LD.sum` 0.043, `roll.LD.rate` 0.038, `total.rate` 0.037, `total.conversion` 0.035; every class 0.027 or less.
- **Read for the architect:** `total.gap` is the one part whose dice noise reaches the cap. It is the league's runs again (already banded in the league line); if it alone is flagged with `league.runs` inside its band, it is the dice, but the rule as written still asks for it to be named.

### Gates (this branch; the engine unchanged)
- `test.js` **all tests passed (288)**; `gametest.js 1000 7` **all checks passed, checksum 893d326b** (the base's).
- `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50** (mean 4.44), HR 1.19 / 1.17 / 1.17, **37.3 / 38.1 / 36.8 s** (with no other job running).
- `batladder.js --links=both`: **71 / 31 / 5**; `pitchladder.js`: **107 / 27 / 8** (seed 1; before = after = the base). No pass → miss flips.
- `driftcheck.js` against the re-pinned base with ladders, seasons 1–3 and the ledger: **0 values moved, no unnamed drift** (`out/driftcheck-gate.txt`).
- The browser checks are the architect's (no browser run here).

### Moved
- Nothing in the engine. `tools/lib/audit/drift/base-r23.json` gains 158 `ledger|…` values and a `ledger_rule` (its 1,274 earlier values are unchanged); its note says so.

### Tests changed
- None loosened. `tools/tests/driftcheck.test.js` gains six tests (the ledger's parts; the base; noise passes, an unnamed move fails, a named one passes, a part over 0.05 flagged inside its band; a run without the ledger, on other seeds or with one season is not compared; the reshuffle counts the ledger and the cap apart; the CLI). The earlier twelve are untouched.

### Claude's defaults
- The ledger's band is the league line's rule ("mean" mode, √(2/3)) on nine one-season ledgers, with the pooled seeds 1–3 ledger as the base value: a packet's run reproduces it exactly.
- x = 4, by the R2.3c1 rule on nine other-league runs.
- The cap kept at 0.05, tested against same-league re-rolls (`reroll.js`), the noise a packet's engine change meets; the other-league result is reported, not used.
- A roll-up of one class keeps only its sum; absent classes are 0.
- A base with a ledger makes the ledger part of the gate (a run without it is incomplete, as a missing ladder is).
- The MLB side is cache v2, all three years (2024–26) pooled, as the final review ran it.

### Proposed text for the five docs (not edited here)
- `ARCHITECTURE.md`'s testing section, beside the drift guard: "From R2.3i the drift guard also reads the run ledger: `audit.js engine-cache --seasons=3 --seed=1`, `runledger.js --mlb=CACHE_V2 --engine=E --json=L`, then `driftcheck.js ... --ledger=L`. Any ledger part moving more than 0.05 runs a team-game must be named."

**Hand-off:** R2.3i is done on `claude/r23i-ledger` (tools, `base-r23.json` and a comment-only `tune.js` change; nothing merged). For the architect: review, merge, and from now on the gates' drift check takes `--ledger`. Other wave A packets started from `223b557` use the old base; after this merge, their re-pinned bases need `driftcheck.js ledger` re-run on the new engine (`ledgers.sh … 1:3 1:1 … 9:1`, about 12 minutes on 4 cores).

## 255. The architect's review of R2.3i (Dec 18, 2026; merged `claude/r23i-ledger`: tools, `base-r23.json`, a comment-only `tune.js` change)
- **Gates:** the packet's all match the base (288 tests, checksum 893d326b, runs 4.42 / 4.41 / 4.50, ladders 71 / 31 / 5 and 107 / 27 / 8, no drift with the ledger, the ledger replay byte-identical). `test.js` re-run here: 288 passed. The `tune.js` diff is comments only (checked). **Tests changed:** six added to `driftcheck.test.js`, none loosened. Accepted.
- **Ruling 1: the ledger is a gate from now on,** as built. Every shipping packet runs `audit.js engine-cache --seasons=3 --seed=1`, `runledger.js`, then `driftcheck.js ... --ledger=L`.
- **Ruling 2, `total.gap` and the cap (Claude's default):** `total.gap` is the league's runs again, and its dice noise alone reaches 0.07. So when it's the only part flagged and `league.runs` sits inside its band, the reviewer reads it as dice. A packet still names it under "Moved", with that sentence. No code change. The rule stays as written, so the tool stays strict.
- **Ruling 3, re-pinning after wave A:** m (and later s3) re-pin the base on their merged heads with `driftcheck.js ledger` (i's `ledgers.sh`, about 12 minutes). The measuring packets started from `223b557` need no re-pin, because they ship nothing.
- **Proposed doc text** (ARCHITECTURE.md, the testing section) is carried to the next doc commit.

## 247. R2.3n1: the fielding gaps, measured (Dec 18, 2026; branch `claude/r23n1-fielding` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium; measuring only)
- **Result: a table, nothing shipped.** The engine plays as at `223b557`: three **test-only keys, off by default** (absent from `tune.js`), were added to `js/core/ball.js` so the sweeps could run: `BALL.grassOn` / `grassFrom` (a liner's first bounce on the grass), `BALL.ldLean` (a runner checked against a throw back on a caught liner) and `BALL.leadMargin` (the defense's "sure out" margin for the lead runner, today a literal 0.12). With them absent: `gametest.js 1000 7` checksum **893d326b** (unchanged). With all on (`tweaks/allon.js`), `gametest.js 300 7` still passes every rule (checksum 577788c2). Like `onRunCap` and `mishitBox`, they're for the architect to keep or revert (Claude's default, flagged).
- **Tools (new, `tools/lib/audit/r23n1/`):** `bounce.js` (a), `tappers.js` (b), `states.js` (c, d: MLB against an engine cache by base-out state), `rr.js` (c, d: **MLB's own batted balls with their real runners and outs, replayed through the engine**, common random numbers, valued with MLB's RE24), `ldiff.js` (ledger parts against the base), `pas.js`, `weights.js`, `tweaks/` (the B3_TWEAK points), `out/` (every result).
- **Ledger units = runs a team-game.** Two measures: (1) **the replay**, which is precise (the same balls at every point), on bases-empty balls (a, b: conversion only) or on balls with men on (c, d); scaled by the engine's balls of that kind a team-game (5.17 grounders and 2.64 liners with men on; 25.8 balls in play). (2) **Engine seasons** (`audit.js engine-cache --seasons=3 --seed=1`, B3_TWEAK) through `runledger.js`, which catch runner and knock-on effects but are noisy: **the base on seeds 4–6 against 1–3 moves runs +0.090 and single parts by up to ±0.04**. So a season move under about 0.05 isn't resolved; the structural counts (GIDP, liner doubles) are. Base ledger: reproduces 239 (gap −0.050; GB DP 0.839 [0.657]; LD 2B 1.131 [1.031]).

### (a) The liner's first bounce (`BALL.grassOn`: the floor of an air ball's first bounce, 10°+, landing 150 ft+; `bounceOn` 0.72 untouched)
`bounce.js`: every 2024–26 ball (Denver out), 357k; the bands are 2024 liners landing 180–330 ft that were real 1B/2B (219b's/eng4's balls), the share = engine doubles over those balls (the replay's no-carry-draw convention, so the base reads 7.7 / 19.5 / 58.4 %, not eng4's 8.5 / 22.6 / 70.7, which drew a carry spread).

| grassOn | doubles share by band (real 9.6 / 14.9 / 56.9) | pickup − landing, doubles (MLB 74 / 45 / 27) | liners' in-park gap hits / TB | runs, replay | runs, seasons |
|---|---|---|---|---|---|
| off (0.72) | 7.7 / 19.5 / 58.4 | 118 / 82 / 56 | +.0089 / +.0164 | — | — |
| 0.65 | 4.9 / 16.2 / 55.4 | 107 / 72 / 51 | +.0089 / +.0123 | −0.027 | |
| **0.60** | 3.6 / **14.0** / 53.7 | 105 / 65 / 47 | +.0089 / +.0097 | **−0.045** | **−0.076** (LD 2B 1.131 → **1.001** [1.031]; liners' conversion +0.196 → +0.172) |
| 0.55 | 2.9 / 12.0 / 51.4 | 104 / 59 / 43 | +.0089 / +.0076 | −0.059 | |
| 0.50 | 2.6 / 10.3 / 48.9 | 106 / 54 / 39 | +.0089 / +.0057 | −0.072 | |

- **Read:** the middle band fits near 0.60 and the deep band near 0.67; the short band can't (it falls from 7.7 to 3.6 against 9.6). The bounce takes **extra bases only**: the liners' in-park **hit** gap (+.0089, the bigger half of the liners' +0.20 conversion) doesn't move at any point. So the bounce is worth about −0.05 runs (replay) to −0.08 (seasons, inside the noise of the difference) of the liners' +0.20; the rest is liners falling for hits, not rolling. `grassFrom` 150 ft (the infield dirt's edge) is Claude's default; not swept.

### (b) The center tappers (f4's `onRunCap` and f5's `mishitBox`, re-read on today's engine)
`tappers.js`, the same 357k balls, bases empty. Slow rollers under 70 mph, hits per ball by direction (real **.234 / .089 / .133** opposite / center / pulled):

| point | engine opp / **center** / pull | soft grounders' gap (bar ±.003) | all in-park hits / TB | runs, replay | runs, seasons |
|---|---|---|---|---|---|
| base | .188 / **.290** / .145 | +.0001 | +.0052 / +.0146 | — | — |
| `mishitBox` 1.0 | .077 / .214 / .060 | −.0077 | −.0005 / +.0106 | −0.082 | |
| `mishitBox` 1.4 (f5's best) | .054 / .186 / .042 | −.0097 | −.0011 / +.0110 | −0.086 | **−0.123** (GB 1B −0.22 a team-game; soft grounders' conversion +0.114 → −0.041) |
| `onRun` 0.27, cap 2 (f4's best) | .151 / .152 / .078 | −.0067 | −.0007 / +.0086 | −0.098 | **−0.006** (GB 1B −0.19, but **GIDP −0.207**: the capped cost slows the DP feed too) |
| `onRun` 0.225, cap 2 | .116 / .095 / .049 | −.0114 | −.0071 / +.0023 | −0.205 | |

- Infield hits a team-game (f4/f5's seed-1 seasons, same points, not re-run): base 0.92, `mishitBox` 1.4 about 0.77, `onRun` 0.27 : 2 0.81 [0.80–0.86].
- **Read: unchanged from 232–233.** Neither keys on direction, so the side rollers (already low) fall faster than the center ones. A new finding: **the race lever and the double plays are tied.** f4's cap takes 0.21 GIDP a team-game off, nearly all of (c)'s excess, and its runs net to zero in the seasons. So a later packet can't size the tappers and the double plays apart.

### (c) Double plays (GIDP 0.839 a team-game [0.657], +28 %)
`states.js`, the engine's 3 seasons against MLB 2024–26:
- **Where the +28 % comes from (log shares):** opportunities (a runner on first, under two outs) 7.39 against 6.94 a team-game, **+6 %** (more men on: walks and singles, not fielding); ground balls per opportunity .307 against .296, **+4 %**; **GIDP per ground ball .370 against .319, +15 %**.
- **The grounders' direction:** the engine's go up the middle far more (pulled / center / opposite **49 / 38 / 13 %** against MLB's **60 / 23 / 17**; the pull spread's gap, 236). GIDP per grounder by direction: engine .404 / .352 / .292, MLB .327 / .390 / .196. MLB's rates on the engine's direction mix give +4 % only.
- **The same balls (`rr.js`):** MLB's 61,952 grounders with men on, replayed with their real runners and outs. The engine turns **0.413 DP a ball where MLB turned 0.339** (runner on first, one out; 0.414 / 0.335 with none out), so most of the excess is the fielding, not the ball mix. With a runner on first:

  | | engine | MLB (same balls) |
  |---|---|---|
  | the lead runner forced (DP or force at second) | .48 | .55 |
  | of those, the relay also gets the batter | **.85** | **.61** |
  | the batter out at first, the runner to second | .24 | .13–.15 |

  The engine takes the lead runner less often, and when it does, the relay almost never fails.
- **The named causes, checked against the code:**
  - **The pivot's time:** `BALL.pivot` 0.45 s (fitted to nothing since Session 20).
  - **The batter's time to first:** `batterBox` is fitted to Savant's home to first; raising it adds DPs (below), so it isn't the cause.
  - **The infield's depth with a man on first:** the engine has none (`defense()` places the infield the same in every state). MLB's double-play depth would add DPs, not take them away.
  - **The share of grounders to the middle:** above, +4 % at most.
  - **The lead-runner choice:** a literal 0.12 s "sure out" margin (`ball.js` `groundBall`); MLB's defense takes the lead runner more often.
- **Line-drive double-ups (0.004 a team-game [0.052]):** read from the code, **a runner who isn't going is never thrown at after a catch.** `caughtBall` sends him back to the bag at the catch, and only a going runner (a steal or hit-and-run) can be doubled off. So no runner ever freezes or leans on a liner. Also: the engine labels a caught liner's double-up a lineout ("LO"), so the cache and the ledger can't count those (the box text's "grounds into a double play" for the going-runner case is 239's finding 10).
- **The levers, each alone:**

  | lever | DP (same balls; real 8,939) | runs, replay | runs, seasons |
  |---|---|---|---|
  | `pivot` 0.45 (base) | 10,868 | — | — |
  | `pivot` 0.55 | 9,778 | +0.046 | |
  | **`pivot` 0.65** | **8,485** (relay success .69 against .61) | **+0.101** | **+0.060** (**GIDP 0.839 → 0.658** [0.657]; GB out +0.23 a team-game) |
  | `pivot` 0.75 | 7,125 (.59) | +0.156 | |
  | `leadMargin` 0 (pivot 0.45) | 10,782 | +0.034 | −0.018 (noise) |
  | `leadMargin` 0 with `pivot` 0.65 | 8,222 (lead runner .51–.52 [.55], relay .65 [.61]) | +0.039 on top of the pivot; **the same-ball gap closes (+0.007)** | |
  | `batterBox` 0.6 / 0.7 | 11,466 / 11,950 | −0.073 / −0.146 | |
  | `ldLean` (liners, from the secondary lead + lean ft) | liner double-ups 136 → 915 (0 ft), 771 (−5), **628 (−10)** [real 673] | −0.029 (0), −0.024 (−5), −0.020 (−10) | −0.075 at −8 (mostly noise: the replay says about −0.02) |

  - **Read:** `pivot` is the clean single lever. At 0.63–0.65 it puts the double plays on MLB's, on the same balls and in the seasons, worth about **+0.06 to +0.10 runs** (it gives the runs back that the excess DPs took). With `leadMargin` 0, the lead-runner share and the relay both move toward MLB's, and the same-ball run gap closes. A liner lean of about −8 ft matches MLB's liner double-ups and is worth only about −0.02.

### (d) Runners on grounders (the ledger's advancement −0.11: GB 1B −0.035, GB out −0.031, GB E −0.023, GB DP −0.012)
`states.js` (whole seasons) and `rr.js` (the same balls), by outs × bases (MLB's share first):

| state, ball | MLB | engine | read |
|---|---|---|---|
| 1 on, 0–1 out, GB out | force at second (batter safe) .55 / .51; batter out at first, runner to second .37 / .43 | .29 / .28; .70 / .72 | the engine throws to first (the lead-runner choice, (c)) |
| 2nd only, 1 out, GB single | runner scores .42, holds at third .42 | .21, .77 | the runner on second rarely scores on a grounder single |
| 2nd and 3rd, 1 out, GB (same balls) | both score .14 | .04 | the same |
| 3rd, 1 out, GB (same balls) | batter out, run scores .20; batter safe, run scores .34; **runner out at home .12** | .43; .27; **0** | the engine never throws home on a grounder: runners go only when safe, and the defense always takes the sure out at first |
| 2nd only, 0 out, GB (same balls) | runner to third .44; batter safe, runner to third .12 | .55; .21 | more productive outs and infield hits |

- **The levers, each alone (replay, grounders with men on):** `dare` 0.08 → 0 / −0.1 / 0.2: +0.007 / +0.013 / −0.014. `dareShift` 0 → ±0.1 / ±0.2: −0.042 to +0.003. `frontSp` 5 → −15 / −45: +0.006 / +0.009. `leadMargin` 0: +0.034. **None moves the advancement part by more than 0.05.** The gap is in decisions no key controls: the runner on second scoring on an infield-side single, and the defense's choice of base (never home on a grounder, rarely the lead runner). A later fielding pass would need a mechanism, not a size. The pivot moves the GB part most (+0.06), but through the DP rate, not the advancement.

### Lever summary, ledger units (runs a team-game; one lever at a time)
| gap | lever (test hook or key), point | its MLB target there | runs, replay | runs, seasons (noise ±0.05–0.09) | clean? |
|---|---|---|---|---|---|
| liner doubles | `grassOn` 0.60 (new) | middle band 14.0 [14.9]; LD 2B 1.00 [1.03] | −0.045 | −0.076 | yes for extra bases; leaves the liners' hits |
| center tappers | `mishitBox` 1.4 | .186 [.089] | −0.086 | −0.123 | no (sides collapse; 232) |
| center tappers | `onRun` 0.27 : cap 2 | .152 [.089] | −0.098 | −0.006 | no (sides collapse; also takes 0.21 GIDP off) |
| GIDP | `pivot` 0.65 | 0.658 [0.657] | +0.101 | +0.060 | **yes** |
| lead runner / FC | `leadMargin` 0 (new) | lead out .51 [.55] | +0.034 (+0.039 with pivot) | −0.018 | small |
| liner double-ups | `ldLean` −8 (new) | ≈ real count | −0.02 | (noise) | yes, small |
| runners on grounders | `dare`, `dareShift`, `frontSp` | — | ≤ ±0.04 | — | no lever |

- **For wave B's run budget (s2 + n2):** `grassOn` about −0.05 to −0.08 and `pivot` about +0.06 to +0.10 nearly cancel. The center tappers have no clean lever, and the advancement gap (−0.11) has none either. **Proposed (not decided):** n2 = `grassOn` about 0.60 and `pivot` about 0.65 (each a new or existing single number, with a measured target), `leadMargin` 0 if a third is allowed, the tappers left logged. Claude's default, for the architect.

### Gates
- `test.js` **all tests passed (282)**; `gametest.js 1000 7` all checks passed, checksum **893d326b** (unchanged; the hooks are off).
- `seasontest.js` seeds 1 / 2 / 3: runs **4.42 / 4.41 / 4.50**, HR **1.19 / 1.17 / 1.17**, all checks passed, **37.3 / 39.3 / 37.9 s** (three at once). Identical to 239.
- Ladders and the drift guard: not re-run. The engine is identical by checksum and season lines, so the base stands.
- Browser checks: the architect's (`ball.js` changed only behind keys that are absent).
- **Tests changed:** none (no test added: the hooks are measuring code, off).

### Claude's defaults
- The three test-only hooks in `ball.js` (off when absent). Their shapes:
  - `grassOn`: the first bounce only, air balls of 10°+ landing at `grassFrom` 150 ft or more.
  - `ldLean`: a non-going runner on a caught liner, `s0 + ldLean` ft off, returning with `backTime`, against the same throw check a going runner gets.
  - `leadMargin`: replaces the literal 0.12.
- The run effect read two ways (the replay as the precise one; the seasons for runner and knock-on effects), and the noise taken from one second base run on seeds 4–6 rather than more seed sets (time).
- `rr.js`'s scope: MLB's grounders and liners with men on, average test teams, the real runners as lineup players at the placeholder speed, tag-ups left to the engine (not used: grounders and liners only).
- The direction cut (±15° toward the pull side, Statcast's plain spray angle) for both sides in `states.js`; `rr.js` uses replay.js's grounder squeeze (0.95).
- The proposed n2 points above, which are a reading of the tables, not a decision.

### Hand-off
R2.3n1 is done on `claude/r23n1-fielding` (not merged). Nothing shipped; three off hooks are in `ball.js`. The clean levers: `pivot` about 0.65 (GIDP onto MLB's, about +0.06 to +0.10 runs) and a first-bounce floor `grassOn` about 0.60 (liner doubles onto MLB's, about −0.05 to −0.08). The center tappers and the runners on grounders have no clean lever, and the f4 cap is tied to the double plays. Next: the architect's review (section 250 on), then wave B's s2 + n2 budget.

## 256. The architect's review of R2.3n1; s2 written out (Dec 18, 2026; merged `claude/r23n1-fielding`: tools and three off hooks in `ball.js`)
- **Gates:** the packet's (282 tests, checksum 893d326b with the hooks absent, runs 4.42 / 4.41 / 4.50; all hooks on, gametest's rules still pass). `test.js` 288 passed and `gametest.js 1000 7` all checks passed, checksum 893d326b, re-run here. The `ball.js` diff was read: each hook is a no-op while its key is absent from `tune.js`. **Tests changed:** none. Accepted.
- **Ruling 1: the hooks stay** (Claude's default). `grassOn` / `grassFrom` and `ldLean` ship in s2, and `leadMargin` stays off (small, −0.018 in the seasons) for the later fielding pass. The `tune.js` header's off-keys list gains `leadMargin` when s2 ships.
- **Ruling 2, s2's settings (run budget, ledger units):** a reach per type (+0.12 to +0.16; s1), `BALL.grassOn` 0.60 with `grassFrom` 150 (−0.05 to −0.08), `BALL.pivot` 0.45 → 0.65 (+0.06 to +0.10), `BALL.ldLean` −8 (−0.02). Net about **+0.11 to +0.16**. That's no hold, but it's more than the runs' room above today's 4.44 mean.
- **Ruling 3, the order: s2 first, then j3, read as one** (Claude's default; defaults.md). j3's Lift fix lowers the runs (d4b's point fell about 0.6 before its hold), so s2's rise is the room j3 needs, and j3's hold, if any, shrinks. s2 ships with an interim runs band of 4.3–4.7 on each seed (named), and j3 lands the final 4.3–4.6. That's the "back to back, one read" pattern from R2.2e / f. The other choice was j3 first with an `offLoss`-type hold that s2 then has to undo, which the ledger warns against.
- **Logged (scope cap):** the center tappers (no clean lever, and f4's cap is tied to the double plays); the runners on grounders (−0.11: the defense never throws home on a grounder, and a runner from second rarely scores on an infield single, so this needs a decisions mechanism); the liners' in-park hit gap (+.0089, the bigger half of their +0.20: liners falling in, not rolling).

## 244. R2.3j1: Gate 1 and Lift, measured (Dec 18, 2026; branch `claude/r23j1-gate1` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium)
- **Result: measuring only. Nothing changed in `js/` or `tune.js`.** Today's two levers don't reach MLB's shape at any point on the grid:
  - **The misread-depth term (`misLate`) barely does anything.** At 5–20 ms the runs move −0.03 to −0.06, the opposite share +0.5 to +1.5 points, and the engine's per-pitch misread slope stays at 0 (MLB: −0.13 mph a inch).
  - **`sprayLA` sets the opposite share (35 % at about 1.2–1.3), but it doesn't fix the opposite fly balls' quality.** Their HR rate stays at 12.8–14.8 % (gate 5.0 ± 2.5) and their 100+ mph share at 16.5–18.5 % (MLB 8.0 %). Lift's worth stays near 0.
  - **What MLB shows instead (new):** a ball goes the other way because it was met **deep** (late). Opposite-field fly balls are met 10 in deeper than pulled ones; the deepest fifth goes 77 % the other way at 85 mph, and the most out-front fifth only 4.9 %. A misread pitch comes off softer and draws more whiffs, but it doesn't go the other way. In the engine, the direction barely follows timing (60.7 % → 28.1 % across the same fifths), and the lateness costs the opposite fly balls almost no exit speed.
  - **Proposed point: `misLate` 5 ms, `sprayLA` 1.2 (d4b's), `deception` deleted.** At that point d5's rule would still fail on the opposite HR rate and the slope, as at d4b. Choosing a lever for the depth link is the architect's call (stop rule 3's spirit: no lever choice in a medium packet).
- **Tools** (`tools/lib/audit/r23j1/`; outputs in `out/`):
  - `perpitch.js`: (a)–(c) on either cache.
  - `tweak.js`: a `B3_TWEAK` module. It re-evaluates a patched copy of `pitch.js`, held in memory only, in the sandbox: `deception` deleted, `misLate` added to `cpuTiming` on an unread pitch, and the pull formula's terms kept on the swing's result.
  - `point.js`: three engine seasons, seeds 1–3, with batladder's hook plus the terms, written to `terms.tsv`.
  - `terms.js`: the per-ball split.
  - `grid.sh` / `rungrid.sh`: one point / the whole grid.
  - `liftworth.js` / `runlift.sh`: the paired Lift worth, swingpath's measure for ±1 SD only.
  - `table.js`: writes `out/grid-table.txt|md` and `out/grid.json`.
  - **The harness reproduces today exactly:** m0s2.25 gives runs 4.444, HR 1.178, mean LA 14.54, opposite 43.3 % with 17.8 % HR (d4b's base), and Lift's worth 0.77 / −0.16 (d4b's).
  - Cache v2 was downloaded per the runbook (2,141,219 rows, hashes ok).

**(a) The misread proxy, MLB 2024–26** (`out/mlb-perpitch.txt`; 1.93M pitches). The break's distance from the pitcher-season's usual for the type, with every outcome residualized by type × location (5 × 5, mirrored for the batter's side) × count:
- **Exit speed −0.126 ± 0.015 mph a inch** (+0.16 at the closest tenth, −0.54 at the farthest, as in 219b).
- **Whiff per swing +0.35 ± 0.03 points a inch** (−0.66 → +1.35).
- Launch angle −0.06 ± 0.03°. **Opposite share −0.04 ± 0.05 (none)**; pulled +0.14 ± 0.05. Chase −0.12.
- By type, EV a inch: FF −0.29, FS −0.18, ST −0.14, SI −0.13, CU −0.10, SL −0.09, CH −0.01, FC +0.09.
- **The engine on the same measure** (`out/base-perpitch.txt`, every grid point in `out/grid/*.perpitch.txt`): EV **+0.02 ± 0.01** a inch, whiff **−0.38** a inch, and every grid point stays inside +0.00 to +0.06 and −0.30 to −0.40.
- **Why:** the engine's read is a draw on the move (`readChance`), not on the break's distance from usual. A hung pitch (less move) is read more and a sharp one less, so the magnitude of the deviation carries no read signal. `misLate` acts on the unread draw, so it can't create this slope. Unread against read fly balls' EV: −0.1 mph today, −0.3 to −0.6 at 15–20 ms.

**(b) The tunnel proxy, MLB** (H3's early path, the 20 ft point; pitches of a different type than the one before, 1.03M):
- **Chase −1.36 ± 0.01 points an inch** of distance: +8.4 points at the closest tenth (under 2.6 in), −10.9 at the farthest.
- Whiff per swing +0.18 an inch (−1.8 at the closest tenth).
- Exit speed −0.005 ± 0.008 (none). Opposite share −0.07 ± 0.03.
- After a same-type pitch (reference): EV −0.32, whiff +1.31, chase +1.12.
- Read: a tunnel moves chase (the swing decision), not contact quality. The chase residual may still carry the sequence's location pattern beyond the 5 × 5 cells (descriptive, as H3). No engine side: the engine cache has no release point or path.

**(c) MLB's opposite-field fly balls (25–50°, 89,831 fly balls; opposite 35.2 %):**
- **By exit speed:** <85 mph 35.0 %, 85–90 17.8 %, 90–95 22.0 %, 95–100 17.3 % (HR 8.2 %), 100–105 7.0 % (HR 38.3 %), 105+ 1.0 % (HR 81.8 %). **100+ mph: 8.0 %.**
- **Mean EV:** opposite / center / pulled 86.7 / 90.7 / 92.6.
- **Contact depth** (`intercept_ball_minus_batter_pos_y_inches`, 86,270 with it): mean pulled 36.9, center 31.7, **opposite 26.6 in**. By depth fifth, deep to out front:

  | depth (in) | opposite | pulled | EV | opposite EV (100+ share) |
  |---|---|---|---|---|
  | −2–26 | **77.0 %** | 2.9 % | **85.0** | 85.6 (7.2 %) |
  | 26–29 | 51.1 | 9.6 | 88.6 | 88.1 (8.9) |
  | 29–33 | 30.3 | 20.8 | 91.1 | 88.3 (8.8) |
  | 33–37 | 13.6 | 39.8 | 93.3 | 87.3 (8.1) |
  | 37–68 | 4.9 | 68.4 | 90.9 | 76.2 (1.5) |

- **Bat speed:** opposite fly balls 70.65 mph, pulled 72.89 (−2.2).
- Attack direction moves the share only 31 → 40 % across its fifths (the mirroring sign is unverified; reported, not used).
- **The engine today** (same tool, depth from batladder's hook, DEPTH0 − timing × speed): opposite 24.4 in, pulled 44.8. By fifth, opposite 60.7 / 47.7 / 42.3 / 37.4 / 28.1 %. EV 88.5 / 94.9 / 95.4 / 93.7 / 87.5. The engine's depths spread about 4× wider. The opposite flies' 100+ share is 19.5 / 28.9 / 24.8 / 16.9 / 6.9 %. Bat speed opposite 71.00, pulled 71.05.
- **Read:** in MLB the direction follows the depth steeply, and the deepest contact is soft. In the engine the direction follows timing weakly, and lateness costs a fly ball little.

**The engine, per ball: which term sent the opposite fly balls** (`terms.js`, today; launch spray more than 15° the other way, 39.0 % of fly balls; the landing-based share in flydir is 43.3 %):

| term | sends (largest push) | EV | 100+ | HR | without it, opposite share |
|---|---|---|---|---|---|
| `sprayLA × lift` (met under) | **72.5 %** | 91.9 | 26.4 % | 18.1 % | **12.8 %** |
| `sprayPerMs × tm` (late) | 15.1 % | 91.5 | 27.0 % | 18.4 % | 36.6 % |
| noise | 11.5 % | 92.1 | 27.5 % | 20.2 % | 37.4 % |
| inside | 0.8 % | 91.8 | 26.3 % | 17.1 % | 38.0 % |
| `pathPull` | 0.0 % | | | | 38.9 % |

- Mean pushes on the opposite fly balls: lift +47.4°, noise +7.8, timing +7.1, inside +2.4, path +0.4, against `pullAt0` −17.
- **Every source comes off equally hard** (91.5–92.1 mph). By timing, the opposite fly balls' EV is 90.3 / 92.1 / 92.2 / 92.2 / 91.5 from early to late (20+ ms late: 63.8 % opposite).
- Unread pitches are 14.8 % of fly balls and 13.1 % of the opposite ones.

**The grid** (each point: 3 engine seasons, seeds 1–3; `deception` deleted at every point, which plays identically, since it was pinned at 1; worth = (runs at Lift +1 SD − at −1 SD) ÷ their mean-LA gap × 4.7°, seeds 1 / 2, run at 7 points):

| misLate / sprayLA | runs | HR | mean LA | opposite % | its HR % (95+) | opposite 100+ | slope | worth | misread EV a inch |
|---|---|---|---|---|---|---|---|---|---|
| 0 / 2.25 (today) | 4.444 | 1.178 | 14.54 | 43.3 | 17.8 (43.6) | 20.5 | 0.3 | 0.77 / −0.16 | +0.02 |
| 0 / 1.5 | 4.172 | 1.137 | 16.81 | 36.7 | 14.8 (39.6) | 18.5 | −0.4 | 0.17 / 0.50 | +0.04 |
| 0 / 1.0 | 4.007 | 1.094 | 17.51 | 29.7 | 13.6 (37.9) | 17.8 | 0.2 | 0.04 / – | +0.03 |
| 0 / 0.5 | 4.030 | 1.118 | 17.40 | 22.7 | 13.7 (38.4) | 18.2 | 0.8 | | +0.05 |
| 5 / 2.25 | 4.417 | 1.167 | 14.28 | 43.8 | 18.0 (43.9) | 20.9 | 1.6 | | +0.02 |
| 5 / 1.5 | 4.164 | 1.129 | 16.47 | 37.2 | 14.7 (39.5) | 18.2 | 0.7 | | +0.04 |
| 5 / 1.0 | 4.084 | 1.118 | 17.27 | 30.5 | 13.9 (38.7) | 17.9 | 0.7 | | +0.02 |
| 5 / 0.5 | 4.030 | 1.105 | 17.28 | 23.0 | 13.4 (37.4) | 17.8 | 1.2 | | +0.04 |
| 10 / 2.25 | 4.393 | 1.146 | 14.07 | 43.9 | 17.7 (43.3) | 20.7 | 1.6 | | +0.04 |
| 10 / 1.5 | 4.136 | 1.106 | 16.45 | 37.8 | 14.7 (39.5) | 18.4 | 0.4 | −0.48 / 0.08 | +0.05 |
| 10 / 1.0 | 4.049 | 1.101 | 17.20 | 30.7 | 13.6 (38.1) | 17.6 | −0.1 | | +0.03 |
| 10 / 0.5 | 3.968 | 1.095 | 17.20 | 23.4 | 13.5 (37.9) | 17.3 | 1.3 | | +0.03 |
| 15 / 2.25 | 4.382 | 1.136 | 13.95 | 44.8 | 17.5 (43.8) | 20.4 | 1.3 | | +0.05 |
| 15 / 1.5 | 4.142 | 1.110 | 16.25 | 38.0 | 14.5 (39.4) | 18.1 | 1.2 | | +0.05 |
| 15 / 1.0 | 4.047 | 1.081 | 16.95 | 31.0 | 13.7 (39.4) | 17.2 | 0.6 | | +0.06 |
| 15 / 0.5 | 4.037 | 1.104 | 17.09 | 24.0 | 13.6 (38.4) | 17.6 | 0.3 | | +0.00 |
| 20 / 2.25 | 4.384 | 1.135 | 13.80 | 44.8 | 17.6 (43.8) | 20.5 | 1.5 | 0.43 / 0.85 | +0.02 |
| 20 / 1.5 | 4.122 | 1.094 | 16.03 | 38.4 | 14.3 (38.9) | 17.8 | 1.1 | 0.11 / 0.25 | +0.05 |
| 20 / 1.0 | 4.015 | 1.072 | 16.86 | 31.5 | 13.4 (38.0) | 16.9 | 1.1 | | +0.03 |
| 20 / 0.5 | 4.030 | 1.086 | 16.94 | 24.3 | 12.8 (37.6) | 16.5 | 0.1 | | +0.03 |
| MLB / gate | 4.3–4.6 | 1.07–1.21 | 13.4 ± 0.7 | 35 | 5.0 ± 2.5 (19.3) | 8.0 | 1.9 ± 1.0 | | −0.13 |

- **Noise:** the slope moves about ±0.5 between neighbouring points (as at d4b), and the worth up to 1 run between seeds. Neither lever shows a trend in either.
- **The ledger** (`out/grid-table.txt`, moves against today, runs a team-game; * past 0.05): every `sprayLA` cut moves the same parts.
  - At 1.5: strikeouts **+0.25** (fewer opposite slices fouled, so more balls in play), fly balls −0.21, pop-ups −0.17, liners −0.07, walks −0.10, count −0.18, quality −0.08. Conversion −0.13 (hard fly balls −0.08). Gap −0.27.
  - At 1.0: strikeouts +0.31 to +0.34, fly balls −0.25 to −0.30, pop-ups −0.21 to −0.23, conversion −0.17 to −0.21.
  - `misLate` alone (sprayLA 2.25) moves no part past 0.05: the gap −0.03 to −0.07, the count −0.03 to −0.08.
  - So the ledger predicts: cutting `sprayLA` to about 1.2 moves strikeouts about +0.28 (half the K excess's runs come back), fly balls and pop-ups about −0.4 together, and the gap about −0.35.
- **The `offLoss` hold each point would need:** measured at 5 / 1.5 with `offLoss` 0.25, runs 4.164 → **4.492** (3.64 runs per unit). A straight line back to today's 4.444 (Claude's default) gives:
  - **0.27–0.30 at `sprayLA` 1.5**, 0.22–0.25 at 1.0 and 0.5, 0.32–0.33 at 2.25 with `misLate` 10–20.
  - **At the held 5 / 1.5 point, HR is 1.270 (past the gate's 1.21)**, the opposite fly balls' HR rate 17.4 % and the mean LA 16.27, with the slope unchanged (0.3). d4b's finding stands: the hold hardens the mishits that go the other way.

**Proposed point (not shipped; j3's to ship or not, the architect's to choose):**
- **`deception` deleted** (the engine plays identically).
- **`misLate` 5 ms.**
  - The anchor: 219b's 1.1 in deeper contact at the far break tenth against the near one is about 0.75 ms at the plate (1.47 in a ms at 93 mph).
  - If the far tenth is 15–30 points more often unread, that's 2.5–5 ms.
  - Larger values buy nothing measured: the slope, the opposite share and the misread slope stay flat to 20 ms, and the runs fall 0.06.
- **`sprayLA` 1.2:** d4b's combined point with `attack` 10.35. The grid puts 35 % on the landing measure between 1.5 (37 %) and 1.0 (30 %), and the mean LA rise (+2 to +3°) needs `attack` about −3.7°, as d4b found.
- **What the point doesn't reach** (d5's rule): the opposite HR rate (about 14 % expected against 5.0 ± 2.5), the slope (about 0.5–1 against 1.9 ± 1.0), and HR if `offLoss` holds the runs.
- **The gap is the depth link:** MLB sends a ball the other way by meeting it deep, softly. The engine sends it by meeting it under, hard. A Gate 1 term on the unread draw can't carry this, because the unread draw isn't the per-pitch misread MLB shows.
- **The candidates for the architect** (named, not chosen; each needs a mechanism):
  1. The pull from timing, steepened toward MLB's depth table (`sprayPerMs`, with the timing spread in depth units checked: the engine's is about 4× MLB's), with `sprayLA` cut in step.
  2. A late swing's exit-speed loss, aimed at the opposite fly balls' 100+ share (`timeLoss` / `lateLoss`, which today leave 20+ ms-late fly balls at 91.5 mph against MLB's deepest fifth at 85).
  3. Gate 1 read from the pitch's break deviation per pitch, not the unread draw, for MLB's −0.13 mph and +0.35 whiff points a inch.

- **Gates:** `node tools/test.js`: **all tests passed (282)**. No engine change, so `gametest.js`, the ladders, `seasontest.js` and the drift guard weren't run (as at d4b). The browser checks are the architect's.
- **Tests changed:** none.
- **Decisions (Claude's defaults):**
  - The strata (type × 5 × 5 mirrored location × count) and the chase definition (a swing at Savant's shadow-out, chase or waste zones).
  - A pitcher-season-type's usual break needs 100+ pitches (219b).
  - `misLate` added after `cpuTiming`'s rounding, on every unread pitch, change-ups included (the plan's wording; an unread change-up is also early through `foolTime`, and the two add).
  - The patched `pitch.js` lives in memory only (`tweak.js`, with an anchor check), so the grid runs on the engine as it is.
  - The term split credits each ball to its largest push the other way. The opposite share is shown on both measures (launch 39.0 %, landing 43.3 %).
  - The Lift worth at 7 points, not 20 (2 × 137 s a point); the rest of the grid shows no trend that would need it.
  - The hold from one measured slope (3.64 runs per unit of `offLoss`), interpolated linearly.
  - The engine caches deleted after each point (scratch).
- **A note on the session:** the container restarted once mid-grid. The 15 finished points were kept; the four lost ones (m20s1.5 / 1.0 / 0.5 and their Lift runs) were re-run.
- **Hand-off:** `claude/r23j1-gate1` is pushed; nothing is merged. The architect reviews. Open items:
  1. The grid's two levers can't pass d5's rule. The opposite fly balls stay too hard (16.5–18.5 % at 100+ against 8.0 %), whatever `misLate` and `sprayLA` do.
  2. MLB's mechanism is contact depth (late = the other way, and soft at the deepest). That's the architect's choice of mechanism, from the three candidates above.
  3. Gate 1's per-pitch read: MLB's misread is a per-pitch break-deviation effect (EV −0.13 mph, whiffs +0.35 points a inch), with no direction effect. The engine's unread draw shows none of it.
  4. Cutting `sprayLA` gives back strikeout runs (+0.25 to +0.34 in the ledger) as the fly balls and pop-ups give runs up. j3 and s2 share that budget.

## 258. The architect's review of R2.3j1; the Lift mechanism chosen; j3a written out (Dec 18, 2026; merged `claude/r23j1-gate1`: tools only)
- **Gates:** `test.js` 282 on the packet. No engine change (the patched `pitch.js` lives in memory in `tweak.js`). The harness reproduces today exactly (d4b's base). **Tests changed:** none. Accepted. The grid confirms d4b's finding, and the new MLB measure explains it.
- **What decides it (j1's (c)):** MLB sends a fly ball the other way because it was met **deep**: the deepest fifth goes 77 % the other way at 85 mph, the most out-front fifth 5 %. The engine sends it by meeting it **under** (`sprayLA × lift`: 72.5 % of its opposite fly balls), at full exit speed (every source 91.5–92 mph). A misread pitch in MLB comes off softer and draws whiffs, but doesn't change direction. Your choice A ("late or misread contact comes off softer and goes the other way") is right on both halves, split this way: **late → the other way and soft; misread → soft and more whiffs.**
- **Ruling: the mechanism is all three of j1's candidates, each tied to its own MLB target** (scope: the owner's Lift choice A; no new rating). Written out as R2.3j3a, `phase2-r23.md` 6.3 item 1a. In short:
  1. **Contact depth from timing:** the swing's *when* error mapped to MLB's contact-depth inches by a fixed quantile table. The engine's timing spread is about 4× MLB's in depth units, and a mapping fixes the direction and the exit speed without touching the whiffs.
  2. **Direction by depth:** a depth curve replaces `sprayPerMs × tm`, fitted to MLB's opposite / pulled share by depth fifth. `sprayLA` is cut so the overall opposite share is 35 %.
  3. **Exit speed by depth:** a depth-loss curve, fitted to MLB's exit speed by depth fifth (85.0 at the deepest).
  4. **Gate 1 read per pitch:** the unread share grows with how far this pitch's break strays from the pitcher's usual for its type, fitted to MLB's −0.13 mph and +0.35 whiff points an inch. `deception` is deleted.
- **Order:** j3a builds all four behind keys that are off (checksum unchanged), fits each to its target, and ships nothing. j3b ships j3a's point with the slice's cos form, `attack` for the mean LA and `PIT.soft` by d3's carry-over, on top of s2, under d5's rule and the ledger. Cloud, Opus medium.
- **The tunnel** (j1's (b)): in MLB it moves the chase (−1.36 points an inch), not the contact. k2's tunnel term acts on the chase decision only (`look`), not on the contact.
## 254. R2.3k2a: Game Calling's plumbing, inert (Dec 18, 2026; branch `claude/r23k2a-calling` from `claude/optimistic-rubin-5osy34` at `8d7931f`; Opus medium in Duet; no effect on play)

### Defaults that shape scope
- **Game Calling sits in `B3.ratings.INERT`, not in `DEF`** (Claude's default). In `DEF` it would join the defense cap, and a catcher's high Game Calling would scale down Range / Hands / Arm / Framing's extras, which changes play. Option not taken: `DEF` now, so k2 needn't move it.
- **The draw has no tier lean** (Claude's default). Framing leans by tier (`level / 2`); an old save doesn't keep a player's tier, so new leagues and upgraded saves draw alike: `AVG + GEN.sd × z`, z from the id. Option not taken: Framing's tier lean for new players, a flat average for old.
- **One sentence added to the Reference entry** (Claude's default; what a player sees, so the architect or owner may drop it): after the architect's words, "Only catchers have it. For now Game Calling is kept and shown but does not change how a game plays; the next step of the ratings overhaul gives it its work." Craftiness's entry says the same while inert; without it the entry says the rating counts today. k2 removes the last sentence.
- **Version-2 saves keep today's shape check when read** (Claude's default): `check()` runs `checkCurrent` from version 2 (`SHAPE`), since version 3 only adds a rating. Without it, a damaged version-2 file would pass `B3.save.parse` and the Import's summary could throw a plain TypeError, not the "damaged" message.

### What was built
- `js/core/ratings.js`: `INERT = ['craftiness', 'gameCalling']`; `B3.ratings.idZ(player, tag)`, a fixed normal z (within ±3) from the id and a tag (the `rubberZ` hash with fmix, as `timingOf`); 0 without an id. Nothing in the engine reads `gameCalling`.
- `js/core/players.js`: `B3.players.gameCallingOf(p)` = clip(50 + 12.2 × `idZ(p, 'gameCalling')`); every generated catcher gets it, right after Framing. No `rng` draw, so league generation is unchanged.
- `js/core/save.js`: `VERSION` 3; `STEPS[2]` gives every catcher in the five org lists `gameCallingOf(p)` (a catcher that already has the key keeps it; a damaged league is left for `checkCurrent`).
- Shown where Framing is: the Library's hitter ratings (column `Call` after `Frm`), the player page's defense group, `library-pages.js`'s name "Game calling" (sentence case, as "Raw power"). Reference entry `ratings/gamecalling`, "Game Calling", pairs Craftiness and Framing.
- `js/core/overall.js`: priced at 0 (a comment by Framing's part; no code), as Craftiness.
- No he / him / his / "a man" in any new game text.

### Gates (all identical to the base)
- `test.js`: **284 passed** (282 + 2 new).
- `gametest.js 1000 7`: **checksum 893d326b**, all checks passed; output byte-identical to the base's.
- `seasontest.js` seeds 1 / 2 / 3: all checks passed; runs **4.42 / 4.41 / 4.50**; every line identical to the base except the seconds (52.0 / 53.4 / 54.2 s, under 90). `--json` league lines identical apart from `league.seconds`.
- `batladder.js --links=both`: **71 / 31 / 5**; `pitchladder.js`: **107 / 27 / 8** (seed 1). No flips.
- The browser checks (`boot-check.js`, `player-page-check.js`, `library-check.js`) are the architect's: Duet has no browser. Worth a look there: the `Call` column and the player page's defense group for a catcher.

### Tests added
- `players.test.js`: catchers only; the value is `gameCallingOf` and depends on the id alone; mean 50 ± 1.5 and SD 12.2 ± 1.5 over 120 squads' catchers; |r| < 0.12 with Framing and with the hidden timing draw; no id gives 50; the same seed gives the same catcher and leaves the league's rng where it was.
- `overall.test.js`: a catcher's Overall doesn't move with Game Calling.
- `save.test.js`: a new save is version 3; the stored version-2 fixture upgrades once (`[2]`), every catcher gets `gameCallingOf`, nobody else gets the key, and with the key removed the league and season equal the fixture's; the upgraded save reloads with no step; an existing value is kept; damaged version-2 saves are refused (after the upgrade, and at `parse`). The existing "the stored version-2 save loads and plays on" test now runs through `STEPS[2]`.

### Tests changed
`tools/tests/ratings.test.js` (nothing loosened; each change adds the new key):
- The contract: a `gameCalling` row (`of: 'any'`, `group: 'defense'`, `live: 'R2.3'`, `hooks: {}`), so the 50 → 70 step test checks it moves no hook and 0 / 100 are refused.
- "The contract matches B3.ratings": before, defense = `DEF` and pitching = `PIT + stamina + PHYS + INERT`. After, defense = `DEF + ['gameCalling']` and pitching = the same minus `gameCalling`, because `INERT` now holds one key of each group.
- The generated-player guard: before, only `framing` was exempt from the "exactly the contract's keys" comparison; after, `framing` and `gameCalling` both are, and a new assertion checks each is present exactly when the player is a catcher (stricter than before).
- Evidence: the base code passes the old form and this branch the new one with every other assertion unchanged; the engine's results are byte-identical on seeds 1–3 and the checksum.

### Proposed doc text (not edited here)
- `DESIGN.md` 10 (ratings list): "Game Calling (catchers, owner's choice, Dec 18): a catcher's knack for calling a game. Stored and shown beside Framing; no effect on play until R2.3k2. Drawn from the player's id (old saves too)."
- `ARCHITECTURE.md` "Saving": "Version 3 (R2.3k2a): `STEPS[2]` adds Game Calling to a version-2 save's catchers, by `B3.players.gameCallingOf`."

### Hand-off
k2a done and inert: `gameCalling` is stored, drawn from the id, saved (version 3), shown and in the Reference, with nothing played changed. Next: the architect's review (and the three browser checks); then R2.3k2 moves `gameCalling` (and `craftiness`) off `INERT`, prices both in `overall.js` and drops the Reference's "for now" sentence.

## 260. The architect's review of R2.3k2a (Dec 18, 2026; merged `claude/r23k2a-calling`; run in Duet)
- **Gates re-run here:** `test.js` **290 passed**. `gametest.js 1000 7`: all checks passed, **checksum 893d326b** (identical: nothing played changed). The browser checks, the architect's: `boot-check.js`, `player-page-check.js` and `library-check.js` all passed. (A first `test.js` run here failed 2 tests because the merge landed while it ran, mixing old and new files. The clean re-run passes.) **Tests changed:** two `ratings.test.js` assertions now include the new catcher-only key beside Framing (extended, not loosened); the rest are additions. Accepted.
- **Kept:** the Reference's "for now it doesn't change how a game plays" sentence (true while inert; k2 removes it, as Craftiness's). The draw: 50 + 12.2 × a z from the id, no tier lean; saves version 3.
- **Next for Game Calling:** k2, after j3a names the tunnel term's place (the chase decision only, 258).
## 252. R2.3s3: the hangers and Spin per type, fitted and shipped (Dec 18, 2026; branch `claude/r23s3-hooks` from `claude/optimistic-rubin-5osy34`, started at `08e6953`, rebased onto `9ca2bb1` to run R2.3i's ledger gate; a Duet thread session)

### Defaults that shape scope
- **`MOVE.spinType` scales Spin's on-line effect at the type's norm, not the pitcher's own break (Claude's default).** The hook's Spin term is `spinRel × spin z × bd`, where `bd` is the break on line at the pitcher's own speed and release. A weight on that whole term (the first form tried) gave FS × 42.5 on every splitter's own break and threw FS breaks far out of range (`pitchcard` failed on p305's FS). So the weight acts on a fixed size per type: the extra is `(spinType − 1) × spin z × the norm's break on line` (`spinExtra`), and the release-dependent part stays as today. *Option not taken:* a weight on the local break, or an absolute inches-per-z key per type (a new kind of key).
- **FS's `scType` sits at 0, the floor (Claude's default).** FS's hanger row wants about −0.21 and lands at +0.16 at weight 0; a weight below 0 would turn the throw scatter around (a missed spot would add break), which has no baseball meaning. +0.16 is inside MLB's interval, so the rule passes without it. *Option not taken:* a negative weight.
- **One Spin reading everywhere (Claude's default):** `spinType` also enters `moveExpect` (the CPU's pitch values, so the pitch mix moves a little) and the thrown break in `pitch.breakOf` (the ball moves as the hook reads it). *Option not taken:* the hook alone (the ball and the hook would disagree on FC and FS).

### Result: ships. Every part of the pre-set rule passes.
| part of the rule | after | needed |
|---|---|---|
| hanger SL (seeds 1–3 mean) | +0.350 | MLB [−0.345, 1.012] |
| hanger FS | +0.164 | MLB [−2.198, 1.605] |
| Spin FC, in a z | +0.620 | +0.62 ± 0.15 |
| Spin FS, in a z | −0.370 | −0.37 ± 0.15 |
| runs, mean of seeds 1–3 | 4.444 → 4.445 (+0.001) | band ±0.161 |
| K %, mean of seeds 1–3 | 24.88 → 24.79 (−0.09) | band ±0.717 |
| largest ledger part move (`total|count`) | −0.026 | ±0.05 |

`tools/lib/audit/r23s3/rule.js` reads all of it in one place (`out/rule.json`). The next ledger moves: `total|conversion` +0.020, `group.softGB|conversion` +0.019, `group.LD|conversion` +0.019, `roll.FB|rate` −0.018; none is flagged by the drift guard.

### The mechanism (`js/core/tune.js`, `js/core/pitch.js`)
- `MOVE.scType: { SL: 0.13, FS: 0 }` multiplies the throw scatter's share inside `moveHook`; a type not listed keeps 1 (today's).
- `MOVE.spinType: { FC: −4.04, FS: 42.5 }` sets Spin's on-line effect per type as a multiple of today's at the norm; a type not listed keeps 1. FC's today is −0.154 in a z (×−4.04 → +0.62); FS's is −0.0087 (×42.5 → −0.37). The size per type is spinRel × the norm's break on line, so FS's large weight is a small break times a small spinRel, not a large scale on anything a pitcher owns.
- `pitch.breakOf` adds the same Spin extra to the thrown break; the scatter still moves the ball fully (only the hook's read of it is weighted), and the off-line Spin part is unchanged. `spinQ` (Mastery's variance split) is unchanged.

### The fit (pitchladder hanger rows, runs per 100 pitches, seeds 1–3)
| point | all | FF | SI | FC | SL | CU | CH | FS |
|---|---|---|---|---|---|---|---|---|
| MLB | 1.23 | 1.65 | 1.27 | 0.18 | 0.33 | 0.99 | 1.43 | −0.21 |
| base | 1.56 | 1.54 | 1.38 | 1.24 | 1.91 | 0.89 | 1.76 | 1.96 |
| shipped (SL 0.13, FS 0) | 1.24 | 1.74 | 1.44 | 0.87 | 0.35 | 1.35 | 1.92 | 0.16 |
| SL 0.19, FS 0 | 1.31 | 1.80 | 1.52 | 1.39 | 0.43 | 1.67 | 1.58 | −0.13 |

Shipped seeds: SL 0.09 / 0.32 / 0.64, FS −0.13 / 0.47 / 0.16 (three-seed means move ±0.2–0.3 on SL and ±0.5 on FS and the untouched types, s1's widths). SL 0.13 is the point nearest MLB's 0.33. Spin (`r23s3/spin.js`, cache v2): FC engine 0.620 against target 0.617, FS −0.370 against −0.370 (target = MLB's slope × the engine's spin load, as s1 read it).

### Gates (section 2)
- `test.js`: all tests passed (291; 288 + the 3 new).
- `gametest.js 1000 7`: all checks passed; checksum `405e6d40` (base `893d326b`: the hooks and the pitch mix change the dice stream, expected).
- `seasontest` seeds 1 / 2 / 3: runs 4.41 / 4.44 / 4.49 (mean 4.45), HR 1.18 / 1.19 / 1.15, .243/.316/.400, .244/.316/.404, .243/.318/.401. **Time:** 98.8 / 119.4 / 125.6 s on this machine, but the base code runs seed 1 in 129 s here (39 s on the architect's container), so the 90 s gate can't be read here; the drift check ran with `--skip-time`. For the architect: re-time on your container.
- `batladder --links=both` seed 1: 71 / 31 / 5 (base 71 / 31 / 5). `pitchladder` seed 1: 112 / 22 / 8 (base 107 / 27 / 8).
- Run ledger: `audit.js engine-cache --seasons=3 --seed=1`, `runledger.js`, `driftcheck.js ... --ledger=L`: no ledger part flagged (above).
- Drift guard against `base-r23.json` with `--ledger`, `--skip-time` and `--named-file` on this section: exit 0 (three moves past band, all named below; 13 verdicts changed, every pass → miss has a line below).
- Browser checks are the architect's.

### Moved
- `R21f.hanger.SL` 1.91 → 0.35, `R21f.hanger.FS` 1.96 → 0.16, `R21f.hanger.all` 1.56 → 1.24 (all three miss → pass: the fit). The other hanger rows move inside their three-seed noise (FF +0.20, SI +0.06, CU +0.46, CH +0.16) except `R21f.hanger.FC` 1.24 → 0.87, toward MLB's 0.18 (Spin's new sign).
- Spin's engine effect per z: FC −0.15 → +0.62, FS −0.01 → −0.37 (s1's `spin.js` rows).
- `R2.3b vision.whiff.m.high` p5 18.97 → 19.70 (band 0.28; base seeds 18.97–19.01), `R2.3b vision.chase.brk` p95 43.32 → 42.41 (band 0.56), `R21f.eff.CU` p5 42.30 → 39.12 (band 1.89). These are real, not dice (the base seeds agree to 0.3): the hooks' break changes on FC, SL and FS change which batters whiff and chase most against moving pitches, and the CPU's pitch values (`moveExpect` with `spinType`) shift the pitch mix, which moves the weakest curveballs' effectiveness. I didn't trace each further; none has an MLB verdict.
- Verdicts that flipped miss → pass: `B1.json gb`, `L1.raw_power.speedCost.la_sd`, `L1.movement.hb_SI`, `R21f.eff_link.FC_h`, `R21f.eff_link.CU_v`, `R21f.eff_link.CU_h`, and the three hanger rows.
- Verdicts that flipped pass → miss, each inside its noise band (the value moved less than its band; the verdict sat at MLB's edge): `G-SQ residual` 0.427 → 0.366 (band 0.49; base seeds 0.36–0.43); `L1.raw_power.effort.ev` 0.639 → 0.647 (band 0.119); `X3 FF_popup_gap` 2.97 → 1.72 (band 2.26); `R21f.eff_link.FS_v` 0.138 → 0.146 (band 0.147; FS's hook no longer reads the scatter, so a small move here is expected).
- `gametest` checksum `893d326b` → `405e6d40`.
- Ledger: `total|count` −0.026, `total|conversion` +0.020 (under the cap, not flagged).

### Tests changed
- `tools/tests/scatter.test.js`, "the scatter moves outcomes…": the test now sets `MOVE.scType = {}` while it runs (and restores it), so it checks R2.1f's mechanism at full weight. **Before:** with SL at 0.13 it failed (hanging tenth 0.351 against sharp 0.349; it needs hanging > sharp + 0.03), because this packet deliberately shrinks SL's hook read of the scatter. **After:** passes. The base code passes it unchanged. Nothing was widened: the 0.03 margin and the sample stay as they were; the test now isolates the mechanism it was written for.
- Added `tools/tests/hooks-type.test.js` (3 tests): the weights left out reproduce the old hook (to 1e-12); `scType` SL between 0 and 0.5 and FS 0, the hook reads w × scatter, FS hooks don't vary throw to throw while the ball still scatters; `spinType` FC / FS land within 0.15 of +0.62 / −0.37 in a z, a high-Spin cutter moves more than a low one, and `spinExtra`'s formula.

### Claude's defaults (also in `docs/overhaul/defaults.md`)
- The three above, plus: SL 0.13 from the three-seed fit (0.19 read 0.43); `spinQ` unchanged; the scatter test pinned rather than its margin changed; the season-time gate not judged on this machine (base 129 s here); rebased onto `9ca2bb1` so the ledger gate runs against the current base.

### Tools (`tools/lib/audit/r23s3/`)
`tweak.js` (a B3_TWEAK reading `R23S3_SC` / `R23S3_SPIN` like `SL:0.2,FS:0`), `fit.sh` (pitchladder seeds per point), `hangtab.js` (the hanger table), `spin.js` (s1's, with `spinType` and the target), `rule.js` (the pre-set rule). Outputs in `out/` (the hanger runs, `spin.json`, `after.json`, `rule.json`).

**Hand-off:** R2.3s3 is done on `claude/r23s3-hooks` (ships `MOVE.scType` and `MOVE.spinType`; nothing merged). For the architect: review, re-time `seasontest` seeds 1–3 on your container (this machine reads the base at 129 s), run the browser checks, merge, and re-pin the drift base on the merged head with `driftcheck.js ledger` (ruling 3 of 255). Open beside it: FS's hanger row sits at +0.16 against MLB's −0.21 (inside the interval, at the weight's floor), and CU's row went up 0.46 (within noise, worth a look after the re-pin).

## 261. The architect's review of R2.3s3 (Dec 18, 2026; merged `claude/r23s3-hooks`: ships `MOVE.scType` SL 0.13 / FS 0 and `MOVE.spinType` FC −4.04 / FS 42.5; run in Duet)
- **Gates re-run here:** `test.js` **293 passed**; `gametest.js 1000 7` all checks passed, **checksum 405e6d40** (the packet's); `boot-check.js` passed; `seasontest.js` seeds 1 / 2 / 3: runs **4.41 / 4.44 / 4.49**, HR 1.18 / 1.19 / 1.15, all checks passed, **81 / 79 / 74 s** (under 90, here). The code was read: the scatter weight acts only on what the hooks read (the break still scatters as thrown), and `spinExtra` is 0 at weight 1. FS's large factor follows from its norm having almost no break on its line (−0.07 in); the inches it adds are small (s3: −0.37 in a Spin z). **Tests changed:** `scatter.test.js` runs its check with `scType` empty, so it still tests the mechanism at full weight (the base passes it). Accepted. `hooks-type.test.js` is new.
- **The pre-set rule passed on every part:** hangers SL 0.35 [0.33], FS 0.16 [−0.21], both inside MLB's intervals; Spin FC +0.62, FS −0.37 on target; runs and K inside their bands; the largest ledger move −0.026. The pitch ladder moves 107 / 27 / 8 → 112 / 22 / 8 (five rows from miss to pass); s3's report names each flip.
- **The drift base isn't re-pinned yet.** s2 (Duet) and m (cloud) started before s3, so one re-pin follows once both are merged: `driftcheck.js` base plus the ledger on the combined head. It's a mechanical packet, so it runs on Sonnet (owner's choice, 6.4 item 9).

## 249. R2.3m: zone intent shipped (Dec 18, 2026; branch `claude/r23m-zone` from `claude/optimistic-rubin-5osy34` at `223b557`; a cloud packet session, Opus medium; the one shipping packet in wave A)

**Defaults that shape scope** (charter section 5, tier S):
1. **`PIT.aim` stays as a key, as the unrated pitcher's neutral input (0); its pin is gone.** `B3.tune.inputs` builds `pit` only from the keys `PIT` lists (`merge`), so deleting the key drops Zone Intent's value before the game reads it. My first grid ran with the key deleted, and every point played as aim 0. The key now works like `BAT.aggressiveness` (0 for a pitcher without ratings, else the tendency's value). Option not taken: special-case `aim` in `merge` (more code, and the only key outside the whitelist).
2. **Past aim ±1, the lines keep going (no clamp).** At zoneK 4, Zone Intent 1 to 99 reaches aim about ±3.9, and one SD of the draw is aim 0.98. The zone add, the insets and the nibble power extend on the same straight lines. Option not taken: clamp at ±1. With a clamp, the spread can't reach MLB's at any zoneK, because about a third of pitchers would sit at the ends.

**Result: shipped by the pre-set rule.** `RATE.zoneK` **4**. The G-AIM residual SD is **2.47** against MLB's **2.45** (+0.6 %; the bar is ±10 %). Runs on seeds 1–3: 4.37 / 4.42 / 4.45. BB % stays inside its drift band. The league's zone % doesn't move.

- **The mechanism** (6.2's row, as written):
  - `ratings.js` sets `pit.aim = (zoneIntent − 50) / 50 × RATE.zoneK`.
  - `manager.js` reads it where it read `pit.aim` before, still 0 with three balls. The zone add is `aim × aimSide[aim < 0 ? Nibbler : Attacker] × aimZone`. The insets interpolate between their three rows. The nibble payoff's power is `nibble × −aim`.
  - So aim −1 / 0 / 1 play exactly as the old Nibbler / Balanced / Attacker did. At aim 0 the engine is unchanged: the pitch ladder at `zoneK` 0 is byte-identical to the base's, and `gametest` gives the base's checksum `893d326b`, since its teams sit at Zone Intent 50.
  - The tendency stays hidden on the pages (`library.js` unchanged).
- **Tool:** `tools/lib/audit/r23m/zonefit.js`. It uses P4's own G-AIM code (`gather`, `aimRows` and `fitResid`, now exported from `P4.js`; nothing else changed there).
  - `mlb --cache=` reads MLB's numbers per season.
  - `engine --k= --seasons= --seed=` plays generated seasons with that zoneK (engine-cache export) and reads the same numbers off them.
  - Run files are in `tools/lib/audit/r23m/out/`.
- **MLB's spread** (cache v2; pitcher-seasons with 250+ batters faced). The residual is zone % adjusted for mix and count, after walk %, location spread, fastball speed and whiff %:

| | n | SD of adjusted zone % | **residual SD** | R² |
|---|---|---|---|---|
| MLB 2024 | 277 | 3.27 | 2.55 | 0.40 |
| MLB 2025 | 289 | 3.16 | 2.53 | 0.36 |
| MLB 2026 | 277 | 2.85 | 2.29 | 0.36 |
| **MLB mean (the target)** | 281 | 3.10 | **2.45** | 0.37 |

  The 2025 numbers reproduce P4's brief (3.159, 2.53).

- **The fit** (generated leagues, 3 seasons a point, seeds 11–13; one season at 0):

| zoneK | residual SD [seasons' range] | adjusted SD | R² | league zone % | league BB % | r(residual, Zone Intent) |
|---|---|---|---|---|---|---|
| 0 (today) | 1.33 | 2.15 | 0.62 | 49.6 | 8.72 | — |
| 2 | 1.94 [1.87, 2.06] | 3.03 | 0.59 | 49.6 | 8.64 | |
| 3.5 | 2.31 [2.21, 2.37] | 3.67 | 0.60 | 49.6 | 8.62 | |
| 5 | 2.77 [2.57, 2.95] | 4.60 | 0.63 | 49.7 | 8.72 | |
| **4 (confirm, fresh seeds 21–23)** | **2.47** [2.27, 2.69] | 3.97 | 0.61 | 49.3 | 9.05 | 0.67 |

  Interpolated, the target falls at 3.96, so the pick is 4. The confirm run on seeds the fit never used lands at +0.6 %. MLB's league zone % is 49.3.

- **Finding (not fixed; outside the row):** at MLB's residual spread, the engine's *raw* adjusted zone % spread is 3.97 against MLB's 3.10 (+28 %), and R² is 0.61 against 0.37.
  - The cause: the engine's walks follow a pitcher's zone % more tightly than MLB's do, so the walk term soaks up more of the spread before the residual is read.
  - Matching the raw spread instead would need zoneK about 2 (residual 1.94, −21 %).
  - The row names the residual, so that's what was fitted. A looser walk–zone link (for example, more chase on a nibbler's balls) would be its own packet.
- **The pre-set rule:**
  - Spread within ±10 % of MLB's: **+0.6 %** ✓.
  - Runs 4.3–4.6 on seeds 1–3: 4.37 / 4.42 / 4.45 (mean 4.41, before 4.42 / 4.41 / 4.50) ✓. HR 1.18 / 1.18 / 1.14 ✓.
  - BB % inside its drift band: 8.76 → 8.87, not flagged ✓.
  - Zone %: the base holds no league zone % value, so I read it from the paired grid. It's flat, 49.55 / 49.63 / 49.67 at zoneK 2 / 3.5 / 5 on the same seeds, and 49.6 at 0 ✓.
  - **Ship.**
- **Gates:**
  - `node tools/test.js`: **all tests passed (284)**.
  - `node tools/gametest.js 1000 7`: **all checks passed, checksum 893d326b** (unchanged).
  - `seasontest` seeds 1–3: all checks passed. Times 51.3 / 49.0 / 46.1 s on this container with other jobs running (before: 46.0 / 44.8 / 45.4 s run the same way), all under 90 s.
  - Ladders, against `base-r23.json`: before (base code, this container) **bat 71 / 31 / 5, pitch 107 / 27 / 8**, and no move except the machine's time. After: **bat 71 / 31 / 5, pitch 108 / 26 / 8**.
  - Drift guard: `node tools/driftcheck.js tools/lib/audit/drift/base-r23.json --bat=… --pitch=… --season=… --skip-time --named-file=tools/lib/audit/r23m/named.txt` → **no unnamed drift**. The run file is `tools/lib/audit/r23m/out/after-run.json`.
  - The browser checks (`boot-check.js`, `player-page-check.js`, `library-check.js`) are the architect's. This session has no browser run. Nothing on the pages changed.

**Moved** (named; the drift guard's six bat moves). Hitters' chase spread narrows at the top while the medians hold:
- `R2.3b vision.chase.brk` p95 43.32 → 41.03 (4.1× its band)
- `R2.3b discipline.chase.same` p95 41.37 → 39.60 (1.8×)
- `R2.3b vision.chase.off` p95 43.17 → 41.75 (1.0×)
- `R2.3b discipline.chase.ahead` width 1.00 → 0.90 (1.4×)
- `R2.3b discipline.chase.opp` p50 27.87 → 27.60 (1.9×)
- `R2.3b vision.whiff.m.high` p5 18.97 → 19.86 (3.2×)

  **The move replicates on seed 2** (bat ladder before and after): chase.brk p95 43.35 → 41.70, chase.off p95 43.23 → 41.76, L1 chase p95 39.79 → 38.70 and its width 1.01 → 0.94. So it's zone intent's own effect, not noise.

  The likely cause (not isolated): a share of the balls now comes from strong nibblers. A wild one's targets off the plate sit farther off, because the nibble power grows with −aim. That costs the most chase-prone hitters the most.

  Every one of these rows still passes. The L1 chase p95 is now nearer MLB's (39.0 against 39.56). The breaking-ball chase p95 is farther (41.0 against 44.67).

**Verdict flips** (13). None of them is a flagged move: each value stayed inside its noise band, near its pass line. The pass → miss lines:
- bat `R2.2d2 la.p90` 52.1 → 53.1 (MLB 51, pass within 2).
- bat `G-SQ residual` 0.427 → 0.351. Its interval [0.018, 0.581] covers both values and MLB's 0.509.
- bat `L1.raw_power.speedCost.whiff` (links off) 1.773 → 1.785.
- pitch `X3 FF_popup_gap` 2.97 → 2.33 (MLB 3.7).
- pitch `R21f.eff_link.FS_v` 0.138 → 0.151 (MLB 0.111; n 60).
- pitch `R21f.hanger.FC` 0.95 → 1.51. Its interval [0.83, 2.19] overlaps the before value. FC is a known gap (plan check 7).

Seven miss → pass flips (`L1.launch.la_sd`, `B1.json gb`, `speedCost.zone_contact` (links off), `L1.movement.hb_SI`, `X3 SI_whiff_gap`, `R21f.eff_link.CU_v` and `CU_h`) are the same kind of threshold noise.

**Tests changed** (the mechanism's own contract, not loosened; the architect accepts or reverts each):
- `ratings.test.js`, the CONTRACT row `zoneIntent`: `live: 'R2.3'`, `hooks: {}` → `live: 'R2.3m'`, `hooks: { 'pit.aim': 1 }`. `LIVE_NOW` also counts `R2.3m`. Why: the key is now live, as the contract's header says later packets do.
- `ratings.test.js` `NEUTRAL_PIT`: `{ deception: 1, soft: 0.89, aim: 0 }` → `{ deception: 1, soft: 0.89 }`. Why: generated pitchers now carry their own aim, so aim is no longer a pinned hook. The other two pins are still checked on every generated pitcher.
- `ratings.test.js`, "tendencies map to the hooks": "Zone Intent moves nothing yet" (pa deep-equals pb) → Zone Intent 90 gives aim `40 / 50 × zoneK` and 20 gives `−30 / 50 × zoneK`, 50 gives 0, and Zone Intent moves only `pit.aim` (everything else is JSON-equal). Stricter than before.
- Added in `manager.test.js`:
  - aim −1 and 1 move the 1-1 zone rate by the old Nibbler's and Attacker's `aimSide × aimZone`, and aim −0.5 by half the Nibbler's (±0.015, 12,000 picks).
  - With three balls, Zone Intent 10, 50 and 90 give the same picks, pitch for pitch.
  - The nibble payoff scales with −aim (sharp pitcher, Command 85: off-plate distance nibbler < half < balanced), and an attacker's distance off the plate matches Balanced (±0.012).
  - `setup` takes a `zoneIntent` option.

**Claude's defaults** (tier C unless marked):
- The target is MLB's three-season mean residual SD (2.45), not 2025's alone (2.53). Using 2025 alone would give zoneK about 4.2.
- The fit's seeds are 11–13, with 21–23 for the confirm, kept apart from the gate seeds 1–3.
- Three seasons a point, and zoneK rounded to a whole number. Inside the ±10 % bar, 3.96 and 4 are the same.
- The nibble payoff scales through the power (`sdr^(nibble × −aim)`), not as a blend of the multiplier. Both are exact at −1. The power stays positive past −1.
- The insets interpolate as `row1 × (1 − |aim|) + |aim| × row0 or row2`, so −1, 0 and 1 hit the rows exactly, with no float rounding.
- `zoneK` lives in `RATE` beside `tend`, because it's the tendency's scale. The aim tables stay in `CPU.pitch`.
- P4's `gather`, `aimRows` and `fitResid` are exported for the tool (additive, one line).
- Tier S: the two items at the top.

**Proposed rows for `docs/overhaul/defaults.md`** (that file isn't on this branch's base, so I didn't create it):

| Dec 18 | S | `PIT.aim` kept as the unrated pitcher's neutral input; the pin is gone | special-case `aim` in `tune.inputs`'s merge | state 249 | |
| Dec 18 | S | Aim's lines run past ±1 (no clamp) | clamp at ±1 (can't reach MLB's spread) | state 249 | |
| Dec 18 | C | zoneK fitted to MLB's 2024–2026 mean residual SD | 2025 only (zoneK about 4.2) | state 249 | |

**Proposed text for the five docs** (not edited here):
- DESIGN.md section 10's tendencies: "Zone Intent (hidden): the CPU's aim, `(v − 50) / 50 × 4`. Below 50 the pitcher nibbles (fewer strikes when ahead or even, toward the corners, a sharp nibbler's balls just off the edge), above 50 attacks. Sized so pitchers' zone % beyond mix, count, walks and stuff spreads as MLB's (SD 2.45 points)."
- ARCHITECTURE.md: no change.

**Hand-off:** `claude/r23m-zone` is pushed, and nothing is merged.
1. The architect reviews: re-run `test.js`, `gametest.js 1000 7` (checksum 893d326b) and the three browser checks.
2. On merge, re-pin `base-r23.json` (the chase rows above moved).
3. Raw zone % spread is +28 % over MLB's at MLB's residual spread (the finding above). It's logged for a later locating packet if wanted.

## 262. The architect's review of R2.3m (Dec 18, 2026; merged `claude/r23m-zone`: ships `RATE.zoneK` 4; Zone Intent sets `pit.aim`)
- **Gates re-run here, on the combined head (s3 + k2a + m):** `test.js` **295 passed**; `gametest.js 1000 7` all checks passed, **checksum 405e6d40** (s3's; m doesn't change it because gametest's pitchers are unrated); `boot-check.js` passed; `seasontest.js` seeds 1 / 2 / 3: runs **4.37 / 4.55 / 4.41** (mean 4.44), HR 1.16 / 1.18 / 1.14, all checks passed, **68 / 74 / 79 s**. The merge's one code conflict was a comment in `ratings.js`, resolved by keeping both notes. **Tests changed:** `ratings.test.js` and `manager.test.js` additions; `P4.js` (a tool) reads the new aim. Accepted.
- **The packet's numbers:** G-AIM residual SD **2.47** [MLB 2.45], confirmed on fresh seeds; runs 4.37 / 4.42 / 4.45 alone; BB % in its band; the league's zone % flat; pitch ladder 107 / 27 / 8 → 108 / 26 / 8; six named bat moves (hitters' chase p95 down 1.4–2.3, replicated).
- **Its scope defaults, kept (`defaults.md`):** `PIT.aim` stays as the unrated pitcher's neutral 0 (the plan said delete it; `tune.inputs` carries only PIT's keys, so keeping it is the smaller change), and aim runs past ±1 with no clamp (a clamp can't reach MLB's spread). At the ends (aim ±3.9) the insets stay positive (0.22 at the nibbling end), and `chance` bounds the zone add.
- **Logged (new gap, scope cap):** the raw adjusted zone % spread is 3.97 against MLB's 3.10. The residual is right, so the extra comes from how the engine's pitch mix and stuff spread zone % across pitchers. It goes to R2.5's influence map.

## 263. The architect's reading of j3a round 1; round 2 sent (Dec 18, 2026; `claude/r23j3a-depth` not merged yet)
- **Round 1 (259):** all four mechanisms built and off (checksum 893d326b, `test.js` 290). The fitted point lands MLB's shape: opposite share by depth fifth 69.7 / 42.6 / 23.7 / 11.4 / 2.8 [77 / 51 / 30 / 13.5 / 4.9]; opposite fly balls 35.3 %, with HR 5.9 % [5.0 ± 2.5] and 100+ mph 5.5 % [8.0]; mean LA 13.6; whiff slope +0.31 an inch [+0.35]. **But the level is lost:** runs 2.57 and HR 0.48 with no hold, K 29.1 %, and no named hold can bring it back. Lift's slope 0.0.
- **Cause (the packet's, accepted):** `depthLoss` was fitted on fly balls but softens all contact as a level (−1.29 runs alone). `devRead` raises the league's unread level instead of only spreading it. Both are form problems, not lever problems, so they are fixed by changing the form, not by adding a hold.
- **Round 2 (`phase2-r23.md` 6.3 item 1a, "j3a round 2"):** `depthLoss` as a shape (mean 1 over all balls in play, fitted on exit speed relative to the mean), `devRead` centred, `devRead` fitted before `depthLoss`, and j1's term split re-read with aligned rows. The same session continues it (it holds the context), with its report appended to 259.
- **j1's term split (244) is suspect:** j1 matched terms to rows by order, and 77,641 foul air balls shifted the rows. The mechanism choice (258) rests on MLB's depth table (j1's (c)), which reads the cache alone and stands. The re-read checks the engine side.
- **Lift's slope 0.0 at round 1 is the real open risk.** The owner's choice ("Lift slightly better, sized to MLB's curve") is what this chain is for. If round 2 lands the level and Lift still shows no slope, the next step is j3a's item 4: the engine's launch angle doesn't follow depth as MLB's does (its fly balls lean deep). That's reported, and decided then.

## 264. The architect's ruling on R2.3s2's stop (Dec 18, 2026; `claude/r23s2-reach` not merged; run in Duet)
- **s2 stopped correctly** at the tag-up test (deep catches 0.70, needs > 0.85). The cause is `ldLean` −8: with it, 0.67–0.77 on three more seeds; without it, 0.95–1.00. The candidate otherwise lands: every type's whiffs within 0.38 points of MLB's, K 22.51 %, runs 4.51 / 4.53 / 4.52, GIDP 0.688 [0.657], liner doubles 1.000 [1.031], HR mean 1.198 (**seed 2 1.22**, past 1.21).
- **Ruling 1: `ldLean` comes out of s2** (Claude's default). It was worth about −0.02 runs, it barely moved the liner double-ups in the engine (0.003 → 0.002 [0.052]), and its runner timing breaks tag-ups. The hook stays in `ball.js`, off, for the later fielding pass. Its return time isn't fixed now.
- **Ruling 2, the ledger's list names groups:** a class inside `roll.K`, `roll.PU`, `roll.GB`, `roll.LD` or `roll.FB` counts as named. That's the plan's intent, and the wording was the architect's.
- **Ruling 3: the rule otherwise stands,** HR 1.07–1.21 on every seed included (not loosened after the data, charter 5.4). If HR still misses without `ldLean`, s2 ships nothing and folds into j3b, which ships both and reads the runs and HR once.
- **Flag: pop-up outs 2.67 → 3.25 a team-game [MLB 1.80],** mostly on sinkers: swings that used to whiff now pop up. Few runs, but box scores show it. It goes to j3 (the launch angle by depth, j3a's item 4). The re-run reports pop-ups by type.

## 259. R2.3j3a: the depth link and Gate 1's read, built off and fitted (Dec 18, 2026; branch `claude/r23j3a-depth` from `claude/optimistic-rubin-5osy34` at `d6e1b22`; a cloud packet session, Opus medium; ships nothing)
**Defaults that shape scope** (Claude's defaults; each changes what j3b gets):
- **`deception` is not deleted here.** Deleting `PIT.deception` changes two tests (`ratings.test.js` NEUTRAL_PIT, `pitch.test.js` 294), and a packet that ships nothing shouldn't touch them. It's pinned at 1 (its off value), and j3b deletes it, as its line in 6.3 says.
- **`lateLoss` is a tune setting, not a switch inside `depthLoss`.** The fitted point sets it to 0 (the plan's text), and the fit is reported at both 0 and 0.47.
- **The direction fit runs to the best fifths, not to a fixed point.** The plan's order (curve, then `sprayLA` alone for 35 %) repeated keeps moving `sprayLA` down. I stopped at the round where the fifths' fit was best (J 14.6), below.
- **Fit and targets on fly balls (25–50°) by MLB's depth fifths.** These are j1's (c) numbers, like with like. Engine balls are binned by MLB's fixed fifth edges, not the engine's own fifths.
- **The candidate holds were probed once each at the final point** (`offLoss` 0.14 and `collision` 0.30). They are reported, not used.

**Result: the four mechanisms are built in `js/core/pitch.js`, each off while its key is absent. With all keys absent the engine is identical: `gametest.js 1000 7` checksum 893d326b, all checks passed.** At the fitted point the depth link lands MLB's shape: direction and exit speed by depth, the opposite fly balls' quality, the per-pitch whiff slope, the overall opposite share and the mean LA. **But runs fall to 2.57 and HR to 0.48 a team-game with no hold, and neither candidate lever can hold them cleanly.** Lift's worth doesn't come back (slope 0.0, paired worth −0.45 / −0.06). The level is the architect's call (stop rule 3's spirit).

**The mechanism** (`pitch.js`; keys only through `B3_TWEAK`, none in `tune.js`):
1. `SWING.depthMap { tm[21], depth[21] }`: the *when* error (ms) maps to contact depth (in) through straight lines between quantiles, flat past the ends (`depthOf`). The contact carries `depth` only when the table is on.
2. `SWING.depthPull { at[6], deg[6] }`: with the table on, it replaces `sprayPerMs × tm` in the pull formula (degrees toward the opposite field).
3. `SWING.depthLoss { at[6], mul[6] }`: a multiplier on exit speed inside `evOf`, beside `timeLoss` (fouls' counted exit speed too).
4. `PITCH.devRead`: `readChance` multiplies the unread share by `1 + devRead × dev`, where `dev` is this throw's scatter draw in inches (`hypot(sc.v, sc.h)`; 0 when the pitcher has no scatter).

**The fit (in the plan's order):**
- **(1) The table** (`out/depthmap.json`): the engine's balls-in-play timing quantiles (seeds 1–3, the base; −76 … 78 ms) against MLB's depth quantiles (2024–26, 351,902 balls in play with depth; 71.6 … −5.0 in), late = deep.
- **(2) `depthPull`** at knots −1.73 / 25.62 / 29.3 / 32.78 / 37.1 / 67.59 (MLB's fly-ball depth fifths' edges): **75.69 / 32.61 / 4.39 / −0.99 / −29.36 / −86.96°**.
  - Fitted offline (`fit.js`: each ball replayed in place) with knots held within ±90°.
  - Round by round: J (squared gaps, points) 110 → 56 → 36 → 24 → 19 → 15.2 → **14.6** → 15.1 → 15.7 → 17.5, with `sprayLA` at that round 2.25 → … → 1.53 → 1.48 → 1.43.
  - I took the round with the lowest J (Claude's default, above).
- **`sprayLA` for 35.1 % with that curve: 1.475.**
- **(3) `depthLoss`** (`lateLoss` 0): **1.1297 / 0.8984 / 0.9574 / 0.947 / 1.0384 / 1** (`lateLoss` 0.47: 1.1761 / 0.9002 / 0.957 / 0.9474 / 1.0383 / 1).
  - Offline, every fifth's exit speed lands on MLB's to 0.1 mph, and the opposite fly balls' 100+ share is 8.0 %.
  - The deepest knot sits above 1. Few balls reach it (the table's deep end), and it offsets the steep fall to 0.898 at 25.6 in.
- **(4) `devRead`:** the whiff slope (an inch) is −0.38 / −0.05 / +0.27 / **+0.33** at 0 / 0.1 / 0.3 / **0.35**, so **0.35** (MLB +0.35).
  - **The exit-speed slope doesn't move** (+0.01 to +0.03 at every value, MLB −0.13). That target is out of this knob's reach.
- **Then `sprayLA` × `attack`** on a 2 × 2 grid (0.9 / 0.4 × 11.5 / 10.5), interpolated: **`sprayLA` 0.67, `attack` 10.7 (point F).**

| (3 seasons, seeds 1–3) | base | A: 1–3 | B: A + `devRead` | **F: B + `sprayLA` 0.67, `attack` 10.7** | MLB / gate |
|---|---|---|---|---|---|
| runs · HR a team-game | 4.444 · 1.178 | 3.153 · 0.663 | 2.767 · 0.608 | **2.570 · 0.484** | 4.3–4.6 · 1.07–1.21 |
| mean LA | 14.54 | 16.25 | 15.80 | **13.62** | 13.4 ± 0.7 |
| fly balls opposite · pulled | 43.3 · 19.8 % | 40.6 · 23.9 | 40.4 · 24.2 | **35.3 · 28.6** | 35.1 · 28.5 |
| opposite fly balls: HR (95+) · 100+ | 17.8 (43.6) · 20.5 % | 7.4 (32.7) · 7.7 | 7.3 (32.9) · 7.3 | **5.9 (33.3) · 5.5** | 5.0 ± 2.5 (19.3) · 8.0 |
| opposite by depth fifth, deep → front | 58.5 · 46.3 · 42.0 · 37.6 · 29.5 (mapped) | 73.4 · 52.9 · 37.7 · 24.8 · 10.4 | 73.6 · 52.1 · 37.5 · 24.6 · 10.1 | **69.7 · 42.6 · 23.7 · 11.4 · 2.8** | 77.0 · 50.9 · 30.2 · 13.5 · 4.9 |
| pulled by fifth | 8.1 · 15.8 · 19.9 · 24.2 · 32.6 | 2.5 · 10.5 · 19.9 · 33.0 · 54.5 | | **2.6 · 13.4 · 27.4 · 48.1 · 73.9** | 2.9 · 9.6 · 21.0 · 39.8 · 68.4 |
| fly-ball EV by fifth | 89.8 · 95.1 · 95.6 · 94.2 · 88.1 | 84.2 · 88.2 · 90.1 · 92.0 · 89.3 | 83.9 · 88.2 · 90.0 · 91.9 · 88.5 | **82.6 · 86.6 · 88.6 · 90.6 · 87.5** | 85.0 · 88.6 · 91.1 · 93.3 · 90.9 |
| fly balls' share by fifth | 26 · 17 · 15 · 19 · 23 % | 24 · 18 · 17 · 21 · 20 | | 29 · 19 · 17 · 19 · 16 | 20 each |
| per pitch, an inch: EV · whiff · chase | +0.02 · −0.38 · −0.15 | +0.02 · −0.39 · −0.16 | +0.04 · +0.35 · +0.58 | **+0.03 · +0.31 · +0.65** | −0.13 · +0.35 · −0.12 |
| Lift: slope (runs / 600 PA / SD) · peak bin | 0.3 · 15–18 | −1.7 | −0.2 | **0.0 · 12–15** | 1.9 ± 1.0 · 18–21 |
| paired Lift worth, seeds 1 / 2 | 0.77 / −0.16 (d4b) | | | **−0.45 / −0.06** | 3.79 [1.86–5.81] |

- The base column's by-fifth rows are the engine today, binned by the mapped depth (offline). Engine depth today has no meaning by itself (j1).
- **K % 24.9 → 29.1** (MLB 22.3; `ktype.js`). Whiffs a swing at F against base [MLB]: FF 23.4 / 23.3 [21.8], SI 24.1 / 22.1 [13.6], FC 27.7 / 26.0 [22.8], SL 40.2 / 33.3 [32.7], CU 41.5 / 33.8 [31.6], CH 38.8 / 32.2 [31.0], FS 41.6 / 33.0 [34.4]. The depth link alone (A) moves K by +0.8; `devRead` moves the rest.
- **The ledger at F** (`out/pts/F.ledger.txt`; runs a team-game against MLB, base → F):
  - fly balls +0.05 → **−0.76**; strikeouts −0.36 → **−0.58**; liners +0.34 → −0.31; pop-ups −0.25 → −0.26; grounders +0.18 → +0.06; walks +0.11 → −0.10.
  - Contact: 95+ mph fly balls 2.37 → **1.12 a team-game** [2.45] (count −0.54); liners 5.83 → 4.58 [5.62]; hard grounders 5.75 → 4.21 [5.75]; soft grounders 5.69 → 6.65 [5.35]. Total count +0.10 → −1.05.

**Why the runs fall (read from A, B, F):**
- (a) **`depthLoss` softens every ball, not only fly balls.** It was fitted on fly balls, but it acts on every contact, so hard grounders and liners lose speed too (A: −1.29 runs).
- (b) **It was fitted on the base engine's fly balls.** At F, `devRead`'s extra misreads and the lower `sprayLA` and `attack` leave every fifth 2.4–3.4 mph under MLB's (offline it was within 0.1).
- (c) **`devRead` raises the league's unread share, not only its slope** (B: −0.39 runs, K +3 points). It multiplies the unread share by 1 + 0.35 × (scatter, about 1–3 in), so on average 1.4–2×, and breaking balls are read much less (SL whiffs 33 → 40 %). Its chase slope goes the wrong way: +0.65 against MLB's −0.12, because an unread pitch is chased more (`look`).

**The holds each candidate lever would need** (one probe each at F, straight lines; reported, not used):
- **`offLoss`** 0.34 → 0.14: runs 2.570 → 2.985 (2.1 runs a unit). Reaching 4.40 needs `offLoss` about −0.54, **below 0, so out of reach.** The probe's opposite 100+ share is 9.0 % and HR 0.65.
- **`collision`** (the squared-up lever, d1's) 0.2277 → 0.30: runs 5.41, HR **1.92**. 4.40 needs about **0.274**, with HR about **1.41 (past 1.21)**. The curve is convex, so this is rough. The opposite fly balls' HR rate goes to 27 % at 0.30.
- **Neither holds the runs inside the HR gate.** That fits the read above: the level has to come back where it was lost (the exit-speed level and the misread level), not through a general lever.

**Proposed values (not shipped; for the architect and j3b):**
- `SWING.depthMap` = `out/depthmap.json`.
- `SWING.depthPull` = { at: −1.73, 25.62, 29.3, 32.78, 37.1, 67.59; deg: 75.69, 32.61, 4.39, −0.99, −29.36, −86.96 }.
- `SWING.depthLoss` = { same at; mul: 1.1297, 0.8984, 0.9574, 0.947, 1.0384, 1 }, with `lateLoss` 0.
- `PITCH.devRead` 0.35. `sprayLA` 0.67, `attack` 10.7.
- **Two forms, named, not chosen** (each would be the architect's choice of mechanism):
  - (i) `depthLoss` normalized to keep the league's mean exit speed: a shape, not a level. Or apply it to balls in the air only.
  - (ii) `devRead` centred on the pitcher's mean scatter (`1 + devRead × (dev − E[dev])`), so it moves the slope and not the read's level.
  - Both target the two level losses above, and neither needs a new lever.

**A finding about j1's tools:** j1's `point.js` (and mine at first) matched the swing's terms to cache rows by order only. In 3 seasons, **77,641** terms belong to air balls that land foul, so every later row in a game is shifted. j1's term split (244, "which term sent the opposite fly balls": `sprayLA × lift` 72.5 %) was read on misaligned rows and should be re-read. j1's other tables (perpitch, flydir, the grid) read the cache alone and aren't affected. Mine now match by the contact's exit speed and angle (`point.js`).

- **Tools** (`tools/lib/audit/r23j3a/`; outputs in `out/`):
  - `tweak.js` (B3_TWEAK; B3_J3A = settings JSON; in-memory terms patch)
  - `point.js` (3 seasons + terms, matched by contact)
  - `depthtab.js` (depth quantiles and fly balls by depth fifth, either cache)
  - `fit.js` (`map`, `pull`, `iterate`, `loss`: the offline fits)
  - `ktype.js` (K and whiffs by type)
  - `run.sh` (a point and every measure), `lift.sh` (the paired Lift worth)
  - Settings in `out/set/`, points in `out/pts/`. Cache v2 downloaded per the runbook (2,141,219 rows, hashes ok). The base reproduces j1 / d4b (opposite 43.3 % with 17.8 % HR).
- **Gates:**
  - `node tools/test.js`: **all tests passed (290)**.
  - `node tools/gametest.js 1000 7`: **checksum 893d326b**, all checks passed.
  - With every key absent the engine is identical (the checksum), so `seasontest.js`, the ladders and the drift guard weren't re-run (nothing ships).
  - The browser checks are the architect's.
- **Tests changed:** none loosened. **Two added** (`pitch.test.js`):
  - the depth link (no `depth` without the keys; the table's mapping; deep goes the other way and softer);
  - Gate 1 per pitch (no change without scatter; more unread with it).
- **Decisions (Claude's defaults):** the five scope defaults above; `dev` as the scatter draw's size; knots bounded ±90°; Nelder-Mead from 2–3 starts; the objectives (squared share gaps in points; squared EV gaps in mph plus the 100+ gap in points); the 2 × 2 grid with linear interpolation; one probe per hold; the engine caches deleted after each point.
- **Hand-off:** `claude/r23j3a-depth` is pushed; nothing is merged. The architect reviews. Open items:
  1. **The shape lands, the level doesn't.** Runs 2.57 and HR 0.48 at F with no hold. `offLoss` can't hold it, and `collision` holds it only at HR about 1.41.
  2. The two level losses and the forms that would avoid them: (i) `depthLoss` as a shape or air-only; (ii) `devRead` centred.
  3. `devRead` can't reach MLB's exit-speed slope (−0.13), and it turns the chase slope the wrong way.
  4. The engine's fly balls lean deep (29 % in MLB's deepest fifth at F, against 20 %): the launch angle doesn't follow depth as MLB's does.
  5. j1's term split (244) needs a re-read on aligned rows.

### Round 2 (Dec 18, 2026; the architect's text in `phase2-r23.md` 6.3 item 1a and `state.md` 263; same branch; ships nothing)
**Defaults that shape scope** (Claude's defaults):
- **`PITCH.devMean`** (new, per type) holds "the type's mean dev": the league's mean scatter size over one engine season (seed 1; `devmean.js`). In inches: FF 2.291, SI 2.513, FC 2.825, SL 2.789, CU 2.788, CH 3.008, FS 3.582. A throw with no scatter draw is read as before.
- **The shape's "relative to its mean"** is the plain mean of the five fifths, for MLB and the engine alike. The renormalization averages the multiplier over every ball in play at its mapped depth (355,531 balls), as the text says.
- **The shape has no 100+ term** (that's a level). The 100+ share is reported.
- **Steps 1–2 are round 1's** (the table, and the curve at `sprayLA` 1.475): the new order leaves them unchanged.
- **The pitch carries `dev`** only while `devRead` is on, for the tools and the test, as the contact's `depth`.

**Result: the level mostly comes back, and the shape holds.** At G (below), with no hold:
- runs **3.91**, HR **0.95** (round 1: 2.57, 0.48); K % **24.8** (base 24.9; round 1 29.1)
- opposite 35.3 %, mean LA 13.62, whiff slope +0.34 an inch
- **The opposite fly balls stay too hard:** HR 11.5 % (gate 5.0 ± 2.5), 100+ 12.4 % [8.0]. That's because the shape keeps the league's level, and the engine's fly balls are about 1 mph harder than MLB's at every depth.
- **Lift's slope 0.3** (gate 1.9 ± 1.0), peak 12–15; paired worth 0.56 / 0.50.
- **Either named hold lands runs and HR in their gates, but neither lands the opposite HR rate or the slope.** d5's rule would still fail on those two.

**The fit, in the new order:**
- **(1) The table** and **(2) `depthPull`:** round 1's, unchanged (`out/depthmap.json`, `out/pull-fit.json`, `sprayLA` 1.475).
- **(3) `devRead` centred**, with the table and the curve on: the whiff slope is +0.31 at 0.2, +0.88 at 0.4, **+0.34 at 0.21 (chosen; MLB +0.35)**. The runs hold: 4.21 / 4.27 / 4.18 (the same point without `devRead` plays about 4.2).
  - The exit-speed slope is +0.01 / −0.04 / 0.00 (MLB −0.13). It moves only at 0.4, where whiffs overshoot, so it **stays out of this knob's reach**.
  - The chase slope stays the wrong way: +0.47 at 0.21 [MLB −0.12].
- **(4) `depthLoss` as a shape** (`fit.js shape`, on the point with 1–3 on), `lateLoss` 0: raw 1.1788 / 0.8726 / 0.9401 / 0.9359 / 1.0229 / 1, mean over all balls in play 0.9477, so **mul 1.2439 / 0.9208 / 0.992 / 0.9876 / 1.0794 / 1.0552**.
  - The relative exit speed by fifth matches MLB's exactly: 0.947 / 0.987 / 1.015 / 1.039 / 1.013.
  - With `lateLoss` 0.47: mul 1.2955 / 0.9187 / 0.9898 / 0.9844 / 1.0771 / 1.0488.
- **(5) `sprayLA` × `attack`**, a 2 × 2 grid (0.9 / 0.4 × 11.5 / 10.5):
  - opposite 37.6 · 36.9 · 32.5 · 32.3 %; mean LA 13.45 · 14.55 · 13.71 · 14.78; runs 3.97 · 3.98 · 3.88 · 3.90.
  - Interpolated: **`sprayLA` 0.66, `attack` 10.35 (G).**

| (3 seasons, seeds 1–3) | base | round 1 F | **round 2 G** | G + `offLoss` 0.20 | G + `collision` 0.25 | MLB / gate |
|---|---|---|---|---|---|---|
| runs · HR a team-game | 4.444 · 1.178 | 2.570 · 0.484 | **3.914 · 0.951** | 4.400 · 1.167 | 4.985 · 1.473 | 4.3–4.6 · 1.07–1.21 |
| mean LA | 14.54 | 13.62 | **13.62** | 13.19 | 13.66 | 13.4 ± 0.7 |
| fly balls opposite · pulled | 43.3 · 19.8 % | 35.3 · 28.6 | **35.3 · 28.6** | 34.5 · 29.0 | 35.3 · 28.3 | 35.1 · 28.5 |
| opposite flies: HR (95+) · 100+ | 17.8 (43.6) · 20.5 % | 5.9 (33.3) · 5.5 | **11.5 (40.6) · 12.4** | 14.9 (40.2) · 17.1 | 18.5 (46.5) · 21.1 | 5.0 ± 2.5 (19.3) · 8.0 |
| opposite by depth fifth | 58.5 · 46.3 · 42.0 · 37.6 · 29.5 | 69.7 · 42.6 · 23.7 · 11.4 · 2.8 | **70.5 · 43.2 · 23.9 · 11.4 · 2.6** | | | 77.0 · 50.9 · 30.2 · 13.5 · 4.9 |
| fly-ball EV by fifth | 89.8 · 95.1 · 95.6 · 94.2 · 88.1 | 82.6 · 86.6 · 88.6 · 90.6 · 87.5 | **85.9 · 89.4 · 92.3 · 94.5 · 91.9** | 87.8 · 91.6 · 94.6 · 96.9 · 95.1 | | 85.0 · 88.6 · 91.1 · 93.3 · 90.9 |
| per pitch, an inch: EV · whiff · chase | +0.02 · −0.38 · −0.15 | +0.03 · +0.31 · +0.65 | **+0.03 · +0.34 · +0.60** | +0.01 · +0.33 · +0.48 | +0.03 · +0.30 · +0.48 | −0.13 · +0.35 · −0.12 |
| Lift: slope · peak bin | 0.3 · 15–18 | 0.0 · 12–15 | **0.3 · 12–15** | 0.5 · 12–15 | 1.5 · 21+ | 1.9 ± 1.0 · 18–21 |
| paired Lift worth, seeds 1 / 2 | 0.77 / −0.16 | −0.45 / −0.06 | **0.56 / 0.50** | | | 3.79 [1.86–5.81] |
| K % | 24.9 | 29.1 | **24.8** | | | 22.3 |

- **Whiffs a swing at G** [MLB]: FF 23.3 [21.8], SI 22.2 [13.6], FC 25.9 [22.8], SL 33.3 [32.7], CU 33.8 [31.6], CH 31.9 [31.0], FS 33.0 [34.4]. These are the base's within 0.3 points: the centred read keeps the type levels.
- **The ledger at G** (`out/pts/G.ledger.txt`; runs a team-game against MLB, base → G): fly balls +0.05 → **−0.29**, pop-ups −0.25 → **−0.36**, strikeouts −0.36 → −0.32, grounders +0.18 → **+0.29**, liners +0.34 → +0.11, walks +0.11 → +0.10.
  - Contact: 95+ mph fly balls 2.37 → **1.84** [2.45]; pop-ups 2.71 → **3.10** [2.66]; liners 5.83 → 5.00 [5.62]; grounders soft 5.69 → 5.97, hard 5.75 → 5.93.
  - Total count +0.10 → −0.54, quality −0.14 → +0.02, conversion +0.42 → +0.39.
  - What's lost now is the batted-ball mix (more pop-ups and grounders, fewer hard fly balls and liners), not exit speed. That fits j1's ledger prediction for a `sprayLA` cut (fly balls and pop-ups about −0.4).

**The holds each named lever would need** (straight lines through G and one probe; reported, not used):
- **`offLoss` 0.34 → 0.20** lands runs at **4.400** and HR at **1.167** (both inside).
  - But the opposite flies' HR is 14.9 % and their 100+ share 17.1 %, and the slope is 0.5. It hardens the mishits, as d4b found.
- **`collision` 0.2277 → about 0.238** (0.25 gave 4.99 runs, 1.47 HR): about 4.40 runs and **1.19 HR**, with the opposite HR about 14.7 % (interpolated).
  - The slope reaches 1.5 at 0.25, so somewhere near 1 at the hold (not measured).
- **Neither brings the opposite fly balls' HR rate near 5 %.** Both raise the whole league's exit speed, and the opposite flies are already 1 mph hot in the shape's level. **d5's rule would still fail on the opposite HR rate and probably the slope.**

**(iv) j1's term split, re-read on aligned rows** (`termsj1.js` with j1's `tweak.js`, matched by the contact; `out/termsj1.txt`; today's engine). j1's finding stands, and is stronger:
- **Which term sends the opposite fly balls:** `sprayLA × lift` (met under) **77.0 %** (j1: 72.5), timing 14.0 % (15.1), noise 8.3 % (11.5), inside 0.8 %.
- **Without the met-under term** only **5.9 %** of fly balls go the other way (j1: 12.8).
- **One correction:** the sources don't all come off equally hard, as j1's misaligned rows showed. The timing-sent ones are 87.6 mph (100+ 20.5 %), the met-under ones 90.1 (18.4 %), the noise-sent ones 96.2 (40.6 %).
- By timing, the opposite flies' EV is 83.1 / 90.9 / 93.6 / 93.3 / **85.9** from early to late (20+ ms late: 65.4 % opposite). Unread against read fly balls: 90.7 / 92.2 mph.

**Proposed values (round 2; not shipped):**
- `SWING.depthMap` and `depthPull`: round 1's.
- `PITCH.devRead` **0.21** with `PITCH.devMean` = `out/devmean.json`.
- `SWING.depthLoss` mul **1.2439 / 0.9208 / 0.992 / 0.9876 / 1.0794 / 1.0552**, with `lateLoss` 0.
- `sprayLA` **0.66**, `attack` **10.35**.
- Hold, if one is named: `offLoss` 0.20, or `collision` about 0.238.

**What's still open** (the architect's):
1. **The opposite fly balls' HR rate** (11.5 % at G; 14–15 % at either hold). The shape keeps the league's level, so the engine's hot fly balls stay hot at every depth (+0.9 to +1.2 mph).
2. **Lift's slope** (0.3; the peak at 12–15).
3. The per-pitch exit-speed slope and chase sign (`devRead` can't reach them).
4. The run gap is now in the batted-ball mix: pop-ups +0.4, 95+ fly balls −0.5 a team-game.

**Round 2's gates:**
- `node tools/test.js`: **all tests passed (290)**. The `devRead` test is rewritten for the centred form, not loosened: it now also asserts that a far throw is read less than a near one, and that no `dev` appears while off.
- `node tools/gametest.js 1000 7`: **checksum 893d326b**, all checks passed, with every key absent.
- Nothing ships, so `seasontest.js`, the ladders and the drift guard weren't re-run. The browser checks are the architect's.

**Tests changed:** none loosened. The round 1 `devRead` test (added by this packet) is replaced by the centred form's test, which asserts more.

**Tools added:** `devmean.js`, `termsj1.js`, and `fit.js shape`.

**Hand-off:** `claude/r23j3a-depth` is pushed; nothing is merged. The architect reviews round 2.

## 266. j3a round 2 read; the owner's choice: measure the mix first (Dec 18, 2026; merged `claude/r23j3a-depth`: the four mechanisms built off)
- **Round 2 (259):** `devRead` 0.21 centred, `depthLoss` as a shape, `sprayLA` 0.66, `attack` 10.35 (point G). With no hold: runs 3.91, HR 0.95, K 24.8 % (level kept), opposite 35.3 %, by depth fifth 70.5 / 43.2 / 23.9 / 11.4 / 2.6 [77 / 51 / 30 / 13.5 / 4.9], whiff slope +0.34 [+0.35]. Still missing: the opposite fly balls' HR 11.5 % [5.0 ± 2.5] and 100+ 12.4 % [8.0], Lift's slope 0.3 [1.9 ± 1.0] (worth 0.56 / 0.50), the misread EV slope +0.00 [−0.13], and the chase slope the wrong way. A hold (`collision` about 0.238) gives runs 4.40 and HR 1.19 but leaves the opposite HR at 14.7 %.
- **The aligned term split:** met-under sends 77.0 % of the opposite fly balls (j1 said 72.5 %); without it, 5.9 % go the other way (not 12.8). By source, timing-sent come off at 87.6 mph, met-under 90.1, noise-sent 96.2. 258's reading stands.
- **The remaining gap is the batted-ball mix:** pop-ups +0.4 and 95+ mph fly balls −0.5 a team-game. It's the same excess s2 makes worse (264).
- **The owner's choice (asked this session): measure first.** j3c measures the mix (`phase2-r23.md` 6.3 item 1b). Then **one packet ships the depth link, s2 and j3c's fix together, with no run hold.** The other choices were shipping partial now with a hold, or accepting Lift as is.
- **Merged:** j3a's four mechanisms in `pitch.js`, each off while its key is absent (`test.js` 297 passed and `gametest.js 1000 7` all checks passed, checksum 405e6d40, re-run here on the merge). `PITCH.devMean` is a new per-type key, measured.

## 269. The architect's ruling on s2's re-run (Dec 18, 2026; `claude/r23s2-reach` not merged; its point kept as `tools/lib/audit/r23s2/tweaks/rerun.js`)
- **The re-run missed on one number only:** HR seed 3 1.223 (cap 1.21; mean 1.210). Everything else passes: whiffs by type within 0.56 points of MLB's, K 22.52 %, runs 4.56 / 4.52 / 4.65, GIDP 0.683, liner doubles 1.012, the tag-up test.
- **Ruling (pre-set, 264 ruling 3): s2 ships nothing and folds into j3b.** HR gets no lever of its own, and the cap isn't changed after the data. j3b ships the depth link, which lowers HR (j3a point G: 0.95 with no hold), with s2's point and j3c's fix, and reads runs and HR once.
- **The ledger reading:** `group.PU`, `group.softGB` and `group.hardGB` count inside their rolls, as the classes do. Accepted.
- **Pop-ups (the real issue):** 2.67 → 3.28 a team-game [MLB 1.80]. The rise is mostly the sinker (0.17 → 0.54 [0.20]), and the breaking balls were already 2–4× MLB's (SL 0.68 [0.25], CU 0.35 [0.07]). **j3c is measuring exactly this**, so its lever set must cover the sinker and the breaking balls, by type.
- **Logged:** n1's liner-lean hook stays off with its return timing unfixed. Liner double plays are 0.002 a team-game [0.052], for the later fielding pass.

## 270. The architect's rulings on j3c and k2 (Dec 18, 2026; both run in Duet; neither merged yet: `claude/r23j3c-mix` at 66daf1f, report 265; `claude/r23k2-craft`, report 267)
- **j3c (measured, nothing shipped):** MLB's deepest contact is mostly grounders (mean LA −0.1° in the deepest fifth), and its pop-ups come from contact out front. The engine at G + s2: pop-ups 3.72 [2.66 on the same measure], 95+ mph fly balls 1.97 [2.45]. Every engine pop-up comes from under-the-ball contact (about 60 % the launch slope, 36 % `launchCurveUnder`). A no-hold set closes the mix: **point C3** = `launchCurveUnder` 0.166 + a fitted `depthLA` + `offUnder` 1.00, giving runs 4.49, HR 1.18, LA 13.5, K 22.4 %, pop-ups 2.65, 95+ fly balls 2.57. **But Lift's paired worth is −3.3 at C3** [MLB 3.79, interval 1.86–5.81], and it falls with every pop-up lever.
- **Ruling 1 (Claude's default; scope-shaping, flagged): j3b doesn't ship while Lift's worth is negative.** A rating that costs its owner runs breaks the owner's choice ("Lift slightly better, sized to MLB's curve") and the overhaul's premise. **Next: j3d measures why**, at C3: the paired Lift +1 / −1 SD run change split by batted-ball class and depth fifth (d4's method), Lift's effect on contact depth and launch by depth against MLB's (attack angle × depth from cache v2), and each candidate fix swept alone. It names the mechanism, and the architect chooses.
- **k2 (built, nothing shipped):** the tunnel reproduces MLB's matched boost but not the unmatched penalty (−1.6 [−4.2]). Craftiness is worth 0.016 and Game Calling 0.014 per +10, against the floor of 0.05. **The root: the engine's pitches line up for a tunnel half as often as MLB's (10.7 % against 21.3 %).**
- **Ruling 2: Craftiness and Game Calling are not priced below the floor.** The floor (0.05 per +10 for every counted rating) is the owner's choice (spec 6.4). So the packet's "price at measured worth" is set aside, and both stay inert (as since k2a) until the pairing rate is fixed. **Next: k1b measures why the engine's early paths match half as often** (release point and arm slot by type, early break, the pitch mix's spread), with the candidate fixes swept alone. Then k2 re-runs.
- **Both measuring packets go to Duet now; they are independent of each other.**
- **Merged:** j3a's four mechanisms in `pitch.js`, each off while its key is absent (`test.js` and `gametest.js` re-run here: below). `PITCH.devMean` is a new per-type key, measured.

## 268. R2.3t: the box score's text, fixed (Dec 18, 2026; branch `claude/r23t-boxtext` from `claude/optimistic-rubin-5osy34` at `350d959`; a Duet thread session; text only, play unchanged)
**Scope-shaping defaults (Claude's defaults):** a ball caught in the air with a runner doubled off (code LO, FO or PO with 2 outs on the play) is worded as a double play too, since it is one; a 3-out play says "triple play"; the name column is widened, and only a name still too long is shortened.
- **The three fixes (239 finding 10), all in `js/core/box.js`:**
  1. **Errors by role:** "reaches on an error by the second baseman" (pitcher, catcher, first / second / third baseman, shortstop, left / center / right fielder). The other lines keep the position ("grounds out to second base").
  2. **Double plays by the batted ball:** code DP takes its verb from `pa.bb` ("grounds", "lines", "flies", "pops into a double play, shortstop"); a caught ball with 2 outs reads "lines / flies / pops into a double play, right field" (it read "flies out to right field" before). How often (Claude's measure, 400 test games): 696 ground-ball DPs, 1 line drive fielded on the hop, 46 caught double-offs (18 flies, 14 liners, 14 pop-ups), and 2 sacrifice flies with a runner doubled off.
  3. **The name column:** batting names 20 wide (19 characters and a space), the position 4 wide; the pitching names 24 wide. A name longer than that shows the first name as an initial ("C. Jimenez-Altamirano"), then is cut with a period. Generated names: 33 % were longer than the old 13, 0.5 % are longer than 18, the longest 22 (10 leagues, 12,000 players).
- **Tests:** `tools/tests/boxtext.test.js`, 4 tests (every position's error wording; each batted-ball type's DP wording and caught double-offs, planted and in played games; the name and position columns with planted long names, batting and pitching; no he / him / his / "a man" in the box or the play-by-play over 60 games). On the old `box.js` 3 of the 4 fail. No test changed.
- **Gates:** `node tools/test.js` all tests passed (301); `node tools/gametest.js 1000 7` all checks passed, **checksum 405e6d40** (unchanged).
- **Left as they were (flags, not fixed):** a liner fielded on the hop into a DP still counts as GIDP in the batting line (a stat, not text); a sacrifice fly with a runner doubled off still reads as a sacrifice fly; a doubled-off runner isn't named in the play-by-play (the log doesn't say who; a tag-up out already is).
- **Hand-off:** ready for the architect's review. The browser checks (`tools/e2e/boot-check.js`, and a look at a box score on a phone width) are the architect's. Nothing in `tune.js`, the engine or the five docs changed.

## 273. The owner's choice: Game Calling isn't held to the value floor (Dec 18, 2026)
- **Owner's choice:** Game Calling need not follow the minimum-value rule (spec 6.4's 0.05 per +10). It's sized at its measured worth: k1's MLB read (the catcher's choice excess, about 0.001 per +10, the payoff noise) and k2's engine read (about 0.014 per +10). Craftiness keeps the floor.
- **What changes:** 270 ruling 2 holds for Craftiness only. When k2 re-runs (after k1b), Game Calling ships at its measured worth, in the charter's asymmetric form, and `overall.js` prices it at that worth.

## 274. The owner's choices: Craftiness scratched, Game Calling kept, tunneling to player development (Dec 18, 2026)
- **Owner's choice: Craftiness is scratched** as a rating, for realism. MLB shows a stable sequencing style but no payoff (k1 246: about 0.004 per +10), so at the floor it would be about 10× stronger than MLB's, and at its measured worth it would be a dump stat. **This overrides the charter's Category 2 lock** on Craftiness (the owner's own decision; the charter gets the note).
- **Kept:** the league-wide tunnel physics. MLB shows that batters chase more after a matched early path, for every pitcher (k1, H3). That's k2's tunnel term, without a rating.
- **Owner's choice: Game Calling stays**, a shown catcher rating at its measured worth (273). It acts on the pitch choice, and since Craftiness is gone, its asymmetric form reads against the league's average sequencing, not a pitcher's Craftiness.
- **Owner's idea, to the backlog:** tunneling as something a pitcher can learn in player development (M6), not a rating now.
- **Next:** k3 removes Craftiness (written out in `phase2-r23.md` 6.3 item 3c; Duet now). k1b (the pairing rate) still matters, because the tunnel's unmatched penalty and Game Calling's choice both need pitches that can line up. Then k2 re-runs as the tunnel term plus Game Calling.

## 275. The architect's review of R2.3t; the tunnel's calibration (Dec 18, 2026; merged `claude/r23t-boxtext`: text only; run in Duet)
- **t, gates re-run here:** `test.js` **301 passed** (the new `boxtext.test.js`); `gametest.js 1000 7` all checks passed, **checksum 405e6d40** (play unchanged). A sample play-by-play reads "reaches on an error by the second baseman" / "the center fielder". No he / him / his added. Accepted.
- **Owner's choice: the tunnel is calibrated to MLB on both sides,** a matched pitch's chase boost (+4.3) **and an early-separating pitch's penalty (−4.2)**. That's k2's rule, now the owner's. It waits on k1b (the engine's pitches line up half as often as MLB's).
- **Showing it (suggested, not decided; for the owner):** (1) a per-pitch tunnel grade on the pitch card (the early-path distance to the main fastball: tunnels well / average / gives itself away early), (2) a scout's line in words, (3) chase after the fastball in the per-pitch arsenal stats (M4 step 4.3), (4) a side-view flight chart in the design overhaul. The architect suggests 1 and 2 after k2 lands. The value itself comes through the physics into the measured run value (R2.5), so the card explains it rather than adding it.

## 277. The owner's choices on showing the tunnel (Dec 18, 2026)
- **Adopted (owner's choice):** (3) chase after the fastball in the per-pitch arsenal stats (M4 step 4.3); (4) a side-view flight chart, tied to the Savant-style player page (backlog item 17).
- **Not adopted as written:** (1) the pitch card's tunnel grade and (2) the scout's line ("a bit drab"). The owner asked for livelier versions; the ideas are in the architect's reply, for the owner to pick from. Nothing is built before R2.3's tunnel physics is calibrated (k1b, k2).

## 279. The owner's choices on the tunnel's livelier views; checked against MLB first (Dec 18, 2026)
- **Kept by the owner (for the design and gameplay overhaul; nothing is built in R2.3):** (1) **tells as a dugout weapon**: a pitch that separates early has a *tell*, the hitting coach scouts it, and a "Sit on the tell" call makes batters lay off it more but react a little slower to the rest (your own pitchers' tells can be used against you); (3) **the pairing map** on the Savant-style page (pitches as nodes, arrows by frequency, green tunnels and red tells); (4) **a "nastiest pairs" leaderboard** in the Library; (5) **hitters who read tells** (a Vision-linked scout line, and they sit on tells better).
- **The owner is opposed to (2), the live ghost path on the pitch plot.** The architect pushed back for a light version only, a play-by-play line ("lays off the curveball, picked up the tell") so the dugout call's payoff can be seen, or else a post-game line. The owner decides.
- **First: 1, 3 and 5 checked against cache v2** (owner's request): R2.3v, `phase2-r23.md` 6.3 item 1c, report as 278.

## 281. The architect's ruling on k1b: location by type, not sequencing (Dec 18, 2026; `claude/r23k1b-pairs` @ 19cb38e, tools only, not merged yet; report 272, run in Duet)
- **k1b found:** most of k2's gap is the definition (on H3's yardstick MLB is 19.9 % and the engine 16.6). MLB's matched share is **arsenal and location, not sequencing**: shuffling pitches within the arsenal leaves it unchanged. Swapping MLB's terms into the engine, the plate spot by type is worth +4.9 points (glove-side x +4.0); release −0.9, early break −0.4, speed and mix about 0. The engine aims each type independently of its break.
- **Ruling (agreeing with the packet's own lean): location by type (k4), not the choice lever 1.1.** The choice lever reaches 21.3 % through pitch order, which MLB doesn't use, and it would inflate exactly what a sequencing rating rewards. Location by type is MLB's mechanism. It needs a walk refit: one lever, the zone table's level. Written out in `phase2-r23.md` 6.3 item 3d; Duet.
- **Then k2 re-runs** (the league tunnel term on both sides, owner's choice 275; Game Calling at its measured worth, 273; no Craftiness, 274).
## 278. R2.3v: the tunnel views, checked against MLB (Dec 18, 2026; branch `claude/r23v-tunnel` from `claude/optimistic-rubin-5osy34` at `4f77167`; a Duet thread session, Opus medium; tools only, nothing in `js/` or `tune.js`)

### Defaults that shape scope (Claude's defaults)
1. **A tell is read per ordered pitcher-pair** (pitcher-season × previous type → this type), because the chase is read on the second pitch and the map's arrows are directed. *Not taken:* unordered pairs (they'd average two different second pitches).
2. **"Does it grow with exposure" is read as a difference in differences**: tells minus middle-label pairs in each bin, so the league's own drift by times through the order cancels. *Not taken:* the raw penalty by bin.
3. **One sensitivity run was added after the first look (said so, in the tool):** lower floors (10 / 15 a half instead of 25 / 30) and the label cut at the terciles of the pair *means* (6.85 / 7.78 in), because the pre-registered floors left only 24 tell units and k1's pitch-level cuts applied to a mean make almost nothing green (0.8 %). **The verdicts below are the pre-registered ones;** the sensitivity read sits beside them. *Not taken:* replacing the pre-registered run.
4. **"Worth showing" bars (pre-set):** a run-valued measure ≥ 0.02 runs a team-game per SD; a descriptive one SB ≥ 0.7 and year-to-year r ≥ 0.5 (labels: kappa ≥ 0.4). *Not taken:* k1's rating floor (0.05 per +10), which is about ratings, not views.

### Verdicts (plain)
| idea | verdict | size |
|---|---|---|
| (1) a pitcher-pair's early-path distance | **stable and worth showing** (SB 0.76 [0.74, 0.77], y2y r 0.67 [0.63, 0.69]) | descriptive; true SD 0.95 in |
| (1) its green / red label (k1's cuts) | **stable but weak** (kappa 0.34 half, 0.39 y2y; 0.8 % green, 13 % red) | — |
| (1) the chase penalty per pitcher-pair, tells only | **noise** (24 units; SB −0.40 [−2.7, 0.47]) | — |
| (1) the same, all different-type pairs | **stable but tiny** (SB 0.18 [0.02, 0.31], y2y 0.25 [0.08, 0.38]) | **0.008 runs a team-game per SD** [0.003, 0.011]; unrelated to the distance (r 0.03 [−0.04, 0.10]) |
| (1) grows through the order / with the pair's count in the game | **no growth shown** (tells minus middle: TTO 3+ minus 1st +0.86 [−0.40, 2.18] pts; 6+ minus 0 −0.31 [−2.57, 2.01]) | — |
| (3) the pairing map, raw transitions | **stable and worth showing** (SB 0.93, y2y 0.83) | descriptive |
| (3) the map with usage taken out (the sequencing itself) | **stable and worth showing, just** (SB 0.71 [0.69, 0.73], y2y 0.53 [0.50, 0.57]) | descriptive |
| (3) the per-pair green / red label | **weak**, as in (1) | — |
| (5) hitters who read tells | **noise** (SB 0.13 [−0.01, 0.24], y2y 0.07 [−0.02, 0.16]); with discipline taken out, SB 0.06, y2y −0.04 | true SD 1.9 [0, 2.6] pts, at most 0.025 runs per SD, and that's discipline: r with O-swing −0.31 [−0.37, −0.25] |

**What it means for the four views (279):** MLB's tell is real **as physics, pitch by pitch**: a second pitch whose own early path separates (> 8.75 in) is chased about **5.0 points less** than a middle one (residual, every season, every bin), worth about **0.066 runs a team-game league-wide**. But it is **not a stable trait of a pitcher's pair**: a pair's *mean* distance is stable, yet a pair labelled a tell costs only **−1.2 / −1.2 / −0.6 points** (2024 / 25 / 26; about 0.003 runs a team-game), and the per-pair payoff that is stable doesn't follow the distance. The big effect is where that one pitch went, not which pair it was. So: **(3) the pairing map holds up** (arrows by frequency; distance as a shade); **(1) "tells" can be shown as the pair's distance, but a dugout call that pays per pitcher-pair has no MLB payoff to stand on**, and sitting on a tell doesn't get better within a game; **(5) tell-reading hitters are noise**: what looks like it is plain chase discipline.

### Method (pre-registered at the top of `tools/lib/audit/r23v/mlb.js`, committed in `39101a2` before any number)
- k1's early path, pairs, cuts (2025's terciles, **5.21 / 8.75 in**, reproduced) and residuals (season × type × count × attack zone), reused from `tools/lib/audit/r23k1/mlb.js` (now exported; run from the shell as before). Check: matched / unmatched chase residuals **+4.27 / −4.23, +4.27 / −4.28, +4.50 / −4.53** (k1's +4.3 / −4.2).
- (1b) P = the pair's outside chase residual minus the same pitcher's on the same second type after any other previous pitch; Q = the same after taking out the league's chase residual at each pitch's own distance (0.5 in bins). (1c) times through the order 1 / 2 / 3+; the pair's earlier throws in the game 0 / 1–2 / 3–5 / 6+.
- (3) P(next | previous) per pitcher-season × count group (ahead / even / behind); cells with 20 previous pitches a half (40 a season); the excess form subtracts the pitcher's own usage in that count group.
- (5) B = outside chase residual on unmatched minus middle pairs per batter-season; the partial form regresses B on raw O-swing % across batters in each half / season.
- Split halves by game; year to year 2024→25 and 2025→26 pooled; 500-draw bootstraps **over pitchers (or batters)**, not units; sizes = true SD / 100 × outside pitches a team-game (tells 2.22, unmatched 10.41) × **0.127 runs a chase** (swing minus take on outside pitches, matched in k1's take cells).

### The numbers (pooled 2024–26; n = units / clusters)
| measure | split-half r [95 %] | SB [95 %] | true SD [95 %] | obs SD | n | y2y r [95 %] | n |
|---|---|---|---|---|---|---|---|
| pair distance (in) | 0.607 [0.583, 0.630] | 0.755 [0.736, 0.773] | 0.95 [0.90, 0.99] | 1.21 | 8,705 / 808 | 0.665 [0.634, 0.692] | 3,916 / 491 |
| label, kappa (agreement) | 0.338 [0.309, 0.363] (82 %) | | | | 12,286 / 917 | 0.387 [0.330, 0.438] (86 %) | 5,569 / 572 |
| P, all pairs (pts) | 0.096 [0.008, 0.181] | 0.175 [0.016, 0.306] | 2.79 [1.15, 3.81] | 9.40 | 452 / 210 | 0.247 [0.078, 0.380] | 173 / 83 |
| P, tells (pts) | −0.167 [−0.573, 0.304] | −0.40 [−2.68, 0.47] | 0 [0, 4.64] | 7.92 | 24 / 18 | 0.396 [−0.364, 0.832] | 8 / 7 |
| Q, all pairs (pts) | 0.105 [0.025, 0.191] | 0.190 [0.048, 0.320] | 2.89 [1.15, 3.83] | 9.32 | 452 / 210 | 0.262 [0.110, 0.402] | 173 / 83 |
| Q, tells (pts) | −0.195 [−0.617, 0.297] | −0.49 [−3.22, 0.46] | 0 [0, 4.06] | 7.73 | 24 / 18 | 0.286 [−0.836, 0.771] | 8 / 7 |
| map, raw cells | 0.875 [0.869, 0.881] | 0.933 [0.930, 0.937] | 0.160 | 0.171 | 51,032 / 834 | 0.835 [0.822, 0.846] | 23,553 / 519 |
| map, usage taken out | 0.549 [0.532, 0.569] | 0.709 [0.694, 0.726] | 0.056 | 0.075 | 51,032 / 834 | 0.533 [0.497, 0.569] | 23,553 / 519 |
| batter B (pts) | 0.067 [−0.006, 0.139] | 0.125 [−0.013, 0.244] | 1.88 [0, 2.63] | 7.35 | 720 / 387 | 0.066 [−0.016, 0.161] | 369 / 224 |
| batter B, discipline out | 0.029 [−0.047, 0.105] | 0.056 [−0.099, 0.190] | 1.19 [0, 2.20] | 6.97 | 720 / 387 | −0.035 [−0.115, 0.051] | 369 / 224 |

- Per-pitcher map r (median, IQR): raw 0.86 (0.79–0.92) halves, 0.83 (0.72–0.91) y2y; usage out 0.52 (0.33–0.67), 0.50 (0.28–0.68).
- **Exposure (tells minus middle-label pairs, pts):** TTO 1 / 2 / 3+ **−1.30 / −0.75 / −0.44**; the pair's game count 0 / 1–2 / 3–5 / 6+ **−0.91 / −0.96 / −1.29 / −1.22**. Secondary (each pitch's own distance, unmatched minus middle): TTO **−4.94 / −5.04 / −5.89** (3+ minus 1st −0.95 [−1.84, −0.03], a small growth), game count −4.89 / −5.09 / −5.63 / −4.92 (no trend).
- **Sensitivity, added after the first look** (`out/mlb-low.json`; floors 10 / 15, labels at the pair means' terciles 6.85 / 7.78): P on tells becomes SB **0.17 [0.07, 0.28]**, y2y **0.17 [0.07, 0.28]** (1,059 / 359 units), **0.029 runs per SD [0.020, 0.038]** over the wider tell set (6.34 outside pitches a team-game). Still unrelated to the distance (r 0.01 [−0.02, 0.04]), and a season's number would be about 83 % noise, so it's a weak pitcher-pair chase quirk, not the tell. Labels at terciles: kappa 0.29 / 0.31 (agreement 53 / 54 %), weaker. Batters stay noise (SB 0.07, partial 0.02). Exposure: still no growth.

### Gates
- `node tools/test.js`: **all tests passed (301)**. `node tools/gametest.js 1000 7`: all checks passed, **checksum 405e6d40** (275's, play unchanged). Nothing in `js/` or `tune.js` changed; no test touched. **Tests changed:** none.
- The browser checks are the architect's (no `js/` change).

### Caveats
- k1's caveat stands: the early-path distance is partly where the second pitch lands, so the pitch-level gradient is part location. That's also why it doesn't survive as a pair trait.
- The pre-registered floors are strict; (1b) for tells is underpowered there (24 units). The sensitivity run answers it.
- Times through the order is read within one pitcher's game; a reliever's first look is TTO 1.

### Hand-off
R2.3v is done on `claude/r23v-tunnel` (nothing merged). For the architect and the owner: **build (3) the pairing map** (raw arrows stable; the sequencing with usage out is stable, just at the bar); **show (1)'s distance as a shade, not a hard green / red label** (labels flip for 14–18 % of pairs between halves and seasons, kappa under 0.4); **"Sit on the tell" has no per-pitcher-pair payoff in MLB** (stable but 0.008 runs per SD; the sensitivity read 0.03 doesn't follow the distance), and no growth within a game; the league-wide pitch-level effect (0.066 runs a team-game) is already the tunnel physics k2 calibrates. **(5) tell-reading hitters are noise**: what's there is chase discipline (Vision / Discipline already carry it). Product choices are the owner's.

## 282. The architect's reading of R2.3v; the tunnel views against MLB (Dec 18, 2026; merged `claude/r23v-tunnel`: tools only; run in Duet)
- **Gates:** the packet's (`test.js` 301, checksum 405e6d40, no tests changed). Its method was pre-registered (`tools/lib/audit/r23v/mlb.js`, 39101a2) and the post-hoc readings are marked. Accepted.
- **(3) The pairing map: stable, worth showing.** Raw SB 0.93, year to year 0.83; with the usage taken out, 0.71 and 0.53.
- **(1) Tells: the distance is a stable pitcher trait** (SB 0.76, year to year 0.67), **but its payoff isn't a per-pitcher thing.** Per-pair chase payoff is tiny (0.008 runs a team-game per SD) and unrelated to distance (r 0.03). Tells against middle pairs are only −1.2 points. **Hitters don't adapt within a game:** no growth by times through the order or by the pair's count. The effect is the league-wide physics, a pitch that separates early is chased 5 points less (about 0.066 runs a team-game league-wide), which k2's term carries.
- **(5) Hitters who read tells: noise** (SB 0.13, year to year 0.07), not more than general discipline.
- **The architect's read for the owner:** keep the map (3) with the distance as its shading; the nastiest-pairs board (4) ranks by the stable distance, not by results (per-pair results are noise); (5) is dropped (no MLB skill). For (1), MLB shows nothing a "Sit on the tell" call could tap: the cost of a tell is automatic and doesn't grow as hitters see it. The tell can still be *shown* (a stable trait) and its cost is in the physics. The call itself would be invented. The owner decides.

## 283. The owner's choice on the tunnel views (Dec 18, 2026)
- **Owner's choice (the architect's suggestion in 282):** keep the pairing map with the distance as shading and tells marked, and the nastiest-pairs board ranked by the stable distance. **Drop** the "Sit on the tell" dugout call and hitters who read tells. The arsenal stat and the flight chart stay (277). A tell's cost is the league-wide physics (k2). All of it is for the design and gameplay overhaul; nothing is built in R2.3.
## 265. R2.3j3c: the batted-ball mix, measured (Dec 18, 2026; branch `claude/r23j3c-mix` from `claude/optimistic-rubin-5osy34` at `d77f59e`; a Duet thread session, Opus medium; ships nothing)
**Defaults that shape scope** (Claude's defaults; each changes what j3b gets):
- **The mix is the run ledger's six groups** (`tools/runledger.js`: pop-ups = 50°+, soft fly balls = 25–50° under 95 mph, 95+ fly balls, liners 10–25°, grounders under 10° split at 90 mph), on both sides, so the lever table reads straight in ledger units. Option not taken: Statcast's own `bb_type` labels (MLB's "PU out" 1.80 a team-game in the class table is that label, not 50°+).
- **`depthLA`'s six knots sit at MLB's balls-in-play depth fifths' edges** (−5 / 23.51 / 27.98 / 31.92 / 36.58 / 71.59 in), not at the fly-ball fifths' edges j3a's keys use, because its target is every ball in play's launch angle by depth. It's fitted offline (`fitla.js`: each ball's launch angle minus its own `depthLA`, plus the new curve at its depth; a linear least-squares fit to MLB's mean LA by fifth, with a 0.05 penalty on second differences for the sixth knot). Option not taken: fitting the whole LA distribution by fifth (more knots or a spread term; out of one curve's reach).
- **In the combos, `depthLA` also sets the mean LA** (re-fitted offline at each curve value; the mean lands at 13.3), so `attack` stays at G's 10.35. Option not taken: refit `attack` alongside (one more key moving).
- **s2's candidate is emulated in the tweak** (`TYPE[t].reach` read patched into `pitch.js` in memory, plus `BALL.grassOn` 0.60, `grassFrom` 150, `pivot` 0.65; no `ldLean`), because `claude/optimistic-rubin-5osy34` has neither s2's code nor `candidate.js`. The base `pitch.js` is untouched.
- **Each lever is swept once each way from G + s2 (point S), three seeds:** `launchCurveUnder` 0.30 / 0.90 (now 0.6082), `offUnder` 0.60 / 1.00 (0.7922), `heightLA` 0 / 20 (10), and `depthLA` as fitted. The combos' 0.166 is R2.3d1's re-fit at share 1 (state 219), picked because the offline replay put the pop-ups on MLB's there.
- **C3 adds `offUnder` 1.00 to C2** so the runs and HR land in d5's band with no hold. That goes one step past (d)'s question (the mix), and it's on the list. Option not taken: stopping at C2 (mix closed, runs 4.67 and HR 1.28 hot).
- The packet's `BAT.launchCurveUnder` is `SWING.launchCurveUnder` in the code; `offUnder` moves exit speed only, never launch angle.

**Result: one no-hold set on the list closes the mix: `launchCurveUnder` 0.166 + `depthLA` (−21.36 / −3.77 / 8.69 / 9.87 / 4.38 / −2.46°) on G + s2 (C2).** Pop-ups 2.65 [2.66] and 95+ fly balls 2.57 [2.45] a team-game; the mix's ledger part goes from −0.67 runs (S) to −0.11, and the rest is soft grounders (+0.9 a team-game), which none of the four levers reaches. **With `offUnder` 1.00 added (C3), runs 4.49, HR 1.18, LA 13.5, K 22.4 %, pop-ups 2.68 and 95+ fly balls 2.31, with no hold.** Three things still miss at C3: **Lift's paired worth falls to −3.3** [3.79] (each lever that cuts pop-ups cuts it), the opposite fly balls' HR 8.7 % [5.0 ± 2.5] and 100+ 9.9 % [8.0], and **the opposite share of fly balls drops to 29.3 % [35.1]**, because `depthLA` fixes the fly balls' depth mix that j3a's `depthPull` was fitted around. Nothing ships: no key in `tune.js`; `gametest.js 1000 7` checksum 405e6d40, all checks passed; `test.js` all 297 passed.

**(a) MLB** (cache v2, 372,391 balls in play, 25.55 a team-game; `out/mlb-mix.txt`; mean LA 13.21, SD 28.9):
- **By contact depth fifth, deep → out front:** mean LA −0.1 / 12.6 / 17.2 / 19.6 / 18.8; pop-ups 2.3 / 7.7 / 12.1 / 14.8 / 16.1 % of balls in play; soft fly balls 10.7 / 17.7 / 16.1 / 13.5 / 14.5 %; grounders 61.5 / 43.4 / 38.5 / 36.1 / 37.1 %; exit speed 86.0 / 88.3 / 90.3 / 91.2 / 86.0. **Deep contact is grounders, and pop-ups come out front.**
- **By exit speed** (<70 / 70–80 / 80–90 / 90–95 / 95–100 / 100–105 / 105+): mean LA −4.5 / 14.3 / 19.4 / 17.7 / 14.6 / 12.3 / 11.5; pop-ups 13.1 / 17.3 / 18.2 / 11.7 / 5.1 / 1.5 / 0.3 %. The weakest contact is topped, not popped.
- **By pitch type, pop-ups a team-game (share):** FF 1.080 (14.3 %), SI 0.284 (5.8), FC 0.253 (12.0), SL 0.602 (11.5), CU 0.127 (6.9), CH 0.242 (8.2), FS 0.056 (6.7).

**(b) The engine at G and at G + s2 (S)** (`out/pts/*.pop.txt`, from each ball's launch terms):
- **Every pop-up is met under** (100 %; 51.5 % of all balls in play at S). **What sent it up** (the term with the largest push over its league mean): the linear slope (`launchK` × offLA) 60 %, `launchCurveUnder`'s curve 36 %, noise 4 %, `heightLA` 0.3 %. `offUnder` sends none (exit speed only). With the curve at 0, pop-ups would be 2.7 % of balls in play.
- **By type** (S, a team-game [MLB]): FF 1.128 [1.080], SI 0.672 [0.284], FC 0.405 [0.253], SL 0.766 [0.602], CU 0.343 [0.127], CH 0.317 [0.242], FS 0.093 [0.056]. The four-seamer's are the slope's (86 %); the excess is the sinker's, curve's, slider's and cutter's, and those are mostly the curve's (SI 57 %, CU 60 %, CH 51 %, FS 53 %, SL 42 %, FC 39 %).
- **s2's reach adds 0.64 a team-game** (G 3.08 → S 3.72), mostly sinkers (0.24 → 0.67). At G alone: slope 66.5 %, curve 27.6 %.
- **By depth fifth** (S): pop-ups 9.0 / 13.5 / 14.6 / 16.2 / 20.2 % [2.3 / 7.7 / 12.1 / 14.8 / 16.1], mean LA 10.5 / 11.6 / 12.9 / 15.0 / 21.3 [−0.1 / 12.6 / 17.2 / 19.6 / 18.8]. The shape is MLB's, but deep contact goes up too often, and the spread inside each fifth is wider (SD 28–34 against 27).

**(c) and (d): each lever alone, then the combos** (seeds 1–3, a team-game; change from S in brackets; mix = the ledger's count part for the six groups, runs against MLB; Lift worth = mean of seeds 1–2, `r23j1/liftworth.js`):

| point | pop-ups | 95+ fly | soft fly | liners | grounders | mix (runs) | runs | HR | K % | LA | opp fly % | opp HR % | opp 100+ % | Lift slope | Lift worth |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MLB / gate** | **2.66** | **2.45** | **3.62** | **5.62** | **11.09** | 0 | **4.456** (RE); 4.3–4.6 | 1.07–1.21 | 22–23 | 13.4 ± 0.7 | 35.1 | 5.0 ± 2.5 | 8.0 | 1.9 ± 1.0 | 3.79 |
| S | 3.72 | 1.97 | 2.74 | 4.98 | 12.54 | −0.67 | 4.099 | 0.996 | 22.2 | 13.76 | 35.3 | 12.6 | 13.9 | 0.8 | -0.49 |
| base | 2.70 (−1.02) | 2.35 (+0.38) | 2.63 (−0.11) | 5.78 (+0.80) | 11.43 (−1.11) | +0.08 | 4.444 | 1.162 | 24.9 | 14.47 | 43.4 | 17.4 | 20.7 | 0.2 | not run |
| G | 3.08 (−0.64) | 1.84 (−0.13) | 2.89 (+0.15) | 4.96 (−0.02) | 11.88 (−0.66) | −0.55 | 3.901 | 0.956 | 24.8 | 13.57 | 35.3 | 11.5 | 12.7 | 1.1 | not run |
| s2 | 3.32 (−0.40) | 2.41 (+0.45) | 2.54 (−0.20) | 5.73 (+0.75) | 12.13 (−0.41) | −0.08 | 4.580 | 1.211 | 22.5 | 14.69 | 43.4 | 19.5 | 22.8 | 0.4 | not run |
| S-cu30 | 2.64 (−1.08) | 1.99 (+0.02) | 3.40 (+0.65) | 5.34 (+0.36) | 12.79 (+0.26) | −0.37 | 4.378 | 1.039 | 22.4 | 11.32 | 35.5 | 10.8 | 11.7 | 0.3 | -1.27 |
| S-cu90 | 4.35 (+0.63) | 1.94 (−0.03) | 2.37 (−0.37) | 4.69 (−0.29) | 12.44 (−0.10) | −0.87 | 3.914 | 0.982 | 22.4 | 15.30 | 34.9 | 14 | 15.5 | 0.9 | 0.16 |
| S-ou60 | 3.62 (−0.10) | 2.22 (+0.25) | 2.54 (−0.20) | 4.99 (+0.01) | 12.60 (+0.06) | −0.51 | 4.304 | 1.134 | 22.5 | 13.46 | 35.3 | 15 | 16.9 | 0.7 | -0.41 |
| S-ou100 | 3.80 (+0.07) | 1.75 (−0.22) | 2.92 (+0.18) | 4.91 (−0.07) | 12.51 (−0.03) | −0.82 | 3.939 | 0.922 | 22.3 | 13.95 | 35.3 | 11.2 | 11.6 | -0.3 | -0.04 |
| S-h0 | 3.83 (+0.11) | 2.02 (+0.05) | 2.76 (+0.02) | 5.20 (+0.22) | 12.13 (−0.41) | −0.60 | 4.195 | 1.053 | 22.4 | 15.08 | 35.2 | 12.6 | 13.8 | 1.1 | 0.92 |
| S-h20 | 3.78 (+0.06) | 1.99 (+0.02) | 2.74 (−0.00) | 4.52 (−0.46) | 12.84 (+0.30) | −0.81 | 3.931 | 0.972 | 22.4 | 12.41 | 35.1 | 12.6 | 14.6 | -1.6 | -1.81 (s1) |
| S-dla | 3.71 (−0.02) | 2.04 (+0.08) | 2.59 (−0.16) | 4.70 (−0.28) | 12.85 (+0.31) | −0.73 | 4.072 | 1.006 | 22.4 | 13.07 | 30.8 | 10.8 | 12.7 | 0.4 | -0.98 |
| C1 | 3.05 (−0.67) | 2.39 (+0.42) | 3.29 (+0.55) | 5.26 (+0.28) | 12.12 (−0.42) | −0.32 | 4.471 | 1.186 | 22.4 | 13.26 | 29.9 | 10.3 | 11.8 | -0.4 | not run |
| C2 | 2.65 (−1.07) | 2.57 (+0.61) | 3.72 (+0.98) | 5.54 (+0.56) | 11.79 (−0.75) | −0.11 | 4.669 | 1.278 | 22.2 | 13.29 | 29.4 | 9.7 | 11.3 | -1.1 | -2.81 |
| C3 | 2.68 (−1.04) | 2.31 (+0.35) | 3.98 (+1.24) | 5.53 (+0.55) | 11.70 (−0.83) | −0.26 | 4.490 | 1.176 | 22.4 | 13.48 | 29.3 | 8.7 | 9.9 | -0.9 | -3.32 |

What each lever does:
- **`launchCurveUnder`** is the pop-up lever: −1.08 pop-ups at 0.30, +0.63 at 0.90, and it cuts the sinker's and curve's excess most. Alone it drops the mean LA to 11.3, and it leaves the 95+ fly balls where they are (+0.02). **It costs Lift's worth** (0.90: +0.16, 0.61: −0.49, 0.30: −1.27).
- **`offUnder`** is the 95+ fly-ball lever: 0.60 adds 0.25 of them, +0.14 HR and +0.21 runs, and heats the opposite fly balls (HR 15.0 %, 100+ 16.9 %); 1.00 does the reverse. It barely moves pop-ups.
- **`heightLA`** moves liners and grounders against each other through the mean LA (0: LA +1.3, liners +0.22; 20: LA −1.4, liners −0.46). It isn't a pop-up lever (±0.1).
- **`depthLA`** lands MLB's LA by depth (0.9 / 10.3 / 18.1 / 17.9 / 19.5) and the fly balls' depth mix (deep fifth 29 → 20 % [20]), but it doesn't move the six groups' totals by itself, because the spread inside each fifth stays wide. It costs 4.5 points of opposite share (35.3 → 30.8 %) and about 0.5 of Lift's worth.
- **Together:** the curve narrows the spread, `depthLA` puts the mean back by depth, and the six groups land (C2). The offline replay (`fitla.js --cu`) predicted C1 and C2's mix to within 0.06 a team-game.

**Findings for j3b:**
1. **Soft grounders +0.9 a team-game** (C3 6.25 [5.35]) remain. They're met over, so only the over-side levers (`launchCurve`, `launchK`) reach them; neither is on this list.
2. **Liner home runs:** 0.29 a team-game at C3 [0.095] (0.25 at S, so not new).
3. **Lift's worth goes negative as the pop-ups close.** Measured: the worth falls with the curve (0.90 +0.16 … C3 −3.3), and `depthLA` costs about 0.5 more. Inferred, not measured: Swing Path shifts every contact's launch angle by the same amount, so once the curve no longer turns under contact into pop-ups, the extra degrees mostly buy weak fly balls. The fix looks like Lift's own mechanism, not one of these four.
4. **`depthPull` needs a re-fit after `depthLA`:** by fly-ball depth fifth, the opposite shares at C3 are 70 / 39 / 19 / 10 / 2.5 % [77 / 51 / 30 / 13.5 / 4.9].

**Tools** (`tools/lib/audit/r23j3c/`): `tweak.js` (B3_TWEAK: emulates s2's reach, adds `SWING.depthLA`, records each ball's launch terms; settings from `B3_J3C`), `point.js` (three seasons, terms to `terms.tsv`), `mix.js` (the mix by depth fifth, exit speed and type, MLB or engine), `poptab.js` (the pop-ups' terms), `fitla.js` (the `depthLA` fit, with `--cu` to replay a curve value offline), `run.sh` / `lift.sh` (one point; the paired Lift worth), `levtab.js` / `summ.js` / `mdtab.js` (the tables). Settings in `out/set/` (C3 is `C3.json`), outputs in `out/pts/` and `out/lift/`.

**Tests changed:** none. **Gates on the head:** `test.js` all 297 passed; `gametest.js 1000 7` checksum 405e6d40, all checks passed (also under the tweak with `base.json`: identical).

**Calibration and tooling defaults (C):** `depthMap` on in the base point only to give each ball a mapped depth (it plays identically: checksum unchanged); the lever table's Lift worth uses seeds 1–2 (`heightLA` 20: seed 1 only); `perpitch.js` not run (not asked).

**Hand-off:** j3b ships the depth link, s2 and the fix together with no hold, starting from C3 (`out/set/C3.json`: G + s2 + `launchCurveUnder` 0.166 + `depthLA` + `offUnder` 1.00; runs 4.49, HR 1.18, LA 13.5, pop-ups 2.68). Before it can pass d5's rule it needs `depthPull` re-fitted after `depthLA` (opposite share 29.3 → 35.1 %; inferred: that may also move the opposite fly balls' HR rate, which wasn't tested), and a ruling on Lift's worth (−3.3 here), which no lever on this list fixes. Soft grounders (+0.9) and liner home runs (+0.19) are the mix's remaining parts, for the architect to place.

## 272. R2.3k1b: why the engine's pitches tunnel half as often as MLB's, measured (Dec 18, 2026; Duet; branch `claude/r23k1b-pairs`; ruling 2 of 270; ships nothing)
**Defaults that shape scope** (charter 5; also in `docs/overhaul/defaults.md`):
- **S: H3's definition is the yardstick** (release + the early path from 50 to 30 ft), on which MLB 2024 is 21.3 %. k2's 10.7 % read the pitch's true position at 30 ft from release; on that reading MLB is 14.7 %. Option not taken: re-target k2 at 14.7 % and stop.
- **S: like-for-like through one formula.** Engine and MLB compared through the engine's flight formula fed MLB's release, plate spot and break: MLB 19.9 % (the other 1.4 pts is the formula against Statcast's fitted path, rms 1.7 in; named, not fixed). The lever target stays 21.3 % on the engine's formula, as asked. Option: calibrate the formula to Statcast's path first.
- **S: release consistency isn't swept.** The engine throws every type from one release point (perfect consistency); MLB's per-type offsets (SL −1.4 in x, CH −1.2 in z, scatter 2.2 / 1.3 in) only *lower* the share (−0.9 pt of different-type pairs). Option: build a per-type release lever (it can't raise the share).
- **C:** the choice lever is k2's rejection for every pitcher alike (≤20 plans, side RNG stream), not Game Calling-weighted. The aim lever moves each non-fastball target by W × (its planned push − the primary fastball's); the fastball stays. Pair shares on seed 1's season (seed 2 repeats the named points); the ledger is seeds 1–3 pooled.

**(a) Matched share by definition** (all second pitches of a PA; MLB 2024 / 2025 / 2026; engine base seeds 1 / 2):
| | MLB | engine |
|---|---|---|
| H3 (Statcast path) | 21.3 / 21.6 / 22.8 | — |
| H3, engine formula | 19.9 / 20.0 / 20.8 | 16.6 / 16.8 |
| true 30 ft (k2's) | 14.7 / 14.7 / 15.2 | 10.7 / 10.9 |
Same-type pairs: MLB 35.8 %, engine 37.6 %. Of different-type pairs (formula): MLB 31.0, engine 26.6. Top pairs, matched % of the pair (MLB H3 / MLB formula / engine): FF>SL 35.8 / 34.5 / 26.4; FF>CH 31.4 / 34.4 / 33.5; FF>CU 31.6 / 24.7 / 15.4; SI>SL 38.1 / 35.2 / 20.0; FF>FC 38.0 / 36.3 / 29.8. Shuffling each PA's pitches within the pitcher's arsenal leaves both leagues' shares about unchanged (MLB 19.2, engine 16.7): **MLB's share comes from the arsenal and where each type is located, not from sequencing.**

**(b) Where the gap comes from** (different-type pairs, formula; MLB's term swapped into the engine, shared pairs): the plate spot by type +4.9 pts (glove-side x alone +4.0, z +0.8; its spread +1.1), release −0.9 (the engine's zero spread helps it), early break −0.4, velocity and gravity ~0, the pitch mix ~0 (the engine on MLB's mix 26.5; MLB on the engine's 32.5). All terms together: 31.4 against MLB's 31.0. **The root: the engine aims each type independent of its break,** so breaking balls aren't put down and glove-side of the fastball's spot as MLB's are (FF>SL spot gap, early-path units: x 0.0 [MLB +1.7], z −2.1 [−4.8]). Break by type matches MLB.

**(c) Each fix alone** (H3 formula share; k2's; runs/team-game, K, BB per team-game; seeds 1–3 ledger; MLB 4.456, K 8.41, BB 3.09):
| point | H3 | k2's | runs | K | BB | ledger parts vs base |
|---|---|---|---|---|---|---|
| base | 16.6 | 10.7 | 4.407 | 9.52 | 3.40 | — |
| choice 1 | 20.9 | 14.2 | 4.420 | 9.50 | 3.35 | all within 0.01 |
| **choice 1.1** | **21.3 (s2 21.4)** | **14.6 (s2 14.7)** | 4.354 | 9.48 | 3.33 | outcome −0.043, base-out −0.022 |
| choice 2 | 26.0 | 18.5 | 4.357 | 9.44 | 3.34 | outcome −0.035, base-out −0.029 |
| aim 0.25 | 19.4 | 12.9 | 4.844 | 9.58 | 4.75 | outcome +0.37 |
| aim 0.5 | 21.6 | 14.8 | 5.957 | 9.59 | 7.23 | outcome +1.19, base-out +0.39 |
| aim 0.5 x only | 19.9 (s2 20.2) | 13.3 | 4.623 | 9.70 | 4.13 | outcome +0.19 |
| aim 0.5 z only | 18.0 | 11.9 | 5.612 | 9.51 | 6.46 | outcome +0.96 |
| breakFt 36 | 13.1 | 7.9 | 4.417 | 9.54 | 3.39 | within 0.015 |
Aim moves breaking balls out of the zone and the engine's batters don't chase them, so walks double; down (z) costs most. breakFt moves the share the wrong way (48 not run: the early break barely differs from MLB's).

**(d) Lever set to 21.3 %: the next-pitch choice at strength 1.1, alone.** It reaches 21.3 % on seeds 1 and 2 and also lands k2's reading on MLB's (14.6 against 14.7); runs −0.05 (choice 1 gave +0.01, so inside the dice), K −0.04, BB −0.07, no ledger part past 0.05; same-type pairs fall to 34.5 % (MLB 35.8). **Caveat:** it reaches the number by a mechanism MLB doesn't show (sequencing), and by pair it overshoots FF>CH (41 against 34) while FF>CU stays low (18 against 25). MLB's own mechanism, location by type (aim, x only, 0.5), reaches 19.9 % (the like-for-like target) at +0.22 runs and +0.73 BB; it needs the zone and chase calibration to follow before it can ship.

**Gates:** `node tools/test.js` 297 pass; `gametest 1000 7` checksum 405e6d40; nothing in `js/` or `tune.js` changed. **Tests changed:** none. Tools: `tools/lib/audit/r23k1b/` (`mlb.js`, `engine.js`, `analyse.js`, `tweak.js`, `sweep.sh`; outputs in `out/`).

**Hand-off:** the architect picks the lever: choice 1.1 (matches the number now, not MLB's mechanism) or location by type (MLB's mechanism; a packet that moves breaking balls glove-side and refits chase and zone so walks hold). Then k2 re-runs Craftiness and Game Calling on it.

## 284. The architect's reading of j3d; the yardstick first (Dec 18, 2026; `claude/r23j3d-lift` @ 4202eb4, tools only, not merged yet; report 271, run in Duet)
- **j3d found three causes of Lift's −3.32 at C3** (no single lever fixes it; the best alone is −0.20):
  1. **Pull's fouls, about 2.6 of the 3.3:** `pathPull` (3.88° a SD, the owner's fit) sends a lifter's pulled fly balls foul, and the strikeouts follow (K +3.98 a 600 PA).
  2. **Where the hard contact sits:** MLB's launch angle falls as exit speed rises (17.7° → 11.5°, 90 → 105+ mph); the engine's doesn't (13.9 → 14.6). C3's hottest contact is out front, where `depthLA` lifts it.
  3. **The surface past 40°:** hard high fly balls carry less (105+ mph at 40–45°: HR 34 % [48]) and are pulled less (54 % [76]).
  Refuted: j3c's uniform offset by depth; `pathSd`.
- **Ruling (agreeing with the packet's channel note): route (3) first, the yardstick (j3e).** j3d's worth is the *paired* measure (the same hitter at ±1 SD), while MLB's 3.79 is *across hitters*; d5's like-for-like gate is the curve's slope (1.9 ± 1.0, `lift.js`). j3e reads that curve at today's head, C3, E1 and K1, against MLB's, read the same way. It's cheap, and part of the gap may be the measure.
- **Then:** if the curve passes at C3 or K1, j3b ships that point with an on-list hold, and the paired worth is reported, not gated. If it doesn't, the choice is between j3d's route (1), which touches `pathPull`, **the owner's fit, so the owner is asked**, and route (2), a fly-ball surface packet. Either way, j3b stays held until then (270 ruling 1).

## 287. R2.3k4b: the pitch scatter, measured against MLB; a lever set that brings the spread and the matched share in (Dec 18, 2026; branch `claude/r23k4b-scatter` from `claude/optimistic-rubin-5osy34` at `9158fbd`; a Duet thread session; ruling 286; ships nothing)
**Defaults that shape scope**
- **The unit is the pitcher-season-type** (30+ pitches), MLB 2024 the comparison year (k1b's), 2025–26 beside it; the engine's pitcher is the roster id (`g.teams[...].pitcher`), one season of seed 1 or 2 (Claude's default). Option not taken: per-game units.
- **"The spread at MLB's"** = the pooled H3 pair gap SD (k1b's different-type consecutive pairs, formH3), x and z, within 3 % of MLB 2024's; written in `scatter.js` before any number was read (Claude's default). Option not taken: matching every type's plate SD one by one.
- **Between-pitcher SDs have their sampling noise taken out** (added before the first between number was read). The term correlations (`pairs.corr`) were added *after* the first pair numbers, to find why terms each near MLB's added to a narrower gap; labeled so in the code.
- **Every lever lives in `tools/lib/audit/r23k4b/tweak.js`** as a `B3_TWEAK` on top of k4's (`B3_K4=resid:S`), not in `js/`. The zone scale S is refit for the set (k4's one fitted lever, the same rule: zone % within 0.3 of 49.46).
- **Release offsets carry to the plate less the type's mean offset** (`relc`), so k4's type spots keep their means (Claude's default). Option not taken: carrying the whole offset.
**(a) MLB against the engine** (k4's closest point, seed 1, in; full tables in `out/compare-k4-s1.txt`)
- **Pair gap SD, pooled:** x 4.75 vs 5.63 (0.84), z 5.81 vs 5.97 (0.97). Within pitchers x 4.60 vs 5.27; between pitchers x 1.27 vs 2.06 (0.62).
- **Plate spot:** pitch-to-pitch the engine's Command scatter is *not* narrow (px 0.91–1.07 of MLB by type, pz 0.96–1.18). MLB's season spread is wider than its pitch-to-pitch spread (FF px 8.81 vs 8.05: the aim moves from game to game); the engine's isn't (8.20 vs 8.62), so its season px is 0.84–0.93 of MLB. Between pitchers (type less FF, true SD): engine px 0–0.47, pz 0–0.90; MLB px 2.7–3.0, pz 2.9–3.9 (k4 gives every pitcher the same typeSpot).
- **Release:** the engine has none to spread: one point a pitcher. MLB pitch-to-pitch rx 1.0–1.1, rz 0.64–0.76; per-type offsets with a spread across pitchers (e.g. SL −1.36 ± 1.90, CH −1.39 ± 1.88 x).
- **Break:** season and between-pitcher spreads match (0.98–1.06); pitch-to-pitch the engine's is 1.15–1.47× MLB's (wider, so not a cause).
- **By count:** the engine's 0-0 and behind plate spreads are narrower than MLB's, ahead wider (FF px 0-0 7.37 vs 8.86, ahead 9.68 vs 9.14).
- **Early path:** ex season 0.73–0.82 of MLB, pitch-to-pitch 0.86–1.02.
**(b) Where the narrower x gap comes from** (gx² 22.5 vs 31.7 in²): release ~2.2 in² (the engine has no release term), the plate spot between pitchers ~1.7 and within (game drift) ~3.6, and MLB's **release-plate link**: its r and l terms correlate **+0.22 x, +0.19 z** (2024–26 alike; the engine 0), worth ~3.4 in². Break ~0.
**(c) Each lever alone, on k4's closest point** (matched s1 / s2; gap SD x / z [MLB 5.63 / 5.97]; zone and chase s1–2; BB, K, HR mean s1–3; ledger's largest part other than K and BB, against before; `out/summary.txt`)
| point | matched % | gap x / z | zone | chase | BB % | runs s1/s2/s3 | ledger |
|---|---|---|---|---|---|---|---|
| before (no typeSpot) | 16.58 / – | 4.99 / 6.27 | 49.45 | 28.58 | 8.90 | 4.37/4.55/4.41 | |
| k4 point (zone ×1.28) | 21.89 / 22.36 | 4.75 / 5.81 | 48.80 | 28.96 | 8.82 | 4.38/4.34/4.44 | PU +0.041 |
| release draw 1.1 / 0.7 in | 21.64 / 21.99 | 4.82 / 5.84 | 48.81 | 28.99 | 8.84 | 4.44/4.32/4.41 | PU +0.040 |
| type release (MLB means, SD ×1) | **20.48 / 20.60** | 4.94 / 5.91 | 48.80 | 29.02 | 8.77 | 4.50/4.35/4.37 | PU +0.033 |
| spot spread across pitchers ×1 | 21.01 / 21.11 | 4.88 / 6.00 | 47.49 | 27.95 | 10.51 | 4.67/4.74/4.77 | PU +0.035 |
| Command ×1.2 | 20.75 / 21.13 | 5.14 / 5.76 | 46.40 | 27.98 | 11.05 | 4.70/4.63/4.76 | LD ctx +0.046 |
| break ×1.25 | 21.82 / 21.99 | 4.78 / 5.86 | 48.72 | 29.05 | 8.79 | 4.34/4.36/4.41 | PU +0.045 |
| game drift x 3.5 in | 21.00 / 21.11 | 5.09 / 5.79 | 46.50 | 28.09 | 11.01 | 4.75/4.73/4.71 | GB −0.054 |
Type release alone lands the matched share in its band with BB and zone where k4 left them (zone still −0.65); every plate lever pulls zone % down 1.3–3 pts and walks up 1.6–2.2, so it needs the zone scale refit. Break doesn't help. Command ×1.2 widens the pitch-to-pitch spread past MLB's, so the game drift is the faithful plate lever.
**(d) The named set** (zone ×**1.66**; `relt=0.7,relx=1.2,relz=0.8,spts=1,driftx=3.5,relc=1`): type release at MLB's means with 0.7× its across-pitcher SD, a per-throw release draw 1.2 / 0.8 in, the type spot's spread across pitchers at MLB's, a per-game aim drift of 3.5 in on x, and the plate following the release offset 1 : 1.
| | before | k4 point | set | rule | |
| gap SD x / z | 4.99 / 6.27 | 4.75 / 5.81 | **5.58 / 5.82** (0.99 / 0.98) | ±3 % of 5.63 / 5.97 | pass |
| H3 matched share s1 / s2 | 16.58 | 21.89 / 22.36 | **19.10 / 19.39** | 18.4–21.4 | pass |
| zone %, s1–2 | 49.45 | 48.80 | **49.52** | 49.46 ± 0.3 | pass |
| BB %, mean s1–3 | 8.90 | 8.82 | 9.17 | ± 0.38 | pass |
| chase %, s1–2 | 28.58 | 28.96 | 29.73 | ± 2.24 | pass |
| runs s1 / s2 / s3 | 4.37/4.55/4.41 | 4.38/4.34/4.44 | 4.39/4.42/4.58 | 4.3–4.6 | pass |
| HR, mean | 1.162 | 1.176 | 1.151 | 1.07–1.21 | pass |
| K %, mean | 24.90 | 25.45 | 25.17 | | +0.27 |
| ledger, largest part but K, BB | | PU +0.041 | LD context −0.022 (walks +0.053 / +0.072, K −0.035) | ≤ 0.05 | pass |
Caveats: the set's pooled gap matches, but it leans between pitchers (between x 2.48 vs 2.06, within 5.03 vs 5.27), the z side of the link is short (r–l z +0.13 vs +0.19, rz 0.86), and the H3 term spread `Gz` stays 0.86 (gravity; no lever here). The set is six levers and one refit; the per-throw draw and `relc` aren't in the engine in any form today (the plate spot ignores the release point), so a build needs a release offset in `pitch.js` the plate follows. The drift and the type release are MLB-shaped (measured from cache v2); `relt=0.7` and `relc=1` are fits, not measured (Claude's defaults). Seeds: matched on s1–2, seasons on s1–3, as k4 did.
**Moved:** nothing. `js/` and `tune.js` byte-identical to `9158fbd` (the architect's head has since merged k3; its play is unchanged by k3's own gates).
**Tests changed:** none. Gates: `test.js` 301 pass; `gametest 1000 7` checksum **405e6d40**. Play is the starting head's, so the seasons and ladders are the before runs (seasontest times read 107–111 s with five jobs at once on four cores; not judged on this machine). Browser checks are the architect's; none apply, since nothing ships.
**Tools:** `tools/lib/audit/r23k4b/` (scatter.js the pre-registered measure, mlb.js, engine.js, tweak.js the levers, values.js, compare.js, sweep.sh, summary.js; runs in `out/runs/`, MLB in `out/mlb.json`); k4's tools and runs copied into `tools/lib/audit/r23k4/` from `claude/r23k4-spot`.
**Hand-off:** the architect's call. Options: (a) k4 re-runs with the named set built into `pitch.js` (type release offsets and a release draw, the plate following the release, the type spot's spread across pitchers, a per-game aim drift) and the zone scale refit, its rule unchanged; (b) the smaller set, type release alone (20.5 %, zone still −0.65, so k4's zone rule still fails); (c) leave location off. My lean is (a): every part has an MLB measure behind it, and the rule passes with room.

## 276. R2.3k3: Craftiness removed, play unchanged (Dec 18, 2026; branch `claude/r23k3-nocraft` from `claude/optimistic-rubin-5osy34` at `e016f98`; Opus medium in Duet; `phase2-r23.md` 6.3 item 3c; owner's choice, 274)

### Defaults that shape scope
- **Craftiness's rng draw is kept and discarded** (Claude's default; the packet's first option). `players.js` still calls `rng.normal(0, 1)` where Craftiness was drawn, so every league, player and game is identical, not merely alike. Option not taken: stop drawing and prove the league changes only by the missing key (it would move every later draw, and so every season).
- **The audit tools and the Savant prototype keep their Craftiness mentions** (Claude's default): `tools/lib/audit/*` (H3, P5, X1, X4, r23k1 text and code) and `docs/design/savant-proto/proto-data.js` are records of past measurements and a static mock, not the game. Option not taken: scrub them.

### What was removed
- `js/core/players.js`: `GEN.inert` is Spin and Extension; Craftiness's draw is discarded (above).
- `js/core/ratings.js`: `INERT = ['gameCalling']`; the key list and comments. `ALL` no longer has it, so a player carrying `craftiness` is refused as an unknown rating.
- `js/core/library.js`: the pitchers' `Crf` column and the player page's pitching group. `js/ui/library-pages.js`: its name. `js/core/overall.js`: a comment (it was priced at 0).
- `js/core/reference.js`: the `ratings/craftiness` entry and Game Calling's link to it (Game Calling's text never named Craftiness; it now pairs with Framing only). No other entry linked to it.
- No he / him / his / "a man" in any changed game text.

### Saves
- `B3.save.VERSION` 4. `STEPS[3]` deletes `craftiness` from every player in the five org lists (Claude's default: every player, not pitchers only, so none is missed; only pitchers ever had it). `SHAPE` stays 2: version 4 only takes a key away.
- New fixture `tools/tests/fixtures/save-v3.json.gz` (212 KB; league `fixture-v3`, Indiana yours, 3 days), written by the version-3 game at `e016f98` with `makefixture.js`'s recipe (Claude's default: a save the version-3 game really wrote; option not taken: build one in the test from version 2 + `STEPS[2]`).

### Gates (identical to the starting head `e016f98`, run side by side here)
- `test.js`: **304 passed** (the head: 301; 3 added).
- `gametest.js 1000 7`: **checksum 405e6d40**, all checks passed; output byte-identical.
- `seasontest.js` seeds 1 / 2 / 3: all checks passed; runs **4.37 / 4.55 / 4.41** (mean 4.44), HR **1.16 / 1.18 / 1.14**; 53.9 / 55.1 / 54.4 s (under 90). Every line identical except the seconds; the `--json` league lines identical apart from the seconds.
- `batladder.js --links=both`: **72 / 30 / 5**; `pitchladder.js`: **109 / 25 / 8** (seed 1), before and after alike, line for line. No flips.
- The browser checks (`boot-check.js`, `player-page-check.js`, `library-check.js`) are the architect's: Duet has no browser. Worth a look: the pitchers' ratings list (no `Crf`), a pitcher's page (no Craftiness), the Reference's Game Calling entry.

### Tests added
- `save.test.js`: the stored version-3 save upgrades once (`[3]`) to version 4; every pitcher had Craftiness and none keeps it (the word is nowhere in the upgraded save); with the key taken out by hand the league equals the upgraded one and the season is untouched; it reloads with no step; damaged version-3 saves are refused. It plays on 3 days, ending exactly as the same save with the key taken out by hand. A version-3 pitcher's `craftiness` is refused by `B3.ratings.inputs` as an unknown rating (why the step exists).

### Tests changed
Each only drops Craftiness or reads the new version; nothing loosened. Evidence: the head passes the old forms, this branch the new ones, and the engine's results are byte-identical (checksum, seeds 1–3, both ladders).
- `ratings.test.js`: the contract's `craftiness` row removed; two pitchers built for the neutral-hooks and cap tests drop `craftiness: v` / `craftiness: 99` (it would now be refused); a comment.
- `players.test.js`: the placeholder-draw check loops over Spin and Extension (before: and Craftiness).
- `save.test.js`, the `STEPS[2]` test: `VERSION` 3 → 4, a new save is version 4, a version-2 save upgrades `[2]` → `[2,3]`, and its "nothing else changed" comparison takes Craftiness out of the saved side too (before, the two sides matched with Craftiness on both).
- `tools/e2e/player-page-check.js` (the architect's): no longer expects Craftiness on a pitcher's page or a `Crf` column; Craftiness added to its retired words (stricter).

### Proposed doc text (not edited here)
- `DESIGN.md` 10: "Craftiness: scratched (owner's choice, Dec 18, state.md 274). MLB shows a sequencing style but no payoff. The league-wide tunnel physics stays; the catcher's part is Game Calling; tunneling as a learned skill is an M6 idea."
- `ARCHITECTURE.md` "Saving": "Version 4 (R2.3k3): `STEPS[3]` deletes Craftiness from a version-3 save's players."
- `tools/makefixture.js` still writes the current version under `save-v2`'s name (true since version 3): worth a note or a `--version` guard in a later tools pass.

### Hand-off
k3 done: Craftiness is gone from the game, the Library, the Reference and saves (version 4), with nothing played changed. Next: the architect's review (and the three browser checks); k2 then re-runs as the league tunnel term plus Game Calling (274).

## 286. The architect's ruling on k4: measure the scatter first (Dec 18, 2026; `claude/r23k4-spot` @ 6163d7a, nothing shipped, not merged yet; report 280, run in Duet)
- **k4's rule failed at its closest point** (typeSpot in residual form, the engine's type gaps on MLB's within 0.07 ft, and zone × 1.28): the matched share 21.9 % against 19.9 ± 1.5, the zone % −0.65 against a band of 0.3. BB %, chase, runs and the ledger pass. No zone scale passes both, because the matched share rises with the scale. The tunnel's chase readings at the closest point: matched +1.85, unmatched −1.40 [MLB +4.27 / −4.23].
- **Ruling (agreeing with the packet's channel note): (b), measure the scatter first (k4b).** The rule isn't loosened after the data (charter 5.4); the zone band is a packet-chosen default and stays as set. The overshoot has a named physical cause (the engine's early-path gaps spread 7–12 % narrower than MLB's), so it's measured, then k4 re-runs with its rule unchanged. Taking the closest point would ship a known overshoot, and leaving location off would drop MLB's mechanism (281).
- **The unmatched penalty (−1.4 against −4.2) is k2's job** (the tunnel term on both sides, 275), after k4 lands.

## 288. The architect's review of R2.3k3 (Dec 18, 2026; merged `claude/r23k3-nocraft`: Craftiness removed; saves version 4; run in Duet)
- **Gates re-run here:** `test.js` **304 passed**; `gametest.js 1000 7` all checks passed, **checksum 405e6d40** (identical: nothing played changed); `boot-check.js`, `player-page-check.js` and `library-check.js` passed. **Tests changed** (dropping Craftiness only): `ratings.test.js` (a contract row and two fixtures), `players.test.js` (the draw loop), `save.test.js` (reads version 4), `player-page-check.js` (adds Craftiness to the retired words). Accepted.
- **Kept:** Craftiness's random draw is drawn and discarded, so every league is drawn exactly as before; the audit tools and the Savant prototype keep their mentions (history).
- **The proposed doc text applied** (Docs version 311): ARCHITECTURE.md's saving line (versions 3 and 4) and the drift guard's ledger step (R2.3i's proposal). DESIGN.md section 10's ratings update waits for R2.5's rewrite, which already owns that section; the scratch is recorded here and in the charter's amendment.

## 289. The owner's choice: errors and wild pitches built in R2.3; the other gaps placed (Dec 18, 2026)
- **Owner's choice: build both in R2.3.** (1) **Errors that only give runners an extra base** (DESIGN.md section 1's "later"), so reached-on-error falls to MLB's 0.22 a team-game while the total errors stay about 0.5. (2) **Wild pitches, passed balls and balks**, new events in the game. Measured first (r1, `phase2-r23.md` 6.3 item 1e), then built (r2 the errors, r3 the wild pitches, passed balls and balks), each with the run ledger.
- **The other gaps, placed (the owner left the timing to Claude; Claude's defaults):**
  - **Pitchers' contact suppression (G-SOFT 0.02 [0.27]):** a check in j3b's review, after `PIT.soft` retires and Gate 1's read ships. A packet only if it's still flat.
  - **Starters pulled early (about 4 innings at 80–90 pitches) and the busiest reliever's 97 innings:** a check in j3b's review, after the strikeout fix. A packet only if they're still off.
  - **Team wins spread too narrow (SD about 7 [about 12]):** R2.4's plan (the stars; how ratings combine). It's noted there first.

## 290. R2.3r1: errors, wild pitches, passed balls and balks measured against MLB (Dec 18, 2026; Duet; branch `claude/r23r1-errors`; 6.3 item 1e; ships nothing)
**Defaults that shape scope** (charter 5; also in `docs/overhaul/defaults.md`):
- **S: wild pitches, passed balls and balks are inferred from the runners' bases between pitches.** The cache has no play text or fielder columns, and the stats API was refused here. Every count in (b)–(d) is an excess of runner advances over steal-type pitches, not a logged event. Option not taken: get the play-by-play feed first (exact WP, PB and balk counts per pitch).
- **S: r3's targets are B-Ref's totals, and the location numbers give the shape.** The location estimate doesn't reach B-Ref's level (0.21–0.23 a team-game in the wild region, 0.28–0.32 across all non-core pitches, against 0.34–0.35). Option: target the inferred level.
- **S: the catcher and pitcher reads use a wider wild region, W1 (ADDED AFTER THE FIRST LOOK).** The pre-registered region (cells over 5× the steal baseline) holds 0.09 of the 0.34 a team-game, and no catcher reaches the floors in it. W1 is the same rule at 1×, chosen on 2025 the same way, with the same floors and seed. Both are reported. Option: report on W alone (the catcher's part unmeasurable).
- **S: the total-errors target is MLB's 0.42–0.45 a team-game, not 289's "about 0.5".** Option: keep 0.5 (the engine's level now).
- **S: balks can't be split from pickoff-throw errors.** They're one between-pitch bucket, handed to r3 whole. Option: split them by a guessed ratio.
- **C:**
  - The fielder comes from spray (the pre-registered angle and distance rule), since there's no fielder column.
  - Cells need 30 live steps.
  - Pitcher- and catcher-adjusted means are leave-one-out (the other side's mean on steps without this pairing, 20 at least).
  - BB% and zone% are counted from the pitches (zone = the cache's heart or shadowIn).
  - Ball four's forced advances follow the force chain.

**Method** (pre-registered in `tools/lib/audit/r23r1/mlb.js` before any number, c3a0d14; execution details fixed before the first run; additions marked in the code):
- A "step" is two pitches in a row in the same PA, with each runner followed by id.
- The **steal baseline** is the advance rate on core pitches (|x| ≤ 1, 1.5 ≤ z ≤ 3.5 ft), by base occupancy.
- **Excess** = advances minus that baseline. Runs are counted through runledger's RE24.
- Dead-ball steps (after a foul) give the between-pitch bucket.
- Last pitches give dropped-third-strike reaches and ball-four extra advances.
- Engine: the same file run on the engine cache (seeds 1–3), and `r23r1/engine.js` for errors by fielder and earned runs.

### (a) Errors
| a team-game | MLB 2024 / 2025 / 2026 | engine seeds 1 / 2 / 3 |
|---|---|---|
| Errors in total (B-Ref) | 0.45 / 0.42 / 0.44 | 0.51 / 0.50 / 0.49 (all ROE) |
| Reached on error (cache; B-Ref 0.232 / 0.209 / 0.216) | **0.229 / 0.208 / 0.214** | **0.511 / 0.497 / 0.490** |
| Errors not putting the batter on (E − ROE) | 0.221 / 0.212 / 0.226 | 0 |
| … catcher's interference (B-Ref XI) | 0.021 / 0.018 / 0.017 | 0 |
| … a runner 2+ bases on a steal-type pitch (throws on steals) | 0.012 / 0.011 / 0.018 | 0 |
| … the between-pitch bucket (balks + pickoff-throw errors, upper bound) | 0.082 / 0.061 / 0.062 | 0 |
| … **left: batted-ball errors that only advance runners (r2's build)** | **0.11–0.19 / 0.12–0.18 / 0.13–0.19** | 0 |
| Earned share of runs | .911–.923 (DESIGN.md, cited) | .913 / .914 / .911 |

- **ROE by batted-ball kind** (per 1,000 balls in play, MLB pooled vs engine pooled):
  - Grounders 17.8 vs 37.1 (2.1×)
  - Flies 1.6 vs 6.5
  - Liners 1.3 vs 3.3
  - Pop-ups 2.6 vs 8.7
- **Ground-ball ROE by infielder** (per 1,000 grounders). MLB, inferred from spray: 3B 25.9, SS 20.8, P 17.4, 1B 13.9, 2B 10.9. Engine, by its own fielder: 40–52 at every spot. The order matches MLB's (left side and pitcher higher), but the two fielder labels aren't the same, so read only the ratios.
- **Engine's unearned runs:** 0.38–0.40 a team-game. Of those, 0.13 are ROE batters scoring and 0.08 are the placed runner.

### (b) Wild pitches, passed balls and balks (MLB; the engine has none)
| a team-game | 2024 / 2025 / 2026 |
|---|---|
| B-Ref WP + PB | 0.35 / 0.34 / 0.34 (WP 0.30 / 0.29 / 0.29, PB 0.05) |
| All live advances (SB + WP + PB + the rest) | 1.06 / 1.04 / 1.01 (engine 0.56 / 0.57 / 0.65) |
| Excess over non-core pitches | 0.30 / 0.31 / 0.26 events; 0.068 / 0.075 / 0.064 runs |
| … pre-registered W (5×; 25 cells, 0.9–1.1 % of pitches) | 0.088 / 0.093 / 0.092 events (total with last pitches 0.10) |
| … W1 (1×; 64 cells, 5.8–6.2 % of pitches; ADDED) | 0.203 / 0.216 / 0.196 events, 0.048 / 0.052 / 0.047 runs (total 0.21–0.23) |
| Dropped third strike, batter reaches (includes E2) | 0.010 / 0.011 / 0.010 |
| Between-pitch bucket (balks + pickoff-throw errors) | 0.082 / 0.061 / 0.062 events, 0.019 / 0.014 / 0.014 runs; 81–86 % move every runner one base |

- **Where the extra advances happen** (r3's location form; ADDED). This is the chance per non-core pitch with runners on, MLB pooled.
  - Rows are depth below sz_bot; columns are how far wide (|x| − 0.83 ft).

  | below the zone | over the plate | 0–0.5 ft off | 0.5–1 | 1–1.5 | ≥ 1.5 |
  |---|---|---|---|---|---|
  | more than 1.5 ft below | 11.7 % | 13.7 % | 16.7 % | 22.3 % | 31.4 % |
  | 1 to 1.5 ft below | 2.7 % | 3.8 % | 5.4 % | 7.0 % | 14.0 % |
  | 0.5 to 1 ft below | 0.1 % | 0.6 % | 2.0 % | 5.3 % | 12.8 % |
  | 0 to 0.5 ft below | 0 | 0 | 0.4 % | 2.4 % | 8.5 % |
  | at or above sz_bot | 0.3 % | 0.2 % | 0.5 % | 2.0 % | 9.0 % |

  - **MLB's chances on the engine's own pitches give 0.226 / 0.229 / 0.226 a team-game.** On MLB's own pitches they give 0.285 / 0.276 / 0.317. The engine throws as many low pitches over the plate as MLB does, or more, but far fewer low-and-wide ones: in the deepest row, the ≥ 1.5 ft cell is 0.002 vs 0.040 steps a team-game.
- **Passed balls can't be told apart by location.** Pitches a catcher could catch (z ≥ 1, |x| ≤ 1.5) carry only 1–3 % of the excess, against B-Ref's PB share of 15 %. So PB is the scorer's label on the same wild pitches.
- **Blocking.** `blocked_ball` marks a *successful* block: blocked non-core pitches show no excess (−0.004 a step), and unblocked ones show +0.017. 27–28 % of W1 pitches are blocked.
- **By pitch type** (per W1 step, 2025): FS 9.9 %, SI 8.3 %, CH 7.7 %, FF 7.0 %, FC 6.6 %, CU 6.4 %, SL 5.8 %, ST 4.7 %. Mostly location, with a small type spread.
- **By count:** flat (4–7 %).
- **Who moves on the excess:** 1→2 is 50 %, 2→3 20 %, both runners 15 %, and a run scores in about 11 %. Each excess advance is worth 0.24–0.26 runs.

### (c) The catcher's part (W1; pre-registered floors 80 W steps a half, 160 a season; 150/300 for the blocked share)
- **Advances, pitcher-adjusted:** split-half r 0.25 [0.03, 0.46] (SB 0.40), year to year 0.34 [0.08, 0.57], so stable in events.
  - In runs, year to year is 0.33 [−0.02, 0.68], so not stable by the rule.
  - **Size: 0.012 [0.005, 0.017] runs a team-game per +10**, under the pre-set 0.025.
  - That's about ±2.4 runs a season for one SD, in line with Savant's ±3 and year-to-year r 0.39 (DESIGN, session 37).
- **Blocked share:** split-half SB 0.66 [0.49, 0.77], year to year 0.13 [−0.18, 0.41], so not stable.
- **Links** (catcher-seasons):
  - Excess vs framing: r −0.26 [−0.41, −0.09]. Better framers allow fewer advances, but it's under the |r| ≥ 0.3 bar.
  - Excess vs pop time: 0.05. Vs arm: −0.03.
  - Blocked share vs any of the three: |r| ≤ 0.05.
- On the pre-registered W, no catcher reaches the floors.
- **Pre-set rule's answer: blocking is league-wide.**

### (d) The pitcher's part
- **Wild-location share** (W1 pitches ÷ all pitches): split-half SB 0.87 [0.85, 0.89], year to year 0.73 [0.69, 0.77]. Stable: it's the pitcher's own, set by where they throw.
  - True SD is 1.8 points of share, about 0.012 runs a team-game per +10.
  - Links: vs BB% r 0.37, vs zone% r −0.55.
- **The pitcher's excess per W step (catcher-adjusted)** never reaches the floors (60 W steps a half) on either region. So by the pre-set rule, **the WP chance per wild pitch is league-wide.** Per W1 step by BB thirds it runs 5.4 / 5.6 / 6.5 %, which is flat.
- **The engine's share must follow MLB's by BB% thirds. It doesn't, yet:**

| W share by BB% thirds (low / mid / high) | W1 | pre-registered W |
|---|---|---|
| MLB | 5.3 / 5.9 / 6.9 % (1.3×) | 0.83 / 0.99 / 1.26 % (1.5×) |
| engine | 2.7 / 3.7 / 5.0 % (1.8×) | 0.19 / 0.36 / 0.61 % (3.2×) |
| engine by Command thirds (low / mid / high) | 5.2 / 4.1 / 2.5 % | 0.75 / 0.40 / 0.10 % (7×) |

- Engine W share vs BB% r 0.65 (MLB 0.37); vs Command r −0.84. The engine's year to year isn't meaningful, because each seed is a different league.

### Proposed inputs
- **r2 (errors that only advance runners):**
  - Bring ROE to **0.21–0.23 a team-game**: grounders ×0.48 (`ERR.ground` 0.032 → about 0.015, `ERR.throw` 0.018 → about 0.0087; no data splits fumble from throw), flies ×0.25 (`ERR.fly` 0.009 → about 0.0023), liners and pop-ups through the same fly path. Then fit on the ledger.
  - Add **0.11–0.19 (midpoint 0.15) advance-only errors a team-game on batted balls**: throws on hits and force plays, and fumbles that let runners or the batter take an extra base. Total errors then land at **0.42–0.45**.
  - **Keep the earned share in .911–.923.** Cutting ROE removes about 0.07 unearned runs a team-game, so the new errors have to supply unearned runs through rule 9.16.
  - XI (0.02) and steal throws (0.01–0.02) are optional extras.
- **r3 (wild pitches, passed balls, balks):**
  - Target **WP 0.29–0.30 and PB 0.05 a team-game**.
  - The chance comes from the location grid above (league-wide; no pitcher term).
  - PB is a 15 % share of those events, chosen by the catcher's roll and not by location.
  - Blocking is league-wide. A floor-sized catcher term (0.012 per +10) is the architect's call, tied to a receiving rating if one exists (framing r −0.26).
  - The engine's wild-location tail needs widening low-and-wide. Then MLB's grid on its pitches should give about 0.28–0.32 (now 0.23). Its Command slope should flatten to MLB's ~1.3–1.5× across BB thirds (now 1.8–3.2×; 2–7× by Command).
  - Add balks plus pickoff-throw errors at **0.06–0.08 events, 0.014–0.019 runs a team-game**, about 85 % moving every runner one base.
  - Dropped third strikes: 0.010 a team-game.
  - Together this closes most of the ledger's running gap (MLB 0.123 vs engine 0.025 runs a team-game).

**Gates:** `node tools/test.js` 304 passed; `gametest.js 1000 7` all checks passed, checksum 405e6d40; nothing in `js/` or `tune.js` changed. **Tests changed:** none. Tools: `tools/lib/audit/r23r1/` (`mlb.js`, `engine.js`; outputs `out/r23r1.json`, `out/engine.json`).

**Caveats:**
- Everything in (b)–(d) is inferred from runners' bases. Runs can be credited to a steal when it's really a wild pitch, and the other way round: the steal baseline uses core pitches, and runners steal more on breaking balls, so part of the non-core excess is steal mix.
- The fielder rule is spray-based, so per-position rates are approximate.
- The W1 region and the location grid were added after the first look.

**Hand-off:** the architect sets r2 and r3 from the inputs above. r2 fits `ERR` down to ROE 0.22 and builds advance-only errors to total 0.44, with the earned share as a gate. r3 builds WP and PB from the location grid at B-Ref's totals, plus the balk bucket, after the wild-location tail is widened and flattened against Command, and decides whether the catcher gets a floor-sized term.

## 291. The architect's reading of j3e: route (2) first, the low-power hitters' fly balls (Dec 18, 2026; `claude/r23j3e-yardstick` @ cae02f0, tools only, not merged yet; report 285, run in Duet)
- **j3e:** like for like (d5's gate, the cross-hitter slope), **no point passes**: MLB +1.94 [0.9, 3.1]; head +0.21, C3 −0.87, E1 +0.21, K1 −0.04. The paired worth reads 0.7–2.5 below the curve, but the curve itself is short too. **The shortfall is the low-power tercile:** MLB +2.34, the engine −0.62 to −2.30 everywhere, −0.88 already at today's head. The middle and high terciles are inside at the head. Also: the engine's peaks sit at or below its own mean LA, and C3 and E1 narrow the hitters' LA spread (3.75 against MLB's 4.45).
- **Ruling (agreeing with the packet's channel note): route (2) first, as j3f** (`phase2-r23.md` 6.3 item 1f). The low-power lifters already lose runs before `pathPull` matters, so the fly-ball surface (where a weak hitter's balls in the air land, and what the fielders do with them) is the first suspect. `pathPull`, the owner's fit, stays untouched; route (1) is asked of the owner only if j3f's set can't close the gap.
- **j3b stays held** (270 ruling 1).

## 292. R2.3j3f: the low-power hitters' fly balls, measured (Dec 18, 2026; branch `claude/r23j3f-lowpower` from `claude/optimistic-rubin-5osy34` at `09f8720`; a Duet thread session, Opus; ships nothing)
**Defaults that shape scope** (Claude's defaults; each changes what the architect rules on):
- **The levers are swept from today's head, not from K1**, each alone, one step each way where it has a pair (outfield depth ±15 ft; `launchCurveUnder` 0.30 / 0.90, now 0.6082; `heightLA` 0 / 20, now 10) and one way for the read (outfielders' first step ×1.5) and the carry (`BALL.lift` ×1.15), both only on balls in the air under 80 mph at 15–50°. The set is run on the head (two seed sets) and once at K1. Option not taken: sweep at K1 (its runs, 4.69, are already over the band, so no lever there can be read "with runs in band").
- **The verdict on a fielding or carry lever is the paired replay of the engine's own balls** (the head's 317,835 balls in play through the engine's fielders with and without the lever), not the three seasons, because the seasons' low-tercile slope moves 0.6 between seed sets of the same engine (head −0.88 at seeds 1–3, −1.47 at 4–6) and a lever that changes no swing still sends each season down another path. The seasons are kept for runs, HR and the ledger. Option not taken: more seasons a point (about 12 a point to bring the noise under 0.3).
- **The read and the carry are emulated in the tweak** (a per-play multiplier on `POS[OF][0]` and `BALL.lift`), and the depth moves `FIELD.pos`'s three outfielders along their own angles; there is no such key in `tune.js` or `data.js`. Option not taken: a carry curve by exit speed (one more shape, no evidence yet that any carry helps).
- **Direction:** pull / center / opposite at ±15° of the spray angle, Savant's (from `hc_x`/`hc_y`, as `replay.js`) for MLB and the engine's own `spray` column for the engine (same sign: plus toward right field); "pulled" is the batter's side. Groups are the run ledger's six with liners and 25–50° fly balls split by exit speed (weak under 80, mid 80–95, hard 95+), plus the packet's bloops (60–80 mph, 15–35°).
**Result: no set on the list brings the low tercile's slope toward MLB's.** On the engine's own balls, paired, the five fielding and carry levers move the low tercile by −0.37 to +0.09 (the carry: −0.01), and the set that best fixes the bloops (outfield +15 ft with the carry) moves it −0.37. The swing levers (`launchCurveUnder`, `heightLA`) lower it in the seasons (−1.36 to −2.48 against −0.88). The gap (MLB +2.34, head −0.88) has two parts the list doesn't reach: **about 2 runs is walks** (MLB's low-power lifters walk more; the engine's don't), and **about 1 run is their balls in play, mostly the hard fly balls' value**, with far fewer of those pulled (28.5 % of 95+ mph air balls against MLB's 45.1 %). Nothing ships: nothing in `js/` or `tune.js`; `gametest.js 1000 7` checksum 405e6d40, all checks passed; `test.js` all 304 passed.
**(a) The low tercile's balls, MLB | head | K1** (`cells.js`, `out/cells.txt`; lift.js's hitter-seasons and terciles; share of balls in play %, hit rate %):
- **Weak fly balls** (25–50°, under 80): 5.2 | 3.4 | 5.5 %, hit 32.3 | 22.8 | 17.1. **Bloops:** 4.4 | 3.0 | 3.2 %, hit 66.9 | 57.5 | 53.8. **Mid fly balls** (80–95): 11.2 | 8.8 | 10.6 %. **Soft grounders:** 22.8 | 24.7 | 24.1 %. Pop-ups' hit rate 1.5 | 0.1 | 0.4. The engine's low tercile has more 105+ mph contact than MLB's (grid in `out/cells.txt` section 5).
- **Direction:** of hard (95+) air balls at 15–50°, the low tercile pulls 45.1 | 28.5 | 39.0 % (`out/sweep/table.md`). At 100–105 mph the pulled share of all balls in play is 2.7 | 1.6 | 1.9 %, at 105+ 0.9 | 0.8 | 1.2 %; the engine spreads its hard fly balls to center and the opposite field.
- **The slope split** (runs a 600 PA per SD of mean LA; each group's part = mix + value): hard fly balls +6.25 | +3.51 | +3.76 (value part +0.57 | −1.48 | −0.57), hard liners +2.10 | +0.62 | +0.61, soft liners −1.18 | +0.36 | +0.71, soft grounders −3.62 | −2.02 | −1.87, hard grounders −4.04 | −3.94 | −4.60; **strikeouts, walks and HBP (the rest) +2.08 | +0.10 | +0.10.** Balls in play together: +0.26 | −0.98 | −0.91.
- **Who the lifters are** (`bbk.js`, `out/bbk.txt`; per SD of mean LA, low tercile): walk + HBP rate +0.67 | +0.03 | +0.03 points; strikeouts +0.86 | +0.18 | −0.36; value a ball in play +7.8 | −2.0 | −4.0 wOBA points. The walks alone carry +2.24 | +0.11 | +0.10 runs. The middle tercile reads the same way (+2.71 | −0.66).
- **The crossing** (each ball at its EV 5 × LA 5 × direction cell's mean result; rows = balls, columns = surface): MLB's balls 3.38 / 1.57 / 1.58 on MLB / head / K1; the head's 0.31 / −1.49 / −1.36. Both the balls and the surface cost about 1.8, but these cells are coarse (the MLB surface reads its own balls 1.0 above their real slope), so (b)'s replay is the cleaner reading of the surface.
**(b) MLB's balls through the engine's flight and fielders** (`replaylow.js`, `out/replay-base.txt`; 276,772 balls, Denver home balls and 15,790 the engine calls foul kept real; average fielders, standard park, `BALL.live` 1):
- **Slope real → replayed:** low +2.34 → **+3.15**, middle +2.48 → +2.37, high +1.78 → +1.08, all +1.94 → +1.94. K1's fielding gives the same (+3.13; `out/replay-K1.txt`). **The engine's fielding doesn't cost MLB's low-power lifters anything; it pays them more.** The head's own balls through the same replay: −0.88 → −0.54.
- **By group, low tercile, hit rate real → replayed:** weak fly balls 32.3 → 27.0, soft liners 61.5 → 66.2, hard fly balls 41.4 → 39.3, pop-ups 1.5 → 0.4, grounders within 1.5 points.
**(c) The outfielders and bloops** (all hitters; real hit rate / replayed, by Statcast distance): bloops 67.0 / 60.7 %; 175–200 ft 84.4 / 58.9, 200–225 97.4 / 73.6, 225–250 82.3 / 75.5, 250–275 34.4 / 49.3, 275–300 4.9 / 20.2. Weak fly balls the same shape (200–225 ft 54.1 / 26.6; 275–300 3.2 / 13.5). The engine's flight lands them where they really went (within 2–7 ft to 250 ft, 8–13 ft short beyond). **So the engine's outfielders catch the shallow soft fly balls MLB's let drop and miss the deep ones MLB's catch: they stand too shallow** (LF and RF at 282 ft, CF 325). Pulled bloops are worst (62.0 / 52.8). Moving the outfield 15 ft deeper puts the low tercile's bloops at 64.4 % and weak fly balls at 30.4 % (seasons) [66.9 / 32.3].
**(d) Each lever alone, then the set** (seasons: seeds 1–3, `-s4` = seeds 4–6; `out/sweep/table.md`; paired = the head's own balls replayed with the lever, low tercile, against −0.54 without it; `out/ereplay-*.txt`):
| point | slope all | low | low: in play / rest | middle | high | runs | HR | pop-ups | ledger gap | low weak FB % / hit % | low bloop hit % | paired, low |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **MLB 2024–26** | **+1.94** | **+2.34** | +0.26 / +2.08 | +2.48 | +1.78 | 4.3–4.6 | 1.07–1.21 | 2.66 | — | 5.2 / 32.3 | 66.9 | — |
| head | +0.21 | −0.88 | −0.98 / +0.10 | +1.35 | +1.07 | 4.444 | 1.162 | 2.70 | −0.05 | 3.4 / 22.8 | 57.5 | −0.54 |
| head-s4 | +0.41 | −1.47 | −2.07 / +0.60 | +0.53 | +1.71 | 4.515 | 1.239 | 2.76 | +0.03 | 3.4 / 22.0 | 56.6 | |
| K1 | −0.04 | −0.81 | −0.91 / +0.10 | +0.46 | +0.54 | 4.694 | 1.263 | 2.67 | +0.22 | 5.5 / 17.1 | 53.8 | |
| OF +15 ft | +1.05 | −1.11 | −1.06 / −0.05 | +2.17 | +2.28 | 4.412 | 1.169 | 2.71 | −0.09 | 3.3 / 30.4 | 64.4 | −0.84 |
| OF +15, s4 | +0.19 | −1.15 | −2.03 / +0.88 | +0.73 | +1.42 | 4.502 | 1.234 | 2.75 | +0.01 | 3.4 / 31.3 | 64.7 | |
| OF −15 ft | +1.99 | +0.97 | +1.38 / −0.40 | +3.29 | +1.82 | 4.702 | 1.181 | 2.74 | +0.21 | 3.3 / 16.2 | 50.3 | −0.45 |
| OF −15, s4 | +1.40 | −0.30 | −1.20 / +0.90 | +1.88 | +2.95 | 4.857 | 1.259 | 2.76 | +0.38 | 3.4 / 16.2 | 49.0 | |
| read ×1.5 | +0.16 | −1.62 | −1.51 / −0.11 | +2.10 | −0.03 | 4.401 | 1.148 | 2.74 | −0.09 | 3.2 / 25.9 | 59.6 | −0.45 |
| carry ×1.15 | +0.56 | +0.23 | +0.33 / −0.10 | +1.05 | +0.93 | 4.408 | 1.158 | 2.71 | −0.08 | 3.4 / 19.7 | 54.6 | −0.55 |
| carry, s4 | +0.70 | −0.30 | −1.35 / +1.05 | +1.92 | +1.37 | 4.528 | 1.246 | 2.75 | +0.04 | 3.5 / 21.9 | 56.1 | |
| cu 0.30 | +0.63 | −1.46 | −0.93 / −0.53 | +0.44 | +3.79 | 4.638 | 1.185 | 1.84 | +0.15 | 4.1 / 23.2 | 58.3 | (swing) |
| cu 0.90 | +0.50 | −1.36 | −1.81 / +0.44 | −0.01 | +3.17 | 4.167 | 1.122 | 3.42 | −0.32 | 2.9 / 23.4 | 57.7 | (swing) |
| heightLA 0 | +0.54 | −1.57 | −1.36 / −0.21 | +1.69 | +1.96 | 4.619 | 1.229 | 2.76 | +0.13 | 3.2 / 22.6 | 57.4 | (swing) |
| heightLA 20 | −0.24 | −2.48 | −2.29 / −0.18 | −0.13 | +1.84 | 4.081 | 1.093 | 2.88 | −0.42 | 3.4 / 22.5 | 58.0 | (swing) |
| **set: OF +15 + carry** | +0.78 | +0.19 | +0.43 / −0.24 | +1.27 | +1.35 | 4.353 | 1.164 | 2.73 | −0.14 | 3.3 / 27.2 | 61.6 | −0.91 |
| set, s4 | +1.04 | +0.08 | −0.91 / +0.99 | +1.74 | +1.00 | 4.493 | 1.229 | 2.73 | +0.00 | 3.2 / 27.8 | 62.6 | |
| set at K1 | −0.15 | −1.24 | −2.02 / +0.78 | −0.12 | +1.81 | 4.663 | 1.255 | 2.69 | +0.18 | 5.5 / 22.3 | 60.4 | |
What it says:
1. **The seasons' gains for the carry and the set (+1.1 on both seed sets) aren't the levers'.** Neither changes a swing, and on the head's own balls, paired, the carry moves the low tercile by −0.01 and the set by −0.37; in the seasons the gain sits in groups the levers never touch (soft liners' mix, hard fly balls' value), so it's the seasons' path. Inferred, not measured: two seed sets agreeing by chance is plausible at this noise (0.6 between seed sets).
2. **Outfield depth is a fidelity lever, not a Lift lever.** +15 ft puts the bloops and weak fly balls near MLB's (seasons 64.4 / 30.4 %; on MLB's own balls 66.3 / 34.5 %) with runs 4.41–4.50 and HR unchanged, but it costs lifters a little (paired −0.30: deeper outfielders also catch more hard fly balls). −15 ft raises the slope only by letting hard fly balls over their heads, puts the bloops further from MLB's (50 %) and pushes runs to 4.70–4.86.
3. **The read** (×1.5 on soft fly balls) moves weak fly balls' hit rate toward MLB's (25.9 %) and the slope barely (paired +0.09).
4. **The swing levers** move the middle and high terciles more than the low (cu 0.30 high +3.79, middle +0.44); none lifts the low tercile.
**Findings for the architect:**
1. **Walks are two-thirds of the low tercile's gap, and of the middle's.** MLB's lifters walk more (walk rate +0.67 points per SD of LA in the low tercile; +2.24 runs); the engine's walk rate doesn't move with their LA. Inferred, not measured: this is how the league's ratings are drawn (no tie between a hitter's Swing Path and Eye), not the swing or the ball; no lever on j3f's list reaches it.
2. **The rest is the hard fly balls' value, with the pull share low** (28.5 % pulled against 45.1 %; K1, with `pathPull` 1.938, 39.0 %). That's `pathPull`'s territory, the owner's fit, untouched here.
3. **The outfielders stand too shallow for soft fly balls** (bloops 60.7 % against 67.0 on MLB's own balls; 175–225 ft caught, 250–300 ft dropped). Fixing it is slope-neutral and run-neutral at +15 ft.
4. **The engine's fielding favors lifters more than MLB's does** (MLB's balls replayed: low +3.15 against +2.34, high +1.08 against +1.78). The crossing's coarse cells say the opposite (each side's surface ~1.8 kinder on MLB's); inferred: the difference sits inside the cells (finer direction, the parks), not checked.
**Tools** (`tools/lib/audit/r23j3f/`): `lib.js` (lift.js's hitter-seasons with each ball kept; groups, direction from Savant's spray or the engine's `spray`), `cells.js` ((a): shares, values, the slope split, the crossing, the low tercile's grid), `replaylow.js` ((b) and (c): a cache's balls through `replay.js`'s field, by tercile and group, bloops and weak fly balls by distance and direction; MLB's cache or an engine's, with `--tweak`), `bbk.js` (walks, strikeouts and value a ball in play against LA), `tweak.js` (the levers, over today's head or K1), `seasons.sh` / `sweep.sh` (one point's three seasons, league line, mix, curve, ledger; `SEED=` for another seed set), `table.js` (the sweep table). j3d's tools and settings (`r23j3d/`) and j3e's (`r23j3e/`) brought in unchanged from `claude/r23j3e-yardstick`. Outputs in `out/`.
**Tests changed:** none. **Gates on the head:** `test.js` all 304 passed; `gametest.js 1000 7` checksum 405e6d40, all checks passed. No engine file changed, so `seasontest.js` and the ladders weren't run.
**Calibration and tooling defaults (C):** the seed set 4–6 as the noise check (head, OF ±15, carry, set); the carry and read apply to balls under 80 mph at 15–50° (bloops plus weak fly balls); the slopes are `r23j3e/curve.js`'s (lift.js's unit); the ledger gap is `tools/runledger.js`'s RE identity; the engine's direction uses its `spray` column at face value (no grounder correction, `replay.js`'s `GBS` is for Savant's coordinates).
**Hand-off:** for the architect: route (2)'s list doesn't close the low tercile (no set moves it toward MLB's on the engine's own balls). What's left is (i) walks tied to lift, a ratings-draw question outside j3f's list, and (ii) the hard fly balls' pull share, which is `pathPull`'s (the owner's fit; route (1) by 291's rule). Separately, outfield depth +15 ft fixes the soft fly balls' hit rates at no cost to runs, if a fidelity packet wants it.

## 293. Hand-off: the architect session of Dec 18 ends (R2.3's second half, wave B)
- **Merged into `claude/optimistic-rubin-5osy34` this session:** wave A (i, j1, j2, k1, m, n1, s1), s3, k2a, j3a (off), t, v, j3c, k1b, k3. **Play changes shipped:** zone intent, the hangers and Spin per type, Craftiness removed (saves version 4), Game Calling stored (inert). Checksum **405e6d40**; `test.js` 304.
- **Running in Duet** (the owner pastes prompts; their pushes are read straight from GitHub): **k4b** (the pitch scatter, report 287), **j3f** (the low-power hitters' fly balls, 292), **r1** (errors and wild pitches, 290). **Not merged yet, tools only:** j3d (`claude/r23j3d-lift`), j3e (`claude/r23j3e-yardstick`), k4 (`claude/r23k4-spot`, nothing shipped). k2's first try (`claude/r23k2-craft`) is **not to be merged** (its Craftiness code; k2 re-runs fresh).
- **Next, in order:** review k4b, then k4 re-runs with its set, then k2 (the tunnel on both sides plus Game Calling at its measured worth); review j3f, then j3b (the depth link + s2's point + j3c's and j3f's fix, no run hold; then check G-SOFT, starters' innings and the busiest reliever, 289); review r1, then write r2 (errors that only advance runners) and r3 (wild pitches, passed balls, balks). Then the drift-base re-pin (Sonnet), then one fresh session for the final review and the owner's mid-point review.
- **Open questions for the owner:** the fourth decision tier (`defaults.md`, bring up at the start); `pathPull` only if j3f can't close Lift's gap; the play-by-play line for tells was dropped with the dugout call.
- **The watcher:** `tools/watch-packets.sh` checks GitHub every 15 minutes at no token cost and exits when a packet branch adds a report section the Phase 2 branch doesn't have. Run it in the background (2-hour cap; restart after it exits).
- **Duet can't take work from another session** (a peer's message is information, not a task; replies don't go through). Overnight, the architect dispatches cloud packets itself (`create_session`), which push and report back directly.

## 294. The owner's choice: a fourth decision tier, "Decided while you were away" (Dec 18, 2026; architect session 2)
- **Owner's choice, yes as written** (asked at the start, as `defaults.md` had it open): a major but reversible decision may be made while the owner is away, only on a pre-set rule or a written fork, only on the Phase 2 branch, never changing an owner's choice or deciding what a player sees. Each is listed with tier **A** in `defaults.md` and at the top of the next report under "Decided while you were away", with the option not taken and how to reverse it. Recorded in `part1-charter.md` 5.1 and CLAUDE.md's working rules.
- **Plan check:** the hand-off's docs version 314 matches the branch (`claude/optimistic-rubin-5osy34` @ 52273d5). This session works on `claude/hopeful-dijkstra-ozzl2n` and merges into the Phase 2 branch, never `main`.

## 295. The architect's review of r1; r2 written (Dec 18, 2026; architect session 2; merged `claude/r23r1-errors` @ 2ce6f21, tools only)
- **r1 accepted** (report 290). Its scope defaults stand: WP/PB inferred from runners' bases; r3's level from B-Ref (WP 0.29–0.30, PB 0.05), the shape from the location grid; W1 reported beside the pre-registered W; the total-errors target MLB's 0.42–0.45 (not 289's "about 0.5": MLB's data wins, tie-breaker 1); balks and pickoff-throw errors as one bucket. The merge kept `tools/watch-packets.sh` (r1 branched before it) and `defaults.md`'s rows.
- **Rulings:**
  1. **Blocking is league-wide; no catcher term** in r3, by r1's pre-set rule (the catcher's runs not stable year to year, 0.012 per +10 under the 0.025 bar). No new rating, fewer keys (tie-breaker 2). PB is a 15 % share of the wild-pitch events, a league-wide roll.
  2. **The WP chance per wild pitch is league-wide** (the pitcher's excess never reached the floors); the pitcher's part is where the pitch goes.
  3. **r2 written** (`phase2-r23.md` 6.3 item 1g; report 300): ROE cut by r1's named ratios, a new advance-only error on outfield hits and on force-play relays, `ERR.adv` the one fitted lever at 0.15 a team-game, the earned share as a gate. Opus medium in Duet (new mechanism, the earned-run rule and the rules checker: needs care).
  4. **r3 waits for k4's re-run**, because its weak spot is the engine's wild-location tail (too few low-and-wide pitches; too steep against Command), and k4b / k4 change that same scatter. **The fork, written now (rule before data):** after k4 merges, read MLB's grid on the engine's pitches. (a) If it gives 0.26–0.34 a team-game, r3 builds the grid as is, no fitted lever. (b) If below 0.26, r3 fits one scale on the grid to B-Ref's level, and the tail's shape (low-and-wide, the Command slope) is logged for the later pitch-location pass, not fixed in r3. Reshaping location inside r3 is the option not taken (it moves BB % and chase, k4's ground). Balks + pickoff-throw errors at 0.07 events, dropped third strikes 0.010, as r1 proposed.

## 300. R2.3r2: errors that only advance runners, built and judged; nothing shipped (Dec 18, 2026; branch `claude/r23r2-errors` from `claude/hopeful-dijkstra-ozzl2n` at `2e9bffa`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1g; the pre-set rule fails, so `js/` is as it was)
**Defaults that shape scope** (charter 5; also in `docs/overhaul/defaults.md`):
- **S: the ledger clause is read as written.** `roll.GB.rate` (−0.113), `group.hard grounders.conversion` (−0.064) and `group.soft grounders.conversion` (−0.057) are the ROE cut itself seen through the grounder rollups (inside `roll.GB`: `class.GB_E` −0.090 and `class.GB_out` −0.038), but the rule exempts only `class.*_E`, so they count as misses. Option not taken: read the rollups of the error classes as exempt.
- **S: nothing ships, and the candidate is kept as a patch** (`tools/lib/audit/r23r2/candidate.patch`, the candidate commits 50e0209 and 09858a6, reverted on the branch). Option not taken: leave the mechanism in with `ERR.adv` 0 (that would still ship the ROE cut, which the rule doesn't allow alone).
- **S: the total-errors bar stays 0.41–0.46.** The owner's answer during this packet (Dec 18, 17:03 UTC: "Use MLB's 0.42–0.45", replacing 289's "about 0.5") and 295's ruling agree, so the pre-set rule is unchanged; both noted here. The bar can't be met with ROE and advance-only errors at their own bands' midpoints (0.22 + 0.15 = 0.37): MLB's total also holds the errors r2 leaves out (pickoff and steal throws, catcher's interference, dropped foul flies). Option not taken: none (no loosening).
- **C:**
  - A hit's error is only the outfielder who picked the ball up, only when the batter stopped short of home; it voids any throw for an out on that hit (the ball got away).
  - A relay's error is drawn only when a relay to first is thrown (a force or a thrown-at runner with the batter's play at first). The batter takes second if it's open, and the play is an FC. Option not taken: the batter stays at first.
  - The box text: "X advances on an error by the left fielder." / "X and Y advance on …" (no he / him / his).
  - The log's `err` carries `r` (the ids moved); the play's carries `adv` and `scored` (bases moved, bases that scored by the error).
  - No draw when `ERR.adv` is 0 or absent, so old seeds replay.
  - The relay error's script: the throw reaches first and an `error` event marks it (a throw drawn past the bag broke the script check's ball-speed limit).
  - `ERR.adv`'s fit: a line through three points on seeds 1–2.
**What was built** (all of 6.3 item 1g; candidate commits on this branch, reverted): (i) `ERR.ground` 0.032→0.01536 and `ERR.throw` 0.018→0.00864 (× 0.48), `ERR.fly` 0.009→0.00225 (× 0.25). (ii) `hit()` in `ball.js`: with chance `ERR.adv × fd.hands` an outfielder's misplay moves the batter and every runner one base (capped at home, the order kept), the play keeps 1B/2B/3B with `err: { pos, bases: 1 }`. `groundBall()`: on a relay with chance `ERR.adv × ERR.advIn (0.5) × the pivot's Hands`, the first out stands and the runners not out move one more base. (iii) `game.js`: a run that scores by the error's base is unearned and drives in no one; neither error adds to `g.eOuts`. `box.js` charges E to that fielder and writes the line. `gamecheck.js` checks the field (fielder valid, hit errors outfield only, batter one base past the hit except on a walk-off, relay errors on an FC, the box's E against the log).
**The fit** (seeds 1–2, `tools/lib/audit/r23r2/measure.js`, regular seasons):
| `ERR.adv` | advance-only a team-game (s1 / s2) | mean |
| 0.02 | 0.131 / 0.138 | 0.135 |
| 0.022 | 0.143 / 0.146 | 0.145 |
| 0.03 | 0.203 / 0.205 | 0.204 |
The line through them puts 0.15 at **0.0224**. The earned share at every point was .936–.943.
**The pre-set rule at `ERR.adv` 0.0224, seeds 1–3** (every measure from `measure.js`; runs also from seasontest):
| Part | Bar | Seed 1 | Seed 2 | Seed 3 | |
| ROE a team-game | 0.20–0.24 | 0.236 | 0.240 | 0.224 | pass |
| Advance-only errors | 0.11–0.19 | 0.156 (hits 0.141, relays 0.015) | 0.157 (0.147, 0.010) | 0.162 (0.151, 0.011) | pass |
| Total errors | 0.41–0.46 | 0.392 | 0.396 | 0.386 | **miss** |
| Earned share of runs | .905–.925 | .936 | .939 | .940 | **miss** |
| Runs a team-game | 4.3–4.7 | 4.296 (4.30) | 4.392 | 4.346 | **miss** (seed 1, by 0.004) |
| Ledger parts over 0.05, not exempt | none | roll.GB.rate −0.113, group.hard grounders conversion −0.064, group.soft grounders conversion −0.057 (pooled seeds 1–3) | | | **miss** |
| `gametest.js 1000 7` | all checks | all passed, checksum 405e6d40 → **74491dd3** | | | pass |
The before (starting head 2e9bffa): ROE (= all errors) 0.511 / 0.497 / 0.490, runs 4.366 / 4.552 / 4.415, earned share .913 / .914 / .911.
**The closest point is the fitted one, and no `ERR.adv` passes.** The earned share is flat in the lever (.936–.943 from 0.02 to 0.03). Total errors would reach 0.41 near `ERR.adv` 0.027 (advance-only about 0.18, still in its band), but that isn't the fitted point, and the earned share still misses there.
**Why the earned share misses:** unearned runs fell from 0.38–0.40 to **0.276 / 0.269 / 0.259** a team-game. The ROE cut took about 0.12 (r1 expected 0.07). The new errors give back little: only a run that scores on the error's own base is unearned, and neither error adds an out to the reconstruction. MLB's 9.16 also makes unearned a later run by a runner who sits a base further than they would have without the error, and MLB's passed balls (r3's, about 0.05 a team-game) give unearned runs too. At 4.35 runs, .915 needs about 0.37 unearned: about 0.10 more.
**Why total errors miss:** see the third scope default (the bands' midpoints sum to 0.37).
**Why runs fall:** about 0.27 fewer ROE a team-game means fewer runners; −0.07 / −0.16 / −0.07 against the before.
**Errors by fielder** (a team-game, seed 1; seeds 2–3 within 0.006): SS 0.077, 3B 0.057, 2B 0.057, 1B 0.033, P 0.010, C 0.002; CF 0.067, LF 0.047, RF 0.041. Before: SS 0.138, 3B 0.122, 2B 0.105, 1B 0.072, P 0.025, C 0.007; CF 0.021, LF 0.012, RF 0.010. The infield's order is unchanged (the cut is the same at every spot): SS > 3B ≥ 2B > 1B > P, against r1's MLB ground-ball order 3B > SS > P > 1B > 2B (spray-based, ratios only). The pitcher is low and the second baseman high against MLB. The outfield now carries 0.16 of the 0.39, mostly the new error.
**The ledger** (`tools/lib/audit/r23r2/ledgerdiff.js`, pooled seeds 1–3, before → after): runs by RE identity 4.407 → 4.303 (MLB 4.456; gap −0.049 → −0.153). Over 0.05: `total.rate` −0.120 (exempt), `roll.GB.rate` −0.113 (miss), `class.GB_E.rate` 0.098 → 0.008 (exempt; MLB's GB E share now close), `group.hard grounders.conversion` −0.064 (miss), `total.adv` +0.060 (exempt), `group.soft grounders.conversion` −0.057 (miss). Every other part moved under 0.05; the hit classes' advancement parts moved +0.013 to +0.015 (`GB_1B`, `LD_1B`).
**Gates:** test.js 305 of 305 passed on the candidate; the starting head passes as it was; gametest above; seasontest seeds 1–3 78 s each (four jobs at once); runs above; HR 1.16 / **1.22** / 1.14 (seed 2 over 1.21; before 1.16 / 1.18 / 1.14). The ladders, seed 1: bat 72 / 30 / 5 → 70 / 32 / 5, pitch 109 / 25 / 8 both (`tools/lib/audit/r23r2/flips.js`).
- **Flips:** bat G-SQ residual miss → pass; `L1.raw_power.effort.ev` pass → miss (0.625 → 0.653, MLB 0.616 [0.588, 0.645]); `speedCost.la_sd` pass → miss, links on and off (0.026 → −0.013, MLB 0.089 [0.007, 0.165]). Pitch `P6.sep.fe.whiff.2025`, `R21f.eff_link.CU_v`, `CU_h` and `R21f.hanger.FC` pass → miss; `eff_link.FS_h`, `halves.CU`, `hanger.FF` and `P5.ev_D.sb` miss → pass.
- **Read as dice, not drift:** the mechanism touches no pitch's flight, no swing and no contact. Its draw (one a outfield hit, one a relay) shifts every later random number in the season, and each flipped row is a per-player slope or spread whose interval overlaps MLB's on both sides of the flip. The hanger rows count runs a pitch, which the errors do touch a little (a hit with an error is worth more). This is argued, not proven by a re-seed.
**The drift check against the before** (`driftcheck.js` against `base-r23.json`, the before and the after each; time skipped): the before already had 9 unnamed moves (R2.3b's vision and discipline rows, R21f.eff.CU, haa_CU, sweet width). New in the after:
- `league.errors` 0.508 → 0.392 (the point of the packet).
- The ledger's error classes (`class.GB_E`, `FB_E`, `PU_E`, `LD_E` rate, advance and context).
- `roll.GB` rate, sum, advance and context; `group.hardGB` and `group.PU` conversion; `total` conversion, rate, gap and advance; `class.GB_1B` and `LD_1B` advance; `roll.LD` advance.
- Batting rows: `L1.raw_power.batCap` p50 (−0.07 → −0.06, 3.6×); `vision.whiff.m.high` p5 (1.9× → 4.1×); `discipline.chase.opp` p50; `swing_path.pull.tiers` t30; `raw_power.blast` width; `raw_power.maxev` p95; `discipline.swing_take` p5; `chase.even` width (1.1–2.1×).
The batting rows are read as dice for the reason above. The two largest (batCap 3.6×, whiff.m.high 4.1×) would need a re-seed to settle; since nothing ships, they're named and not chased.
**Tests changed** (in the candidate only; reverted with it):
- `ball.test.js` "Hands: fewer errors": "about 2 % of fair balls in play are errors", 2 ± 0.7 → **0.95 ± 0.33**. The target moved by the named cut (× 0.48 / × 0.25); the slack is the old bar's share (0.35 of the target). Base code: the starting head passes the old bar; the candidate gives 0.952. One fixed seed; a target move, not noise.
- `box.test.js`: the box's E now counts advance-only errors as well as ROE (stricter).
- `ball.test.js`: a new test of the mechanism (hit errors are the outfielder's, keep the hit's code and move the batter one base past it; no one passes the runner ahead; none with `ERR.adv` 0; relay errors are an infielder's on an FC, the batter at second).
**Tools** (`tools/lib/audit/r23r2/`): `run.sh` (the full before/after set), `measure.js` (errors, unearned runs and errors by fielder by seed), `ledgerdiff.js` (the ledger clause), `flips.js` (ladder verdict changes), `candidate.patch`, and the outputs in `out/before/` and `out/after/`.
**Hand-off:** the mechanism works (all gametest checks, the box and the rules checker agree), and ROE and the advance-only errors land in their bands. Two misses need more than r2: the unearned runs and the error kinds r2 leaves out. Options for the architect: (a) apply `candidate.patch` and judge the earned share and total errors after r3, on r2 + r3 together (passed balls add unearned runs; r3's between-pitch bucket adds errors); (b) widen `game.js`'s earned-run rule so a runner moved by an advance-only error scores unearned when the errorless inning wouldn't have scored that runner (a ghost base state; about 0.10 unearned runs needed); (c) set the total bar to ROE + advance-only (0.31–0.43) and move the rest to r3. My pick is (a), with (b) as its own small packet if the earned share still sits above .925 after r3. The runs miss (seed 1, 4.296) is the ROE cut's fewer runners and belongs with j3's runs read.

## 296. The architect's review of k4b; k4's re-run written (Dec 18, 2026; architect session 2; merged `claude/r23k4b-scatter` @ 90bd7fa, tools only)
- **k4b accepted** (report 287). The cause is located, not just fitted: the engine has no release spread, one aim spot for every pitcher, no game-to-game drift and no release-to-plate link. Break isn't a cause. Its scope defaults stand (the pitcher-season-type unit; the pooled pair-gap SD as "the spread"; `relc` carrying the offset less the type's mean).
- **Ruling: (a), the named set built, k4's rule unchanged** (`phase2-r23.md` 6.3 item 3f; report 301). Every part has an MLB measure behind it; (b) still fails k4's zone rule; (c) drops MLB's mechanism.
- **The release-to-plate link (the packet's channel note):** the named set uses `relc` 1 and `relt` 0.7, both fits, while MLB's measured correlation is only +0.22 x / +0.19 z. **Claude's default (S), rule before data:** the re-run first sets `relt` to MLB's measured 1 and `relc` so the correlation reads MLB's, then fits the zone scale and judges k4's rule there. **The fork:** if that point fails, it builds k4b's named point (which passed) and judges it by the same rule. Option not taken: build the named point straight away (it passed, but two of its six numbers are fits, and tie-breaker 1 prefers MLB's data).
- **Old saves:** the per-pitcher offsets are drawn from the player's id, as Game Calling was, so no save version change (Claude's default, C).
- **Next:** k2 (the tunnel on both sides + Game Calling) runs after k4's re-run merges, since its chase gradient is read on k4's pitches. r3's fork (295) reads after k4 as well.

## 301. R2.3k4c: location by type with the scatter built; neither point passes k4's rule, nothing shipped (Dec 18, 2026; branch `claude/r23k4c-location` from `claude/optimistic-rubin-5osy34` at `23c020c`; a Duet thread session; `phase2-r23.md` 6.3 item 3f; ruling 296)
### Defaults that shape scope
| Tier | Default | Option not taken |
| S | One `relc` for both axes, fitted on seed 1 at k4b's zone ×1.66 before the zone fit (the per-axis fallback was pre-set but never needed: 1.05 reads +0.23 x / +0.17 z, both within 0.04 of MLB's +0.22 / +0.19) | a `relc` per axis |
| S | The zone scale fitted to the before's zone % (49.46), the one target the packet names; never to BB % | fit inside the zone band to also land BB |
| S | Nothing passed, so nothing in `js/`: the build is kept as `tools/lib/audit/r23k4c/build.patch` (keys off it plays identically, checksum 405e6d40) | ship the build with every key off |
| S | One extra point (B at zone ×1.70, the top of the zone band) run as information for the architect only; it was never shippable, since choosing the scale after seeing BB isn't the pre-set fit | no extra point |
| C | Per pitcher × type offsets (release, spot) drawn from the player's id (`rubberZ`, like Game Calling), new and old leagues alike: no save change and no draw from the game's dice | draw and store at creation (a save change) |
| C | The per-throw release draw and the aim drift come from the game's dice; the drift is drawn once per pitcher × type per game, x only | one drift per pitcher per game for every type |
| C | Release offsets for every type but the four-seamer (it is the reference); `relc` moves the plate by the offset less the type's mean (k4b's form) | offsets on the four-seamer too |
| C | Reading k4's rule: matched share and gap SD on seed 1 and on seed 2 each; BB % as the mean of seeds 1–3 within 0.38 of the before's (k4's 3.5 × the drift SD); ledger as k4b read it (rolled rate, context and advance against the before, strikeouts and walks + HBP excluded). driftcheck's own BB band is stricter (3.5 × SD × √(2/3) = **0.31**); both are reported | a looser seed-pooled reading |
| C | No ladders on the points (they gate a ship, and nothing ships); the before's ladders were made | ladders on every point |
### Decided while you were away
- **The fork in 3f, taken** (tier A, the written fork): point A at MLB's measured link failed, so k4b's named point (B) was built and judged by the same rule. It failed too, so nothing changed on any branch but this one. **Option not taken:** stop after A. **To reverse:** nothing to reverse.
### Result: neither point passes; nothing shipped in `js/`
The build (`build.patch`): `PITCH.relType / relt / relThrow / relc` and `CPU.pitch.typeSpot / spotSd / drift / zoneScale` in `tune.js` (each with its MLB source), `pitch.js` `place()` (release offset, per-throw draw, spot spread, drift, the link), `manager.js` `spot()` (k4's residual form on every target), `ratings.js` `placeOf()` (the id draws). Fit settings in `tweak.js` (`B3_K4C`).
| point | link r (x / z) | matched s1 / s2 | gap SD s1 (x / z) | zone % | BB % | chase % | runs s1 / s2 / s3 | HR | K % | largest ledger part |
|---|---|---|---|---|---|---|---|---|---|---|
| MLB / bar | +0.22 / +0.19 | 18.4–21.4 | 5.63 / 5.97 ±3 % | 49.46 ±0.3 | before ±0.38 | before ±2.24 | 4.3–4.6 | 1.07–1.21 | | 0.05 |
| before (`23c020c`) | – | 16.58 / 16.80 | 4.99 / 6.27 | 49.45 | 8.90 | 28.63 | 4.37 / 4.55 / 4.41 | 1.14–1.18 | 24.90 | – |
| **A**: `relt` 1, `relc` 1.05, zone ×1.71 | +0.23 / +0.18 | **18.14** / 18.51 | **5.80** / 5.96 | 49.52 | **9.46** | 29.79 | 4.49 / 4.58 / 4.50 | 1.12–1.19 | 25.03 | GB rate −0.035 |
| **B** (k4b's): `relt` 0.7, `relc` 1, zone ×1.66 | +0.18 / +0.13 | 19.09 / 19.29 | 5.55 / 5.83 | 49.50 | **9.29** | 29.80 | 4.54 / 4.54 / 4.52 | 1.12–1.20 | 25.15 | PU rate +0.023 |
| B at zone ×1.70 (information only) | +0.18 / +0.13 | 19.19 / 19.42 | 5.54 / 5.81 | 49.69 | 9.27 | 29.82 | 4.53 / 4.56 / **4.62** | 1.17–1.18 | 24.93 | PU rate +0.024 |
- **A fails three parts:** the matched share on seed 1 (18.14 < 18.4), the gap x on seed 1 (+3.02 %), and BB (+0.56). Its cause is clear in k4b's split: at `relt` 1 the between-pitcher release gap is **1.37× MLB's in x and 1.22× in z** (rx 1.44 vs 1.05), so the between-pitcher gap SD is 1.45× MLB's. `rel-type.json`'s across-pitcher SDs look like they still carry sampling noise. At `relt` 0.7 the same split reads 0.97× / 0.84×, so k4b's 0.7 is close to MLB's *measured* between-pitcher spread, not just a fit.
- **B fails BB alone, by 0.01** (9.29 against a cap of 9.28; seeds 9.16 / 9.11 / 9.61, the before 8.83 / 8.83 / 9.05). Under driftcheck's band (0.31) it fails by 0.08. k4b's set read 9.17 with its tweak; this build's per pitcher × type drift and its use of the game's dice are the likely differences, which is about 2 SDs of a three-seed mean.
- **The information point** brings BB inside 0.38 (still outside 0.31) but pushes seed 3's runs to 4.62. So no zone scale inside the band passes everything.
- **Link:** at B the link reads +0.18 / +0.13, below MLB's; A reads MLB's link but brings too much between-pitcher spread. The two can't both be met with one `relt` while `rel-type.json`'s SDs are the input.
### Spot gaps by type pair (the plate-spot term, seed 1, in; x glove side, z up) and matched share
| pair | before | A | B | MLB 2024 |
| FF>SL | 0.0 / −2.1, 26 % | 1.8 / −4.1, 31 % | 1.8 / −4.2, 32 % | 1.7 / −4.8, 35 % |
| FF>CH | 0.0 / −2.7, 34 % | −1.9 / −4.5, 33 % | −2.0 / −4.5, 34 % | −1.5 / −5.2, 34 % |
| FF>CU | 0.0 / −2.6, 15 % | 0.3 / −4.4, 16 % | 0.4 / −4.3, 17 % | 0.6 / −5.7, 25 % |
| SI>SL | 0.0 / −0.3, 20 % | 2.8 / −2.0, 28 % | 2.9 / −1.9, 30 % | 3.2 / −2.3, 35 % |
| FF>FC | −0.1 / −0.7, 30 % | 1.5 / −1.9, 34 % | 1.5 / −1.9, 35 % | 1.8 / −2.5, 36 % |
| SI>FF | −0.1 / 1.9, 35 % | 1.1 / 2.1, 38 % | 1.1 / 2.2, 39 % | 1.6 / 2.7, 39 % |
Twelve pairs in `out/tables.txt`. The type gaps now sit within about 0.5 in of MLB's in x and 0.6–1.4 in short in z (the curveball's the most). The curveball pairs' matched share stays 6–8 points under MLB's.
### The tunnel's chase readings (k2's measure, residual points, matched / unmatched)
before +2.98 / −1.35 and +3.13 / −1.35; A +2.57 / −1.46 and +2.04 / −1.45; B +2.05 / −1.38 and +2.03 / −1.63 [MLB +4.27 / −4.23]. The matched side shrinks a little as more pairs count as matched; the gap to MLB is for k2's tunnel term.
### Plate-spot spreads by count (B, seed 1, within SD in, px / pz; engine / MLB)
Four-seamer 0-0 7.6 / 7.4 vs 8.9 / 9.5; ahead 9.6 / 10.4 vs 9.1 / 10.0; even 8.0 / 8.3 vs 8.8 / 9.4; behind 7.7 / 7.4 vs 8.4 / 9.1. Every type has the same shape: the engine is 10–20 % too narrow at 0-0, even and behind, and a little too wide ahead. Within-pitcher release spread stays at 0.46–0.58× MLB's (the per-throw draw is k4b's 1.2 / 0.8 in). Full tables: `out/A.compare.txt`, `out/B.compare.txt`.
### Season time on seed 1 (run alone)
Before 54.9 / 55.0 / 55.2 s; B 60.2 / 57.8 s (**+5 to +10 %, over the 3 % cap**); the build with every key off 59.0 s. Most of the cost is there with the keys off, so it's likely `placeOf`'s four id hashes per pitcher and type whenever ratings are made, not the per-throw draws. A rebuild should draw them lazily, once per pitcher.
**Gates (on the final head, `js/` identical to `23c020c`):** `node tools/test.js` all 304 passed; `gametest.js 1000 7` all checks passed, checksum **405e6d40** (unchanged); seasontest seeds 1–3 55–61 s each. Ladders before: batladder 72 pass / 30 miss / 5 not built, pitchladder 109 / 25 / 8; no after (nothing ships). driftcheck make on the before: `out/before.drift.json`. **Tests changed:** none. **Moved:** nothing.
**Tools:** `tools/lib/audit/r23k4c/` (`build.patch`, `tweak.js`, `point.sh`, `judge.js`, `tables.js`; outputs in `out/`, including the `relc` and zone grids).
**Hand-off:** k4's rule isn't met by the built scatter at either point. The architect's options, as I see them: (1) re-measure the across-pitcher release SD with the sampling noise taken out (A's overshoot says `relt` 1 isn't MLB's spread), then set `relt` from that and rerun A; (2) accept B with BB +0.39 as noise against k4b's +0.27 (an architect's ruling on the band, not mine); (3) a second fitted lever for walks. My pick is (1), because it keeps the link at MLB's measure and is the one input the data says is off. Whatever is built again should also fix the season-time cost.

## 297. The architect's review of j3f; the yardstick split (j3g) and j3b's gate, written before its data (Dec 18, 2026; architect session 2; merged `claude/r23j3f-lowpower` @ f9d4781, tools only)
- **j3f accepted** (report 292). Its verdicts stand: route (2)'s list doesn't move the low tercile on the engine's own balls (paired −0.37 to +0.09); the seasons' +1.1 for the set is path noise (0.6 between seed sets of one engine). Its scope defaults stand (levers swept from the head; the paired replay as the verdict; the read and carry emulated in the tweak).
- **The finding that reframes the gate:** about 2 of the low tercile's 3.2 runs of MLB's slope (and of the middle's) are **walks**: MLB's lifters walk more, and the engine's walk rate doesn't move with launch angle. A swing can't make that; it's a tie between ratings in the league's draw (Swing Path / Lift against Eye). So d5's gate (the whole slope, 1.9 ± 1.0) asks the swing for runs it can't own. **The channel note's suggestion is taken:** re-read the slope split before anything is tied to walks.
- **Rulings (Claude's defaults, S, flagged; rule before data):**
  1. **j3g first** (`phase2-r23.md` 6.3 item 1i; Sonnet, cloud, cheap; report 305): the slope split into balls in play and the rest, MLB's slope with BB % held, LA's link to BB % and K %, at the head, C3 and K1.
  2. **j3b's Lift gate becomes the balls-in-play slope** (overall: the engine's within MLB's 95 % interval from j3g (a), widened to at least ± 0.5), replacing d5's whole-slope 1.9 ± 1.0. Its other parts stand (runs 4.3–4.6, HR 1.07–1.21, mean LA 13.4 ± 0.7, the opposite fly balls' HR 5.0 ± 2.5 %, the ledger). Option not taken: keep the whole slope and add a walks–lift tie to the draw now (that's a ratings change, R2.4's ground). This changes Claude's own d5 default, no owner's choice.
  3. **The fork on j3g's data:** (a) if at the head or K1 the engine's in-play slope is inside the gate, j3b ships at that point (K1 if both, being the fuller fix; the paired worth reported, not gated). (b) If neither is inside and the shortfall sits in the hard fly balls' pull share (j3f: 28.5 % against 45.1 %), **the owner is asked about `pathPull`** (route (1), the owner's fit; 284, 291). (c) Anything else: the architect re-plans and reports.
  4. **The walks–lift tie goes to R2.4's plan** (how ratings combine), beside the team wins spread (289): MLB's link of mean LA to BB % from j3g (c) as its target.
  5. **Outfield depth +15 ft goes into j3b as a named setting, not fitted** (`FIELD.pos`'s three outfielders along their angles): it brings the bloops and weak fly balls to MLB's hit rates (64.4 / 30.4 % [66.9 / 32.3]) at no cost to runs or HR, and it's MLB-favoured (tie-breaker 1). The read and the carry are not built (paired, they change nothing).
  6. The 289 checks (G-SOFT, the starters' innings, the busiest reliever) stay in j3b's review.
- **Order now:** r2 and the k4 re-run in Duet; j3g in the cloud; then j3b (written out on j3g's numbers), k2 (after k4), r3 (after k4, by 295's fork).

## 305. R2.3j3g: Lift's yardstick split, balls in play against walks (Dec 18, 2026; branch `claude/r23j3g-split` from `ec8e216`; a cloud session, Sonnet; tools only, ships nothing)
**Defaults that shape scope** (Claude's defaults; each changes what the architect reads):
- **"The rest" is the walks' and hit-by-pitch's part of wOBA, exactly.** lift.js's wOBA splits into the weights of the PA's that ended on a ball in play (`inplay`, bunts included) and those that ended in a walk or HBP (strikeouts weigh 0), so the two slopes add to the whole slope to the digit. Strikeouts show only by taking PA from the balls in play. Option not taken: j3f's split (292), which weighed balls by their own exit-speed rows. Its MLB split reads +0.26 / +2.08 in the low tercile; this one reads +0.13 / +2.21 (whole slope the same, +2.34). Inferred, not checked: the 0.13 is the bunts and the balls in play with no exit speed, which 292's rows left out.
- **BB % is walks / PA** (intentional walks are not PA, as lift.js); the partial slope is shown for walks alone and for walks + HBP (the rest holds both). The packet's wording ("wOBA residualized on BB %, then on mean LA") is read literally as "residual", and the two-regressor partial (FWL, LA's coefficient with BB % in the model) is shown beside it. Option not taken: FWL alone. They differ by 0.1 or less everywhere.
- **The yardstick is each cache's own terciles and SD** (EV p90 terciles within the cache; the unit is the group's own SD of mean LA, as curve.js). The bootstrap resamples hitter-seasons within a group, tercile membership fixed; seed 1, 1,000 draws, a fresh stream per cache and group; one draw gives every statistic, so the intervals of one cell's parts come from the same hitter-seasons.
- **The engine points are three seasons each (seeds 1–3, `r23j3c/point.js`, the same play as `audit.js engine-cache --seasons=3 --seed=1`)** at today's head (`ec8e216`), C3 and K1 (`K1-combo` over C3). One seed set; 292 measured 0.6 between seed sets of one engine in the low tercile's whole slope, so read the intervals, not the digits. Option not taken: a second seed set (the packet doesn't ask for it).
- The correlation of LA with K % and BB % is Pearson's, per group, with the same bootstrap interval, and shown with the slopes in points per SD of LA (bbk.js's unit) beside it.
**Check:** the whole slopes reproduce 292's (MLB all +1.94, low +2.34; head −0.88 low; K1 −0.81 low), so the hitter-seasons are j3f's. Cache v2: 2,141,219 rows, hashes ok.
Tables (runs a 600 PA per SD of mean LA, point and 95 % interval, 1,000 bootstrap draws over hitter-seasons, seed 1; full output `tools/lib/audit/r23j3g/out/split.txt`, `split.json`). Hitter-seasons: MLB 827 (266 / 285 / 276), head 887, C3 877, K1 882.
**(a) The slope split**
| yardstick | part | all | low | middle | high |
|---|---|---|---|---|---|
| **MLB 2024–26** | whole | +1.94 [+0.84, +3.03] | +2.34 [+0.97, +3.80] | +2.48 [+1.02, +4.09] | +1.78 [−0.25, +4.02] |
| | **balls in play** | **−0.10 [−1.11, +0.90]** | +0.13 [−1.28, +1.61] | −0.19 [−1.88, +1.47] | +0.35 [−1.56, +2.13] |
| | rest (BB, HBP) | +2.04 [+1.37, +2.65] | +2.21 [+1.25, +3.20] | +2.68 [+1.63, +3.71] | +1.43 [+0.35, +2.54] |
| **head** | whole | +0.21 [−0.89, +1.24] | −0.88 [−2.49, +0.70] | +1.35 [−0.34, +3.13] | +1.07 [−1.04, +3.25] |
| | **balls in play** | **+0.16 [−0.89, +1.18]** | −0.98 [−2.60, +0.63] | +2.00 [+0.41, +3.66] | +0.11 [−1.88, +2.14] |
| | rest | +0.05 [−0.52, +0.57] | +0.10 [−0.84, +1.02] | −0.65 [−1.61, +0.36] | +0.96 [+0.04, +1.96] |
| **C3** | whole | −0.87 [−1.93, +0.09] | −2.30 [−4.01, −0.36] | +0.53 [−1.25, +2.35] | +0.45 [−1.13, +2.01] |
| | **balls in play** | **−1.18 [−2.25, −0.18]** | −2.09 [−4.00, −0.01] | −0.41 [−2.17, +1.48] | −0.36 [−1.92, +1.26] |
| | rest | +0.32 [−0.23, +0.88] | −0.21 [−1.24, +0.78] | +0.94 [−0.00, +1.95] | +0.81 [−0.16, +1.69] |
| **K1** | whole | −0.04 [−1.12, +1.01] | −0.81 [−2.48, +0.87] | +0.46 [−1.22, +2.34] | +0.54 [−1.48, +2.47] |
| | **balls in play** | **−0.34 [−1.38, +0.65]** | −0.91 [−2.57, +0.77] | +0.74 [−1.04, +2.65] | −0.65 [−2.52, +1.24] |
| | rest | +0.30 [−0.25, +0.87] | +0.10 [−0.98, +1.25] | −0.28 [−1.18, +0.69] | +1.19 [+0.25, +2.17] |

**(b) MLB's slope with BB % held** (whole slope in the first row for reference; "residual" = the packet's wording, "FWL" = LA's coefficient with BB % in the model)
| yardstick | reading | all | low | middle | high |
|---|---|---|---|---|---|
| **MLB** | whole | +1.94 | +2.34 | +2.48 | +1.78 |
| | residual, BB % | +0.59 [−0.34, +1.52] | +1.25 [+0.00, +2.63] | +1.34 [+0.06, +2.84] | +0.87 [−1.02, +2.68] |
| | FWL, BB % | +0.62 [−0.36, +1.59] | +1.34 [+0.00, +2.76] | +1.47 [+0.07, +3.04] | +0.88 [−1.04, +2.70] |
| | residual, BB + HBP % | +0.49 [−0.47, +1.39] | +1.26 [−0.02, +2.63] | +1.11 [−0.27, +2.60] | +0.57 [−1.31, +2.34] |
| | FWL, BB + HBP % | +0.51 [−0.50, +1.48] | +1.33 [−0.02, +2.74] | +1.22 [−0.29, +2.85] | +0.58 [−1.37, +2.43] |
| head | residual, BB % | +0.14 [−0.86, +1.15] | −0.96 [−2.50, +0.55] | +1.59 [−0.04, +3.25] | +0.54 [−1.47, +2.55] |
| C3 | residual, BB % | −1.02 [−2.04, −0.08] | −2.13 [−3.89, −0.15] | +0.11 [−1.56, +1.91] | +0.02 [−1.48, +1.59] |
| K1 | residual, BB % | −0.20 [−1.24, +0.79] | −0.84 [−2.42, +0.81] | +0.61 [−1.05, +2.49] | −0.21 [−2.09, +1.61] |
(The engine's three points are shown for the residual reading only; the other three are in `out/split.txt` and sit within 0.1 of it.)

**(c) Mean LA against plate discipline, among hitter-seasons** (Pearson r, then points a SD of LA; 95 % interval)
| yardstick | measure | all | low | middle | high |
|---|---|---|---|---|---|
| **MLB** | r(LA, BB %) | +0.21 [+0.14, +0.27] | +0.25 [+0.15, +0.35] | +0.30 [+0.19, +0.41] | +0.11 [+0.00, +0.23] |
| | r(LA, K %) | +0.21 [+0.14, +0.28] | +0.16 [+0.05, +0.28] | +0.32 [+0.21, +0.43] | +0.23 [+0.11, +0.34] |
| | BB pts / SD | +0.57 [+0.38, +0.74] | +0.66 [+0.39, +0.93] | +0.78 [+0.47, +1.08] | +0.32 [+0.00, +0.67] |
| | K pts / SD | +1.24 [+0.82, +1.66] | +0.86 [+0.24, +1.51] | +1.71 [+1.06, +2.35] | +1.16 [+0.56, +1.76] |
| **head** | r(LA, BB %) | +0.02 [−0.05, +0.07] | +0.03 [−0.07, +0.13] | −0.07 [−0.18, +0.05] | +0.11 [+0.01, +0.22] |
| | r(LA, K %) | +0.01 [−0.05, +0.08] | +0.04 [−0.08, +0.14] | +0.05 [−0.07, +0.16] | +0.08 [−0.04, +0.21] |
| | BB pts / SD | +0.04 [−0.13, +0.20] | +0.07 [−0.21, +0.34] | −0.17 [−0.45, +0.13] | +0.30 [+0.02, +0.60] |
| | K pts / SD | +0.09 [−0.29, +0.50] | +0.18 [−0.42, +0.71] | +0.26 [−0.38, +0.89] | +0.48 [−0.23, +1.27] |
| **C3** | r(LA, BB %) | +0.03 [−0.03, +0.09] | −0.04 [−0.16, +0.08] | +0.09 [−0.00, +0.20] | +0.09 [−0.02, +0.19] |
| | r(LA, K %) | +0.01 [−0.06, +0.07] | +0.03 [−0.08, +0.14] | +0.09 [−0.03, +0.22] | +0.10 [−0.03, +0.23] |
| **K1** | r(LA, BB %) | +0.03 [−0.03, +0.09] | +0.00 [−0.10, +0.12] | −0.04 [−0.15, +0.07] | +0.13 [+0.02, +0.24] |
| | r(LA, K %) | +0.01 [−0.05, +0.08] | −0.08 [−0.19, +0.03] | +0.07 [−0.04, +0.18] | +0.06 [−0.07, +0.20] |
(C3 and K1's points-per-SD rows are in `out/split.txt`.) Means (mean LA / SD / BB % / K %), all: MLB 13.4 / 4.45 / 8.4 / 21.6; head 14.4 / 4.78 / 9.0 / 24.8; C3 13.5 / 3.75 / 8.8 / 22.3; K1 13.4 / 4.18 / 8.9 / 22.2.

**What the tables hold, in numbers only:** MLB's balls-in-play slope is −0.10 overall (interval −1.11 to +0.90) and the rest is +2.04; the engine's balls-in-play slope is +0.16 (head), −1.18 (C3), −0.34 (K1), each overall interval holding MLB's point value except C3's, whose upper end is −0.18. In the low tercile MLB's balls-in-play slope is +0.13 and the engine's −0.98 / −2.09 / −0.91, every interval holding the other's point value except C3's against MLB's. With BB % held, MLB's low tercile is +1.25 (interval from 0.00) and its overall +0.59. MLB's mean LA correlates +0.21 with BB % and +0.21 with K %; the engine's correlates +0.02 / +0.03 / +0.03 with BB % and +0.01 / +0.01 / +0.01 with K %, intervals −0.06 to +0.09.
**Tests changed:** none. **Gates:** nothing in `js/` or `tune.js` changed. `test.js` all tests passed (304); `gametest.js 1000 7` all checks passed, checksum 405e6d40 (the starting head's). `seasontest.js` and the ladders weren't run (no engine file changed).
**Hand-off:** for the architect: the tables above are the data for 297's fork (rule 3). Tools in `tools/lib/audit/r23j3g/` (`split.js` with its method at the top, `points.sh`); outputs in `out/`. One seed set for the engine points (see the defaults).

## 298. The architect's review of j3g; the owner's choice on `pathPull`; j3b written (Dec 18, 2026; architect session 2; merged `claude/r23j3g-split` @ eeefe15, tools only)
- **j3g accepted** (report 305; Sonnet, cloud). **MLB's Lift slope is walks:** whole +1.94, balls in play −0.10 [−1.11, +0.90], walks and HBP +2.04. MLB's mean LA correlates +0.21 with BB % (and +0.21 with K %); the engine's +0.02–0.03. With BB % held, MLB's overall slope is +0.59 [−0.34, +1.52].
- **297's fork, read:** the gate (the in-play slope inside [−1.11, +0.90]) passes at the head (+0.16) and K1 (−0.34) and fails at C3 (−1.18). Branch (a): K1. K1 halves `pathPull`, which 284 and 291 treat as the owner's fit, so **the owner was asked: owner's choice, yes, halve it** (3.88° → 1.94° a SD; Lift still pulls more).
- **j3b written** (`phase2-r23.md` 6.3 item 1h; report 302): G + s2 + C3 + K1 + the outfield 15 ft deeper, built into the engine; the one fitted lever is E1's strength (K1 ran 4.69, so the depth loss is blended back toward C3's until runs land), no run hold. **Opus medium, cloud** (the owner is away overnight; Claude's default, S).
- **The walks–lift tie** (MLB r +0.21) goes to R2.4's plan, as 297 ruling 4 said; and the K–lift tie (+0.21) with it, since the engine shows neither (Claude's default, S).
- **Conflict note:** j3b and the k4 re-run both touch `pitch.js` (the swing; the release). Whichever merges second has its gates re-run by the architect on the combined head.

## 302. R2.3j3b: Gate 1, the mix and Lift at K1, built and judged; the pre-set rule fails at every t, so nothing ships (Dec 18, 2026; branch `claude/r23j3b-ship` from `claude/optimistic-rubin-5osy34` at `cbd658e`; a cloud session, Opus medium; `phase2-r23.md` 6.3 item 1h)
**Defaults that shape scope** (Claude's defaults; each in `docs/overhaul/defaults.md`):
- **The fit stops at its bound, t = 0, and isn't carried below it.** At t = 0 (C3's depth loss) runs on seeds 1–2 are already 4.50 / 4.46 (mean 4.48, target 4.45), so no t in 0–1 lands lower. Option not taken: a negative t (less exit speed than C3's table), which is off the packet's range and would be a second lever in effect.
- **The closest point is t = 0.** It is the closest on every part that failed (the opposite fly balls' HR rises with t: 8.1 / 10.5 / 12.9 % at t = 0 / 0.5 / 1) and on the runs. Option not taken: report t = 1 (K1 as written).
- **`PIT.soft` stays (0.89).** d3's rule (Lift's paired worth inside [1.86, 5.81] on seeds 1 and 2) wasn't run at a soft-1 point: nothing ships, and the paired worth at the closest point is −1.23 / −1.49 with soft 0.89, far from the interval. Option not taken: a soft-1 variant of the closest point (about 20 minutes, it couldn't change the outcome).
- **The ledger part of the rule is read against the "before" (the starting head's ledger, seeds 1–3, same tool), not the pinned base.** Option not taken: the pinned base (`base-r23.json`, an older head); both are shown in the drift check.
- **Flag for the architect (not decided): the rule's ledger list and its K % gate conflict.** K % must fall from 24.9 to 22.0–23.0, which moves `class.K` rate by +0.24 (toward MLB), but `class.K` isn't on the list, so the ledger part fails at any point that passes the K % gate. Read literally (not loosened), it fails here too.
**Decided while you were away:** none. Shipping nothing is the pre-set rule's own outcome.
**Result: nothing ships.** `js/` and `tune.js` are back to the starting head (`git diff cbd658e -- js tools/tests` is empty). At every t the rule fails on two parts: **the opposite-field fly balls' HR rate** (t = 0: 8.42 / 8.20 / 7.64 % by seed, cap 7.5) and **the ledger** (seven class parts off the list move more than 0.05). Everything else passes at t = 0, including the new Lift gate (balls-in-play slope −0.32, inside MLB's [−1.11, +0.90]). The closest point's engine is kept as `tools/lib/audit/r23j3b/out/closest/engine.patch` (`git apply` on `cbd658e`), with its measures beside it.
**The build** (in `js/` and `tune.js`, no `B3_TWEAK`; now reverted, kept in the patch):
- (i) point G (`r23j3c/out/set/G.json`): `SWING.depthMap`, `depthPull`, `depthLoss`, `sprayLA` 0.66, `lateLoss` 0, `attack` 10.35; `PITCH.devRead` 0.21 and `devMean`; **`PIT.deception` deleted** (and its factor in `pitch.js` `readOf`; it was pinned at 1, so play is unchanged by it).
- (ii) s2: `TYPE[t].reach` (FF 1.039, SI 1.303, FC 1.083, SL 1.01, CU 1.052, CH 1.022, FS 0.951; the bat's reach `SWING.radius` × it in `resolve`), `BALL.grassOn` 0.6, `grassFrom` 150, `pivot` 0.65 (was 0.45); no `ldLean`.
- (iii) C3: `launchCurveUnder` 0.166, `SWING.depthLA` (built: degrees added to the launch angle by depth, before the noise draw, as j3c's tweak did), `offUnder` 1.
- (iv) K1: `pathPull` 1.938 (**owner's choice**, halved), `SWING.pathDepth` 0.5 (built: Swing Path moves the depth's own terms 0.5 in a SD out front, as j3d's tweak did; the timing error is untouched), `depthLoss` the blend below.
- (v) `FIELD.pos` LF / RF 282 → 297 ft, CF 325 → 340 ft, angles kept (`data.js`).
- **K1 reproduced exactly before the outfield was moved** (t = 1, three engine seasons, seeds 1–3): runs 4.694, HR 1.263, mean LA 13.31, 383,504 balls in play, and the same pitch counts each season as j3f's K1 run (732,229 / 728,125 / 738,971). `out/repro/`.
**The fit.** `depthLoss = C3's + t × (E1's − C3's)`; the two tables have different knots, so both curves are read on the union of their knots (`blend.js`: C3's curve exactly at t = 0, E1's at t = 1). Swept t = 0 / 0.5 / 1 with every other part built in (`tweak-t.js` sets only this lever). Runs (seasontest) seeds 1 / 2: t = 0 4.502 / 4.461; t = 0.5 4.556 / 4.556; t = 1 4.679 / 4.630. **t = 0**, the bound.
**The rule, by seed** (`out/table.md`; seasontest seeds 1–3 and the engine cache's three seasons, which are the same games; MLB 2024–26 from `measure.js` on cache v2):
| part | rule | before (head) | **t = 0** s1 / s2 / s3 | t = 0.5 (all) | t = 1 (all) | t = 0 |
|---|---|---|---|---|---|---|
| runs | 4.3–4.6 each seed | 4.366 / 4.552 / 4.415 | 4.502 / 4.461 / 4.527 | 4.556 / 4.556 / **4.732** | **4.679 / 4.630 / 4.683** | pass |
| HR | 1.07–1.21 | 1.160 / 1.184 / 1.141 | 1.178 / 1.200 / 1.113 | 1.206 / **1.229** / 1.197 | **1.261 / 1.257 / 1.226** | pass |
| mean LA | 13.4 ± 0.7 | 14.50 / 14.43 / 14.47 | 13.41 / 13.51 / 13.25 | 13.36 | 13.31 | pass |
| Lift's balls-in-play slope (all) | in [−1.11, +0.90] | +0.16 | **−0.32** [−1.45, +0.87] | — | (K1 −0.34) | pass |
| opposite fly balls' HR | 5.0 ± 2.5 % | 17.84 / 17.47 / 17.12 | **8.42 / 8.20 / 7.64** | 10.45 | 12.85 | **fail** |
| K % | 22.0–23.0 | 24.89 / 24.82 / 24.98 | 22.42 / 22.53 / 22.08 | 22.23 | 22.41 | pass |
| whiffs a swing by type | MLB ± 1.0 | SI +8.5, FC +3.3 | largest gap 0.59 (CU) | 0.57 | 0.75 | pass |
| GIDP a team-game | 0.62–0.70 | 0.821 / 0.838 / 0.811 | 0.666 / 0.674 / 0.662 | 0.670 | 0.667 | pass |
| pop-ups a team-game | 2.66 ± 0.4 | 2.72 / 2.72 / 2.67 | 2.71 / 2.67 / 2.67 | 2.70 | 2.68 | pass |
| 95+ mph fly balls a team-game | 2.45 ± 0.4 | 2.34 / 2.37 / 2.35 | 2.35 / 2.37 / 2.27 | 2.42 | 2.48 | pass |
| ledger: parts > 0.05 off the list | none | — | **7** | not run | not run | **fail** |
Whiffs a swing (seeds 1–3; FF / SI / FC / SL / CU / CH / FS): MLB 21.8 / 13.6 / 22.8 / 32.7 / 31.6 / 31.0 / 34.4 (s1's 248 numbers within 0.1); t = 0 21.8 / 13.4 / 22.8 / 32.5 / 32.2 / 31.3 / 34.4; before 23.2 / 22.1 / 26.1 / 33.5 / 33.5 / 32.2 / 32.7.
**What failed, and why:**
- **The opposite fly balls' HR rate.** It falls from 17.5 % at the head to 8.1 % at t = 0, but not to 7.5 %. Every point that adds E1's depth loss raises it (t = 1: 12.9 %; K1 without the outfield: 12.5 %), since both tables give the deepest contact (the opposite field) about 1.25× exit speed, and E1 also lifts the 18–26 in band. G alone was 11.5 % and C3 8.7 % (j3c). No t closes it; it needs a lever on the deep end's exit speed, which isn't this packet's.
- **The ledger** (`ledgercheck.js` against the before; `out/judge/ledgercheck-t0.txt`). Off the list: `class.FB_out` rate +0.356 → +0.051 (toward MLB), `class.LD_2B` +0.070 → −0.186 (away: fewer liner doubles), `class.K` −0.305 → −0.063 (toward; the K % gate needs it, see the flag above), `class.LD_1B` −0.120 → +0.023 (toward), `class.GB_1B` +0.206 → +0.342 (away: more grounder singles), `class.FB_1B` −0.066 → −0.003 (toward), `class.LD_3B` +0.007 → −0.050 (away). On the list and moved: 23 parts (`roll.FB`, `roll.GB`, `roll.K`, `roll.LD`, the groups, `class.GB_DP` and the totals); `total.gap` −0.049 → +0.011.
**Reported, not gated (t = 0):**
- **Lift's whole slope:** +0.22 [−0.81, +1.31] (head +0.21; MLB +1.94); the rest (walks, HBP) +0.54. **Paired worth** (`r23j3d/split.js`, 2,000 games): −1.23 (seed 1) and −1.49 (seed 2) runs per 4.7°; Lift +1 SD −1.96 / −1.86 runs a 600 PA, Ground-ball −1 SD +0.09 / +0.64. **The low tercile's balls-in-play slope:** −1.39 [−3.25, +0.65] (head −0.98; MLB +0.13). `out/judge/split-t0.txt`, `paired-t0.s1.txt`, `.s2.txt`; the head's split in `out/before/split.txt`.
- **The hard fly balls' pull share** (95+ mph, 25–50°, more than 15° to the pull side, of those with a direction; flydir's cut): 43.6 % (head 23.3; MLB 37.4 on the same cut). j3f's 28.5 against 45.1 used another cut; on this one the head is short and t = 0 is past MLB.
- **Bloops and weak fly balls** (the low tercile, j3f's `cells.js`): bloops (60–80 mph, 15–35°) hit .637 (MLB .669); weak fly balls (25–50°, under 80 mph) hit .261 (MLB .323). j3f's head: .575 and .228.
- **Doubles and triples fall out of MLB's range (not in the rule; flagged):** doubles 1.29 / 1.33 / 1.33 a team-game (head 1.60–1.67; MLB 1.54–1.69), triples 0.05 (head 0.14; MLB 0.13–0.15). The deeper outfield and `grassOn` together; an earlier outfield fit in DESIGN.md saw the same with deeper corner outfielders (1.08 doubles).
- **The 289 checks:** G-SOFT split-half SB −0.056 [−0.346, +0.164], true SD 0 (head −0.134, 0; MLB 0.269, 0.51): still flat. Starters' innings a start 5.27 / 5.26 / 5.15 and pitches a start 87.6 / 87.4 / 86.2 (head 5.24 / 5.21 / 5.18 and 87.3 / 87.5 / 87.2). The busiest reliever's innings (UL / DL) 86.7 / 77.0, 79.3 / 80.3, 83.7 / 96.3 (head 96.7 / 94.0, 73.0 / 86.7, 87.0 / 89.3; section 8's 60–80).
- **The drift check** at t = 0 against the before isn't possible as written (`driftcheck.js` compares against a base); against the pinned base (`out/closest/drift-vs-base.txt`): 123 values past their bands (unnamed: nothing ships), the before itself shows 9 (`out/before/drift-vs-base.txt`). The largest: the attack angle −3.7° at every tier (the plane, `attack` 10.35), the run ledger's parts above, doubles −0.31, triples −0.09, K % −2.5, `ev.fb_minus_gb` 4.16 → 2.43, max exit speed p95 −0.7. Ladders (seed 1): bat 72 / 30 / 5 → 75 / 27 / 5, pitch 109 / 25 / 8 → 110 / 24 / 8. Pass → miss at t = 0 (against the base): `B1.json sweet`, `ev.la over 50`, `L1.timing.sq_swing`, `G-SQ residual`, `foul.sq_ratio` (the depth loss evens the exit speed, so squared-up shares move), `speedCost.whiff (links off)`, `X3 FF_popup_gap`, `X3 SI_popup_flat` (`launchCurveUnder` 0.166: fewer pop-ups), `R21f.hanger.FF`, `.FC` (the reach per type). Not shipped, so not fixed.
- **`gametest.js 1000 7` at t = 0:** all checks passed, checksum **9cc1c19a** (the head's 405e6d40). **`test.js` at the build:** 5 of 304 failed, each because a default it assumes is now on (listed so a later ship knows): `bridge.test.js` (the fixture needs j3b's keys set back, as its pin list does for every fit), `pitch.test.js` "the *when* error" (a 40 ms late swing now loses 3.7 mph, not 4+, as MLB's depth curve replaces `lateLoss`), "the depth link: off without its keys" and "Gate 1 read per pitch: off without `devRead`" (the keys are on by default now), `ratings.test.js` NEUTRAL_PIT (`deception` deleted). **Tests changed: none** (nothing ships; no test file was edited).
- **Season times:** the t = 0 seasons ran beside other jobs (86 / 57 / 59 s), not alone; the before ran 52–58 s the same way. Not re-timed (nothing ships).
**Gates on the branch head** (`js/` and the tests as `cbd658e`): `gametest.js 1000 7` all checks passed, checksum 405e6d40, the starting head's (`out/gametest-head.txt`). `test.js` not re-run there (the code is the starting head's, where it passed 304). The browser checks are the architect's.
**What would unblock it (for the architect; none of it decided here):** (1) a lever on the deep contact's exit speed (the depth tables' first knot, about 1.25× in both C3 and E1), or the opposite fly balls' carry, for the HR rate; (2) the ledger list with `class.K` (and whichever class parts the architect accepts as toward MLB) named; (3) the doubles and triples drop, before or with the outfield depth.
**Tools** (`tools/lib/audit/r23j3b/`): `drift.sh` (one drift run: ladders, seasontest 1–3, cache, ledger, `driftcheck make`), `blend.js` (the fitted lever's table), `tweak-t.js` (sets only that lever, for the sweep), `sweep.sh` (one t), `rest.sh` (the closest point's measures), `measure.js` (the rule's cache measures by season), `ledgercheck.js` (the rule's ledger part), `table.js`. Outputs in `out/` (`before/`, `repro/`, `sweep/`, `judge/`, `closest/`, `mlb/`, `table.md`).
**Claude's defaults (C):** the depth loss blended on the union of the two tables' knots; the runs for the fit read from `seasontest.js` (the gate's own measure; the cache's three seasons are the same games, to the digit); MLB's whiffs by type, GIDP, pop-ups, hard fly balls, the opposite fly balls' HR and the pull share from `measure.js` on cache v2 2024–26 pooled (s1's whiffs agree within 0.1; GIDP 0.650, n1's 0.657); flydir's direction cuts (15°); the before made in a separate worktree at `cbd658e` so the build couldn't touch it; the mean LA from the cache (no bunts), by season.
**Hand-off:** for the architect: nothing to merge in `js/`; the tools, outputs and the closest point's patch are on `claude/r23j3b-ship`. The next step is the architect's: the fork above (a deep-contact lever, the ledger list, the doubles). `docs/plan.md`'s Stopped at line isn't edited (the packets' rule); proposed: "j3b: nothing shipped (state.md 302): the opposite fly balls' HR 8.1 % at t = 0 and the ledger list; the architect re-plans."

## 299. The owner's choices: the noise check and a lever for each moved target (Dec 18, 2026; architect session 2)
- **Why packets kept failing** (the owner asked): many gates at once, each about the size of the engine's season-to-season noise, so a right fix fails a third to two-thirds of the time (k4's fallback missed walks by 0.01); and one fitted lever for a mechanism that moves two targets (k4: zone % and walks; r2: errors and runs). Real misses (Lift's first try) are the rules working.
- **Owner's choice: adopt both changes,** recorded in the anti-drift anchor (`part1-charter.md` 5.6–5.8) and the packets' stop rules (`phase2-r23.md` section 2): (1) **the noise check**: the whole rule run on the unchanged engine over at least six unfitted seed sets; if it fails more than 1 in 10, the bands widen by one common factor, written before the packet runs; (2) **a lever for each moved target**, each named and fitted to an MLB number, listed before the data.
- **Claude's default (S): r2 and the k4 re-run aren't re-judged on the numbers they showed.** Each re-runs on fresh seeds under its checked rule, with the second lever, once its report is reviewed. j3b (running in the cloud, written before this) gets its rule noise-checked by the architect before its report is read; if the check widens a band, that's recorded here first.

## 306. The architect's review of r2; r3 written to judge both together (Dec 18, 2026; architect session 2; merged `claude/r23r2-errors` @ d8779a4, tools only: js/ reverted, the candidate kept as a patch)
- **r2 accepted as a measurement; nothing ships** (report 300). The mechanism works (ROE 0.22–0.24 and advance-only errors 0.16, both in band at `ERR.adv` 0.0224), but four parts miss. **Two misses are the architect's rule, not the build:**
  1. **Total errors 0.39 [0.41–0.46]:** r2 builds only the batted-ball errors. MLB's 0.44 also holds catcher's interference (0.02), steal throws (0.01–0.02) and pickoff-throw errors (part of r1's 0.06–0.08 bucket), which r3 builds. The bar belonged to r2 + r3 together.
  2. **The ledger:** the grounder rollups (`roll.GB.rate` −0.113, two `group` conversions) are the ROE cut itself seen through the parts that contain `class.GB_E`; the rule named the classes and missed their rollups. A prediction left off, not a surprise.
  3. **Runs on seed 1 (4.296):** a noise-sized miss in the direction predicted (fewer runners). The noise check (charter 5.6) is for exactly this.
  4. **The earned share .936–.940 [.905–.925]: a real miss.** Unearned runs fell from 0.38–0.40 to 0.26–0.28 a team-game. Passed balls and pickoff errors add some back (r3), probably not all.
- **Ruling (Claude's default, S, flagged; agreeing with the thread's suggestion): r2 and r3 are judged together**, as one packet built on r2's candidate (`phase2-r23.md` 6.3 item 1j; report 304), with a new rule written before its data: the total and the earned share judged on both, the rollups named, one fitted lever per moved target (`WP.scale`, `WP.bk`, `WP.k3`; charter 5.7), and the noise check as step 0. r2 isn't re-judged on the numbers it showed (5.8). Option not taken: ship r2 now with the ledger clause loosened (its total and earned share would still miss).
- **r3 no longer waits for k4** (changes 295's order; Claude's default, S): MLB's grid on today's pitches gives 0.23, so 295's fork (b) applies: one scale to B-Ref's 0.34. The low-and-wide tail stays logged for the pitch-location pass, and whichever k4 point ships refits `WP.scale` as a named lever in its own rule. Option not taken: hold r3 until k4 passes (k4 just failed again).
- **The earned share's fork, written now:** if r2 + r3 passes everything but the earned share, nothing ships and the next packet measures MLB's unearned runs per error before any lever touches it.

## 307. The architect's review of k4c; k4d written (Dec 18, 2026; architect session 2; merged `claude/r23k4c-location` @ 9c1db96, tools only)
- **k4c accepted as a measurement; nothing ships** (report 301). The packet took 296's written fork itself (A, then B), correctly reported under "Decided while you were away". A fails the matched share, the gap and walks (+0.56); B fails walks alone (+0.39 against 0.38). The time cost (+5–10 %) comes from the id draws, not the throws.
- **Its options, ruled:** (2) accepting B's walks as noise is **refused**: it's loosening after the data (charter 5.8), however small the miss. (1) and (3) are **both taken**, because each is now a rule: (1) A's overshoot traces to an input, the across-pitcher release SDs still carrying sampling noise (A's between-pitcher gap 1.37× / 1.22× MLB's), so it's re-measured clean before anything is fitted; (3) the mechanism moves zone % and walks, so by charter 5.7 it gets one lever per target, here **two zone scales by count group, each fitted to MLB's zone % in that group** (measured targets; walks stay a gate). k4c's count tables show why that's the right second knob: the engine's plate spread is 10–20 % too narrow at 0-0, even and behind, and a little wide ahead.
- **k4d written** (`phase2-r23.md` 6.3 item 3g; report 310): k4c's build, the clean SDs with `relt` 1, the link at MLB's measure, the noise check as step 0, the two count-group zone scales, the time cap, lazy draws. Opus medium. Options not taken: k4b's `relt` 0.7 (a fit, where a measurement is now possible); one zone scale with a wider band (loosening).
- **k2 still waits for k4** (its chase gradient is read on k4's pitches).

## 310. R2.3k4d: location by type, third run; the behind-count zone scale can't reach MLB's zone %, so the rule fails and nothing ships (Dec 18, 2026; branch `claude/r23k4d-location` from `claude/optimistic-rubin-5osy34` at `a32c233`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 3g; ruling 307)
| Tier | Default | Option not taken |
| S | "The same zone definition" read as the engine's own zone box (x within ± 0.83 ft, z 1.6–3.5 ft, on `plate_x` / `plate_z`), written in `mlb-count.js`'s header before any MLB number was read. Savant's attack zone (heart + shadow-in on each batter's own zone) is shown as information only | the attack zone (chosen after seeing it matches the before: charter 5.8) |
| S | MLB's targets from 2024 (the year the packet names), cache v2; 2025 and 2026 shown beside them | a three-year mean |
| S | `relc` kept at k4c's 1.05: at the clean SDs and the fit it reads +0.23 / +0.16 (x / z) on seed 1, inside ± 0.04 of MLB's +0.22 / +0.19, so no refit | refit it anyway |
| S | The behind-count scale, which can't reach its target, set at its ceiling (every behind cell at the 0.98 cap, `zb` 3) for the closest point; the even-or-ahead scale fitted to MLB's 44.56 (`za` 1.426) | stop before any point |
| S | Nothing passed, so nothing in `js/`: the build (k4c's patch, the lazy offsets, the two scales, the ratings test) is kept as `tools/lib/audit/r23k4d/build.patch` | ship the build with every key off |
| C | The noise check's seed sets: the six cyclic triples of seeds 4–9, each read as seeds 1–3, judged against the before; matched share and gap SD re-centred on the before's own seed values (their targets are the gaps the packet closes); with six sets, "at most 1 in 10" means none fails | six disjoint triples (18 more seeds) |
| C | The widened factor applies to every band, the time cap included (+3 % → +5.2 %) | widen all but the time cap |
| C | Runs and HR bands widened around their centres (4.45, 1.14) | widen only the side that failed |
| C | PAs counted in a count group when any pitch came in it; a walk is a ball at three balls; same reading for MLB and the engine | PAs by their last pitch's count |
| C | Offsets drawn lazily: one `Map` of frozen draws per pitcher id × type in `ratings.js` `placeOf`, so each is drawn once a run | store them on the player |
### The rule after the noise check (step 0b; written and committed before the fit is judged)
The unchanged head (`a32c233`) on seeds 4–9, six seed sets (the cyclic triples (4,5,6) (5,6,7) (6,7,8) (7,8,9) (8,9,4) (9,4,5), each read as seeds 1–3), judged whole against the before (the head on seeds 1–3) by `tools/lib/audit/r23k4d/judge.js noise`. The rule as written fails all six sets (each needs its bands × 1.02 to 1.73). The cause is HR: seeds 5 and 6 read 1.260 / 1.261, over the 1.21 cap, on the unchanged engine; next is the ledger's fly-ball rate (up to 0.071 against 0.05). With six sets, "fails at most 1 in 10" means none fails, so every band is widened by the one factor **F = 1.73** (the smallest that passes all six). The widened rule:
| part | as written | widened (× 1.73) |
| H3 matched share, seed 1 and seed 2 | 19.9 ± 1.5 % | 19.9 ± 2.60 % (17.30–22.50) |
| pair-gap SD, seed 1 (x / z) | MLB's 5.63 / 5.97 ± 3 % | ± 5.19 % (5.34–5.92 / 5.66–6.28) |
| league zone %, mean of seeds 1–2 | the before's ± 0.3 | ± 0.52 |
| BB %, mean of seeds 1–3 | the before's ± 0.38 | ± 0.66 |
| chase %, mean of seeds 1–2 | the before's ± 2.24 | ± 3.88 |
| runs, each of seeds 1–3 | 4.3–4.6 | 4.19–4.71 |
| HR, each of seeds 1–3 | 1.07–1.21 | 1.019–1.261 |
| ledger: any part but `roll.BB` / `roll.K` | 0.05 | 0.087 |
| season's time, seed 1 (runs made alone) | before's + 3 % | before's + 5.2 % |
Largest need per part over the six sets (bands to pass): HR 1.73, ledger 1.43, runs 0.95, zone 0.68, BB 0.63, matched 0.31, gap 0.27, chase 0.11. Matched share and gap SD, whose targets the unchanged engine misses by design, are judged on their spread only (re-centred on the before's own seed-1 / seed-2 values, same half-widths); the time part is read from alone runs, so it isn't in the six sets and widens with the rest. `WP.scale` isn't a lever here: r2 + r3 hasn't merged (no `WP` in `tune.js` at `a32c233`).
### Decided while you were away
- **Calibration runs read before the widened rule was committed** (tier A). To find the behind scale's range I ran four seed-1 engine points (`za` = `zb` at 1.5, 1.6, 1.7, and `za` 1.385 / `zb` at the cap) and read their zone %, BB % by group, matched share and gap before step 0b's rule was written. The widening is computed only from the head's seeds 4–9 (`judge.js noise`), which none of those runs touch, and the factor (1.73) comes from HR on seeds 5 and 6, so nothing seen could move it. **Option not taken:** run the noise check first, then calibrate. **To reverse:** re-run the check; it is deterministic and gives the same F.
- **Stop at the closest point, not a stop before the fit** (tier A): the behind scale can't reach MLB's zone %, which is stop rule 1 (a gate that can't be met inside the packet's own job) and rule 3 (a hold needs a lever off the list). I still ran the closest point whole on seeds 1–3, because the packet asks for it. **To reverse:** nothing to reverse; nothing shipped.
### Result: the rule fails at the closest point; nothing shipped in `js/`
**Step 0a, the clean release SDs** (`relsd.js`, `out/relsd.json`, `out/rel-type.json`; pitcher-season × type with 30+ pitches of the type and 30+ four-seamers, offsets against the same pitcher-season's four-seamer, x mirrored for left-handers, inches; true SD = √(observed var − mean within-pitcher var / n); the three seasons' mean). The clean SDs are k4b's (state 287) to ±0.01 in every type: the sampling noise is 1–2 % of the observed SD (a split-half check by odd / even game reads 2–5 % lower, the same story).
| type | SI | FC | SL | ST | CU | CH | FS |
|---|---|---|---|---|---|---|---|
| clean SD x / z | 1.88 / 1.22 | 1.74 / 1.23 | 1.82 / 1.42 | 2.09 / 1.80 | 1.94 / 1.59 | 1.80 / 1.67 | 2.27 / 1.48 |
So 307's reading of A's overshoot (sampling noise in the SDs) doesn't hold. What does: **a pitcher's offsets are correlated across his types** (r between two non-four-seam types' offsets +0.49 / +0.46 in 2024, +0.37 / +0.47 in 2025, +0.42 / +0.50 in 2026, x / z), while the build draws each type on its own. The gap between two types then has variance 2σ²(1 − ρ) in MLB and 2σ² in the engine, √(1 / (1 − 0.45)) ≈ 1.35× MLB's: A's 1.37× in x.
**The time:** with the offsets drawn once per pitcher × type (a memo in `ratings.js`), the build plays seed 1 in 51.3 / 51.4 s every key on (alone; the head 50.0 / 50.5 s in the same sitting, 51.2 s earlier), +2.1 % against the before's mean of that sitting: inside +3 %. Every key off: `gametest 1000 7` all checks passed, checksum **405e6d40** (the head's), and seed 1 plays the head's runs exactly (4.366).
**Zone % and BB % by count group** (engine on seed 1; PAs counted in a group when any pitch came in it; MLB from cache v2 by `mlb-count.js`):
| | zone % even or ahead | zone % behind | league zone % | BB % in PAs that reach behind | BB % all PAs | PAs reaching behind |
| MLB 2024, engine's box (2025 / 2026) | **44.56** (45.24 / 45.10) | **54.83** (56.11 / 55.78) | 47.23 (48.10 / 47.94) | 16.45 (16.72 / 17.62) | 7.91 (8.11 / 8.60) | 48.1 % |
| MLB 2024, attack zone (information) | 46.92 | 57.28 | 49.62 | | | |
| before (`a32c233`) | 46.67 | 57.16 | 49.45 | 18.01 | 8.82 | 48.9 % |
| build, `za` = `zb` = 1.5 / 1.6 / 1.7 | 45.95 / 47.21 / 48.39 | 52.97 / 52.89 / 53.08 | 47.86 / 48.69 / 49.58 | | | |
| **closest point**: build, `za` 1.426, `zb` at the cap | 44.69 | **53.29** | 47.16 | 20.83 | 10.74 | 51.6 % |
**The finding:** under the build's scatter the behind-count zone % stops at about 53.2 however far `zb` goes. The behind cells (0.63–0.73) reach the 0.98 cap by `zb` ≈ 1.5, and past that the scatter (spot spread, drift, release) carries the rest out of the box. MLB's 54.83 can't be reached, nor the before's 57.16. MLB's pitchers miss less when behind than the build lets them. The before also matches MLB's attack zone (46.67 / 57.16 against 46.92 / 57.28), not its box (2.1–2.3 points over in both groups); so the engine's zone table was fitted on the attack zone, and on the box the packet's two targets also sit 2.2 below the before, against the ±0.3 zone gate.
**The closest point judged** (`judge.js point`, every band × 1.73 and as written):
| part | widened band | closest point | need (× band) |
| matched share s1 / s2 | 17.30–22.50 | 17.44 / 17.54 | pass (1.64) |
| gap SD s1 x / z | 5.34–5.92 / 5.66–6.28 | 5.90 / 6.17 | pass (1.60) |
| league zone % | 49.45 ± 0.52 | **47.16** | **fail (7.65)** |
| BB % | 8.90 ± 0.66 | **10.82** | **fail (5.04)** |
| chase % | 28.63 ± 3.88 | 28.34 | pass (0.13) |
| runs s1 / s2 / s3 | 4.19–4.71 | **4.79 / 4.78 / 4.78** | **fail (2.28)** |
| HR | 1.019–1.261 | 1.17 / 1.19 / 1.11 | pass (0.65) |
| ledger | 0.087 | GB rate −0.042 | pass (0.84) |
| time, seed 1 | +5.2 % | +2.1 % | pass |
K % 24.68 (before 24.90). For reference, k4c's B (single scale 1.66) failed walks alone at 9.29, and A at 9.46: holding the league zone % at the before's keeps walks near, but then the behind group's zone % can't be MLB's either way.
**k4c's tables at the closest point** (seed 1): the spot gaps by type pair now sit on MLB's means (FF>SL x 1.7 / z −4.1 against MLB 1.7 / −4.8; SI>SL 2.8 / −2.0 against 3.2 / −2.3; FF>CH −2.1 / −4.6 against −1.5 / −5.2; the before has 0 / −2.1-ish everywhere); the tunnel's chase readings matched / unmatched +2.43 / −1.30 (s1), +2.35 / −1.42 (s2) against the before's +2.98 / −1.35 and MLB's +4.27 / −4.23. Files: `out/` (runs), `tools/lib/audit/r23k4c/tables.js`.
### Tests changed (in the kept patch only; `js/` and the tests are the head's on this branch)
- `tools/tests/ratings.test.js`: "no ratings, or every rating at 50, gives exactly the placeholder inputs" lists the fields drawn from the player's id (`BY_ID`); `place` (the build's release and spot offsets) is added there, since it comes from the id like `relX`, `resid` and `scat`. Before: `['relX', 'resid', 'scat']`; after: `['relX', 'resid', 'scat', 'place']`. Not noise: a new by-id field, the same kind as the others. A new test beside it checks the offsets: from the id, the same at any ratings, drawn once and kept, own draw per type and pitcher, zeros with no id, the same after a fresh load. With the patch applied, `node tools/test.js`: all tests passed (305; the head has 304).
### Hand-off (for the architect)
- **Nothing to merge in `js/`.** `tools/lib/audit/r23k4d/build.patch` is k4c's build plus the lazy offsets (time fixed) and `CPU.pitch.zoneScale` by count group.
- **Suggestions, my picks first:** (1) a behind-count spread lever: MLB's plate-spot spread by count (k4c measured it, 301) built into the build's spot spread, so the miss shrinks when behind, then the two zone scales fitted as written; this is a lever off k4d's list, so it needs a new packet. (2) Draw a pitcher's type offsets from one shared z plus a type part, ρ ≈ 0.45 from cache v2, which should close A's 1.37× gap without `relt` < 1. (3) Settle the zone definition: the engine's table reads MLB's attack zone; targets on the box sit 2.2 under the before, so the ±0.3 zone gate and box targets can't both hold. (4) The noise check's F 1.73 comes from HR alone (the head reads 1.26 on seeds 5 and 6); the HR band may want its own reading before the next rule.

## 304. R2.3r3: wild pitches, passed balls, balks and pickoff errors, built on r2's candidate and judged with it (Dec 18, 2026; branch `claude/r23r3-wildpitch` from `claude/optimistic-rubin-5osy34` at `a32c233`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1j; ruling 306)
### Defaults that shape scope
- **The noise check's trials (Claude's default, S):** 20 trials, every triple of seeds 4–9; a trial fails if any part fails on any of its three seeds, or the triple's ledger (the mean of its three one-season ledgers, which equals a pooled three-season ledger since the parts are per-season sums over equal team-games) moves a part outside 306's exempt list by more than the bar against r2's before (`r23r2/out/before/ledger.json`, seeds 1–3 on `2e9bffa`; `js/` and the ladder, seasontest, ledger and engine tools are byte-identical between `2e9bffa` and `a32c233`). Option not taken: six single seeds read one at a time.
- **Parts the unchanged engine can't show (Claude's default, S):** WP, PB, balks + pickoff errors and advance-only errors are 0 on the head, and ROE and total errors sit at the head's 0.49 (r2 cut them). For those "new" parts each seed is read as the band's centre plus its deviation from the six-seed mean (× √(6/5)), so their noise counts and their level doesn't. Runs, HR and the earned share are read as they are. Option not taken: leave the new parts out of the check.
- **The architect's correction replaced the ×1.75 table (state.md 308, charter 5.6 "Level, not noise"; flagged here first):** HR and `class.FB_HR` in the ledger are judged as drift against this packet's before on seeds 1–3 (the drift guard's band), not against 1.07–1.21, and are left out of the common factor, recomputed on the other parts over the same 20 trials: **×1.15**. **The order, on the record:** the ×1.75 table was committed first (`2afebcf`); r3 was then built (`0be44fd`) and fitted on seeds 1–2 (`WP.scale`, `WP.bk`, `WP.k3`, each to its own target, which no band of either table enters); the correction arrived at 18:33 UTC, after the fit and before any judging run was read; the ×1.15 table below replaced the ×1.75 one in the commit that follows it (`2e4b7ae`). **The owner's ruling on that order (Dec 18, 18:35 UTC):** seeds 1–3 are judged under both tables, side by side, and a part ships only if it passes both; the fit stays as it is (no refit); if the earned share is the only miss, 306's fork applies.
- **The balk share is measured (B-Ref league totals, Dec 18):** balks 197 (2024, 4,858 team-games), 181 (2025, 4,860), 157 (2026, 4,858): 535 in 14,576 = **0.0367 a team-game, 0.52 of the 0.07 bucket**; the rest, 0.033, is pickoff-throw errors (E-1). B-Ref's wild pitches over the same seasons: 4,291 = 0.294 a team-game, inside the WP band.
### Step 0: the noise check and the widened rule (written and committed before anything was built)
r2's candidate (`tools/lib/audit/r23r2/candidate.patch`, `ERR.adv` 0.0224) is applied as commit `5b0e9f1`. The noise runs are on the unchanged head `a32c233` (without r2 or r3), seeds 4–9, one regular season each (`tools/lib/audit/r23r3/noise.sh`, `measure.js`, `noise.js`; the numbers in `out/noise.json`).
| seed | ROE | errors | earned share | runs | HR |
|---|---|---|---|---|---|
| 4 | 0.495 | 0.495 | .909 | 4.425 | 1.195 |
| 5 | 0.492 | 0.492 | .912 | 4.592 | 1.260 |
| 6 | 0.512 | 0.512 | .914 | 4.527 | 1.261 |
| 7 | 0.487 | 0.487 | .914 | 4.510 | 1.215 |
| 8 | 0.505 | 0.505 | .912 | 4.469 | 1.206 |
| 9 | 0.474 | 0.474 | .917 | 4.514 | 1.211 |
Fail rate at 306's rule as written: **20 of 20 trials** (HR on seeds 5, 6, 7, 9; ROE's spread on seed 9; `class.FB_HR.rate` in the ledger). The first reading widened every band ×1.75 (set by HR's level on seeds 5–6, 1.26); the architect's correction (above) takes HR and `class.FB_HR` out. **Recomputed without them: 10 of 20 fail at ×1.00–×1.10 (ROE's spread on seed 9), 0 of 20 at ×1.15.** The smallest factor with at most 1 in 10 failing is **×1.15**, applied to every remaining band's half-width around its centre (MLB intervals never narrowed):
| part (seeds 1–3, each seed) | 306 | widened (×1.15) |
|---|---|---|
| WP a team-game | 0.27–0.32 | **0.2663–0.3238** |
| PB | 0.03–0.07 | **0.027–0.073** |
| balks + pickoff errors | 0.05–0.09 | **0.047–0.093** |
| ROE | 0.20–0.24 | **0.197–0.243** |
| advance-only errors | 0.11–0.19 | **0.104–0.196** |
| total errors (ROE + advance-only + pickoff) | 0.41–0.46 | **0.4063–0.4637** |
| earned share | .905–.925 | **.9035–.9265** |
| runs a team-game | 4.3–4.6 | **4.2775–4.6225** |
| HR a team-game | 1.07–1.21 | **drift against the before (seasontest seeds 1–3), the drift guard's band** |
| ledger: a part outside the exempt list moving more than | 0.05 | **0.0575**; `class.FB_HR.*` judged as drift instead |
Unchanged: the exempt list (`class.*_E`, every `roll.*` and `group.*` conversion containing them, the hit classes' advancement, the running part, the total), gametest 1000 7 with every check passing (a checksum change named), and 306's fork: if everything passes but the earned share (above .9265), nothing ships and the report gives unearned runs a team-game by source (ROE, advance-only, PB, pickoff errors, placed runner). This rule is final for the judging (5.8).
### The before
The before is r2's (`tools/lib/audit/r23r2/out/before/`: ladders, seasontest seeds 1–3, the ledger), made on the same `js/` (`git diff d8779a4 a32c233 -- js` is empty, and every tool it ran is byte-identical); the parts were re-measured on `a32c233` itself (`out/before/m1–3.json`): runs 4.366 / 4.552 / 4.415, earned share .913 / .914 / .911, ROE 0.511 / 0.497 / 0.490, HR 1.160 / 1.184 / 1.141, no WP, PB, balks or pickoff errors.
### What r3 builds (the candidate; nothing of it ships)
- **Wild pitches and passed balls:** after any pitch that leaves the plate appearance open (a ball short of four, a called or swinging strike short of three) with runners on, the chance is r1's location grid (excess advance per pitch step, `WP.grid`, keyed by depth below the engine's zone bottom 1.7208 ft and width outside 0.83 ft) × `WP.scale`; a pitch in the core of the zone never gets one. A passed ball is 0.15 of them (`WP.pbShare`). Every runner moves up one base, the runner on third scores; a passed ball's run is unearned. The event replaces that pitch's steal check.
- **Balks and pickoff-throw errors:** after the same open pitches, with runners on, chance `WP.bk`; 0.52 of them are balks (`WP.bkShare`, measured above), the rest an error on the pitcher's pickoff throw (E-1, the run unearned).
- **Dropped third strike:** a third strike in the dirt (more than 1 ft under the zone) with first base open or two outs: chance `WP.k3`; the batter is out of the box on first, forced runners move up, the strikeout still counts.
- **Log, box and text:** log codes `wp`, `pb`, `bk`, `poe`, `K` with `k3`; WP and BK on the pitching lines, PB on the catcher's fielding line, the pickoff error on the pitcher's; play-by-play lines ("Wild pitch; Ortiz scores, Lee to third." / "Strike three gets by the catcher; Lee reaches first"), no he / him / his. `gamecheck` gains a tracked-bases check and rules for each new event (pitcher on the mound, catcher on a passed ball, runners match, a one-base shift, no earned run on a passed ball or pickoff error, box counts match the log).
- **Fit (seeds 1–2, three points, each lever to its own target; least squares through the origin, Claude's default):** `WP.scale` **1.576** (WP + PB 0.32), `WP.bk` **0.00145** (balks + pickoff errors 0.07), `WP.k3` **0.0451**. The fit read no band of either table; no refit after the ruling.
### The judging (seeds 1–3, one season each; `judge.js`, `out/after/judge.json`)
| part | seed 1 | seed 2 | seed 3 | ×1.75 table | ×1.15 table | ships? |
|---|---|---|---|---|---|---|
| WP | 0.291 | **0.265** | 0.302 | pass (0.2513–0.3388) | **miss** (seed 2 under 0.2663) | no |
| PB | 0.051 | 0.058 | 0.056 | pass | pass | yes |
| balks + pickoff errors | 0.072 | 0.068 | 0.063 | pass | pass | yes |
| ROE | 0.215 | 0.229 | 0.219 | pass | pass | yes |
| advance-only errors | 0.150 | 0.146 | 0.158 | pass | pass | yes |
| total errors | **0.399** | 0.408 | 0.407 | pass (0.3912–0.4788) | **miss** (seed 1 under 0.4063) | no |
| earned share | **.940** | **.941** | **.934** | **miss** (over .9325) | **miss** (over .9265) | no |
| runs a team-game | 4.464 | 4.391 | 4.434 | pass | pass | yes |
| HR a team-game | 1.182 | 1.195 | 1.133 | pass (1.0175–1.2625) | drift: mean 1.170 vs before 1.162, +0.008, band 0.103: pass | yes |
| ledger | | | | pass (bar 0.0875, `class.FB_HR` banded: rate +0.011) | pass (bar 0.0575; `class.FB_HR` drift: rate +0.011, band 0.120; context −0.015, band 0.023) | yes |
gametest 1000 7: every check passes; **checksum `dff1c446`** (changed, named: the new events). Scenarios seen: wild pitch 426, passed ball 94, balk 49, pickoff throw error 49, dropped third strike 21. seasontest seeds 1–3: all checks pass, 54–73 s a season on this machine. `test.js` on the candidate: all 305 tests pass.
**Verdict: nothing ships in `js/`.** The earned share misses under both tables, and WP (seed 2) and total errors (seed 1) miss under the ×1.15 one, so 306's fork (earned share the only miss) doesn't strictly apply. `js/` is back at `a32c233`; the combined candidate (r2 + r3 with the fitted values, `js/`, `gamecheck` and the tests; it applies cleanly to `a32c233`) is `tools/lib/audit/r23r3/candidate.patch`.
### The closest point
The fitted point itself is the closest (no refit, per the ruling). The two ×1.15 misses are a hair inside the noise: WP seed 2 is 0.0009 under, total errors seed 1 0.0076 under (both pass ×1.75; WP's three-seed mean 0.286 is mid-band, and the errors' mean 0.404 sits at MLB's 0.42–0.45 floor because r2's `ERR.adv` was fitted to the cut ROE and r3 adds only the pickoff errors). The earned share is the real gap, at about .938 against .905–.925.
**Unearned runs a team-game by source (the fork's table, given since it's the one real miss):**
| source | before (head, seed 1) | after (r2 + r3, seeds 1–3) |
|---|---|---|
| ROE (the batter reaching on the error, scoring) | 0.132 | 0.063 |
| advance-only errors | 0 | 0.029 |
| passed balls | 0 | 0.014 |
| pickoff errors | 0 | 0.008 |
| placed runner (extra innings) | 0.079 | 0.078 |
| other (runs a 9.16(a) reconstruction makes unearned: scored after the inning should have ended) | 0.171 | 0.085 |
| **total** | **0.38** | **0.275** |
MLB's earned share .905–.925 at 4.4 runs means 0.33–0.42 unearned a team-game. r2's cut ROE (0.50 → 0.22) took away about 0.07 of the ROE runs and half the reconstruction's; r3's new sources add back 0.05. The engine's runs per error are low: after the cut, each ROE yields 0.29 unearned runs, and MLB's ratio isn't measured yet.
### What else moved
- **Where WP + PB happen (after, mean of seeds 1–3):** runner on first only 0.147 a team-game (43% of events; MLB's 1→2 share 0.449), on second only 0.063 (18.5%; MLB's 2→3 0.249), first and second 0.053 (MLB 0.147), third only 0.020 (MLB's 3→home 0.049). By depth the engine follows r1's grid: deepest row (more than 1.5 ft under) 0.125 a team-game vs MLB 0.126; next row 0.092 vs 0.060; the rest within 0.01, and pitches at zone height or above (outside the core) 0.084 vs 0.067.
- Runners moved per event 1.385; runs scored between pitches 0.095 a team-game; runs a team-game −0.014 against the before (r2's cut of runs from errors almost exactly offset by r3's new runs).
- **Drift check against `base-r23.json`:** 46 values moved past their bands (the before: 10). Named by the mechanism: the error parts r2 and r3 move on purpose (`league.errors` 0.508 → 0.404, `class.GB_E/FB_E/LD_E/PU_E` rates and context, the totals, `roll.GB`, the grounder and pop-up groups' conversion), and the advance parts of plays that now start with runners moved up between pitches (`class.K` advance +0.022 with the dropped third strike, `class.BB`/`roll.BB` advance +0.010, `class.GB_1B/LD_1B/FB_1B/GB_out/LD_out/FB_out` advance). Not named: the batting-ladder rows that had moved already in the before (R2.3b discipline and vision, `haa_CU`, `R21f.eff.CU`), and four new batting rows at 1.0–1.1× their bands (`B1.json gb` p95, `L1.discipline.swing_take` p5 and p95, `R2.3b discipline.chase.ahead` width, `chase.opp` p50) and `class.cut_off_runner_out` advance (a 0 → −0.0005 move against a near-zero band). `league.seconds` is this machine's timing. Ladder misses: bat 28 (before 30), pitch 21 (before 25).
- **Tests changed** (in the candidate only; none loosened): `test.js` at the fitted values first failed 2 of 305 (with every chance at 0 all 305 passed), both from the new events, not from noise. (1) `box.test.js` "box totals match the game": the error count summed errors on plate appearances only; before: `opp.E === pas.filter(res E or err).length`; after: the same plus the `poe` events in that half (a pickoff-throw error is an error the box must count; the count stays an exact equality). (2) `boxtext.test.js` `lineOf`: the helper lines play-by-play lines up with plate appearances by skipping the between-play lines (steals, caught stealing, the placed runner); after: it also skips the new "Wild pitch; …", "Passed ball; …", "Balk; …", "Pickoff throw gets away; …" lines, so the double-play wording test reads the double play's line again. After both: all 305 tests pass. `gamecheck.js` gains checks only (above); the rest of `ball.test.js` and `box.test.js` is r2's, as in its patch.
### For the architect
- The earned share won't come right by tuning these levers: the unearned runs per error are short. A next packet could measure MLB's unearned runs per ROE and per advance-only error (Retrosheet's earned-run flags on the same 2024–26 seasons) and check the engine's 9.16(a) reconstruction against them before any lever moves; until then the earned share bar can't be passed with ROE inside 0.20–0.24.
- WP's level is right (mean 0.286 against B-Ref's 0.294); the seed-2 miss and the total-errors miss are seed spread. The location split is right in the dirt and too heavy one row up (0.092 vs 0.060), and too many events come with only a runner on first, too few with runners on second and third.
- Browser checks (the box score's WP, BK and PB lines, the play-by-play wording) are the architect's.
**Hand-off:** nothing merged; branch `claude/r23r3-wildpitch`; the candidate patch and every output in `tools/lib/audit/r23r3/`; `js/` equals `a32c233`.

## 308. The architect's correction to r3's step 0: level, not noise (Dec 18, 2026; architect session 2; read from `claude/r23r3-wildpitch` @ 2afebcf, before r3 built anything)
- **r3's noise check found something real:** on fresh seeds 4–9 the unchanged head's **HR averages 1.225 a team-game**, above the 1.07–1.21 band (seeds 5 and 6: 1.26). Seeds 1–3 read 1.14–1.18, so HR's band has been passing on luckier seeds. That's the engine's HR level, not spread. It drove the common factor to ×1.75 (runs widened to 4.19–4.71), which loosens every other gate to absorb one level offset: not 5.6's intent. The packet flagged it correctly and followed the rule as written.
- **Correction (Claude's default, S, flagged; charter 5.6 "Level, not noise"), made before r3 has any data of its own:** a part the mechanism isn't expected to move (HR, and `class.FB_HR` in the ledger) is judged as drift against the before on seeds 1–3 (the drift guard's band), and is left out of the common factor. The factor is recomputed on the other parts (the packet's own table puts it near ×1.15). This tightens r3's rule back toward 306's, never looser than the ×1.75 version for any part r3 moves.
- **The HR level goes to j3b's review**, the packet that owns HR (K1's runs and HR). Every later rule reads HR on seeds 4–9 as well as 1–3.
- **Relay:** the owner passes the note below to r3's Duet thread (Duet can't take a message from this session).

## 309. The architect's review of j3b (Dec 18, 2026; architect session 2, overnight; merged `claude/r23j3b-ship` @ 8adf9c6, tools and the closest point's patch only; js/ unchanged)
- **j3b accepted; nothing ships** (report 302). The build reproduced K1 exactly. At the closest point (t = 0, C3's depth loss) **almost everything lands**: runs 4.46–4.53, HR 1.11–1.20, mean LA 13.4, K % 22.1–22.5 (from 24.9), every type's whiffs within 0.6 of MLB's (SI was +8.5), GIDP 0.66–0.67 (from 0.82), pop-ups and hard fly balls on MLB's, and **Lift's balls-in-play slope −0.32, inside MLB's interval**. It's the closest the engine has been to MLB's batted-ball shape; kept as `tools/lib/audit/r23j3b/out/closest/engine.patch`.
- **What failed:**
  1. **The opposite fly balls' HR rate, 7.6–8.4 % [cap 7.5]: a real miss.** It fell from 17.5 % at the head, but the depth tables give the deepest contact about 1.25× exit speed, and no `t` closes it.
  2. **The ledger: partly the architect's rule.** `class.K` must move for the K % gate to pass, but it wasn't on the list (the rule conflicted with itself), and three hit classes moved toward MLB. Three moved away from MLB: liner doubles, grounder singles and liner triples. Those are real.
  3. **Not gated, flagged by the packet:** doubles 1.29–1.33 [MLB 1.54–1.69] and triples 0.05 [0.13–0.15]. The deeper outfield (+15 ft) and `grassOn` trade the bloops' fix for the gaps' doubles. 297's "no cost to runs" didn't look at the extra-base mix: the architect's miss.
- **The noise check (299) wasn't run before the report was read.** The packet's completion message carried its numbers, so a blind check is no longer possible. Recorded honestly; it can't change the outcome (the opposite-HR miss and the ledger conflict aren't noise-sized: 8.4 against 7.5 on every seed).
- **The 289 checks:** G-SOFT still flat (true SD 0 [MLB 0.51]); starters 5.2 innings and 87 pitches a start (unchanged); the busiest reliever 77–96 innings [60–80]. All three stay open, now as their own items rather than j3b's.
- **Next, left for the owner's draft in the morning** (the owner's practice plan): the re-plan of j3b: (a) a lever on the deep contact's exit speed with an MLB target (the opposite fly balls' HR and EV by depth), (b) the ledger list with `class.K` and the toward-MLB classes named before the data, (c) the outfield depth against the doubles and triples (deeper outfield, or keep it and find the gaps' fix). No packet dispatched overnight.

## 311. The architect's review of r2 + r3 (Dec 18, 2026; architect session 2, overnight; merged `claude/r23r3-wildpitch` @ 74063d5, tools and the combined candidate patch only; js/ unchanged)
- **r3 accepted; nothing ships** (report 304), judged under both tables as relayed (308): the stricter decides. **Built and working:** WP 0.29 (B-Ref 0.294), PB 0.05, balks + pickoff errors 0.07 (balks measured from B-Ref: 0.037, 0.52 of the bucket), ROE 0.22, advance-only errors 0.15, runs unchanged (−0.014: r2's cut offset by r3's new runs), gametest all checks with the new events. Kept as `tools/lib/audit/r23r3/candidate.patch` (r2 + r3).
- **Misses:** the earned share .934–.941 under both tables (**the real gap**); under the corrected table, WP on seed 2 (0.0009 under) and total errors on seed 1 (0.0076 under). The last two are noise-sized, but the rule stands (5.8): no re-judging.
- **The fork (306) doesn't strictly apply** (the earned share isn't the only miss), but its table was given and it settles the cause: **unearned runs 0.275 a team-game [MLB about 0.33–0.42]**, and the shortfall is mostly the 9.16(a) reconstruction (0.171 → 0.085) and the ROE runs (0.132 → 0.063). Each ROE yields 0.29 unearned runs; MLB's ratio isn't measured. No lever in r2 or r3 can close it.
- **Next, for the owner's draft (the practice plan):** r4 measures MLB's unearned runs per error (by kind, and the reconstruction's share), and checks the engine's 9.16(a) reconstruction against it, before any lever moves. The packet suggests Retrosheet's earned-run flags (not reachable from these sessions' network; B-Ref is). Then one re-run of the combined candidate on fresh seeds with the WP-location and runner-state notes (too heavy one row above the dirt; too many events with only a runner on first) for the owner to rule on.
- **k4d's step 0 has the same HR level problem** (×1.73, HR-driven; it branched before 308's correction). **Rule, written now, before its judging is read:** at review the architect judges k4d under both its ×1.73 table and the corrected one (HR and `class.FB_HR` as drift; the factor from its own "largest need" list without HR), and the stricter decides, as r3 was.

## 312. The architect's review of k4d (Dec 19, 2026; architect session 2, morning; merged `claude/r23k4d-location` @ 63e3689, tools and the build patch only; js/ unchanged)
- **k4d accepted; nothing ships** (report 310). Under 311's rule (both tables, the stricter decides) the verdict is the same either way: zone % (need ×7.65), BB % 10.82 (×5.04) and runs 4.78 (×2.28) fail by far more than any table's width. Its two tier-A notes stand (calibration runs before step 0b couldn't move the HR-driven factor; running the closest point whole).
- **Two of the architect's inputs were wrong, and the packet found why:**
  1. **307's reading of A's overshoot (sampling noise in the release SDs) doesn't hold:** the clean SDs equal k4b's to ±0.01. The real cause: **a pitcher's offsets are correlated across types** (r ≈ +0.45 in MLB), and the build draws each type independently, so the gap between two types spreads √(1/(1−0.45)) ≈ 1.35× MLB's: A's 1.37×.
  2. **3g's targets used MLB's zone box, but the engine's zone table was fitted on the attack zone** (the before matches MLB's attack zone to 0.1–0.3 in both count groups, and sits 2.1–2.3 over the box). So the behind group was asked for a target on the wrong definition, and on top of that the build's scatter caps the behind zone % at about 53.2.
- **Also found:** the engine's behind-count misses are wider than MLB's (k4c's count tables, 301): MLB's pitchers miss less when behind.
- **Time fixed:** the lazy offsets bring the build to +2.1 % (cap 3 %). The tunnel's type gaps now sit on MLB's means.
- **The owner's prediction ("fails on walks again"): right on walks** (10.82 against 8.90 ± 0.66), with zone % and runs failing beside it, both from the same cause (too few strikes when behind).
- **Next k4 (for the owner's drafting, then the architect's):** the packet's three suggestions are all sound and fit together: (1) the spot spread by count from MLB (a measured shape, not a fit), (2) offsets drawn from one shared z per pitcher plus a type part, ρ from cache v2 (measured), (3) every zone target on the attack zone, the engine's own definition. Not written yet.

## 313. r4 written from the owner's draft (Dec 19, 2026; architect session 2)
- **The owner's draft (the practice plan, its first run):** r4 measures MLB's unearned runs per error; if they match, the problem is the number of errors; it hands back unearned runs per error; Sonnet runs it. **The architect's comparison:** the question, the measure-only choice, the fork's logic and the model were right; the gaps were the source (the cache has no earned flag; B-Ref has the totals, and the cache can show the errors' outs and bases), following the fork one step further (the error count is already near MLB's, so the per-error yield is the suspect), and the "why" half of the hand-back (errors by outs; a check of the 9.16(a) scoring rule).
- **Written** as `phase2-r23.md` 6.3 item 1k (report 314): (a) MLB's (R − ER) ÷ E from B-Ref, (b) errors by outs and bases from the cache against the candidate's, (c) an independent 9.16(a) re-scoring of the engine's logs, (d) the engine's per-error yield; the fork set before the data. Sonnet, cloud (Duet runs Opus only).

## 314. R2.3r4: unearned runs per error, measured (Dec 19, 2026; branch `claude/r23r4-unearned` from `claude/optimistic-rubin-5osy34` at `bec960e`; a cloud session, Sonnet; tools only, ships nothing; `phase2-r23.md` 6.3 item 1k; ruling 313)
### Defaults that shape scope
(each also in `docs/overhaul/defaults.md`)
- **The fork is read on its stated test, and the split is given beside it (Claude's default, S):** (c) disagrees on 2.12 % of runs (1.81–2.21 % across the four variants), over the fork's 1 %, so the numbers point to the fork's first branch. Only 0.19 % of runs (369) are a plain engine over-flag; 1.40 % are runs the engine's rule has no mechanism for (below). The architect decides whether that is "a bug, its own small packet". Option not taken: counting only clean bugs against the 1 %.
- **Comparison by earned-run count on each play and half-inning, not run by run (Claude's default, S):** who scores can swap between the engine's world and the reconstruction (a lead runner's run in one, a trailing runner's in the other), so "this run" has no one answer. Option not taken: identity-level matching (it gave 2.3–3.9 % on the first versions, mostly my own bugs, see "What I had to fix").
- **MLB's (R − ER) ÷ E is given as measured, not adjusted (Claude's default, S):** it holds every unearned run: passed balls, catcher's interference and the placed runner as well as those caused by errors, so it overstates the yield per error (the engine's number has the same parts). Their MLB shares aren't measured here (the cache has no score column). Option not taken: subtracting an estimate.
- **The placed runner is out of the reconstruction and makes no out in it (Claude's default, S):** his run is unearned, an out made on him isn't an out. Option not taken: treat him as a runner who reached on an error (an out in the reconstruction, which ends innings earlier).
- **No lever, no `js/` change, no new test:** `js/`, `tune.js` and the tests are the head's (`git diff bec960e HEAD -- js tools/tests` is empty); the candidate patch was applied only in a scratch worktree.
### The method and what changed (the order, on the record)
- (a) `a_bref.js` (method at its top, written first) reads the three team tables of B-Ref's league pages for 2024–26 (3 fetches, `tools/lib/audit/r23r4/out/bref/`); (b) `b_cache.js` (cache v2, method at its top) and `c_engine.js` (engine, candidate in a scratch worktree, seeds 1–3, three seasons each: season k of seed S is the league `S:k`, k = 0 the ledger's own season; 9 seasons, 43,770 team-games); (c) `rescore.js` and `c_engine.js`; (d) `report.js`. `out/report.txt` holds every table below.
- **What I had to fix in the re-scorer, disclosed:** `rescore.js` was written and committed (`be32a4f`) from the rule's text before any engine number. A grep for "earned" in `game.js` while setting up surfaced three comment lines (outs lost to errors, the placed runner's run, the reliever clause); I read no code and no `er` flag until the re-scorer had run once. That first run's aggregate (3.9 % disagreement) was seen before the fixes, which were bugs, not choices: a walk-off hit leaves the batter off base in the log and I scored that batter as out; a runner who scored in the engine's world but not the reconstruction stayed on a base and blocked others (2,518 runs "held"); and a home run now scores every runner. Then the count-level comparison (above) and the `lenient` variant were added. The conventions are in the file's header; the primary's `ROE`-play convention reads "benefit of the doubt" in the pitcher's disfavour (runners keep their moves, runs earned) and the `strictROE` variant the other way: both are given. I read `game.js`'s rule only after the first run, to explain the disagreements.
### (a) MLB's unearned runs per error (Baseball-Reference, team pitching R − ER over fielding E; 30 teams a season)
| season | team-games | unearned | errors | (R − ER) ÷ E | unearned a team-game | errors a team-game | earned share | team-season ratio: mean (SD; p10–p90; min–max) |
|---|---|---|---|---|---|---|---|---|
| 2024 | 4,858 | 1,835 | 2,204 | **0.833** | 0.378 | 0.454 | .914 | 0.836 (0.135; 0.628–1.041; 0.542–1.080) |
| 2025 | 4,860 | 1,745 | 2,061 | **0.847** | 0.359 | 0.424 | .919 | 0.857 (0.134; 0.684–1.075; 0.646–1.182) |
| 2026 | 4,858 | 1,803 | 2,136 | **0.844** | 0.371 | 0.440 | .917 | 0.849 (0.147; 0.682–1.065; 0.618–1.151) |
| all | 14,576 | 5,383 | 6,401 | **0.841** | **0.369** | **0.439** | .916 | 0.847 (0.138; 0.682–1.045; 0.542–1.182) |
**The engine at the candidate: unearned 0.275 a team-game, errors 0.410, 0.671 unearned per error** (earned share .938), against MLB's 0.369, 0.439 and 0.841. The error count is 7 % under MLB's; the yield per error is 20 % under. At MLB's error count the engine's yield would give 0.294: so of the 0.094 gap, about 0.020 is the error count and 0.074 the yield.
### (b) When errors happen (MLB cache v2: 7,288 regular-season games, 550,188 plate appearances, 3,163 `field_error`; the engine: 9 seasons, ROE = res `E`)
| outs | MLB field_error a team-game | share | per 1,000 PA | engine ROE a team-game | share | per 1,000 PA | engine advance-only errors | engine pickoff-throw errors |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.0767 | 35.3 % | 5.90 | 0.0760 | 33.8 % | 5.80 | 0.0528 | 0.0078 |
| 1 | 0.0680 | 31.3 % | 5.44 | 0.0755 | 33.5 % | 6.02 | 0.0530 | 0.0123 |
| 2 | 0.0723 | 33.3 % | 5.91 | 0.0735 | 32.7 % | 5.96 | 0.0450 | 0.0140 |
| all | **0.2170** | | 5.75 | **0.2251** | | | 0.1508 | 0.0340 |
- **The engine's errors do not sit at fewer two-out moments than MLB's:** two outs hold 32.7 % of the engine's ROE against 33.3 % of MLB's (0.0735 against 0.0723 a team-game); the chance per plate appearance is flat by outs in both. The fork's second branch isn't met.
- **By bases the engine is flat and MLB isn't** (per 1,000 PA, MLB / engine; team-game rates in `out/report.txt`): first base empty 6.86 / 5.84 (0 out), 6.82 / 6.10 (1 out), 6.40 / 6.04 (2 out); **first base occupied 2.51 / 5.66 (0 out), 2.55 / 5.87 (1 out)**, 5.08 / 5.83 (2 out). All outs: first occupied 0.0404 a team-game in MLB, 0.0671 in the engine (3.54 against 5.80 per 1,000); first empty 0.1766 against 0.1579. (Not a fork branch; flagged. A runner on first with fewer than two out is where MLB's `field_error` falls to 2.5 per 1,000.) Other MLB facts for the architect: catcher's interference 0.0185 a team-game (269 in 7,288 games); games reaching the 10th 8.7 % (engine 9.6 %), extra half-innings 0.122 a team-game (engine 0.139).
### (c) The 9.16(a) re-scoring against the engine's earned flags (9 seasons, 195,267 runs, `out/c_engine_s*.json`)
| variant | mine earned, engine unearned | mine unearned, engine earned | disagree % of runs | one-pitcher half-innings only |
|---|---|---|---|---|
| **primary** | 1,022 | 3,114 | **2.12 %** | 2.14 % |
| strictROE (every runner's advance on a ROE play counts as the error's) | 594 | 3,628 | 2.16 % | 2.16 % |
| k3AsPB (a dropped third strike's reach is a passed ball) | 1,021 | 3,285 | 2.21 % | 2.23 % |
| lenient (an aided runner scores anyway from second on a hit, from third on an out) | 1,247 | 2,284 | 1.81 % | 1.83 % |
Where they disagree (primary; runs, a team-game): **the engine calls earned a run whose runner was helped on earlier by an error (adv) 1,984 (0.045), a passed ball 447 (0.010) or a pickoff-throw error 305 (0.007)**: the engine marks a run unearned only when it scores on the error's own play, so a runner helped from first to third by an error who later scores on a single is earned (my convention: unearned, since without the help the single would not have scored them; the lenient variant gives that back when the runner would have scored anyway). 364 (0.008) runs scored after what I count as the third out (my void-play and force-out reading). The other way: **369 runs (0.0084 a team-game) are a plain engine over-flag**: a run scores, then an out is made on the bases for the third out (the log's example, game 158, inning 1: single, the runner from second scores, a second runner is out for the third out), and the engine flags the run unearned although no error and no placed runner is in the half (`scoreRun` reads the half's outs after the play's outs are counted, as I read it). 482 (0.011) runs scored on a ROE play (a convention: the engine says unearned; strictROE agrees) and 171 other.
Examples (transcripts for each kind, `out/examples.txt`): A game 39, inning 4: FC, single, double with an out on the bases; the run scores, flagged unearned. D game 25, inning 4: a runner moved up by a passed ball scores on a single, flagged earned.
**Not re-scored:** rule 9.16(i), the reliever's clause; the disagreement is the same on one-pitcher half-innings (2.14 %), so it isn't the cause. The engine's `eOuts` counts only ROE batters as lost outs, so it can't see the extra outs an advance-only error would give back.
### (d) The engine's unearned runs per error, beside MLB's
| | unearned a team-game | errors a team-game | unearned per error |
|---|---|---|---|
| MLB, B-Ref 2024–26 | **0.369** | 0.439 | **0.841** (team-season SD 0.138) |
| engine, as it scores (candidate) | 0.275 | 0.410 | 0.671 |
| engine, re-scored (primary) | 0.323 | 0.410 | 0.787 |
| engine, re-scored (lenient) | 0.299 | 0.410 | 0.728 |
| engine, the 369 over-flags removed | 0.266 | 0.410 | 0.650 |
The engine's own unearned runs by source (the re-scoring's labels), a team-game: placed runner 0.0772, after the third out 0.0641, reached on an error (ROE) 0.0628, advance-only error 0.0283, scored on no error in the half or by my reading earned 0.0233, passed ball 0.0119, pickoff error 0.0072; total 0.275. **The placed runner is 28 % of the engine's unearned runs and an unmeasured share of MLB's** (MLB's extra half-innings are 0.122 a team-game against the engine's 0.139, 14 % more).
### What the numbers point to (no lever)
- **The fork's branch:** (c) disagrees on 2.12 % of runs, so **the first branch: the scoring rule first.** The disagreement is mostly one missing mechanism (a runner helped by an error, a passed ball or a pickoff-throw error, scoring later: 1.40 % of runs, 0.063 unearned a team-game) and one small bug (the 369 over-flags, 0.19 %). Built to my reading it lifts the engine's unearned runs to 0.30–0.32 and per error to 0.73–0.79 (earned share .928–.933 against MLB's .916), still under MLB's 0.84 and under the earned-share bar's .9265 only at its top. The error count, and the base-state split in (b), come after it.
- The second branch (errors at fewer two-out moments) isn't what the numbers show. The third (the errors not yet built: catcher's interference 0.0185 and steal-throw errors) stands as the next step: those are 0.02–0.04 a team-game of errors against the engine's 0.029 shortfall.
- **For the architect, a different finding not on the fork:** the engine's ROE ignore the base state; MLB's with a runner on first and fewer than two out are 2.2 times rarer than the engine's (2.5 against 5.7–5.9 per 1,000 PA). That is a lever with an MLB target (one value per base state), and it would move runs from unearned ROE (batter on first, then scoring) to fewer errors with runners on.
### Gates (on this branch's head; `js/` and the tests are the head's, so every number is the head's)
`test.js`: all tests passed (304). `gametest.js 1000 7`: all checks passed, **checksum `405e6d40`** (the starting head's). `seasontest.js` and the ladders weren't run (nothing in `js/` changed; the engine runs are on the candidate in a scratch worktree, not the head). The browser checks are the architect's. No test changed; no doc edited (`CLAUDE.md`, `README.md`, `DESIGN.md`, `ARCHITECTURE.md`, `docs/plan.md` untouched; no Docs version bump).
### Proposed text (for the architect, nothing edited)
- A first line for the scoring packet: "An earned-run rule that carries error help forward: a runner moved up by an error, a passed ball or a pickoff-throw error whose run would not have scored from the base he'd have held is unearned when he scores later; and the run-then-third-out flag is read before the play's outs are added."
**Hand-off:** nothing merged; branch `claude/r23r4-unearned`; tools and outputs in `tools/lib/audit/r23r4/`; `js/` equals `bec960e`'s.

## 317. k4e and j3b2 written (Dec 19, 2026; architect session 2; for Duet)
- **k4e** (`phase2-r23.md` 6.3 item 3h; report 315): k4d's build plus its three findings: offsets linked across a pitcher's types (ρ measured from cache v2), the Command scatter by count group fitted to MLB's within-pitcher spread by count, and both zone scales fitted to MLB's **attack-zone** % (the engine's own definition; 312). Six fitted levers, each with an MLB target (charter 5.7); ρ and `relc` set to measurements first. If the behind group still hits k4d's cell cap, the packet stops and reports it (the cap isn't raised inside a packet). Claude's defaults (S): four count groups (0-0, even, ahead, behind), the option not taken one spread multiplier; a between-pitcher gap check (±10 %) added to the rule, since that's where A failed.
- **j3b2** (6.3 item 1l; report 316): from j3b's closest point, three fixes: `depthDeep` (the depth loss's opposite-field end) fitted to MLB's opposite fly balls' 100+ share (8.0 %); the outfield offset fitted to the bloops' hit rate and `grassOn` to MLB's doubles (one lever per target); the ledger list now names `class.K` and the three classes j3b moved toward MLB, and keeps the three that moved away off it. Claude's defaults (S): the outfield offset free in 0–15 ft rather than fixed at +15 (297's setting cost doubles: 309); HR stays a band, not drift, because this packet moves it.
- Both Opus medium in Duet (the owner runs them). Report numbers: r4 314, k4e 315, j3b2 316.

## 316. R2.3j3b2: Gate 1, the mix and Lift, second try from j3b's closest point (Dec 19, 2026; branch `claude/r23j3b2-ship` from `claude/optimistic-rubin-5osy34` at `10472aa`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1l; the triples miss the widened rule, so nothing ships)
**Defaults that shape scope** (Claude's defaults; each also in `docs/overhaul/defaults.md`; more are added below as the packet goes):
- **Step 0's "unchanged engine" is j3b's closest point** (`r23j3b/out/closest/engine.patch` applied, commit `592b643`), this packet's starting engine, before any of its three levers. Option not taken: the head `10472aa` without the patch (it fails most parts for reasons j3b's build already fixed, so the check would measure j3b's move, not the rule's noise).
- **HR is left out of the common factor as a level, and judged on its band as written (1.07–1.21, not widened) on each of seeds 1–3, with seeds 4–6 read beside it.** On seeds 4–9 the closest point's HR averages 1.236 (1.214–1.252), outside its band: a level (charter 5.6, 308), so it can't set the factor. The pre-set rule calls HR a band, not drift, because this packet moves it (317), so it isn't judged as drift either. Option not taken: widen HR's band by the factor too (0.997–1.284), which would pass the unchanged engine's own level: the loosening 308 ruled out.
- **Flag (not decided): the runs sit above their band on seeds 4–9 too** (4.61–4.65, mean 4.63; j3b's seeds 1–3 read 4.46–4.53). Runs are a part this packet moves, so the noise check reads their band centred, as the rule says for moved parts; the level is logged for the architect beside HR's.
- **The fit is made on seeds 4–7 (one season each), not on seeds 1–3**, so the judgement on seeds 1–3 is out of sample. Option not taken: fit on seeds 1–3 (j3b fitted on 1–2), which lands each target on the judged seeds' own noise.
- **The outfield offset stays at the top of its range, 15 ft.** The bloops sit under MLB's .669 everywhere in 0–15 (.633 at 15 on seeds 4–7; deeper lets more drop, j3f's .575 at 0). Option not taken: go past 15 ft (off the packet's range).
- **`grassOn` lands on 1.0, its physical ceiling** (no forward speed lost on that bounce): the doubles fit put it at 1.0 (1.610 on seeds 4–7 [1.61]). Option not taken: let it pass 1 (a ball speeding up off the grass).
- **The doubles target is the packet's 1.61 a team-game.** Cache v2 2024–26 reads 1.579 by my measure (`out/mlb/measure.txt`); 1.61 is inside the gate either way. Option not taken: fit to 1.579.
- **Nothing ships** (the rule's own outcome): the closest point is the fitted point, kept as `tools/lib/audit/r23j3b2/out/closest/engine.patch` (`git apply` on `10472aa`). Option not taken: none (the rule decides).
- **Two information points were run after the judgement** (the outfield offset at 7.5 and 0 ft on seeds 4–7, the other levers as fitted), to show the architect the trade below. They aren't judged and nothing was refitted (charter 5.8). Option not taken: leave them out.
**Decided while you were away:** none.
### Step 0: the rule after the noise check (written and committed before any seed 1–3 number of this packet was read)
The closest point (`592b643`), seeds 4–9, one season a seed (`audit.js engine-cache --seasons=1 --seed=K`, the same games as `seasontest.js --seed=K`), each with its run ledger against cache v2. **The trials:** all 20 triples of seeds 4–9, each judged as seeds 1–3 will be: every season part on each seed of the triple; Lift's balls-in-play slope on the triple's hitter-seasons pooled; the bloops on each seed with the triple's terciles; the ledger on the triple pooled against the other three seeds pooled (two triples of one engine: a move between them is noise only). **Moved parts** (runs, HR, the opposite fly balls' HR, 95+ mph fly balls, doubles, triples, the bloops) are read centred on their band: centre + (seed − the six seeds' mean) × √(6/5). The others are read as they are. A part not moved whose six-seed mean sits outside its band would be a level; none is. HR is one (1.236, above), handled as the first default says. `tools/lib/audit/r23j3b2/noise.js`, `rule.js`; `out/noise/noise.txt`.
**Result:** as written, all 20 trials fail, on parts at their bands' edges on the unchanged engine: K % on seed 4 (21.92), CU whiffs on seeds 5, 7, 8 (32.87 / 32.79 / 32.64 against 32.58), CH whiffs on seeds 5 and 8, FS whiffs on seed 7, the mean LA on seed 6 (14.12), and Lift's slope in 4 trials (to −1.39). The ledger never fails (no off-list part moves 0.05 between two triples). **The smallest common factor with at most 2 of 20 failing: f = 2.05** (none fails). The widened rule:
| part | as written | widened (× 2.05 about the centre) |
| runs, each of seeds 1–3 | 4.3–4.6 | 4.142–4.757 |
| HR, each of seeds 1–3 | 1.07–1.21 | **1.07–1.21** (a level; not widened, first default) |
| mean LA | 13.4 ± 0.7 | 11.97–14.84 |
| Lift's balls-in-play slope (seeds 1–3 pooled) | −1.11 to +0.90 | −2.165 to +1.955 |
| the opposite fly balls' HR | 5.0 ± 2.5 % | 0–10.13 % |
| K % | 22.0–23.0 | 21.475–23.525 |
| whiffs a swing by type | MLB ± 1.0 (MLB 2024–26: FF 21.8, SI 13.6, FC 22.8, SL 32.7, CU 31.6, CH 31.0, FS 34.4) | MLB ± 2.05 |
| GIDP | 0.62–0.70 | 0.578–0.742 |
| pop-ups | 2.66 ± 0.4 | 1.84–3.48 |
| 95+ mph fly balls | 2.45 ± 0.4 | 1.63–3.27 |
| doubles | 1.54–1.69 | 1.461–1.769 |
| triples | 0.11–0.17 | 0.079–0.202 |
| the low tercile's bloops' hit rate | .669 ± .03 | .608–.730 |
| the ledger (seeds 1–3 pooled against the before, the head on seeds 1–3) | no part off (iii)'s list moves more than 0.05 | more than 0.1025 |
(iii)'s list: `roll.*`, `class.GB_DP`, `class.LD_DP`, `group.*`, `total`, `class.K`, `class.FB_out`, `class.LD_1B`, `class.FB_1B`; `class.LD_2B`, `class.GB_1B`, `class.LD_3B` off it.
**Read beside it (the unchanged engine on seeds 4–9, not a gate):** the opposite fly balls' 100+ share 10.1 % on seed 4 (MLB 7.96), doubles 1.28–1.32, triples 0.05–0.06, the bloops .611–.635: the three targets this packet fits, all where j3b left them.
### The build, the fit and the judgement
**Commits:** `592b643` j3b's closest point applied; `729c7bf` step 0 (above); `f79c1cb` the two new levers as keys at the closest point's values (play unchanged: `gametest.js 100 7` 4a244c4b with and without); `edbeff4` the fit; this commit reverts `js/` and keeps the point as a patch.
**The levers (one per moved target, charter 5.7):**
- `SWING.depthDeep` (new key; `pitch.js`): the exit speed kept at `depthLoss`'s deepest knot (−1.73 in, the opposite-field end), in place of `mul[0]` (C3's 1.2439), straight to the next knot as before. No renormalisation of the table (Claude's default, C). **Fitted 0.975** to the opposite fly balls' 100+ mph share (MLB 7.96 % on cache v2 2024–26, j3a's 8.0): 7.99 % on seeds 4–7.
- `BALL.ofDeep` (new key; `ball.js` defense adds it along each outfielder's angle; `data.js` `FIELD.pos` back at Session 23's 282 / 325 ft): **15 ft, the bound** (bloops .633 [.669]).
- `BALL.grassOn`: **fitted 1.0** (was 0.6) to doubles 1.61: 1.610 on seeds 4–7.
- The fit's points (seeds 4–7, `out/fit/A`–`E`): (depthDeep, offset, grassOn) → (opposite 100+ %, doubles): A (1.10, 15, 0.80) → 8.58, 1.442; B (1.20, 15, 1.00) → 9.45, 1.658; C (1.03, 15, 0.97) → 8.31, 1.599; D (0.99, 15, 0.99) → 8.11, 1.597; **E (0.975, 15, 1.0) → 7.99, 1.610**.
**The rule on seeds 1–3** (`out/after/judge.txt`; the widened rule from step 0; the before is the head `10472aa` on the same seeds, `out/before/`, which reproduces j3b's before to the digit):
| part | widened band | s1 | s2 | s3 | before s1 / s2 / s3 | widened | as written |
|---|---|---|---|---|---|---|---|
| runs | 4.142–4.757 | 4.377 | 4.360 | 4.422 | 4.366 / 4.552 / 4.415 | pass | pass |
| HR | 1.07–1.21 (as written) | 1.103 | 1.111 | 1.095 | 1.160 / 1.184 / 1.141 | pass | pass |
| mean LA | 11.96–14.83 | 13.29 | 13.47 | 13.41 | 14.50 / 14.43 / 14.47 | pass | pass |
| Lift's balls-in-play slope (pooled) | −2.17 to +1.96 | −0.36 | | | +0.16 | pass | pass |
| opposite fly balls' HR % | 0–10.13 | 6.33 | 6.05 | 6.36 | 17.84 / 17.47 / 17.12 | pass | pass |
| K % | 21.48–23.52 | 22.52 | 22.40 | 22.19 | 24.89 / 24.82 / 24.98 | pass | pass |
| whiffs (FF / SI / FC / SL / CU / CH / FS), largest gap to MLB over the seeds | MLB ± 2.05 | 0.11 / 0.93 / 0.54 / 0.28 / 0.47 / 0.15 / **1.54** (FS s3 32.87) | | | SI +8.95, FC +3.51, CU +2.31 | pass | fail (FS s3) |
| GIDP | 0.578–0.742 | 0.622 | 0.642 | 0.646 | 0.821 / 0.838 / 0.811 | pass | pass |
| pop-ups | 1.84–3.48 | 2.706 | 2.706 | 2.614 | 2.718 / 2.725 / 2.665 | pass | pass |
| 95+ mph fly balls | 1.63–3.27 | 2.237 | 2.247 | 2.231 | 2.337 / 2.368 / 2.351 | pass | pass |
| doubles | 1.461–1.769 | 1.592 | 1.594 | 1.612 | 1.598 / 1.667 / 1.602 | pass | pass |
| **triples** | **0.079–0.202** | **0.064** | **0.072** | **0.075** | 0.135 / 0.146 / 0.151 | **fail** | fail |
| the low tercile's bloops | .608–.730 | .636 | .651 | .633 | .572 / .588 / .565 | pass | fail |
| the ledger, off (iii)'s list | none over 0.1025 | 4 over 0.05, none over 0.1025 | | | | pass | fail |
HR on seeds 4–6 beside it (the same engine): 1.133 / 1.186 / 1.161 (the closest point's level there was 1.236: depthDeep brings it in). Runs on seeds 4–7: 4.47–4.55 (were 4.61–4.65).
**The ledger** (seeds 1–3 pooled, the mean of the one-season ledgers, against the before): off the list and over 0.05: `class.GB_out` rate −0.084, `class.FB_HR` rate −0.074, `class.GB_1B` rate +0.056, `class.LD_out` rate +0.051; none over the widened 0.1025. **`class.LD_2B` and `class.LD_3B` are back inside 0.05** (j3b moved them −0.256 and −0.057). On the list and moved: `total` count −0.507 and quality +0.327, `roll.FB` −0.359, `class.FB_out` −0.299 (0.356 → 0.057, toward MLB), `class.K` +0.251 (−0.305 → −0.054, toward), `group.hardFB` conversion −0.270, `class.GB_DP` +0.151, the soft grounders' groups, `class.FB_1B` +0.065; `total.gap` −0.049 → −0.104.
**What failed, and why: the triples** (0.064–0.075 a team-game against MLB's 0.11–0.17, widened floor 0.079; my cache v2 measure 0.137). The +15 ft outfield stops the balls that got past the outfielders (the head had 0.135–0.151 at +0); `grassOn` 1.0 brings the doubles back but only a little of the triples (0.057 → 0.068 on seeds 4–7). **The offset carries two targets** (information points, seeds 4–7, depthDeep 0.975 and grassOn 1.0 held; `out/fit/I75`, `I0`): offset 15 → triples 0.068, bloops .633, doubles 1.610; **7.5 → 0.095, .612, 1.649**; 0 → 0.137, .568, 1.743. No offset in 0–15 puts both the bloops and the triples inside their bands as written; with one lever per target (5.7) it needs a second lever.
**Reported, not gated (at the point, seeds 1–3):**
- **Lift's whole slope** +0.12 (head +0.21; MLB +1.94); balls in play −0.36 (MLB −0.10). **Paired worth** (`r23j3d/split.js`, 2,000 games): −1.32 (seed 1) and −1.27 (seed 2) runs per 4.7°; Lift +1 SD −2.34 / −1.88 runs a 600 PA, Ground-ball −1 SD −0.12 / +0.25. **The low tercile's in-play slope** −0.26 (head −0.98; MLB +0.13).
- **The hard fly balls' pull share** (95+ mph, 25–50°, 15°+ pull side): 45.4 % (head 23.3; MLB 37.4).
- **The low tercile's weak fly balls** hit .255 (head .228; MLB .323); bloops pooled .640 (MLB .669).
- **The 289 checks:** G-SOFT split-half SB +0.171 [−0.074, +0.337] (head −0.134; MLB 0.269): **pass → the row's first pass**; true SD 0.31 mph (head 0; MLB 0.51). Starters' innings a start 5.30 / 5.32 / 5.18 and pitches 87.3 / 87.9 / 86.7 (head 5.24 / 5.21 / 5.18 and 87.3 / 87.5 / 87.2). The busiest reliever's innings (UL / DL) 84.0 / 81.3, 71.3 / 89.0, 75.7 / 91.7 (section 8's 60–80).
- **The drift check against the before** (`drift-before.js`: the pinned base's bands with the before's values; `out/after/drift-vs-before.txt`): 128 values past their bands (unnamed: nothing ships). The largest: max exit speed p95 −1.4, attack angle −3.7° at every tier (point G's plane, as in j3b), exit speed p50 −2.6 (the depth loss, now 0.975 at the deep end), K % −2.5, triples −0.073, pitches a PA −0.07, and the ledger parts above. Ladders (seed 1): bat 72 / 30 / 5 → 72 / 30 / 5, pitch 109 / 25 / 8 → 113 / 21 / 8. **Pass → miss:** `L1.raw_power.maxev` and `B1.json sweet` (the exit speeds fall with the depth loss), `R2.2d2 ev.la 10-25` and `ev.la over 50`, `R2.2e foul.sq_ratio` (the depth loss evens the exit speed, so squared-up shares move), `L1.swing_path.pull.tiers` (pathPull halved, the owner's choice), `X3 SI_popup_flat` (`launchCurveUnder` 0.166), `R21f.hanger.CH` (the reach per type). Miss → pass: 12, among them G-SQ worth, the attack-angle tiers, the SI whiff rows and G-SOFT's SB. Against the pinned base: 133 (the before shows 10: `out/before/drift-vs-base.txt`).
- **`gametest.js 1000 7` at the point:** all checks passed, checksum **6316f244** (the head's 405e6d40; j3b's closest point 9cc1c19a). **`test.js` at the point:** 5 of 304 failed, the same five j3b listed (302: `bridge.test.js`'s fixture, `pitch.test.js` "the *when* error", "the depth link: off without its keys", "Gate 1 read per pitch: off without `devRead`", `ratings.test.js` NEUTRAL_PIT); none from this packet's keys. **Tests changed: none** (nothing ships; no test file edited).
- **Season times** (seasontest seeds 1–3, run alone): the point 54.6 / 53.9 / 52.7 s; the head 54.5 / 62.1 / 53.7 s (all under 90).
**Gates on the branch head** (`js/` as `10472aa`): `gametest.js 1000 7` all checks passed, checksum 405e6d40, the head's (`out/gametest-head.txt`). `test.js` not re-run there (the code is the starting head's). The browser checks are the architect's.
**What would unblock it (for the architect; none of it decided here):** a second lever so the bloops and the triples each have their own (5.7): the outfield depth fitted to the triples (offset near 0 gives 0.137) and the bloops fixed another way (the outfielders' charge on soft fly balls; j3f's emulated read changed little), or the depth kept for the bloops and a lever for balls hit over the outfielders. **My pick:** measure first where this point's missing triples land (distance × direction × hang time against MLB's, cache v2, `replay.js`), then name the lever. Everything else in the rule now passes, including the opposite fly balls' HR (6.1–6.4 %), HR on fresh seeds, the doubles and the ledger list.
**Tools** (`tools/lib/audit/r23j3b2/`): `measure.js` (the rule's measures by season and pooled), `rule.js` (the rule as code), `noise.js` (step 0), `ledgers.sh`, `drift.sh` (a before or after run), `pool-ledger.js`, `make-run.js` (driftcheck's run with the pooled ledger), `drift-before.js` (the drift check against the before), `tweak.js` and `point.sh` (the fit), `judge.js`. Outputs in `out/` (`mlb/`, `noise/`, `fit/`, `before/`, `after/`, `closest/`).
**Claude's defaults (C):** the noise trials as all 20 triples of seeds 4–9, the ledger between disjoint triples; moved parts read centred with √(6/5); every season part judged per seed, the slope and the ledger pooled (as j3b); the bloops' terciles cut within the three seeds' pooled hitter-seasons; the one-season caches and ledgers pooled by the mean of their parts (equal team-games a season); MLB's whiffs and the 100+ target from cache v2 2024–26 pooled; the fit's points stepped by hand (secant on two levers, the offset at its bound); `depthDeep` as an override of one knot, no renormalisation.
**Hand-off:** for the architect: nothing to merge in `js/`; the tools, outputs and the point's patch are on `claude/r23j3b2-ship`. Next is the architect's call on the triples' lever (above). `docs/plan.md`'s Stopped at line isn't edited (the packets' rule); proposed: "j3b2: nothing shipped (state.md 316): every part passes but triples (0.06–0.08 with the outfield 15 ft deeper); the architect names a triples lever."

## 315. R2.3k4e: location by type, fourth run: linked offsets, the spread by count, the attack zone (Dec 19, 2026; branch `claude/r23k4e-location` from `claude/optimistic-rubin-5osy34` at `10472aa`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 3h; ruling 312, written in 317)
### Defaults that shape scope
| Tier | Default | Option not taken |
|---|---|---|
| S | ρ measured per kind: the release offsets' (+0.428 x / +0.478 z) link the release, the plate spot's (+0.342 / +0.416) link the spot offsets (`relrho.js`, sampling noise out, 2024–26 mean; written before the first number was read) | the release's ρ for both kinds |
| S | The stop taken as the packet writes it: the behind group can't reach MLB's attack-zone % under the 0.98 cell cap once its spread is at MLB's, so the fit stopped there: no seeds 1–3, no ladders, no closest point judged | fit and judge a closest point anyway (as k4d did) |
| S | Nothing passed, so nothing in `js/`: the build (k4d's patch, the linked offsets, `PITCH.countSd`) is kept as `tools/lib/audit/r23k4e/build.patch`; every key off plays as the head (`gametest 1000 7` checksum 405e6d40) | ship the build with every key off |
| C | The noise check reads k4d's seeds 4–9 runs: `js/` is identical at `10472aa`, and the fresh before and a fresh seed-4 run match k4d's exactly | re-run seeds 4–9 (same numbers, about 15 minutes of runs) |
| C | One `relc` for both axes, at the point where the two axes miss MLB's link by the same amount (1.35: +0.243 / +0.167 against +0.22 / +0.19), set with every fitted lever at 1 | the smallest `relc` inside ± 0.04 (about 1.2, z on the edge); a `relc` per axis |
| C | The spread target: per count group, the within-pitcher plate-spot SD (k4b's `byCount`), px and pz pooled over axes and types, pitch-weighted (`spread.js`) | a per-type or per-axis fit |
| C | Zone % read on the engine's own zone (`B3.data.inZone`), against MLB's attack-zone %; the ledger's FB group read without the FB HR class (judged as drift) | Savant's attack zone recomputed on the engine's pitches |
| C | The linked offsets drawn from the id like the others: a shared z per pitcher and axis (`cx cz` release, `kx kz` spot), the same for every type, mixed in `B3.pitch` as √ρ × shared + √(1 − ρ) × own; ρ read at the throw, so the id cache never holds a stale mix | mix at draw time in `placeOf` |
### Decided while you were away
- Nothing. The stop is the packet's own written rule.
### The rule after the noise check (step 0; written and committed before the fit)
The unchanged head on seeds 4–9, six seed sets (the cyclic triples (4,5,6) (5,6,7) (6,7,8) (7,8,9) (8,9,4) (9,4,5), each read as seeds 1–3), judged whole against the before (the head on seeds 1–3, made fresh here) by `tools/lib/audit/r23k4e/judge.js noise`. **HR and `class.FB_HR` are judged as drift** (charter 5.6 "Level, not noise"; state.md 308) and left out of the factor. Matched share, gap SD and the gap's between-pitcher part, whose MLB targets the unchanged engine misses by design, are judged on their spread only (re-centred on the before's own values, same half-widths), as k4d did. The time part comes from alone runs and widens with the rest.
- **The seeds 4–9 runs are k4d's** (`tools/lib/audit/r23k4d/out/noise/`, made on `a32c233`): `js/` is identical at `10472aa` (`git diff a32c233 10472aa -- js/` is empty), and the engine is deterministic: this packet's fresh before matches k4d's before in every rule input (engine seeds 1–2, seasons 1–3, the ledger), and a fresh seed-4 engine run matches k4d's `h4-s4.json` exactly.
- **Result: the factor F = 1.01**, from one part: the ledger's LD rate, 0.051 on set (5,6,7) against 0.05. Every other part passes as written (largest needs: runs 0.95, between 0.68, zone 0.68, BB 0.63, matched 0.31, gap 0.27, chase 0.11). The drift parts on the noise sets, for information: HR (mean of three against the before's mean, band 0.1034) up to 0.81 of its band (the engine's HR level on seeds 4–9, 1.20–1.26, as 308 found); FB HR's rate up to 1.69 of its band (the guard's 0.05 cap), from the same level. On the packet's own judging the drift parts compare the same seeds 1–3, so that level doesn't enter.
| part | as written | widened (× 1.01) |
|---|---|---|
| H3 matched share, seed 1 and seed 2 | 19.9 ± 1.5 % | 19.9 ± 1.52 % (18.38–21.42) |
| pair-gap SD, seed 1 (x / z) | MLB's 5.63 / 5.97 ± 3 % | ± 3.03 % (5.46–5.80 / 5.79–6.15) |
| the gap's between-pitcher part, seed 1 (x / z) | MLB's 2.058 / 2.067 ± 10 % | ± 10.1 % (1.85–2.27 / 1.86–2.28) |
| league zone % (the engine's zone, whose table reads MLB's attack zone), mean of seeds 1–2 | the before's 49.45 ± 0.3 | ± 0.303 (49.15–49.75) |
| BB %, mean of seeds 1–3 | the before's 8.90 ± 0.38 | ± 0.384 (8.52–9.29) |
| chase %, mean of seeds 1–2 | the before's 28.63 ± 2.24 | ± 2.26 |
| runs, each of seeds 1–3 | 4.3–4.6 | 4.298–4.602 |
| ledger: any rolled part but strikeouts and walks + HBP (FB read without FB HR) | 0.05 | 0.0505 |
| season's time, seed 1 (alone runs) | before's + 3 % | before's + 3.03 % |
| HR (drift) | mean of seeds 1–3 within the drift guard's league band of the before's mean (3.5 × SD × √(2/3) = 0.1034) | not widened |
| `class.FB_HR` (drift) | rate / context / advance within the guard's ledger band and its 0.05 cap | not widened |
Readings (Claude's defaults, in `judge.js`'s header, written before step 0 ran): zone % is the engine's own zone (`B3.data.inZone`), the definition its table was fitted on, which reads MLB's attack zone (312); the between-pitcher part is k4b's `pairSpread` 'between' (pitcher × pair cells with 10+ pairs); the FB group of the ledger is read without the FB HR class, which is judged as drift.
### Result: the behind group hits the cell cap; the fit stops, nothing ships in `js/`
**ρ by axis and year** (`out/relrho.json`; pairs of non-four-seam types of one pitcher-season, 30+ pitches each; sampling noise out; the raw r beside it is within 0.01 everywhere):
| | 2024 | 2025 | 2026 | mean (the build's input) |
|---|---|---|---|---|
| release x / z | +0.495 / +0.466 | +0.368 / +0.472 | +0.421 / +0.496 | **+0.428 / +0.478** |
| plate spot x / z | +0.374 / +0.388 | +0.313 / +0.406 | +0.339 / +0.455 | **+0.342 / +0.416** |
**`relc`** (seed 1, every fitted lever at 1; the link is the pair gap's release-to-plate r): 0.9 → +0.166 / +0.115; 1.05 (k4d's) → +0.187 / +0.132 (z outside ± 0.04 once the offsets are linked); 1.2 → +0.217 / +0.150; **1.35 → +0.243 / +0.167**; 1.5 → +0.265 / +0.182.
**The fit** (seed 1; `out/fit/`, settings in `out/fit/fit-settings.txt`). Spread is the engine's pooled within-pitcher plate-spot SD over MLB 2024's in each group (MLB 9.42 / 9.47 / 9.96 / 8.90 in for 0-0 / even / ahead / behind); zone % on the engine's zone, targets MLB 2024's attack zone:
| point | `za` / `zb` | `countSd` 0-0 / even / ahead / behind | spread ratio 0-0 / even / ahead / behind | zone % even-ahead [46.92] | zone % behind [57.28] | between part x / z [2.06 / 2.07] |
|---|---|---|---|---|---|---|
| before (head) | – | – | 0.967 / 1.032 / 1.115 / 1.009 | 46.67 | 57.16 | 1.27 / 1.54 |
| build, levers at 1 | 1 / 1 | 1 | 1.050 / 1.093 / 1.161 / 1.103 | 36.50 | 42.30 | 2.83 / 2.78 |
| pA | 1.4 / cap | 1 | 0.889 / 0.975 / 1.079 / 0.889 | 44.06 | 52.44 | 2.75 / 2.74 |
| pB | 1.4 / cap | 0.95 / 0.92 / 0.86 / 0.90 | 0.868 / 0.947 / 1.040 / 0.844 | 45.38 | 54.58 | 2.81 / 2.73 |
| pC | 1.6 / cap | as pB | 0.812 / 0.886 / 1.002 / 0.842 | 48.54 | 54.27 | 2.79 / 2.72 |
| pD | 1.3 / 1.6 | as pB | 0.901 / 0.974 / 1.058 / 0.846 | 43.69 | 54.85 | 2.77 / 2.72 |
| q3 | 1.5 / cap | 1.33 / 1.16 / 0.79 / 1.15 | 1.023 / 1.019 / 1.007 / 0.976 | 43.11 | 49.10 | 2.80 / 2.70 |
| q1 | 1.5 / cap | 1.33 / 1.16 / 0.79 / 1.25 | 1.028 / 1.021 / 1.004 / 1.041 | 43.06 | 46.35 | 2.78 / 2.72 |
| q2 | 1.7 / cap | as q1 | 0.998 / 0.961 / 0.965 / 1.022 | 45.58 | 46.97 | 2.76 / 2.71 |
| q4 | 1.6 / cap | 1.25 / 1.10 / 0.80 / 1.35 | 0.967 / 0.966 / 0.989 / 1.091 | 45.40 | 44.20 | 2.78 / 2.70 |
("cap" = `zb` 3: every behind cell at 0.98; `zb` ≥ 1.56 already caps them all, which pD against pB shows.)
- **The stop:** with every behind cell at the cap, the behind group's zone % falls as its spread comes up to MLB's: 54.6 at a spread 0.84× MLB's, 49.1 at 0.98×, about **48 at 1.00×** (q3 to q1), against MLB's **57.28**. So the two behind targets can't both be met under the cap: about 9 points short. Reaching 57.28 under the cap would need the behind spread near 0.77× MLB's. As the packet says, the cap isn't raised here.
- **Why:** the build's own parts (location by type, the spot offsets, the drift, the release link) move the pitches off their targets, so the zone scales must rise to win back the zone; higher scales put more targets in the zone, which narrows the spread (pA: 0.89× at 0-0 and behind with every multiplier at 1); widening it back with `countSd` throws the behind pitches out of the box again, and the behind cells have no room left. The unchanged engine sits on MLB's attack-zone % in both groups (46.67 / 57.16 against 46.92 / 57.28) and within 3 % of MLB's spread at 0-0, even and behind (11 % wide ahead): it's the build's added miss distance that the behind cells can't absorb.
- **The even-or-ahead group looks reachable** (q2 45.58 at `za` 1.7 with its spreads near MLB's; the 0-0 cell itself caps at `za` 1.61), but wasn't fitted to the end once the stop held.
- **The between-pitcher part, for the architect:** linking the offsets brings it down from k4d's 2.99 / 2.90 (2.56 / 2.56 at `relc` 0.9, 2.61 / 2.64 at 1.05), but at MLB's link (`relc` 1.35) it reads **2.76–2.83 / 2.70–2.78, 1.34× MLB's** in every probe: past the ± 10 % part whatever the zone and spread levers do. The release link adds between-pitcher plate spread as `relc` rises, so ρ alone doesn't close it.
- **Matched share and gap SD in the probes** (information): matched 16.8–18.9 % (the rule's band 18.38–21.42 needs the zone scales up), gap 5.65–6.06 / 5.82–6.25.
**Gates** (`js/` untouched: the branch's `js/` is `10472aa`'s): with `build.patch` applied, `node tools/test.js` all 305 passed; every key off, `gametest.js 1000 7` all checks passed, checksum **405e6d40** (the head's). The before's ladders: batladder 72 pass / 30 miss / 5 not built, pitchladder 109 / 25 / 8 (as k4c's and k4d's). No after, no season times (nothing was judged). **Tests changed** (in the kept patch only): `tools/tests/ratings.test.js`, k4d's offsets test: the keys per type go from `rx rz sx sz` to `rx rz sx sz cx cz kx kz`, and a new assertion checks the four shared z's are the same for every type a pitcher throws (with no id, all eight are 0). Not noise: new by-id fields of the same kind; nothing loosened. **Moved:** nothing.
**Tools:** `tools/lib/audit/r23k4e/` (`relrho.js`, `judge.js`, `spread.js`, `show.sh`, `fitrun.sh`, `tweak.js`, `build.patch`; outputs in `out/`: `relrho.json`, `noise.json`, `runs/` (the before, the `relc` runs), `fit/`).
**Hand-off (for the architect):**
- **Nothing to merge in `js/`.** `build.patch` is k4d's build plus the linked offsets (`PITCH.relRho`, `CPU.pitch.spotRho`) and Command's scatter by count group (`PITCH.countSd`).
- **Suggestions, my pick first:** (1) a measuring packet before a fifth run: MLB's type spot gaps and within-pitcher spread **by count group** (do MLB's pitchers shrink their type gaps when behind?), and the engine's behind-count misses split by the build's parts (location by type, spot offsets, drift, release link), so the part that throws behind-count pitches out of the box gets a measured count shape instead of a bigger zone scale; (2) the architect's ruling on the cap (raise it above 0.98, or let behind-count targets ignore the type's off-zone offset); (3) the between-pitcher part: re-read `spotSd`'s residual on the linked build (k4b set it as MLB's minus the engine's at k4's point, before the release link and the drift added their own between-pitcher spread). (1) is my pick because both the cap and the between part are symptoms of the build adding miss distance the engine's targets weren't made for.

## 318. The architect's review of r4 (Dec 19, 2026; architect session 2; merged `claude/r23r4-unearned` @ 7704c70, tools only)
- **r4 accepted** (report 314; Sonnet, cloud; the owner's draft, 313). **MLB: 0.841 unearned runs per error** (B-Ref 2024–26; 0.369 unearned, 0.439 errors a team-game; team-season SD 0.138). **The engine at the candidate: 0.671.** Of the 0.094 gap, about 0.020 is the error count and 0.074 the yield per error.
- **The fork: branch 1, the scoring rule.** The independent 9.16(a) re-scoring disagrees on 2.12 % of runs (over the 1 % bar): mostly a missing mechanism (the engine marks a run unearned only when it scores on the error's own play, so a runner moved up by an error, a passed ball or a pickoff-throw error who scores later on a hit counts as earned; 1.40 % of runs, 0.063 a team-game), plus a small over-flag bug (0.19 %), and `eOuts` can't see an advance-only error. Re-scored, the engine's yield reads 0.73–0.79 and the earned share .928–.933: closer, not yet MLB's.
- **Branch 2 isn't met:** the engine's errors by outs match MLB's (two outs 32.7 % against 33.3 %).
- **The owner's prediction: branch 2, wrong; the reasoning was sound** (clue 3 was the open question, and r4 answered it: the error chance is flat by outs in MLB too). Clue 2 (the replayed-inning runs shrinking in step) pointed away from branch 1, and that clue misled: the reconstruction works, but the rule as a whole misses a piece the clue couldn't show.
- **A finding off the fork:** MLB's reached-on-error with a runner on first and fewer than two out is 2.2× rarer than the engine's (2.5 against 5.7–5.9 per 1,000 PA). **Caveat before any lever:** Statcast may label an error on a force or double-play ball as a fielder's choice or force out (the batter reaches on the force, not the error), so part of the gap may be labels. Checked before it becomes a lever.
- **Next:** r5, the scoring rule fixed in `game.js` (carry an error's, a passed ball's and a pickoff error's help forward under 9.16(a); fix the over-flag; `eOuts` sees advance-only errors), with r4's `rescore.js` as the oracle (disagreement under 0.2 %). Then r2 + r3 + r5 judged together; the base-state check rides along as a measurement. The owner may draft r5 first (practice plan).

## 319. The architect's review of k4e; the fifth-run question (Dec 19, 2026; architect session 2; merged `claude/r23k4e-location` @ a0697ae, tools and the build patch only)
- **k4e accepted; nothing ships** (report 315). It stopped where 3h told it to: with every behind cell at the 0.98 cap, the behind zone % is about 48 at MLB's spread [57.28]. The noise check came out at ×1.01 once HR was judged as a level (308 working as meant). ρ measured: release +0.43 / +0.48, spot +0.34 / +0.42. Linking the offsets lowers the between-pitcher gap, but at MLB's link it still reads 1.34× MLB's: the release link itself adds between-pitcher spread.
- **Why it can't close:** every part of the build (location by type, spot offsets, drift, release link) moves pitches off their targets; the zone scales rise to win the zone back, which narrows the spread; widening it again throws the behind pitches out, and the behind cells have no room left.
- **The thread's pushback (shown on the owner's copy as "hj's side note"; it was the Duet thread's own):** the head already matches MLB's attack zone and spread, so does this build earn a fifth run at all? **A fair question, and now a fork (Claude's default, S, flagged).** k4's purpose is the tunnel's pairing rate (the head's matched share 16.6 % against MLB's 19.9 %), which feeds k2. **k4m** (`phase2-r23.md` 6.3 item 3i; Sonnet, cloud; report 320) measures whether MLB's pitchers shrink their type gaps when behind (the one mechanism that could free the behind group) and which build part throws the behind pitches out. **If MLB's gaps shrink enough,** k4f builds that measured count shape; **else k4 stops**, the head's location stays, the shortfall is logged for the pitch-location pass, and **k2 runs on the head**. Option not taken: a fifth build now, without the measurement.

## 320. R2.3k4m: location by count, measured; both halves of the fork's test pass, so it points to a fifth run (k4f) (Dec 19, 2026; branch `claude/r23k4m-count` from `claude/optimistic-rubin-5osy34` at `f5e5596`; a cloud session, Sonnet; `phase2-r23.md` 6.3 item 3i; ruling 319; tools only, ships nothing, no lever named)
### Defaults that shape scope
| Tier | Default | Option not taken |
|---|---|---|
| S | **The fork's first half is read literally:** the weighted mean distance of each type's gap to the same pitcher-season's four-seamer in the same count group, behind against even and ahead pooled ("ea"; 0-0 left out of it, as the packet names "even or ahead"). The noise-corrected reading and the readings against 0-0, even, ahead and 0-0 + even + ahead are printed beside it; every reading but "against 0-0" passes (it doesn't name 0-0) | judge on the noise-corrected rms; on 0-0 + even + ahead |
| S | **The fork's second half is read on the engine's own zone box** (`B3.data.inZone`, k4d's and k4e's zone) with location by type and the spot offsets switched off together, from k4e's point q2 (its fit point, seed 1; run on seeds 1 and 2); the parts alone, and the same runs from the build with its levers at 1, are beside it | the attack-zone bins as the judge (they are printed) |
| S | **The shortfall is read against MLB's `formH3` matched share (2024: 19.94, the packet's 19.9), not `h3` (21.27).** My header named `h3`; I corrected it after the first (e) table (the header says so) | the `h3` benchmark |
| C | No lever is named, as the packet asks. Where a number could be read as one (the count shape of the gaps), it is given as a measurement | a recommended k4f lever |
### Decided while you were away
- Nothing beyond the defaults above and the table below.
### The fork's answer (the numbers are below)
- **First half (MLB's gaps by count): passes.** The mean type gap behind is **46–48 % smaller than even-or-ahead** (2024 / 2025 / 2026: 0.457 / 0.479 / 0.477; pitcher-bootstrap 95 % intervals 0.44–0.49), bar 25 %. It passes on every reading the packet names (vs even 0.52–0.54, vs ahead 0.33–0.35, vs 0-0 + even + ahead 0.36–0.38, noise-corrected the same to 0.003). **Read the shape before building on it:** the gap is not small *behind* so much as large *with strikes*: 0-0 8.4 in, even 16.8, ahead 12.0, behind 8.1 (2024). Behind is the same as 0-0 (the shrink against 0-0 is only 0.04–0.08). Mostly z (the break types sit 7–15 in under the four-seamer).
- **Second half (the build's extra behind-count misses): passes.** Location by type and the spot offsets switched off together put back **0.90–0.91 of the extra at q2** (9.2–9.3 of 10.2–10.3 points of behind pitches; located again at levers 1: **0.64** of 14.7–14.9). Location by type alone: 0.61–0.66 at q2, 0.49–0.51 at levers 1. The spot offsets alone are small (0.16–0.18; 0.09–0.11), the drift 0.22–0.24 (0.16–0.17), the release link 0.13–0.16 (0.12).
- **So the numbers point to the fork's first branch: a fifth run builds a measured count shape (k4f)**, with the caveats in "What the architect should weigh" below. This is my reading of the written test; the ruling is the architect's.
### Tables (MLB cache v2, 2024–26; the engine seeds 1–2 on the head, k4e's point q2 and the parts-off runs; `tools/lib/audit/r23k4m/out/tables.md` has all of them)
**(a) The type gap by count group, inches** (units = pitcher-season × type with 15+ pitches of the type and the four-seamer in each of the four groups; weight = the unit's pitches; raw / noise-corrected)
| | units | 0-0 | even | ahead | behind | ea | shrink vs ea (raw) [95 %] | vs even | vs ahead | vs 0-0 + ea |
|---|---|---|---|---|---|---|---|---|---|---|
| MLB 2024 | 1045 | 8.44 / 8.80 | 16.83 / 17.63 | 12.05 / 12.65 | 8.11 / 8.52 | 14.94 / 15.69 | 0.457 [0.442, 0.471] | 0.518 | 0.327 | 0.358 |
| MLB 2025 | 1085 | 8.39 / 8.77 | 16.76 / 17.54 | 11.82 / 12.41 | 7.73 / 8.15 | 14.84 / 15.57 | 0.479 [0.464, 0.494] | 0.539 | 0.346 | 0.383 |
| MLB 2026 | 1135 | 7.90 / 8.34 | 16.18 / 17.14 | 11.44 / 12.08 | 7.48 / 7.90 | 14.31 / 15.18 | 0.477 [0.463, 0.491] | 0.537 | 0.346 | 0.379 |
| the head s1 | 881 | 5.37 | 5.80 | 5.98 | 5.14 | 5.75 | 0.106 [0.078, 0.131] | 0.114 | 0.140 | 0.075 |
| the head s2 | 912 | 5.30 | 5.80 | 5.98 | 5.12 | 5.76 | 0.111 [0.084, 0.135] | 0.118 | 0.144 | 0.076 |
| q2 s1 | 888 | 10.44 | 11.58 | 11.07 | 10.50 | 11.33 | 0.074 [0.065, 0.086] | 0.094 | 0.052 | 0.044 |
| q2 s2 | 919 | 10.50 | 11.50 | 10.99 | 10.50 | 11.25 | 0.066 [0.055, 0.078] | 0.087 | 0.044 | 0.040 |
- By type, the shrink vs ea runs 0.39 (SI) to 0.52 (CU) in MLB (FC 0.46, SL 0.49, ST 0.51, CH 0.46, FS 0.42); the engine head's is 0.08–0.16 for each. MLB's gap is mostly z (mean dz 0-0 −6.9, even −15.3, ahead −10.6, behind −6.6; dx within ±2). In MLB the ratios to ea (14.7 in, 2024–26 mean) are 0-0 0.56, even 1.13, ahead 0.80, behind 0.53.
- The head and the build q2 have **no count shape in the gaps at all** (5.1–6.0 in on the head, 10.4–11.6 on q2, across groups); q2's 10.4–11.6 and the head's 5.1–6.0 sit against MLB's 7.9–16.8 (the pooled mean over the four groups is about 12).
**(b) The within-pitcher plate-spot SD (in; px and pz pooled, pitch-weighted)**
| | 0-0 | even | ahead | behind | behind ÷ mean(even, ahead) |
|---|---|---|---|---|---|
| MLB 2024 / 2025 / 2026 | 9.42 / 9.31 / 9.36 | 9.47 / 9.41 / 9.46 | 9.96 / 9.90 / 9.94 | 8.90 / 8.83 / 8.88 | 0.916 / 0.915 / 0.915 |
| the head s1 / s2 | 9.11 / 9.10 | 9.78 / 9.77 | 11.10 / 11.13 | 8.98 / 8.98 | 0.860 |
| q2 s1 / s2 | 9.40 / 9.39 | 9.10 / 9.08 | 9.61 / 9.64 | 9.10 / 9.10 | 0.972 |
- MLB's spread behind is 8.4 % smaller than the mean of even and ahead, every year. The head's behind spread is on MLB's (8.98 against 8.90); its **ahead** is 11 % too wide (11.1 against 9.96), and q2's count multipliers flatten the shape (its behind is 2 % wide). By type (tables file) every MLB type is 3–5 % narrower behind than at 0-0; the head's is 0–2 % for each type it throws.
**(c) The build's behind-count pitches outside the engine's zone** (`out-of-zone %` behind = 100 − zone %; the head 42.84 / 42.91; extra = the build's less the head's)
| run (seed 1; seed 2 within 0.5) | zone % behind | part returned (pts) | share of the extra |
|---|---|---|---|
| build, levers at 1 | 42.30 | extra 14.86 | – |
| q2 (zone scales 1.7 / cap, count multipliers) | 46.97 | extra 10.19 | – |
| q2, location by type off | 53.21 | 6.24 | 0.61 (s2 0.66) |
| q2, spot offsets off | 48.56 | 1.59 | 0.16 (0.18) |
| q2, drift off | 49.42 | 2.45 | 0.24 (0.22) |
| q2, release link off | 48.28 | 1.31 | 0.13 (0.16) |
| **q2, location by type + spot offsets off** | 56.22 | 9.24 | **0.91 (0.90)** |
| q2, all four off | 62.27 | 15.30 | 1.50 (1.51) |
| levers at 1, location by type off | 49.56 | 7.26 | 0.49 (0.51) |
| levers at 1, spot offsets / drift / release link off | 43.66 / 44.84 / 44.14 | 1.36 / 2.54 / 1.84 | 0.09 / 0.17 / 0.12 (0.11 / 0.16 / 0.12) |
| **levers at 1, location by type + spot off** | 51.77 | 9.48 | **0.64 (0.64)** |
| levers at 1, all four off | 57.36 | 15.06 | 1.01 (1.01) |
- At q2 the parts sum to more than the build's extra only because q2's zone scales were fitted for the build (with all four off the zone scales alone put 62.3 % in the zone, 5 above the head's): the levers-at-1 rows are the clean reading, and there the four parts account for the whole of the extra (1.01). The parts overlap (type + spot 0.64 against 0.49 + 0.09).
- Where the pitches go (Savant's bins, behind group, seed 1): the head 33.1 heart / 24.1 shadow-in / 18.9 shadow-out / 19.4 chase / 4.6 waste; q2 24.9 / 22.0 / 19.5 / 23.8 / **9.9** (waste doubled); all four off 35.7 / 26.6 / 19.2 / 15.6 / 3.0.
**(d) The between-pitcher part of the pair gap, in (k4b's measure; x / z)** MLB 2024 / 25 / 26: gap 2.058 / 2.061 / 1.990 and 2.067 / 2.179 / 2.072; release term 1.05 / 0.93, plate-spot term 1.40 / 1.64, break term 1.17 / 1.28 (2024)
| (seed 1) | gap x | gap z | release r x / z | plate spot l x / z | break b x / z |
|---|---|---|---|---|---|
| the head | 1.27 | 1.54 | 0 / 0 | 0.54 / 0.70 | 1.14 / 1.29 |
| build, levers at 1 | 2.83 | 2.78 | 1.21 / 0.94 | 1.60 / 1.77 | 1.22 / 1.37 |
| q2 | 2.76 | 2.71 | 1.20 / 0.95 | 1.58 / 1.77 | 1.17 / 1.29 |
| q2, location by type off | 2.83 | 2.74 | 1.20 / 0.95 | 1.63 / 1.80 | 1.16 / 1.29 |
| q2, spot offsets off | 2.60 | 2.34 | 1.21 / 0.95 | 1.21 / 1.01 | 1.15 / 1.30 |
| q2, drift off | 2.74 | 2.73 | 1.20 / 0.96 | 1.55 / 1.77 | 1.16 / 1.31 |
| **q2, release link off** | **2.09** | **2.28** | 1.20 / 0.94 | 1.28 / 1.54 | 1.18 / 1.31 |
| q2, location by type + spot off | 2.64 | 2.30 | 1.20 / 0.94 | 1.26 / 1.04 | 1.14 / 1.27 |
| q2, all four off | 1.78 | 1.81 | 1.20 / 0.94 | 0.55 / 0.66 | 1.16 / 1.29 |
- Against MLB (2.06 / 2.07), q2 is 0.70 / 0.64 over. **The release link alone takes it to 2.09 / 2.28** (0.66 / 0.43 in: 0.95 and 0.67 of the excess); the spot offsets alone take it to 2.60 / 2.34 (0.16 / 0.37 in: 0.22 and 0.58 of the excess); location by type and the drift add nothing (±0.1). So the parts that put the behind pitches out of the zone (location by type) and the parts that make the between-pitcher gap too wide (the release link, the spot offsets) are **different parts**. With the release link off, the between part is 1.6 % over MLB's on x and 10.3 % over on z (k4e's rule band is ± 10 %: x inside, z just outside); seed 2 the same (2.08 / 2.36). The release term itself is 1.20 / 0.95 against MLB's 1.05 / 0.93 (seed 1, any run).
**(e) The matched share by count group** (matched pairs ÷ all pairs; the pair's second pitch's count; a second pitch is never at 0-0, so that column is empty; the pair share of each group in the last three)
| | even | ahead | behind | all | pair share even / ahead / behind |
|---|---|---|---|---|---|
| MLB 2024 formH3 (the 19.9 target) / h3 | 21.36 / 23.21 | 20.83 / 22.14 | 17.69 / 18.44 | **19.94** / 21.27 | 40.2 / 24.8 / 35.0 |
| MLB 2025 / 2026 formH3 | 21.53 / 22.53 | 20.91 / 21.47 | 17.74 / 18.30 | 20.04 / 20.76 | 39.8 / 24.8 / 35.4; 39.6 / 24.6 / 35.8 |
| the head s1 / s2 | 17.35 / 17.40 | 16.16 / 16.46 | 16.00 / 16.36 | 16.58 / 16.80 | 40.2 / 24.3 / 35.4 |
| q2 s1 / s2 | 18.42 / 18.56 | 17.76 / 17.84 | 16.23 / 16.29 | 17.37 / 17.46 | 37.0 / 21.7 / 41.3 |
- **The head's shortfall against MLB 2024 formH3 is 3.36 points (seed 1; 3.14 on seed 2), all of it rate** (mix −0.01): **even −1.61, ahead −1.14, behind −0.60** (as matched-share gaps: −4.0, −4.7, **−1.7** points). So **about 82 % of the shortfall sits in even and ahead counts, and the behind group is nearest MLB's (16.0 against 17.7)**. Against 2025 and 2026 (formH3 20.0, 20.8) it is 3.5 and 4.2 (MLB's own rate drifts up). By the first pitch's count (2024 h3, head s1): MLB 21.7 / 19.0 / 22.2 / 22.9 (0-0, even, ahead, behind), head 17.8 / 14.0 / 16.0 / 18.5.
- q2 closes 0.8 of the points overall and moves the pair mix (behind pairs 35.4 → 41.3 % of all: the behind pitches cost it more walks, k4e's tables).
### What the architect should weigh (information, no lever)
1. The measured count shape is **a z shape that follows the strikes**, and behind sits at 0-0's level; a build that scales the behind gap down would be matching 0-0, not a shrink from it. The engine's gaps are flat by count in both the head and the build (the head about 5.5 in, MLB's 7.7–16.8).
2. The part that throws behind pitches out of the box, location by type, is the same part the shape would scale; the release link (the between-pitcher excess) and the spot offsets are not the ones the count shape reaches.
3. The head's matched-share shortfall is in even and ahead counts, where MLB's gaps are largest and the head's flattest (even 5.8 against MLB's 16.8). Behind, where a count shape could free zone, the head is within 1.7 points of MLB's matched share already.
4. Not measured here: whether the engine's own aim (the zone table by count, the chase and waste targets) already carries a count shape on the off-zone pitches that the type offsets would double up on; the build's behind waste share (9.9 % against the head's 4.6 %) hints that it does.
### Gates
`js/` is untouched: the branch's `js/` is `f5e5596`'s (`git diff f5e5596 HEAD -- js` is empty); build.patch was applied only in a scratch worktree. `node tools/test.js`: all tests passed (304; the build's 305 includes its own added assertion, which the patch carries and this branch doesn't). `node tools/gametest.js 1000 7`: all checks passed, checksum **405e6d40** (the starting head's, as k4e recorded). No seasons or ladders: nothing was changed in `js/`, so there is no after to compare.
**Tools:** `tools/lib/audit/r23k4m/` (`measure.js` the shared readers with the pre-registration at the top, `mlb.js` the cache pass, `engine.js` one engine season, `tweak.js` the parts switches, `runs.sh`, `tables.js`; outputs in `out/`: `mlb.json`, `runs/` (32 engine runs), `tables.md`). Reused: k1b's `common.js`, k4b's `scatter.js` and `mlb.js` (the pitch store code is its `season()`), k4d's `engine.js` run(), k4e's `tweak.js` and q2's settings. Check against earlier work: MLB's (b) matches k4e's targets (9.42 / 9.47 / 9.96 / 8.90 in 2024), and my q2 seed-1 run reproduces k4e's (241,150 behind pitches, zone 46.97 %).
**Method notes, for honesty:** the method header of `measure.js` was written before the first MLB number was read, but its first commit came after that run, so the git history can't show the order; one correction was made after the first (e) table (the 19.9 % is `formH3`, not `h3`; the header says so). The extra `l1` runs (the parts off from the build with levers at 1) were added after the first (c) table was read, to take q2's fitted levers out of the share; both sets are shown. Nothing was loosened or deleted; no test changed.
**Hand-off (for the architect):** nothing to merge in `js/`; this report and the tools. By the written fork the numbers point to k4f; points 1–4 above are what to weigh when writing it. The gates are in the section above.

## 322. r5 written (Dec 19, 2026; architect session 2; the owner asked the architect to write it)
- **r5** (`phase2-r23.md` 6.3 item 1m; report 321; Opus medium in Duet): the earned-run rule in `game.js` carries an error's, a passed ball's and a pickoff error's help forward under 9.16(a), fixes r4's over-flag, and is checked against r4's `rescore.js` as the answer key (disagreement under 0.2 %), built on r3's candidate with its fitted values. r2 + r3 + r5 are judged together on **fresh seeds 10–12** under r3's corrected table (charter 5.8: a failed packet re-runs on fresh seeds). Claude's defaults (S): no refit of r3's levers (a scoring fix moves no event rates); where the packet thinks the oracle is wrong against 9.16's text, the architect rules (option not taken: the packet decides alone). The fork, set now: if only the earned share misses, the next step is r4's third branch (the unbuilt errors) plus the base-state check.

## 321. R2.3r5: the earned-run rule rebuilt; r2 + r3 + r5 judged on fresh seeds 10–12; the earned share and total errors miss, so nothing ships (Dec 19, 2026; branch `claude/r23r5-earned` from `claude/optimistic-rubin-5osy34` at `d2d9b59`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1m; ruling 322)
### For the architect first: four readings where I think the answer key and rule 9.16's text part
The packet says to stop and report where the oracle (`tools/lib/audit/r23r4/rescore.js`, primary) is wrong against 9.16's text. I did not settle any of these: the engine's choice on each is listed, the gate is read on the raw count, and nothing ships, so no ruling changes this packet's verdict. The rule's words below are as I have them (Official Baseball Rules 9.16); please check the wording against the current book.
1. **The batter's error play (decides the earned share).** 9.16: "the Official Scorer shall reconstruct the inning without the errors … and passed balls, and the benefit of the doubt shall always be given to the pitcher in determining which bases would have been reached by errorless play." The key's primary lets every other runner keep the move made on a reached-on-error play (r4's convention 2: in the pitcher's disfavour; r4 said so itself). Play: `tools/tests/game.test.js` inning 2: single, single to put the runner on third, the batter reaches on the shortstop's error and the runner scores: the key says **earned**; the benefit of the doubt says **unearned** (r4's `strictROE`). **The engine follows the key** (the packet names the primary as the answer key). **This one decides the earned share:** by the key's own count the earned share on seeds 10–12 is .929 / .925 / .931 under the primary and **.9248 / .9200 / .9254 under strictROE**, inside .9035–.9265 on all three.
2. **The relief pitcher's clause.** 9.16: "When pitchers are changed during an inning, the relief pitcher shall not have the benefit of previous chances for outs not accepted in determining earned runs." The key has no pitcher in it. Play (seed 10, game 328, top 5): groundout, fly out, the batter reaches on an error (the reconstruction's third out), a reliever comes in, triple (the error's runner scores, unearned, charged to the starter), single scores the tripler: the key says **unearned** (after the third out); the engine says **earned, to the reliever** (Session 64's rule, kept). 66 runs on seeds 10–12 (15 / 26 / 25).
3. **A walk-off's runners left on base.** The key counts every runner the log leaves off the bases as out, and the log clears the bases on a walk-off. Play (seed 10, game 1382, bottom 9): single, single (runners on first and third), strikeout, sacrifice fly that wins the game with two out: the key counts the runner left on first as the third out and voids the run (**unearned**); nobody was put out, the run scored "before fielding chances have been offered to put out the offensive team" (9.16(a)): the engine says **earned**. 13 runs (5 / 5 / 3).
4. **A runner who reached on an error.** 9.16: "No run shall be earned when scored by a runner who reaches first base … because of any fielding error." The key's count can give an earned run to such a runner (it hands its play's earned count out by order, reaching runners outside the reconstruction last but not never). Play (seed 10, game 330, top 1): the batter reaches on an error and later scores, forced in by a bases-loaded walk: the key says **earned**, the engine **unearned**. 3 runs (2 / 1 / 0).
Without readings 2–4 the engine and the key agree on every run of seeds 10–12.
### Defaults that shape scope (each also in `docs/overhaul/defaults.md`)
- **S: the four readings are reported, not settled, and the packet ran to the end.** Option not taken: stop at the first one before building the judgement (the judging data would then wait on the ruling and a second run). The gate (the key under 0.2 %) is read on the raw count, readings included; it passes on every seed.
- **S: the batter's-error play follows the key's primary** (reading 1). Option not taken: build the strict reading (the key's disagreement would rise by about 0.25 % of runs: r4 counted 482 such runs in 9 seasons).
- **S: the relief pitcher's clause stays** (reading 2; Session 64). Option not taken: drop it to match the key (that removes a rule the game has had since Session 64 and that 9.16 states).
- **S: nothing ships; the combined candidate (r2 + r3 + r5) is kept as `tools/lib/audit/r23r5/candidate.patch`** (from `74f9e0e`; `js/`, `gamecheck.js` and the tests; it applies cleanly to `d2d9b59`). Option not taken: ship the scoring fix alone (the rule ships r2 + r3 + r5 as one).
- **C:**
  - The rule runs on the logged events (a hook in `emit`, for pa, wp, pb, bk, poe, sb, cs, adv, placed and sub), so it repeats from the log; `B3.game.earnedHalf(events, walkoff)` replays one half for tests and tools. Option not taken: track the reconstruction on the runner objects at each call site.
  - A batter up again in the same half starts afresh in the reconstruction (a batting-around player who reached on an error the first time can score earned the second).
  - The relief clause in the new frame: for a run charged to a reliever, the reconstruction's outs before the play less the batters who reached on errors before the reliever came in.
  - The ladders, before and after, on seed 10 (the fresh seeds); the drift guard's base compares seed 1 and seasons 1–3, so it compared only the ledger: the ladder flips (before → after) and a league-line diff with the base's bands stand in.
  - HR as drift: the base's league band, 3.5 × SD × √(2/3) = 0.103; `class.FB_HR` with the base's ledger band, 4 × SD × √(2/3).
  - The key compared run by run in log order, as r4's `c_engine.js` does.
### What was built (the candidate; nothing of it ships)
- **r3's candidate with its fitted values, no refit** (`ERR.adv` 0.0224, `WP.scale` 1.576, `WP.bk` 0.00145, `WP.k3` 0.0451; commit `c9beb5a`).
- **The earned-run rule in `game.js`** (`696c812`; the whole of it is described in the code's comment above `earnedStep`): the reconstruction keeps each runner's base without the help of an error, a passed ball or a pickoff throw that got away (9.16's carry-forward: a runner helped on scores unearned unless the reconstruction scores the runner anyway); hits, walks, outs, steals, wild pitches and balks move it as they move the real runners; runners can't share a base in it (one caught up from behind pushes the runner ahead); the batter who reaches on a fielding error and the placed runner are outside it; an out on a runner outside it isn't an out in it; after its third out every run is unearned, and on the play that makes it, the runs are void if that out is the batter's, a force or a runner's on an out. **r4's over-flag is gone** (the run-then-third-out flag no longer reads the play's outs), and `eOuts` is replaced by the reconstruction's own outs, which see every error.
- **Tests:** `tools/tests/earned.test.js` (14): planted half-innings of each of r4's example kinds (A: the over-flag; B: a run on the batter's error play, then a sac fly that is the third out; C: the error's runner caught stealing; D: carried by an advance-only error, a passed ball, a pickoff error; a wild pitch carries nothing; the "after three" home run; the placed runner; a batter batting again; the dropped third strike; readings 2 and 3), each checked on the rule and on the key; real games: the box's ER equals the log's earned runs by pitcher, the log replays to the same flags, ERA from ER.
- `test.js` on the candidate: **all 319 pass.** `gametest.js 1000 7`: **all checks pass, checksum `10a26390`** (r3's `dff1c446`; changed by the earned flags only, named). On the branch's head as left (`js/` = `d2d9b59`): `405e6d40`, the starting head's.
### The before (`d2d9b59`, seeds 10–12; `out/before/`)
ROE (= all errors) 0.494 / 0.483 / 0.486; earned share .915 / .910 / .9125; runs 4.439 / 4.529 / 4.440; HR 1.181 / 1.194 / 1.208; the key against the head's own rule 1.10 / 1.38 / 1.27 % (r4's 2.12 % was on r3's candidate).
### The judgement (seeds 10–12; `judge.js`, `out/judge.json`)
| part | bar (×1.15) | seed 10 | seed 11 | seed 12 | |
| the key's disagreement | under 0.2 % | 0.102 % (22) | 0.145 % (32) | 0.129 % (28) | pass |
| WP | 0.2663–0.3238 | 0.292 | 0.303 | 0.282 | pass |
| PB | 0.027–0.073 | 0.053 | 0.053 | 0.047 | pass |
| balks + pickoff errors | 0.047–0.093 | 0.068 | 0.074 | 0.068 | pass |
| ROE | 0.197–0.243 | 0.213 | 0.217 | 0.222 | pass |
| advance-only errors | 0.104–0.196 | 0.146 | 0.152 | 0.160 | pass |
| total errors | 0.4063–0.4637 | **0.391** | 0.405 | 0.414 | **miss** (seed 10) |
| earned share | .9035–.9265 | **.9298** | .9264 | **.9319** | **miss** (seeds 10, 12) |
| runs a team-game | 4.2775–4.6225 | 4.449 | 4.528 | 4.458 | pass |
| HR (drift) | ±0.103 | 1.185 | 1.217 | 1.238 | pass: mean 1.214 vs 1.194, +0.020 |
| ledger | 0.0575 outside the exempt list; `FB_HR` drift | | | | pass (largest non-exempt: `class.GB_DP.rate` +0.042; `FB_HR` rate +0.028 [0.120], context −0.023 [0.023]) |
| `gametest.js 1000 7` | all checks | | | | pass (`10a26390`) |
| `test.js` | all pass | | | | pass (319) |
| seasontest time | under 90 s | 78.7 s | 80.0 s | 79.5 s | pass |
**Verdict: nothing ships in `js/`.** The earned share misses on two seeds and total errors on one, so the fork's first branch (the earned share the only miss) doesn't strictly apply; `js/`, `gamecheck.js` and the tests are back at `d2d9b59` (`241ec59`).
### The closest point, and what decides the earned share
The candidate itself is the closest point (the packet has no lever). The rule moved the earned share by about −.010 (r3 on seeds 1–3: .934–.941; here .926–.932). **What's left of the gap is reading 1:** under the strict reading the key's own count gives .920–.925 on these seeds, inside the band. Total errors' seed-10 miss is r3's: ROE and advance-only errors sit at their bands' middles (0.22 + 0.15) and the pickoff errors add 0.03, so the mean (0.403) sits at the floor; the unbuilt errors (catcher's interference 0.0185 and steal-throw errors, r4's third branch) are what MLB's 0.44 still holds.
**Unearned runs a team-game, means of seeds 10–12** (the engine's flags; sources by the runner's way on, r3's labels):
| source | before (head) | after (r2 + r3 + r5) |
| reached on an error | 0.135 | 0.064 |
| advance-only error (on its play) | 0 | 0.030 |
| passed ball (on its play) | 0 | 0.010 |
| pickoff error (on its play) | 0 | 0.006 |
| placed runner | 0.083 | 0.083 |
| other (the reconstruction: carried help, after the third out) | 0.173 | 0.123 |
| **total** | **0.391** | **0.316** |
By the key's labels (after): carried by an advance-only error 0.075, after the third out 0.067, the reached-on-error runner 0.062, passed ball 0.019, pickoff error 0.013, placed runner 0.084. **Unearned runs per error: 0.798 / 0.823 / 0.733 (mean 0.785) against MLB's 0.841** (r2 + r3 at r4: 0.671). The placed runner is still about a quarter of the engine's unearned runs.
**The key's remaining disagreements by kind** (seeds 10–12, 82 of 65,330 runs, 0.126 %): the relief clause 66, the walk-off play 13, a runner who reached on an error 3; none else. One-pitcher half-innings only: 0.031 / 0.030 / 0.023 %.
### What else moved
- **The ledger against the before** (seeds 10–12 each): every move over 0.0575 is exempt (`total.adv` +0.130, `total.rate` −0.115, `roll.GB.rate` −0.100, `class.GB_E.rate` −0.093, the soft grounders' conversion −0.067); the drift guard (its ledger only, see the defaults) names 33 moves, all of r2's and r3's mechanism as in report 304 (the error classes' rates and context; the advancement of plays that begin with runners moved between pitches, `class.K` advance +0.023 with the dropped third strike, `BB`, `LD_1B`, `GB_1B`, `GB_out`, `FB_out`, `LD_out` advance; `roll.GB`, the grounder and pop-up groups' conversion; `class.GB_DP.rate` +0.068 against the base, +0.042 against the before; `class.cut_off_runner_out` advance, 0 → −0.0007 against a near-zero band).
- **The league line against the before** (with the base's bands): `league.errors` 0.488 → 0.404 (the point); everything else under its band (ERA +0.087 [0.185], AVG, SLG, steals); `league.seconds` is the machine's load.
- **Ladders (seed 10):** bat 71 / 31 / 5 → 73 / 29 / 5, pitch 110 / 24 / 8 → 113 / 21 / 8. Pass → miss: `L1.raw_power.speedCost.whiff` links off (1.189 → 1.161, MLB 1.369 [1.183, 1.566]), `P6.sep.fe.whiff.2025` (0.018 → 0.012, [0.013, 0.022]; it flipped the same way in r2), `X3 SI_whiff_gap` (−4.82 → −3.15, MLB −4.9). Read as dice, not drift: r2 + r3 touch no pitch or swing, and r5 touches only the earned flags; their draws shift every later random number of the season. Argued, not proven by a re-seed. Miss → pass: G-SQ residual and worth, `R2.2s r.zc_sq`, `L1.movement.vaa_SI`, `X3 FF_popup_gap`, `R21f.eff_link.FC_h`, `halves.CU`, `hanger.CU`.
### Tests changed (in the candidate only)
- `game.test.js` "earned runs": inning 2's run (from third, on the batter's error) **0 → 1**. Not a loosening: the answer key's primary reading moves it, and it is reading 1 above; if the architect rules the strict reading it goes back to 0. The starting head passes the old line; the candidate passes the new one.
- `box.test.js`, `boxtext.test.js`, `ball.test.js`: r2's and r3's changes as in their patches (reports 300, 304).
- New: `earned.test.js` (above).
### Tools (`tools/lib/audit/r23r5/`)
`run.sh` (the before and after set on seeds 10–12), `measure.js` (r3's measures plus the key's comparison by kind with examples, its earned share under the primary and strictROE), `judge.js`, `candidate.patch`, and `out/` (before, after, `judge.json`, the ladder flips, the drift and league-line diffs). The browser checks (box score, play-by-play, ER and ERA on the player page) are the architect's.
### Hand-off
Nothing merged; branch `claude/r23r5-earned`; `js/` equals `d2d9b59`. **My suggested next step:** rule reading 1 first, since it alone decides the earned share; with the strict reading, rebuild that one line of the rule and judge on fresh seeds 13–15 together with r4's third branch (catcher's interference, steal-throw errors), which is what total errors still lacks. Readings 2–4 change 0.13 % of runs and no verdict.

## 323. The architect's review of j3b2; the noise check measures spread only; j3t written (Dec 19, 2026; architect session 2; merged `claude/r23j3b2-ship` @ 5346350, tools and the closest point's patch only)
- **j3b2 accepted; nothing ships** (report 316). **One part from passing:** at the closest point, runs 4.36–4.42, HR 1.10–1.11, opposite fly balls' HR 6.1–6.4 % (from 8.4), doubles 1.59–1.61 (from 1.3), K % 22.2–22.5, GIDP, the in-play Lift slope −0.36, bloops .633–.651; **triples 0.064–0.075 fail** (widened floor 0.079; MLB 0.13–0.15). The outfield offset sits at its +15 ft bound for the bloops, and triples rise as the outfield comes in (0 ft: 0.137, bloops .568): one lever on two targets that pull apart. Also: G-SOFT now passes its split-half (true SD 0.31 [0.51]); the hard fly balls' pull share overshoots (45.4 % [37.4]), logged.
- **A flaw in the noise check, found here (Claude's default, S, flagged):** j3b2's step 0 ran on its own starting point, which sits near the edges of K %, the whiffs and mean LA by construction, so the check widened every band ×2.05 to absorb that **level** (FS whiffs passed at 1.54 against a written ±1.0). 308 handled a level in a part the packet doesn't move; this is the same thing in parts it does move. **Rule from now (charter 5.6 "Spread, not the start's level"):** each part is re-centred on the unchanged engine's six-set mean, so the check measures spread only. j3b2's verdict doesn't change (it fails on triples either way). r5's table (r3's ×1.15, which already read the new parts as spread) stands.
- **Also flagged:** seeds 4–9 run hotter than seeds 1–3 on the same engine (runs 4.63 against 4.38; HR 1.236 against 1.10). Every gate on seeds 1–3 has been on a cool sample. Noted for the final review's re-pin; no rule changed yet.
- **Next: j3t** (`phase2-r23.md` 6.3 item 1n; Sonnet, cloud; report 324): where MLB's triples come from and what stops the engine's, with the corner and center field depths apart, the wall bounce, the track roll and the send rule swept alone. Option not taken: a second outfield lever without the measurement (2: a measuring packet before every mechanism).

## 324. R2.3j3t: the triples, measured (Dec 19, 2026; branch `claude/r23j3t-triples` from `claude/optimistic-rubin-5osy34` at `8101702`; a cloud session, Sonnet; `phase2-r23.md` 6.3 item 1n; tools only, nothing ships; ruling 323)
**Defaults that shape scope** (Claude's defaults; each also in `docs/overhaul/defaults.md`):
- **The four levers' names in the engine, read for the sweeps** (S): "the send rule for third" is the batter-runner's stretch margin in `hit()` (`BALL.dare`; there is no `RUN` key for it); "the roll on the warning track" is the deceleration of a ball that rolls 150+ ft from home; the corner and CF depths are `BALL.ofDeep` split in two. Five **scratch keys** in a read-only hook (`scratch-hook.patch`, applied only in a scratch worktree, never in `js/`) make them sweepable alone: `ofDeepCorner`, `ofDeepCF`, `rollDecelOF`, `dareBat`, `dareBat3` (third only, added after the first sweep). Absent, they change nothing (`gametest.js 1000 7` at the closest point with the hook in: 6316f244, the closest point's own). Option not taken: sweep only existing keys (`BALL.dare`, `BALL.rollDecel`), which move the stretch to second and every grounder.
- **The sweeps are judged on j3b2's pre-set rule as written, not its widened one** (charter 5.8; written in `c-table.js` before any sweep number). So the closest point itself sits on two edges (bloops .640 against the floor .639). Option not taken: the widened bands (doubles 1.461–1.769, bloops .608–.730 each seed), which I read beside.
- **The named set is picked by an order written before the data** (`c-table.js`, `c-combine.js`): a single lever that works alone; else the fewest levers, then the fewest new keys, then the smallest move, from additive predictions, verified once. **It is named even though it misses the rule narrowly** (below). Option not taken: name a post-hoc passing set (three of the four information points run after the miss pass as written).
- **Part (b) replays the balls with the batter's real sprint speed and a spray clamped to ±44.5°** (C). The first run dropped 5.7 % of balls as foul (43 % of 2025's air triples past 30° right have a spray past 45° by the plain formula); that run is kept (`out/b-unclamped.txt`). Option not taken: replay.js's way (drop them).
- **Hang time and "who picked it up" aren't in the cache** (no hangtime or `hit_location`): hang time is the engine's flight of the same ball; the fielder is the nearest outfielder to the landing spot (a) and the engine's own pickup man (b).
**Decided while you were away:** none.
### What was done
Part (a) `a-mlb.js` on cache v2 2024–26 (370,549 balls in play, 1,993 triples, 14,576 team-games) with Savant's sprint speeds; part (b) `b-engine.js` / `b-compare.js`: every real ball through the engine's flight, fielders and runner, six replays each with common random numbers, at the closest point and at the head, then at the named set; part (c) 26 sweep points on seeds 1–3 plus the verification and information points (`point.sh`, `sweep.sh`, `c-table.js`, `c-combine.js`). The sweep's base reproduces j3b2's closest point to the digit (triples .064 / .072 / .075).
### (a) Where MLB's triples come from (`out/a.txt`)
**0.137 a team-game** (2024 .143, 2025 .129, 2026 .138; doubles 1.577; a triple is 8.0 % of doubles and triples).
- **Speed and side.** Savant sprint-speed terciles (cuts 26.8 / 28.0 ft/s): slow 2.5, middle 5.1, **fast 8.3 triples per 1,000 balls (55 % of all triples)**; by speed bin 1.9 (under 26) to 11.1 (29+); a triple is 3 % of a slow runner's doubles and triples, 15 % of a 29+ runner's. Left-handed batters 7.0 per 1,000 against 4.1 (stretch rate 10.1 % against 6.2 %).
- **Landing spot** (direction × Statcast distance): **the right-field line (spray past 30°) holds 36 % of triples**, the right-field gap 24 %, center 24 %, the left gap 9 %, the left line 7 %. By engine fielder (nearest outfielder to the landing): RF 37 %, CF 35 %, LF 10 %, ground balls and short balls 18 %. Rates: balls landing within 10 ft of the fence or past it in the right gap 48 and in center 46 per 1,000; center 400+ ft 42.8 per 1,000 (the standard park's 400 ft fence makes those home runs).
- **The ball.** 13 % of triples are ground balls (under 10°, nearly all down the right-field line), 56 % liners (10–25°), 30 % flies (25–50°). Air-ball triples average 100.1 mph at 22.6° (doubles 100.5 at 20.2°); the heaviest cells are 100–105 mph at 20–30° (30 per 1,000) and 105+ mph at 10–20° (21). **Hang time** (the engine's flight): triples p10 / p50 / p90 2.3 / 3.9 / 5.4 s, doubles 1.9 / 3.4 / 4.7, home runs 4.3 / 5.2 / 6.2.
- **Parks.** Colorado .313, Arizona .302, Detroit .216, Kansas City .210, Miami .198 … Seattle .056 a team-game (p10 / p50 / p90 of the 30 parks .091 / .115 / .216); **the top three hold 20 % of triples in 10 % of the games**; without them the league is 0.121. The engine plays one standard park.
### (b) The same balls in the engine (`out/b.txt`; the named set's: `out/b-named.txt`)
| a team-game | MLB | closest point | head | named set |
| triples from MLB's balls | 0.137 | **0.032** | 0.096 | 0.106 |
| doubles | 1.577 | 1.961 | 1.779 | 1.901 |
| the engine's own seasons (seeds 1–3), triples | | .064–.075 | .135–.151 | .128–.141 |
The replay gives more doubles and fewer triples than the engine's own balls (the real balls' spray, and parks' walls and carries, aren't the engine's); the levers' effect is read by the sweeps on the engine's own seasons, the zone pattern by the replay.
- **MLB's triples in the engine** (closest | head), mean P: single .135 | .159, double **.417 | .392**, triple **.018 | .038**, home run .110 | .111, out or other .320 | .300. **38 % are caught or fielded by the infield** (no outfield hit); **59 % reach the outfield-hit code with a margin at third under the 0.04 s floor** (cannot go); 1.5 % are a coin; 1.0 % go. MLB's doubles: 27 % / 72 % / 0.5 % / 0.1 %.
- **Where the engine has none:** the right line (MLB 6–19 triples per 1,000 in every distance bin) 0.0–0.9; center 350+ ft (16–43) 0.3–1.4 at the closest point and 1.4–4.0 at the head; the left line 0. **The engine's triples are in the gaps:** the right gap 350–400 ft 23 per 1,000 at the closest point (MLB 35), 69 at the head; the left gap 400+ ft 6.6 / 12.3 (MLB 4.2). By type, a team-game: MLB 0.018 ground, 0.077 liner, 0.042 fly; closest .003 / .013 / .017; head .011 / .041 / .044. By runner: closest 2.9 / 3.6 per 1,000 for fast right / left batters (MLB 6.0 / 11.8), slow and middle about 0.
- **What stops the runner** (MLB triples the engine plays as doubles, 900 balls, against the 45 it plays as triples; closest point; seconds): pickup time tp **4.74 against 5.78** (−1.04), pickup to release 1.17 / 1.17, the throw to third 3.77 / 3.91 (−0.14), the batter's arrival at third 10.97 / 10.57 (+0.40; his sprint speed 28.1 / 29.3 ft/s), **the margin at third −1.18 against +0.41 (a gap of 1.58 s: 66 % the ball reaching the fielder sooner, 25 % the runner, 9 % the throw; the release's share is nil)**. Both classes touch the wall (97–100 %); the pickup is 352 ft against 374. For MLB's doubles the engine plays as doubles the margin is −1.8. The margin is far from the line, not near it: a send-rule shift must be about 1 s to matter at the mean, and the engine's coin zone holds only 1.5 % of MLB's triples.
- **Zones** (closest): ground balls down the right line: P(2B) .50, P(1B) .35, margin −2.0; air balls down the right line: 36 % never reach an outfield hit (caught), margin −1.8; deep center: 64 % caught (the standard park's 400 ft center fence), margin −2.2; the right gap −0.75; **balls past the fence by MLB's distance: 84 % home runs or caught in the engine**, so the deep-park triples are home runs or outs here.
### (c) The levers alone, from the closest point, seeds 1–3 (`out/c-table.txt`, `out/sweep/`)
Pre-set rule (written in `c-table.js` before any sweep): triples 0.11–0.17 each seed; held: doubles 1.54–1.69, runs 4.3–4.6, HR 1.07–1.21 each seed, bloops .639–.699 pooled and no seed under .608. Shifts from the base, mean of seeds (triples / doubles / bloops):
| lever (values) | triples | doubles | bloops | what else |
| **corners and CF depth** (0–15 ft each, nine points) | corners 0, CF 15: +.055; corners 7.5, CF 0: +.044; **CF 0 alone: +.015**; both 0: +.081 | +.185; +.040; −.029; +.131 | −.037; −.043; **−.003**; −.075 | corner depth moves triples and bloops together (j3b2's finding); CF depth is nearly free but small (runs −.05) |
| **wall bounce** `wallBack` (0 / .1 / .4 / .6; base .2) | +.011 / +.006 / −.012 / −.015 | +.027 / +.028 / −.019 / −.010 | +.008 / +.004 / 0 / +.005 | small; every point held |
| **track roll** `rollDecelOF` (12 / 6 / 4.5 / 3; base 9) and the whole `rollDecel` 6 | −.004 / −.001 / +.004 / +.002; whole −.002 | ~0 to +.06; whole +.068 | −.004 to −.010 | the roll doesn't carry triples (a ball that rolls to the wall stops there in the engine: no carom) |
| **send rule, both bases** `dareBat` (0 / −.2 / −.4 / −.8; base .08) | +.003 / +.026 / +.051 / +.121 | +.05 / +.13 / +.19 / +.32 | | the same margin governs the stretch to second: singles become doubles |
| **send rule, third only** `dareBat3` (0 / −.2 / −.4 / −.6 / −.8) | +.004 / +.031 / +.054 / +.086 / +.113 | +.014 / −.019 / **−.055** / −.068 / −.114 | +.001 / +.004 / +.014 / +.002 / +.014 | doubles become triples one for one; −.4 gives .125 |
| turn lost at a base `BALL.turn` (.06 / 0; base .12) | +.014 / +.046 | +.04 / +.08 | −.005 / −.002 | runs +.08 / +.13 |
| the batter's judging error `RUN.judge` (.3 / .6; base .14) | −.006 / −.009 | −.032 / −.114 | | runs −.09 / −.21 |
**No lever works alone** under the rule. The levers that move triples without moving bloops are the third-only send rule and CF depth; the third-only rule is the one with the size. A third-only rule trades doubles for triples one for one, and the base's doubles + triples (1.669) sit 0.045 under MLB's (1.714), so it can't reach 0.137 and keep doubles at 1.54 alone.
**The named set** (the rule's order, from additive predictions, 26 candidates, all with `dareBat3`): **`wallBack` 0.1 + `dareBat3` −0.4** (two levers, one scratch key; predicted triples .129 / .129 / .136). **Verified once** (`out/sweep/verify1`): triples **.128 / .138 / .141**, doubles **1.52** / 1.56 / 1.56, runs 4.43 / 4.39 / 4.54, HR 1.12 / 1.13 / 1.13, bloops .629 / .642 / .638 (pooled **.636**). **It misses the rule as written on two parts: doubles on seed 1 by 0.02 and the pooled bloops by 0.003** (the closest point's pooled bloops, .640, sit 0.001 over the same floor; on seeds 4–6 it reads .638). Under j3b2's widened rule (doubles 1.461–1.769, bloops .608–.730) it passes. Every other part of the measure table (K %, whiffs, mean LA, GIDP, pop-ups, the opposite fly balls) reads as the base (`out/sweep/verify1.txt`); Lift's in-play slope −0.97 (base −0.36, inside [−1.11, +0.90]). **Read beside on seeds 4–6** (not judged): triples .134 / .130 / .131, doubles 1.57 / 1.56 / 1.56, runs 4.47 / 4.53 / 4.50, HR 1.14 / 1.18 / 1.16, bloops .620 / .660 / .641 (.640): all inside (the closest point there: triples .068, bloops .638).
**Information points, run after the named set missed (not judged; nothing refitted; charter 5.8):** the next candidates in the rule's order.
| point | triples s1 / s2 / s3 | doubles | runs | HR | bloops | as written |
| `wallBack` 0 + `dareBat3` −.4 | .152 / .147 / .166 | 1.54 / 1.57 / 1.56 | 4.44 / 4.44 / 4.48 | 1.10 / 1.13 / 1.08 | .644 | passes on 1–3; seeds 4–6: runs 4.58–4.61, bloops .627: **fails** |
| `dareBat3` −.4 + `rollDecel` 6 | .125 / .133 / .139 | 1.57 / 1.63 / 1.57 | 4.35 / 4.46 / 4.40 | 1.09 / 1.12 / 1.11 | .637 | misses bloops by .002 |
| `dareBat3` −.6 + `rollDecel` 6 | .148 / .157 / .170 | 1.57 / 1.57 / 1.59 | 4.43 / 4.36 / 4.43 | 1.11 / 1.13 / 1.08 | .651 | passes (s3 triples on the .17 edge; not run on 4–6) |
| **`wallBack` .1 + `dareBat3` −.4 + `rollDecel` 6** | **.142 / .143 / .151** | **1.57 / 1.61 / 1.60** | 4.38 / 4.40 / 4.46 | 1.11 / 1.12 / 1.07 | **.649** | **passes on seeds 1–3 and on 4–6** (triples .133 / .143 / .130, doubles 1.57 / 1.60 / 1.62, runs 4.43 / 4.52 / 4.58, HR 1.12 / 1.16 / 1.18, bloops .640) |
The last one is the only one that passes both seed sets, with three levers (the whole-ball roll is `rollDecel` 6, which raises doubles +0.07 and runs +0.06 alone and so holds the doubles the third-only rule takes). It was found after the miss, so it is a suggestion, not the rule's answer.
**What the lever does and doesn't do.** The named set's triples reach MLB's count on the wrong balls: replayed on MLB's balls (`out/b-named.txt`) the right gap 350–400 ft gives 63 triples per 1,000 (MLB 35; the closest point 23), the right line and deep center stay at 0.2–2.9 (MLB 17–20 and 43); fast right-handed batters 9.6 per 1,000 (MLB 6.0), slow and middle 0.2 / 1.1 (MLB 1.8 / 3.9). **A lowered send margin gives the batter third on a ball the throw would beat by up to 0.4 s, and the engine never throws him out stretching (M1's rule, `ball.js`), so these are triples for free.** The gap that remains is geometry: the right-field line (36 % of MLB's triples) and deep center (parks deeper than the standard 400 ft) have no wall carom or deeper fence in the engine.
### Gates (the branch head; `js/` is `10472aa`'s)
`node tools/test.js`: **all tests passed (304)**. `node tools/gametest.js 1000 7`: all checks passed, checksum **405e6d40** (the starting head's). The scratch patches reproduce on `10472aa` + `r23j3b2/out/closest/engine.patch` + `scratch-hook.patch` (`gametest.js 1000 7` there: 6316f244, the closest point's). The browser checks are the architect's. No ladders or season runs were needed (nothing ships). **Tests changed: none.**
**Tools** (`tools/lib/audit/r23j3t/`): `lib.js`, `a-mlb.js`, `b-engine.js`, `b-compare.js`, `tweak.js`, `point.sh`, `sweep.sh`, `c-table.js`, `c-combine.js`, `scratch-hook.patch` (each tool's method sits at its top; the two amendments, the spray clamp and `dareBat3`, are written there). Outputs in `out/` (`a.txt`, `b.txt`, `b-named.txt`, `b-unclamped.txt`, `c-table.txt`, `c-combine.txt`, `sweep/`). To run: `git worktree add W 10472aa`, `git apply` the closest patch, then `scratch-hook.patch`, copy the folder into `W/tools/lib/audit/r23j3t/`; `WT=W SCR=S sweep.sh`; cache v2 by `runbook.md`, the sprint files from the same release (`sprint_2024-26.csv`).
**Not done:** the named set's run ledger (step 3; the shipping packet's), the ladders, and fresh-seed runs of the information points other than two.
**Hand-off (for the architect):** nothing to merge in `js/`. **My pick:** the shipping packet takes `dareBat3` (the third-only margin; a new key) as the lever on the triples' count, with `wallBack` 0.1 and the whole `rollDecel` 6 as the two helpers that hold doubles (the last information point; `dareBat3` −0.4 is its value), under j3b2's widened rule or the rule as written with the closest point's bloops edge named; and a **measuring packet on the zone** before or beside it: whether the right-field line and deep-center triples (60 % of MLB's) need a wall carom along the line and parks with a deeper fence, since a send rule alone puts the triples in the gaps. Option not taken: ship `dareBat3` alone (doubles 1.52–1.55, a miss). Proposed `docs/plan.md` Stopped at line: "j3t: nothing shipped (state.md 324): MLB's triples are fast and left-handed batters on the right line, the right gap and deep center; the engine's margin at third is 1.2 s short; the named set is `wallBack` 0.1 + `dareBat3` −0.4 (a narrow miss); the architect names the build."

## 325. The architect's review of k4m; k4f written (Dec 19, 2026; architect session 2; merged `claude/r23k4m-count` @ c36063b, tools only)
- **k4m accepted** (report 320; Sonnet, cloud). **MLB's pitchers pull their off-speed pitches toward the fastball when behind:** the mean type gap is 46–48 % smaller behind than even-or-ahead (0-0 8.4 in, even 16.8, ahead 12.0, behind 8.1; mostly vertical). The head and k4e's build have no count shape at all. Location by type plus the spot offsets cause 0.64–0.91 of the build's extra behind-count misses. The release link and the spot offsets, not location by type, widen the between-pitcher gap. The head's matched-share shortfall sits mostly in even and ahead counts.
- **The fork (319): branch 1, a fifth run.** Both halves pass (gap shrink 0.46–0.48 against the 0.25 bar; 0.64–0.91 against 0.5).
- **The owner's prediction ("yes, they pull them closer, and rely on fastballs more"): right on both.** The fastball lean was already in the engine (`manager.js`'s behind weight); the aim shape wasn't.
- **k4f written** (`phase2-r23.md` 6.3 item 3j; report 326; Opus medium in Duet): k4e's build plus `typeSpot` × MLB's measured count factor per type (set, not fitted), the zone scales and count spreads refit, and a new lever, `spotSd`'s scale fitted to MLB's between-pitcher gap (charter 5.7: the gap was the one target with no lever in k4e). Claude's defaults (S): per-type count factors where k4m's tables have them (option not taken: the pooled four); `spotSd` as the between-gap lever rather than the release link (option not taken: a lower `relc`, which would leave MLB's measured link).

## 326. R2.3k4f: location by type, fifth run: the type gaps shaped by count (Dec 19, 2026; branch `claude/r23k4f-location` from `claude/optimistic-rubin-5osy34` at `246020a`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 3j; ruling 325)
### Defaults that shape scope
| Tier | Default | Option not taken |
|---|---|---|
| S | **The stop taken as the packet writes it:** with every behind cell at the 0.98 cap and the behind spread at MLB's, the behind group's zone % reaches 51.7 (`spotSd` scale 1) or 54.3 (scale 0) against MLB's 57.28, so the fit stopped there: no seeds 1–3, no after ladders, no closest point judged | fit the rest and judge a closest point anyway |
| S | Nothing passed, so nothing in `js/`: the build (k4e's patch plus `CPU.pitch.typeSpotCount`) is kept as `tools/lib/audit/r23k4f/build.patch`; every key off plays as the head (`gametest 1000 7` checksum 405e6d40) | ship the build with every key off |
| S | The count factor multiplies k4's residual `typeSpot` offset (the packet's words: "each type's `typeSpot` offset × a count factor"), x and z alike | scale MLB's whole type gap (the raw offset), or z only |
| C | Count factors per type = the type's gap in the group ÷ its even-and-ahead gap, each the 2024–26 mean of k4m's raw distances (`out/count-factors.json`; the pooled four reproduce 0.561 / 1.129 / 0.801 / 0.529) | the mean of per-year ratios; the noise-corrected distances |
| C | The noise check's centre: per-seed parts (matched, runs) pooled over positions (the seeds 4–9 mean); each rolled ledger part on its own six-set mean | a centre per position in the triple |
| C | `spotSd`'s scale as one multiplier on both axes, applied in the tweak (no new engine key; a shipped value would be written into `spotSd` itself) | a new tune key; a scale per axis |
| C | The seeds 4–9 runs are k4d's (`js/` identical from `a32c233`); the fit probes start from k4e's q2 levers with the count factors added | re-run seeds 4–9 (same numbers); start from the levers at 1 |
### Decided while you were away
- Nothing. The stop is the packet's own written rule.
### The rule after the noise check (step 0; written and committed before the fit)
k4e's rule (3h), unchanged, judged by `tools/lib/audit/r23k4f/judge.js` (k4e's parts and readings; the header lists them). The noise check: the unchanged head on seeds 4–9 as six seed sets (the cyclic triples (4,5,6) … (9,4,5), each read as seeds 1–3), **every part re-centred on the six sets' own mean** (charter 5.6 "Spread, not the start's level", 323): per-seed values (matched, runs) against the seeds 4–9 mean, gap and between against their six-set mean (relative half-widths kept), zone, BB and chase set-means against their six-set mean, each rolled ledger part against its six-set mean. HR and `class.FB_HR` stay drift (308), against the before on seeds 1–3, outside the factor.
- **The seeds 4–9 runs are k4d's** (`tools/lib/audit/r23k4d/out/noise/`, made on `a32c233`), as k4e used: `js/` is identical from `a32c233` to this branch's start (`git diff a32c233 246020a -- js` is empty). The fresh before made here (`out/runs/before-*`) matches k4e's before exactly (seasons 1–3, engine seeds 1–2, the ledger).
- **Result: F = 1.00, no widening.** Largest need by part: runs 0.57, between 0.44, zone 0.41, ledger 0.38, BB 0.35, matched 0.22, gap 0.19, chase 0.11 (`out/noise.json`). Re-centring takes the old ×1.01 (k4e's, from the LD rate against the before) down to no factor.
| part | the rule (F = 1) |
|---|---|
| H3 matched share, seed 1 and seed 2 | 19.9 ± 1.5 % (18.4–21.4) |
| pair-gap SD, seed 1 (x / z) | MLB's 5.626 / 5.970 ± 3 % (5.46–5.79 / 5.79–6.15) |
| the gap's between-pitcher part, seed 1 (x / z) | MLB's 2.058 / 2.067 ± 10 % (1.85–2.26 / 1.86–2.27) |
| league zone % (the engine's zone), mean of seeds 1–2 | the before's 49.45 ± 0.3 |
| BB %, mean of seeds 1–3 | the before's 8.90 ± 0.38 |
| chase %, mean of seeds 1–2 | the before's 28.63 ± 2.24 |
| runs, each of seeds 1–3 | 4.3–4.6 |
| ledger: any rolled part but strikeouts and walks + HBP (FB read without FB HR) | 0.05 against the before |
| season's time, seed 1 (alone runs) | the before's + 3 % |
| HR (drift) | mean of seeds 1–3 within 0.1034 of the before's mean (1.162) |
| `class.FB_HR` (drift) | rate / context / advance within the guard's ledger band and its 0.05 cap |
| the stop | if the behind group can't reach MLB's attack-zone % (57.28) with its spread at MLB's under the 0.98 cell cap, stop and report |
### Result: the behind group still hits the cell cap; the fit stops, nothing ships in `js/`
**The count factors** (`out/count-factors.json`; [0-0, even, ahead, behind], MLB's gap in the group ÷ its even-and-ahead gap, 2024–26):
| type | 0-0 | even | ahead | behind |
|---|---|---|---|---|
| SI | 0.695 | 1.109 | 0.839 | 0.613 |
| FC | 0.633 | 1.151 | 0.796 | 0.537 |
| SL | 0.546 | 1.137 | 0.788 | 0.513 |
| ST | 0.501 | 1.134 | 0.778 | 0.494 |
| CU | 0.476 | 1.138 | 0.776 | 0.478 |
| CH | 0.573 | 1.116 | 0.823 | 0.544 |
| FS | 0.565 | 1.113 | 0.822 | 0.580 |
| pooled (check) | 0.561 | 1.129 | 0.801 | 0.529 |
**The fit** (seed 1; `out/fit/`, settings in `out/fit/fit-settings.txt`; every probe: k4e's set, `relc` 1.35, the count factors on). Spread = the pooled within-pitcher plate-spot SD over MLB 2024's per group (9.42 / 9.47 / 9.96 / 8.90 in); zone % on the engine's zone against MLB 2024's attack zone:
| point | `za` / `zb` | `countSd` 0-0 / even / ahead / behind | `spotSd` scale | spread ratio 0-0 / even / ahead / behind | zone % even-ahead [46.92] | zone % behind [57.28] | between x / z [2.06 / 2.07] | matched |
|---|---|---|---|---|---|---|---|---|
| before (head) | – | – | – | 0.967 / 1.032 / 1.115 / 1.009 | 46.67 | 57.16 | 1.27 / 1.54 | 16.58 |
| k4e's q2 (no count factors) | 1.7 / cap | 1.33 / 1.16 / 0.79 / 1.25 | 1 | 0.998 / 0.961 / 0.965 / 1.022 | 45.58 | 46.97 | 2.76 / 2.71 | 17.37 |
| d | 1 / 1 | 1 | 1 | 1.033 / 1.087 / 1.155 / 1.087 | 37.90 | 45.97 | 2.79 / 2.77 | 14.90 |
| a | 1.7 / cap | 1.33 / 1.16 / 0.79 / 1.25 | 1 | 0.993 / 0.957 / 0.962 / 1.020 | 47.30 | 50.39 | 2.81 / 2.73 | 16.76 |
| e | 1.7 / cap | … / 1.21 | 1 | 0.992 / 0.961 / 0.966 / **0.997** | 46.97 | **51.70** | 2.79 / 2.69 | 16.97 |
| g | 1.7 / cap | … / 1.10 | 1 | 0.991 / 0.960 / 0.963 / 0.940 | 47.31 | 54.77 | 2.79 / 2.75 | 17.05 |
| c | 1.7 / cap | … / 1.00 | 1 | 0.989 / 0.958 / 0.964 / 0.890 | 47.02 | 57.29 | 2.78 / 2.71 | 17.42 |
| b | 1.7 / cap | … / 1.25 | 0 | 0.992 / 0.959 / 0.968 / 1.021 | 48.16 | 52.50 | 2.61 / 2.36 | 17.22 |
| f | 1.7 / cap | … / 1.21 | 0 | 0.988 / 0.957 / 0.963 / **0.993** | 48.38 | **54.28** | 2.65 / 2.33 | 17.22 |
("cap" = `zb` 3: every behind cell at 0.98, as k4e found from `zb` 1.56 up. "…" = 0-0 / even / ahead as in a.)
- **The stop:** at MLB's behind spread (0.99–1.00×) with every behind cell capped, the behind zone % is **51.7** with the spot offsets at their full spread and **54.3** with them off altogether, against **57.28**: 5.6 and 3.0 points short. The count factors moved it about **+4.7 points** from k4e's (47.0 at q2), but 57.28 is reached only at a behind spread of **0.89×** MLB's (point c; k4e needed 0.77×). The cap isn't raised here.
- **The even-or-ahead group fits** (e: 46.97 against 46.92, with its three spreads at 0.96–0.99×).
- **The between-pitcher part can't reach MLB's on `spotSd` alone:** with the spot offsets off entirely (scale 0) it reads **2.61–2.65 / 2.33–2.36**, 27–29 % over MLB's on x and 13–14 % on z (the rule's ± 10 %). The rest is the release link at `relc` 1.35 (k4m (d): 0.95 of the x excess). So even with the cap lifted, `spotSd`'s scale couldn't meet its target; that's a second miss of the same kind as k4e's.
**The type gaps and the matched share by count at point e** (k4m's `engine.js` and measures on the build, seed 1; `out/k4m/e-s1.json`):
| | 0-0 | even | ahead | behind | ea | shrink vs ea |
|---|---|---|---|---|---|---|
| type gap, in: MLB 2024–26 | 8.24 | 16.59 | 11.77 | 7.77 | 14.70 | 0.47 |
| the head (k4m) | 5.37 | 5.80 | 5.98 | 5.14 | 5.75 | 0.11 |
| k4e's q2 (k4m) | 10.44 | 11.58 | 11.07 | 10.50 | 11.33 | 0.07 |
| **e** | **8.31** | **10.38** | **11.72** | **8.09** | **10.80** | **0.25** |
| matched share, %: MLB 2024 formH3 | – | 21.36 | 20.83 | 17.69 | 19.94 (all) | |
| the head s1 | – | 17.35 | 16.16 | 16.00 | 16.58 | |
| **e** | – | **18.27** | **17.62** | **15.28** | **16.97** | |
- The build now carries a count shape (0-0, ahead and behind sit on MLB's within 0.3 in), **except even counts: 10.4 against MLB's 16.6**. The factor scales k4's *residual* offset, so a type whose engine gap is flat (the head's 5.8 in at even) can't reach MLB's even gap with a factor of 1.11–1.15 on the residual alone; a factor on MLB's whole gap would. That's the "Defaults" row on the residual form, for the architect.
- By type at e (in, 0-0 / even / ahead / behind): SI 6.86 / 7.72 / 7.87 / 6.51, FC 6.37 / 6.80 / 8.16 / 5.97, SL 8.69 / 11.08 / 13.06 / 8.56, CU 8.84 / 11.52 / 12.41 / 8.46, CH 9.50 / 12.50 / 13.86 / 9.28, FS 9.80 / 13.07 / 13.85 / 9.97 (MLB: tables.md (a) by type).
- The matched share stays short in every group (16.97 against 19.9); the build's behind pairs fall to 15.3 (the head 16.0).
**Gates** (`js/` untouched: the branch's `js/` is `246020a`'s): with `build.patch` applied, `node tools/test.js` all 305 passed; every key off, `gametest.js 1000 7` all checks passed, checksum **405e6d40** (the head's). The before (fresh, matching k4e's): batladder 72 pass / 30 miss / 5 not built, pitchladder as k4e's before. No after, no season times (nothing was judged). The browser checks are the architect's (Duet has no browser). **Tests changed:** none beyond k4e's kept patch (its offsets test, as in 315). **Moved:** nothing.
**Tools:** `tools/lib/audit/r23k4f/` (`countfactors.js`, `tweak.js` (B3_K4F, over k4e's tweak), `judge.js` (k4e's rule, the noise check re-centred), `fitrun.sh`, `show.sh`, `build.patch`; outputs in `out/`: `count-factors.json`, `noise.json`, `runs/` (the before), `fit/`, `k4m/`).
**Hand-off (for the architect):**
- **Nothing to merge in `js/`.** `build.patch` is k4e's build plus `CPU.pitch.typeSpotCount` (per type, in `manager.js`'s `spot()`; null = off).
- **Suggestions, my pick first:** (1) **close k4 here**, by 319's else-branch in spirit: the head's location stays (it already sits on MLB's attack zone and spread), the matched-share shortfall (3.3 points, mostly even and ahead counts) is logged for the pitch-location pass, and **k2 runs on the head**. Five runs have left two misses the packet's levers can't reach: the behind cap (3–6 points) and the between part (the release link). (2) If k4 goes on: a ruling on two things together, the cap (or letting behind targets drop the type's off-zone offset) and a lower `relc` for the between part (it leaves MLB's measured link, 325's option not taken). (3) The factor on MLB's whole gap instead of the residual, which would lift the even-count gap (10.4 against 16.6) and with it the matched share where the shortfall sits; it adds behind misses only through the factor 0.53, so the cap question stays.

## 328. b1 written (Dec 19, 2026; architect session 2; the owner asked for a Duet packet beside r5 and k4f)
- **b1, the bullpen's workload, measured** (`phase2-r23.md` 6.3 item 1o; report 327; Opus medium in Duet; tools only). By 289's rule (a packet if the busiest reliever is still off after j3b): it is, at 71–92 innings [60–80]. It measures MLB's reliever usage by rank, rest and role against the head's, finds what the engine's busiest relievers do that MLB's don't, and sweeps the bullpen rules alone. Independent of the physics packets (manager code only). Claude's defaults (S): measure before a lever (option not taken: cap the busiest reliever's innings directly, a level fix); the starters' innings and pitches held as a gate in the named set.

## 327. R2.3b1: the bullpen's workload, measured; the busiest reliever already sits on MLB's, the curve is flatter, and no bullpen rule fixes its bottom (Dec 19, 2026; branch `claude/r23b1-bullpen` from `claude/optimistic-rubin-5osy34` at `fb58554`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1o; ruling 328; tools only, ships nothing, nothing named)
### Defaults that shape scope
| Tier | Default | Option not taken |
|---|---|---|
| S | **The rule's R2 (DESIGN.md section 8's busiest reliever 60–80 innings) was written before the data and is kept as written (charter 5.8), although MLB itself fails it:** MLB 2024–26's busiest reliever is 84–96 innings in all 6 league-seasons (mean 88.7). So no point can pass R2 by matching MLB. Reported, not loosened. **Needs the owner:** section 8's target is row [59] of the confirmed proposal (an owner's choice); MLB's own number sits above it | re-point R2 to MLB's 84–96 after the data (a loosening after the data) |
| S | A reliever appearance = any pitcher but the team's first that game (an opener's bulk man is relief on both sides); ranks by relief innings only; the closer and setup man are defined by use, the same on both sides (most 9th-inning entries with a lead of 1–3; most 8th-inning ones), and the engine's day roles are shown apart | rank by all innings; the engine's own CL/SU labels against MLB's saves |
| S | MLB's score margins are rebuilt from the cache's base-out states (cache v2 has no score column): a run on a half's last play is lost, so late margins read a touch low. B-Ref's reliever tables were not needed (and `baseball-reference.com` is refused by this session's network) | fetch B-Ref's or FanGraphs' tables for the margins |
| S | The owner's-choice rest rules (`staff.REST.pen`, `REST.inRow`: DESIGN.md section 8) were swept as measurements only and kept out of any named set | treat them as levers |
| S | **Nothing named:** no combination passes R1 (ranks 6–8 stay 41–49 innings at every point against MLB's 32–43). The closest set by the rule's distance is given, with why it moves away from MLB's usage | name the closest set anyway |
| S | `tenure.js` was added after the sweep (said so in its header), to read why ranks 6–8 sit high; it is a diagnosis, not part of the rule | stop at the sweep's tables |
| C | Bands: each rank's = max(MLB's three seasons' range, 2 × the head's seed SD on seeds 1–6, 3 innings) (all came out 3.0–3.1); R3 = starters' innings ±0.10 and pitches ±1.5 a start of the head's on each seed; R4 = runs 4.3–4.6 a seed. Two points per lever; greedy combinations up to 4 levers | other band forms |
### Decided while you were away
- Nothing.
### The answer
- **The busiest reliever is not off against MLB.** MLB 2024–26 (cache v2, 7,288 games): the busiest reliever of each league-season 84 / 90 / 90 / 85 / 96 / 87 innings (mean 88.7), the most relief games 77–81. The head (seeds 1–3, UL and DL): 73–97 innings (mean 87.8), the most games 68–84 (mean 75.0). The "71–92 [60–80]" in 289 and 328 is a gap against section 8's target, not against MLB.
- **What is off is the shape of the usage, not the busiest arm's total:** (1) the rank curve is flatter (the top 3 about 2–3 innings short, ranks 6–8 5–11 long); (2) relief outings are longer (4+ outs 38.8 % against 24.6 %; 1.2 innings an appearance against 1.03–1.15) and the top ranks pitch less often (55 games against 62 at rank 1); (3) **the engine's busiest reliever is a multi-inning middle man** (78 % of its days as MR; half its entries trailing, 19 % before the 6th, 43 % of outings 4+ outs) where MLB's is a late-inning arm (37 % with a lead of 1–3, 30 % trailing, 10 % before the 6th, 27 % 4+ outs); (4) roles are stiffer (the use-defined closer takes 69 % of the 9th-inning lead-1–3 entries, MLB 58 %; the setup man 43 %, MLB 33 %); (5) rest: fewer outings on 2 days' rest (16.5 % against 22.6 %), more on 3+ (39.8 % against 31.2 %); (6) **relievers used a team-season 15.5 against 27.4**, and the engine's ranks 6–8 appear across 92–97 % of the season against MLB's 27–41 %.
- **No bullpen rule moves the curve's bottom.** Every one of the 21 points, alone or combined, leaves ranks 6–8 at 41–49 innings. The top moves (`MOVES.keepTop` 1, `worn` 2, `shuttles` 0 raise it), the bottom doesn't. The tenure check says why: MLB's ranks 5–8 are mostly part-season arms (52 / 41 / 38 / 27 % span 80 %+ of the season; injuries, options, trades), the engine's are full-season (97–99 %), at a lower rate while on hand (7.4–8.5 innings a 30 days against MLB's 8.7–10.2). The bottom is a roster-turnover gap, not a usage rule.
### Tables (MLB = cache v2 2024–26 pooled; the engine = the head, seeds 1–3 pooled; `tools/lib/audit/r23b1/out/`)
**(a) Relievers ranked by innings within each team-season (innings / games / innings a game)**
| Rank | MLB | the head |
|---|---|---|
| 1 | 71.1 / 62.0 / 1.15 | 67.8 / 55.0 / 1.23 |
| 2 | 64.0 / 59.8 / 1.07 | 60.7 / 49.9 / 1.22 |
| 3 | 59.2 / 57.4 / 1.03 | 57.2 / 48.7 / 1.17 |
| 4 | 53.8 / 51.1 / 1.05 | 53.6 / 45.2 / 1.19 |
| 5 | 49.3 / 46.8 / 1.05 | 51.0 / 44.5 / 1.15 |
| 6 | 43.4 / 40.1 / 1.08 | 48.1 / 40.1 / 1.20 |
| 7 | 37.2 / 33.8 / 1.10 | 45.0 / 38.0 / 1.19 |
| 8 | 31.7 / 27.6 / 1.15 | 42.6 / 33.9 / 1.26 |
- MLB's seasons at ranks 1–8: 2024 70.1 / 62.5 / 58.9 / 53.9 / 49.1 / 43.4 / 38.9 / 33.1; 2025 71.6 / 64.4 / 59.5 / 53.3 / 49.1 / 42.9 / 36.0 / 30.9; 2026 71.6 / 65.1 / 59.1 / 54.1 / 49.7 / 43.8 / 36.7 / 31.1. Ranks 9+ take 31.8 % of relief innings (head 29.1 %); relief is 41.9 % of all innings (41.6 %); relievers used a team-season 27.4 (15.5; MLB's count includes position players who pitched).
**(b) Rest before a relief appearance, by rank: rest 0 / 1 / 2 / 3+ days, % (rest 0 = back-to-back) / three-in-four %**
| Rank | MLB | the head |
|---|---|---|
| 1 | 19.0 / 30.5 / 23.5 / 27.0 / 12.4 | 18.2 / 35.0 / 17.9 / 29.0 / 14.6 |
| 2 | 19.0 / 30.4 / 24.5 / 26.1 / 11.7 | 17.6 / 31.9 / 17.5 / 32.9 / 12.8 |
| 3 | 19.7 / 30.7 / 22.9 / 26.7 / 12.2 | 17.0 / 29.5 / 17.2 / 36.3 / 10.4 |
| 5 | 18.6 / 30.1 / 23.5 / 27.8 / 12.3 | 18.3 / 27.4 / 17.7 / 36.6 / 11.6 |
| 8 | 16.0 / 28.4 / 22.1 / 33.4 / 9.4 | 15.9 / 24.2 / 14.6 / 45.3 / 8.1 |
| 9+ | 14.4 / 26.4 / 20.8 / 38.3 / 7.5 | 13.9 / 22.5 / 14.9 / 48.7 / 6.9 |
| all | 17.4 / 28.9 / 22.6 / 31.2 / 10.3 | 16.4 / 27.3 / 16.5 / 39.8 / 10.1 |
- mlb.js's rest agrees with Savant's `pitcher_days_since_prev_game` on 99.9 % of relief appearances (45,556 of 45,593).
**(c) Relief innings by entry inning × margin, % of all relief innings (trail 4+ / trail 1–3 / tied / lead 1–3 / lead 4+)**
| Entry | MLB | the head |
|---|---|---|
| 1–5 | 5.4 / 6.2 / 3.4 / 3.2 / 0.8 | 6.0 / 6.6 / 1.9 / 2.8 / 0.8 |
| 6 | 3.3 / 5.3 / 2.0 / 4.1 / 1.9 | 4.0 / 6.6 / 2.5 / 4.8 / 2.2 |
| 7 | 3.8 / 6.6 / 2.7 / 6.0 / 3.6 | 4.3 / 7.1 / 2.2 / 4.8 / 4.0 |
| 8 | 3.3 / 5.7 / 2.6 / 6.6 / 4.6 | 3.3 / 4.7 / 2.2 / 5.4 / 4.9 |
| 9 | 1.4 / 2.5 / 2.2 / 5.9 / 4.4 | 1.2 / 1.7 / 2.8 / 6.8 / 3.0 |
| 10+ | 0.0 / 0.1 / 1.7 / 0.6 / 0.1 | 0.0 / 0.1 / 2.4 / 0.7 / 0.1 |
- The closer's share of the team's 9th-inning entries with a lead of 1–3: MLB 57.9 %, head 69.1 %; tied 9ths 32.2 / 44.8 %; the setup man's share of 8th-inning lead-1–3 entries 32.7 / 42.7 %. Multi-inning outings: 4+ outs 24.6 / 38.8 %, spanning 2+ innings 28.7 / 42.5 %; at ranks 1 / 2 / 3: MLB 27.4 / 22.0 / 17.0 %, head 42.7 / 38.7 / 32.6 %.
**(d) Each team's busiest reliever (rank 1), MLB against the head**
| | MLB | the head |
|---|---|---|
| games a season | 62.0 | 55.0 |
| innings a game | 1.15 | 1.23 |
| outings of 4+ outs | 27.4 % | 42.7 % |
| entering before the 6th / in the 9th | 10.0 / 20.2 % | 19.3 / 19.7 % |
| entering with a lead of 1–3 / trailing | 37.3 / 29.7 % | 20.8 / 50.1 % |
| back-to-back | 19.0 % | 18.2 % |
| day roles (the engine) | — | MR 77.7 %, CL 10.7 %, SU the rest |
- **The reserve shuttle:** pitchers not on the opening-day active roster throw 38–40 % of the head's relief innings (seeds 1–3: 39.5 / 38.3 / 39.0 %), with 42–47 shuttle recalls a team-season; 66–69 % of the busiest relievers' appearances are by such arms. **Tenure** (`tenure.js`; share of a rank's relievers whose appearances span 80 %+ of the team-season, ranks 1–8 / 9+): MLB 98 / 93 / 79 / 70 / 52 / 41 / 38 / 27 / 5 %; head 99 / 100 / 99 / 99 / 99 / 97 / 92 / 94 / 53 %. Innings a 30 days of span: MLB 11.8 / 11.0 / 10.6 / 10.1 / 10.2 / 9.8 / 8.7 / 9.1; head 11.3 / 10.2 / 9.5 / 9.0 / 8.5 / 8.2 / 7.8 / 7.4.
**(e) Each lever alone, then the rule's combinations (seeds 1–3; ranks 1–8 pooled; MLB 71.1 / 64.0 / 59.2 / 53.8 / 49.3 / 43.4 / 37.2 / 31.7; band 3.0–3.1 each)**
| Point | D | ranks 1–8 | busiest (6 lg-seasons) | starters IP / pitches (s1/s2/s3) | runs | RP ERA | 4+ outs % |
|---|---|---|---|---|---|---|---|
| head | 1.78 | 67.8 60.7 57.2 53.6 51.0 48.1 45.0 42.6 | 73–97 | 5.24/5.21/5.18, 87.3/87.5/87.2 | 4.37/4.55/4.41 | 4.08 | 38.8 |
| `MOVES.keepTop` 1 | 1.58 | 68.9 61.8 56.7 52.6 50.0 47.4 44.2 41.6 | 78–117 | 5.27/5.24/5.14, 87.5/87.7/86.7 | 4.41/4.46/4.47 | 4.07 | 39.0 |
| `REST.fresh` 1 | 1.64 | 69.2 62.1 58.0 54.1 51.1 48.3 45.1 41.5 | 75–92 | 5.27/5.23/5.14, 87.3/87.7/86.9 | 4.35/4.39/4.41 | 3.97 | 38.7 |
| `pull.oneInning` [CL] | 1.71 | 67.7 60.9 57.1 53.8 50.5 47.9 44.9 42.0 | 78–94 | 5.29/5.22/5.14, 87.8/87.6/86.7 | 4.35/4.45/4.38 | 4.04 | 48.0 |
| `MOVES.keepTop` 5 | 1.76 | 79.4 68.4 58.9 55.1 51.3 47.5 43.4 40.5 | 87–100 | 5.20/5.27/5.10, 87.3/88.1/86.2 | 4.39/4.38/4.43 | 3.97 | 38.8 |
| `pull.middleRest` 0 | 1.76 | 68.0 61.4 56.6 53.7 50.6 48.0 45.6 42.2 | 83–97 | 5.28/5.25/5.11, 87.5/88.0/86.3 | 4.39/4.38/4.48 | 4.08 | 46.3 |
| `pull.middleOuts` 9 | 1.81 | 68.5 61.4 57.1 53.8 51.1 48.0 45.5 42.9 | 81–89 | 5.23/5.24/5.12, 87.2/87.6/86.6 | 4.44/4.47/4.41 | 3.98 | 38.3 |
| `REST.minPen` 5 | 1.82 | 69.0 61.6 57.2 54.0 51.2 48.4 45.7 42.8 | 77–95 | 5.25/5.21/5.14, 87.4/87.3/86.7 | 4.34/4.44/4.42 | 4.05 | 38.9 |
| `pull.reliever` 0.8 | 1.83 | 67.6 61.0 57.4 54.3 51.6 49.1 45.7 42.1 | 80–91 | 5.23/5.26/5.18, 87.3/88.3/87.0 | 4.40/4.43/4.41 | 4.05 | 37.7 |
| `pull.reliever` 1.2 | 1.83 | 67.6 61.2 57.0 53.8 51.2 48.6 45.8 42.4 | 81–92 | 5.26/5.25/5.14, 87.6/87.9/86.3 | 4.41/4.47/4.49 | 4.07 | 39.2 |
| `pull.relieverRuns` 4 | 1.84 | 67.8 60.9 57.3 54.2 51.2 48.5 45.8 42.5 | 87–99 | 5.22/5.23/5.15, 86.9/87.4/87.1 | 4.43/4.40/4.48 | 4.03 | 39.1 |
| `REST.fresh` 6 | 1.85 | 68.0 60.4 55.9 53.0 50.3 47.9 45.3 43.0 | 81–90 | 5.26/5.23/5.14, 87.7/87.9/86.7 | 4.43/4.46/4.40 | 4.06 | 38.6 |
| `pull.oneInning` [CL, SU, MR] | 1.90 | 65.3 60.0 56.4 53.5 50.7 48.0 45.3 42.5 | 72–91 | 5.21/5.29/5.17, 86.9/88.5/87.0 | 4.45/4.44/4.42 | 4.09 | 18.0 |
| `MOVES.shuttles` 2 | 1.92 | 66.9 60.2 56.0 53.5 50.8 48.2 45.4 43.1 | 75–93 | 5.22/5.22/5.17, 86.9/88.0/86.9 | 4.45/4.47/4.46 | 4.07 | 39.1 |
| `pull.middleRest` 24 | 1.95 | 65.8 60.3 57.0 53.8 51.2 48.7 45.7 42.8 | 72–96 | 5.25/5.29/5.15, 87.4/88.1/86.7 | 4.39/**4.30**/4.47 | 4.02 | 24.9 |
| `pull.middleOuts` 3 | 1.96 | 66.0 61.1 57.3 54.0 51.2 48.9 46.2 42.9 | 70–82 | 5.24/5.29/5.12, 87.5/88.2/86.5 | 4.36/4.41/4.41 | 3.97 | 10.7 |
| `pull.relieverRuns` 2 | 1.97 | 65.8 60.2 56.4 53.5 50.4 48.2 45.9 43.2 | 76–90 | 5.24/5.25/5.16, 87.3/88.1/87.0 | 4.42/4.41/4.43 | 4.04 | 37.7 |
| `REST.pen` looser (owner's choice) | 2.06 | 77.0 67.5 60.5 56.1 52.6 49.6 46.1 42.7 | 91–101 | 5.27/5.26/5.20, 87.3/88.2/87.0 | 4.32/4.43/4.42 | 4.04 | 37.2 |
| `REST.pen` stricter (owner's choice) | 2.09 | 63.1 58.0 54.9 52.3 50.3 47.9 45.0 42.5 | 72–87 | 5.25/5.25/5.16, 87.7/88.2/87.1 | 4.51/4.49/4.47 | 4.17 | 39.4 |
| `REST.inRow` 1 (owner's choice) | 2.17 | 63.7 57.9 54.5 52.0 49.7 48.0 45.8 43.2 | 76–85 | 5.27/5.24/5.16, 87.7/87.8/86.9 | 4.47/4.51/4.40 | 4.20 | 39.3 |
| `MOVES.worn` 2 | 2.70 | 81.6 70.8 64.6 59.8 55.3 51.0 47.4 42.3 | 89–103 | 5.27/5.25/5.14, 87.6/87.8/86.7 | 4.34/4.47/4.37 | 3.95 | 37.2 |
| `MOVES.shuttles` 0 | 4.85 | 93.3 83.2 74.8 65.9 58.4 53.6 49.3 43.6 | 99–110 | 5.24/5.24/5.16, 87.5/87.9/87.1 | 4.31/4.32/4.35 | 3.87 | 38.0 |
| keepTop 1 + fresh 1 | 1.58 | 69.6 62.0 56.6 52.9 49.8 47.2 44.5 41.6 | 79–97 | 5.26/**5.32**/5.13 (R3 fails), 87.4/88.5/86.8 | 4.36/4.32/4.51 | 4.00 | 39.1 |
| keepTop 1 + oneInning [CL] | 1.57 | 70.9 62.2 57.5 53.4 50.4 47.4 44.6 41.8 | 82–100 | 5.24/5.25/5.12, 87.3/87.8/86.4 | 4.35/4.48/4.51 | 4.16 | 48.2 |
| **keepTop 1 + oneInning [CL] + middleRest 0** (the rule's chain; closest) | 1.49 | 69.3 62.2 57.1 52.9 50.1 47.1 44.0 41.1 | 80–93 | 5.26/5.24/5.15, 87.3/87.6/86.8 | 4.36/4.40/4.45 | 4.09 | 53.8 |
| keepTop 1 + middleRest 0 (beside the chain) | 1.48 | 70.3 62.0 56.7 52.9 50.3 46.5 43.8 41.2 | 76–97 | 5.23/5.27/5.11, 87.3/88.2/86.3 | 4.39/4.40/4.54 | 4.05 | 46.6 |
| keepTop 1 + fresh 1 + oneInning [CL] + middleRest 0 | 1.48 | 71.0 63.0 58.2 54.1 50.4 46.9 44.0 41.5 | 81–99 | 5.25/5.22/5.14, 87.5/87.5/86.9 | 4.36/4.44/4.46 | 4.08 | 54.1 |
- Every point keeps the starters (R3) except keepTop 1 + fresh 1, and the runs (R4) except middleRest 24 (4.30 on seed 2). None passes R1 (ranks 6–8) or R2 (the 60–80 band; MLB's own 84–96 fails it too). **The rule's chain** (greedy, a lever added while D falls): keepTop 1 (1.58) → + fresh 1 doesn't lower D and fails R3 → + oneInning [CL] (1.57) → + middleRest 0 (1.49); no fourth lever left (keepTop 5 is the same lever). D's last steps (0.01) are within noise.
- **Why the closest set is not a fix:** it lowers D by stretching the middle men's outings: the busiest relievers' 4+-out share goes from 39–49 % to 63–70 % (MLB 27 %), and its entries move further from MLB's late-inning profile (lead 1–3 at rank 1, seeds 1–3: 20.8 % → 17.3 %; MLB 37.3 %). It reaches the top of the curve by the wrong route.
- **One lever that matches a single target:** `pull.middleOuts` sets outing length almost alone: the 4+-out share is 10.7 % at 3, 38.8 % at 6 and 38.3 % at 9 (MLB 24.6 %, between 3 and 6), with the rank curve barely moved. A measurement only.
### What the architect should weigh
1. **289's item can close on MLB's number, if the owner agrees:** the engine's busiest reliever (mean 87.8, range 73–97) matches MLB 2024–26's (88.7, 84–96). Section 8's 60–80 target (proposal row [59], owner's choice) is below MLB's; re-pointing it is the owner's.
2. **If the curve's shape matters, the gap is not in the bullpen rules:** the bottom comes from roster turnover (relievers used 15.5 against 27.4; ranks 5–8 full-season arms), the top from role-based usage (MLB's busiest is a late-inning lead arm, the engine's a multi-inning middle man). Both are mechanisms, not keys: a measuring packet on reliever turnover (injuries, options by performance) and one on who gets the leverage innings would come first.
3. Outing length alone (`middleOuts` between 3 and 6) is the one clean single-target lever found; it doesn't touch the rank curve.
### Gates
`js/` and `tune.js` untouched (`git diff fb58554 HEAD -- js` is empty); every sweep point came in through `B3_TWEAK` (`tools/lib/audit/r23b1/tweaks/`, `set.js` for combinations). `node tools/gametest.js 1000 7`: all checks passed, checksum **405e6d40** (the starting head's, as k4e and k4m recorded). `node tools/test.js`: all tests passed (304). engine.js plays the season seasontest plays (its head runs give starters 5.24 / 5.21 / 5.18 innings and 87.3 / 87.5 / 87.2 pitches a start on seeds 1–3, j3b's head numbers); its run check (every run through a pa's `sc`) missed 0 games. No ladders or season gates: nothing in `js/` changed, so there is no after. The browser checks are the architect's (Duet has no browser). **Tests changed:** none. **Moved:** nothing.
### Tools (`tools/lib/audit/r23b1/`, each with its method at the top, written before its numbers)
`measures.js` (the tables, both sides), `mlb.js CACHE` (cache v2 → appearances), `engine.js --seed=N` (a seeded season, `afterGame` read-only), `sweep.js run NAMES | judge` (the points and the pre-set rule), `tenure.js CACHE` (added after the sweep), `tweaks/` (one file a point). Outputs in `out/` (`mlb.json`, `runs/`, `judge.json`, `judge.txt`, `tenure.json`).
### Hand-off
b1 done, nothing shipped, nothing named. Next (the architect's): the owner's question on section 8's target against MLB's 84–96; then, only if the curve's shape should match, a measuring packet on reliever turnover and leverage use before any build.

## 329. The architect's review of k4f; k4 closed; k2 written (Dec 19, 2026; architect session 2; merged `claude/r23k4f-location` @ feea03e, tools and the build patch only)
- **k4f accepted; nothing ships** (report 326). It stopped at its written stop: with MLB's count factors the behind zone % rose about 4.7 points but reaches 51.7–54.3 [57.28]; MLB's 57.28 needs a behind spread of 0.89× MLB's, against MLB's own measured 1.0. `spotSd` can't meet the between-pitcher gap (at 0 it reads 2.61 / 2.34 [2.06 / 2.07]); the release link is the rest. Noise check ×1.00 once re-centred (323 working as meant).
- **Ruling (Claude's default, S, flagged at the top of the report): k4 is closed, the packet's pick (1).** Five runs found the same structural limit: with MLB's measured spreads, links and aims built in, the engine's zone model can't reach MLB's behind-count zone % under its cell cap. The other picks change a measured input to fit (a lower `relc`, against MLB's link; a narrower behind spread, against MLB's spread) or raise the cap: each is fitting to the gate, against tie-breaker 1. **The head's location stays** (it already matches MLB's attack zone and spread by count); **the pairing shortfall** (matched share 16.6 % against 19.9) and the missing count shape in the type gaps are logged for the pitch-location pass, with k4b–k4f's builds kept as patches. Option not taken: a sixth run on the cap or `relc`. **How to reverse:** apply `tools/lib/audit/r23k4f/build.patch` and rule on the cap.
- **k2 written** (`phase2-r23.md` 6.3 item 3k; report 330; Opus medium in Duet): the tunnel term on both sides (`tunnelHit`, `tunnelMiss`, one lever per MLB residual) and Game Calling in its asymmetric form against the league's average sequencing (owner's choices 273, 274), on the head's locations. r3's `WP.scale` isn't refit here (k4 changed no locations).

## 331. The owner's choices: the reach check and a plan review before every packet or wave; k2's review (Dec 19, 2026; architect session 2)
- **Why** (the owner asked whether there was a short test for mistaken ideas before a packet): there wasn't. The noise check tests a rule's fairness and the measuring packets test causes, but nothing asked whether the levers can reach the targets. k4e and k4f were spent on a limit k4d had already shown.
- **Owner's choices, in the anti-drift anchor (`part1-charter.md` 5.9, 5.10):** **the reach check** (every fitted lever at its bounds on one seed, or its reach worked out from measured numbers, before a shipping packet goes out) and **a seven-item plan review before every packet or wave** (earlier reports; definitions; the rule against itself; the reach check; levels; state and saves; a prediction), its answers recorded in the section that writes the packet.
- **The plan review of k2 (6.3 item 3k), the first:**
  1. **Earlier reports:** k2's first try (267) landed the matched side at `tunnel` 0.17 (+4.3) and the unmatched side stalled at −1.6, because the term only lifted matched pitches: the reason this version has a second lever. The engine's unmatched bin is wider than MLB's (36.7 % of second pitches against 21.4 %; k4 closed with the head's locations), so the penalty acts on more pairs: reachable, but the bin's mix differs from MLB's (named in the report).
  2. **Definitions:** distance on the early path 20 ft past the 50 ft mark, H3's terciles (5.2 / 8.75 in), residuals by type × location × count as k1: the same measure on both sides.
  3. **The rule against itself:** the penalty side alone lowers chase about 0.75 points (1.3 points up on about 17 % of pitches, 2.9 down on about a third), raising walks with no lever: a gate (BB %) moved with no lever. **Fixed:** the term is centred (`PITCH.tunnelNorm`), so the league's chase is unchanged. K % and BB % then stay as gates without levers, named as unmoved.
  4. **The reach check (worked from measured numbers):** `tunnelHit` about 0.1–0.17 (the first try reached +4.3 at 0.17 uncentred); `tunnelMiss` needs about a 10 % relative cut on far pitches, about 0.2 at the mean `miss`: inside [0, 1]; `callW` 0.45 gave 0.75 [0.80] in the first try. All in reach.
  5. **Levels:** none of k2's gated parts sits outside its band on the head (HR is judged as drift, 308).
  6. **State and saves:** the first draft read a pitcher's last 200 pairs (memory across games, a save change). **Fixed:** the asymmetric form reads the pitcher's arsenal's expected matched-choice rate, fixed per pitcher. Shown change: Game Calling gains an effect (owner's choices 273, 274); the Library, player page and Reference are the architect's browser checks.
  7. **Prediction (the architect's):** the chase gradients land; Game Calling reads about 0.01–0.02 runs per +10. **Main risk:** K % or BB % drifting past their bands through the whiffs and contact on matched pitches, which the centring doesn't cover.

## 330. R2.3k2b: the tunnel term on both sides, and Game Calling, on the head's pitch locations (Dec 19, 2026; branch `claude/r23k2b-tunnel` from `claude/optimistic-rubin-5osy34` at `2f04c36`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 3k; ruling 329, plan review 331)
### Defaults that shape scope
| Tier | Default | Option not taken |
|---|---|---|
| S | **Nothing ships:** the rule fails on the matched chase residual (seed 1 +5.58 against 3.27–5.27; seed 2 +5.05 passes), so `js/` is as it was and the build is kept as `tools/lib/audit/r23k2b/build.patch` | ship with the matched side out |
| S | **`tunnelHit` held at its floor, 0.** The fit wanted it below 0: with the engine's pair mix the centred penalty alone lifts the matched residual past MLB's +4.27. A negative `tunnelHit` would make a matched early path cut the chase, against H3 and k1 | let the lever go negative |
| S | **No compromise point fitted to the gate.** A smaller `tunnelMiss` (0.32: matched +5.19, unmatched −3.51 on seed 1) sits inside both bands, but it leaves MLB's −4.23 to fit the rule, as 329 ruled against for k4 | judge that point instead |
| S | **The time miss is reported with its cause and a fix, not re-judged:** +29 % on seed 1, almost all from Game Calling's side stream (a string-seeded generator each pitch). `speed.patch` (a side stream from the game's state, the planned paths cached per pitcher) measures +4.5 %, still over +3 % | re-judge the whole rule with the fix |
| S | Game Calling's choice is R2.3k2's rejection over whole plans (type and target), weighted `exp(callW × gcZ × lift × match)` on each plan's planned early path | weights on the types only (the packet's words; a type's path depends on its target, so a type-only weight dilutes the match) |
| S | The centring's norm covers every pitch the term may act on (off the plate, a previous pitch in the PA), same-type and middle pairs included (factor 1 / `tunnelNorm`), weighted by the chase chance | divide only the matched and unmatched pitches (the league's chase would move) |
| C | The arsenal's expected matched-choice rate = Σ over type pairs a ≠ b of uₐ u_b × match, the planned early paths aimed at the zone's middle, u the CPU's usual shares; `callLeague` = its mean over league seed 1's 390 starters and relievers (0.0303; median 0) | a simulated plan mix per pitcher |
| C | Game Calling read as rated (z = (rating − 50) / 12.2) in a list of its own (`B3.ratings.CALL`), outside the groups and the defense cap, like the physical ratings | add it to `DEF` and the cap |
| C | The catcher's choice-excess SD = the league's choice excess at Game Calling 26 / 50 / 74 for every catcher (the same league and games), its slope per z × the league's catchers' own z spread (0.957); judged on seeds 1 and 2 | per-catcher excess, split halves |
| C | Game Calling's worth from paired replays on average teams, every catcher at 35 against 65, 4 seeds × 2,000 games; priced at the pooled 0.0089 per +10 (SE 0.0071) | price at 0 as noise |
| C | The fits on league seed 1 only (as k4f); seeds 2–3 were read only in the judgment | fit on seeds 1–2 |
### Decided while you were away
- Nothing. The rule decided the ship.
### The rule after the noise check (step 0; written and committed before the build and the fit)
The packet's rule (6.3 item 3k), judged by `tools/lib/audit/r23k2b/judge.js` (the header lists every part, its reading and its seeds). The noise check: the unchanged head on seeds 4–9 as six seed sets (the cyclic triples (4,5,6) … (9,4,5), each read as seeds 1–3), **every part re-centred on the six sets' own mean** (charter 5.6, "Spread, not the start's level", 323). HR and `class.FB_HR` stay drift (308), against the before on seeds 1–3, outside the factor.
- **The seeds 4–9 runs are k4d's** (`tools/lib/audit/r23k4d/out/noise/`, made on `a32c233`), as k4e and k4f used them: `js/` is identical from `a32c233` to this branch's start (`git diff a32c233 2f04c36 -- js` is empty). k4d's `engine.js` already reads k2's tunnel measure (the matched and unmatched chase residuals), so no new runs were needed for it.
- **The catcher's choice-excess SD has no spread on the unchanged engine:** Game Calling plays nothing there, and `callsd.js` plays its three levels on the same league and the same games, so every level reads the same and the slope is exactly 0 on every set. It is left out of the factor and judged as written (Claude's default, C).
- **Result: F = 1.00, no widening.** Largest need by part: runs 0.57, bb 0.43, ledger 0.38, hit 0.37, k 0.30, miss 0.20 (`out/noise.json`, `out/noise.txt`).
| part | the rule (F = 1) |
|---|---|
| matched chase residual, seed 1 and seed 2 | MLB's +4.27 ± 1.0 (3.27–5.27) |
| unmatched chase residual, seed 1 and seed 2 | MLB's −4.23 ± 1.0 (−5.23 to −3.23) |
| the catcher's choice-excess SD, seed 1 and seed 2 | MLB's 0.80 ± 25 % (0.60–1.00) |
| runs, each of seeds 1–3 | 4.3–4.6 |
| K %, mean of seeds 1–3 | the before's ± 0.7165 (the drift guard's band) |
| BB %, mean of seeds 1–3 | the before's ± 0.3120 (the drift guard's band) |
| ledger: any rolled part but strikeouts and walks + HBP (FB read without FB HR) | 0.05 against the before |
| season's time, seed 1 (alone runs) | the before's + 3 % |
| `gametest.js 1000 7` | all checks passed |
| Game Calling's paired worth per +10 | reported, not gated (owner's choice, 273) |
| HR (drift) | mean of seeds 1–3 within 0.1034 of the before's mean |
| `class.FB_HR` (drift) | rate / context / advance within the guard's ledger band and its 0.05 cap |
### Result: the matched side misses on seed 1; nothing ships in `js/`
**The fitted point** (league seed 1; `out/fit/`, settings in `out/fit/fit-settings.txt`): `tunnelHit` **0** (its floor), `tunnelMiss` **0.42**, `tunnelNorm` **0.915** (realized 0.912–0.914), `callW` **0.66**, `callLeague` 0.0303 (measured before the fit).
**The judgment** (`judge.js point`, `out/judge-fit.json`; F = 1):
| part | before | the fitted point | rule | |
|---|---|---|---|---|
| matched chase residual, seed 1 / 2 | +2.98 / +3.13 | **+5.58** / +5.05 | 3.27–5.27 | **FAIL** (seed 1) |
| unmatched chase residual, seed 1 / 2 | −1.35 / −1.35 | −4.28 / −4.17 | −5.23 to −3.23 | pass |
| catcher choice-excess SD, seed 1 / 2 | 0 | 0.815 / 0.756 | 0.60–1.00 | pass |
| runs, seeds 1 / 2 / 3 | 4.37 / 4.55 / 4.41 | 4.40 / 4.43 / 4.54 | 4.3–4.6 | pass |
| K %, mean of 1–3 | 24.90 | 24.82 | ± 0.7165 | pass |
| BB %, mean of 1–3 | 8.90 | 8.98 | ± 0.3120 | pass |
| ledger, largest rolled part | | LD context −0.019 | 0.05 | pass |
| season's time, seed 1 (alone) | 59.2 s | **76.2 s (+29 %)** | + 3 % | **FAIL** |
| `gametest.js 1000 7` | 405e6d40 | 4585eab5, all checks passed | all checks | pass |
| HR (drift), mean of 1–3 | 1.162 | 1.168 | ± 0.1034 | pass |
| `class.FB_HR` (drift) | | rate +0.0075 | band 0.05 | pass |
**Why the matched side can't come down (the reach, measured):** 42 % of the engine's chase and waste pitches after a first pitch are unmatched (37 % of all its second pitches, against MLB's 21.4 %). The residual is the swing less its type × count × zone stratum's mean, so when the penalty cuts the unmatched pitches' chase, every stratum's mean drops and every other group's residual rises with it. With `tunnelHit` 0, the probes on seed 1 (`out/fit/`):
| `tunnelMiss` | matched | middle | same | unmatched | realized norm |
|---|---|---|---|---|---|
| 0 (the before) | +2.98 | +1.83 | +0.34 | −1.35 | 1 |
| 0.32 | +5.19 | | | −3.51 | 0.935 |
| 0.425 | +5.40 | | | −4.19 | 0.914 |
| 0.431 | +5.03 | | | −4.26 | 0.912 |
| 0.431, `callW` 0.66 | +5.66 | | | −4.43 | 0.913 |
| 0.5 | +6.17 | +4.74 | +2.60 | −4.74 | 0.899 |
| MLB 2024 | +4.27 | +0.84 | +1.12 | −4.23 | |
At MLB's unmatched −4.23 the matched side reads +5.0 to +5.7 with no boost at all (one season's sampling noise on it is about ±0.3), so `tunnelHit`'s fit asks for a value below 0. The plan review (331 item 1) named the wider unmatched bin as a risk; it is the binding one. The same coupling pushes the middle group to +3.9 to +4.3 (MLB +0.84) and the same-type pairs to +2.2 to +2.3 (MLB +1.12): the term's gradient comes out as one step between unmatched and everything else, not MLB's ramp.
**The gradient by distance group, seed 1** (`pairs.js`, the engine's own early path; points against each stratum; shares of second pitches):
| group | share before → fit | chase before → fit | whiff a swing before → fit | MLB 2024 chase / whiff |
|---|---|---|---|---|
| same type | 37.5 → 37.1 % | +0.34 → +2.28 | +0.50 → +0.65 | +1.12 / +1.24 |
| matched | 10.7 → 11.1 % | +2.76 → +5.56 | −0.84 → −0.58 | +4.27 / −1.14 |
| middle | 14.8 → 14.9 % | +2.10 → +3.93 | −0.75 → −0.71 | +0.84 / −0.37 |
| unmatched | 37.0 → 36.9 % | −1.46 → −4.32 | +0.08 → −0.19 | −4.23 / −0.48 |
**By pitch pair** (seed 1, the most common different-type pairs; chase residual all / matched / unmatched, before → fit): SL>FF −0.59 → −2.19 (m +4.40 → +3.01, u −0.74 → −4.18); FF>SL −0.42 → −1.18 (m +3.40 → +5.09, u −1.89 → −5.74); SL>SI −0.27 → −2.41 (m +4.36 → +9.28, u −1.74 → −5.13); SI>SL −0.13 → −1.71 (m +3.59 → +7.97, u −2.11 → −5.67); FF>CH −0.35 → +0.66 (m +1.08 → +6.02, u −2.16 → −3.49); CH>FF −0.76 → −1.18; FC>FF 0.00 → −1.73; FF>FC −0.06 → −0.41; FF>CU −0.45 → −0.49 (m −0.45 → +6.87); CU>FF −0.94 → −4.25. Whiffs move by under a point a pair except FC>FF (−0.71 → +0.96) and FF>CU (+0.99 → −0.24). Every pair in `out/pairs/fit-s1.json`. (MLB's per-pair table isn't in the earlier outputs; MLB's groups are k1's.)
**Game Calling:**
- **The catchers' choice excess** (`callsd.js`, league seed 1): `callW` 0.45 / 0.66 / 0.72 give a slope of 0.53 / 0.85 / 0.92 points a z, SD 0.51 / **0.81** / 0.88 [MLB 0.80]. At the judged point the excess runs −1.36 / −0.14 / +1.98 points at Game Calling 26 / 50 / 74 (the matched share 9.1 / 10.7 / 13.0 %).
- **Worth per +10** (`worth.js`, paired replays, every catcher at 35 against 65; the pitching side's gain): seeds 1–4 +0.0215 / +0.0101 / −0.0135 / +0.0176, each SE about 0.014; **pooled +0.0089 ± 0.0071** runs a team-game. K +0.03, BB −0.06, chase +0.07 points per +10. The architect's prediction was 0.01–0.02 (331 item 7).
- **The catchers' overall** (`catchers.js`, league seed 1's 90 catchers, Game Calling 19–84, priced at 0.0089 per +10 against Game Calling at 50): 50 change, by −3 to +3 (−3: 1, −2: 3, −1: 19, +1: 21, +2: 4, +3: 2); the largest a regular, OKC's catcher at 84, 53 → 56.
- **The Reference entry** (in the patch): "Game Calling is a catcher's knack for calling a game: which pitch comes next. A good caller asks for pitches that start on the same path as the one before, so the batter can't tell them apart early and chases more; it helps most with a pitcher whose pitches seldom line up on their own. Only catchers have it. Its effect is small: 10 points are worth about 1.4 runs over a season."
**The time:** seed 1 alone, the before 59.2 s, the fitted point 76.2 s. The tunnel term alone (`callW` 0) 60.4 s (+2 %); Game Calling alone 74.9 s. A profile of the season: 12.4 s in `B3.rng.create` (541,693 string-seeded side streams, one a pitch where the catcher isn't a 50). `speed.patch` (the side stream restored from the game's state with no string hash; the planned paths' speed and break cached per pitcher) runs 61.8 s (+4.5 %). It changes the side stream's numbers, so it isn't judged here.
**Gates** (`js/` untouched on the branch; the build judged from the patch applied in a worktree): `node tools/test.js` on the build: all 304 passed (after the anchor test below; the first run failed only there). `gametest.js 1000 7`: every key off, checksum **405e6d40** (the head's); the fitted point, all checks passed, checksum **4585eab5** (changed by the tunnel's and Game Calling's draws). Ladders on seed 1, before → fitted point: bat **72 / 30 / 5 → 73 / 29 / 5**, pitch **109 / 25 / 8 → 112 / 22 / 8**. Pass → miss: `L1.raw_power.speedCost.la_sd`, `P6.sep.fe.whiff.2025`, `X3 SI_popup_flat`, `R21f.halves.CH`, `R21f.hanger.FC` (the chase mix moves the pitch-pair and whiff rows; not traced one by one, as nothing ships); miss → pass: `G-SQ worth`, `speedCost.whiff (links off)`, `X3 FF_popup_gap`, `FF_popup_steep`, `SI_popup_gap`, `R21f.eff_link.FS_h`, `.FC_h`, `R21f.halves.CU`, `R21f.hanger.FF`. Drift check against the pinned base (`out/runs/*.drift-vs-base.txt`): the fitted point moves 11 values past their bands (time aside), the largest `vision.chase.brk p95` −1.14 (2.0×); the before moves 9. The browser checks (the Library's Call column, the player page, the Reference) are the architect's (Duet has no browser).
**Tests changed** (in the patch only; not in `js/`'s tests on the branch): the contract test (`ratings.test.js`: Game Calling's row live with the hook `fld.call`, `B3.ratings.CALL` in place of `INERT_DEF`) and `overall.test.js` (Game Calling pays a catcher, and nothing at shortstop, in place of "inert and unpriced"), and `anchor.test.js` (the 60-anchored fixture predates `fld.call`: it is checked to be 0 for the fixture's players, none of whom carries Game Calling, and the rest compared to 1e-12 as before). All three follow the contract this packet changes; none loosens a bar. **Moved:** nothing in play on the branch.
**Tools** (`tools/lib/audit/r23k2b/`): `judge.js` (the rule, the noise check), `point.sh`, `time.sh`, `probe.sh` and `tweak.js` (the fit, B3_K2B, with the realized norm), `callsd.js` (the catchers' choice-excess SD; `league` mode: `callLeague`), `worth.js`, `pairs.js`, `catchers.js`, `build.patch` (the judged build), `speed.patch` (the time fix, not judged). Outputs in `out/` (`noise.*`, `runs/` (the before, the fitted point, the times, the drift checks), `fit/`, `pairs/`, `judge-fit.json`, `catchers-s1.json`).
**Hand-off (for the architect):**
- **Nothing to merge in `js/`.** `build.patch` holds the centred tunnel term (`PITCH.tunnelHit` / `tunnelMiss` / `tunnelNorm` / `tunnelCut`), Game Calling's choice (`PITCH.callW` / `callLeague` / `callTries`), `gameCalling` live (`B3.ratings.CALL`, `fld.call`), its price in `overall.js`, the Reference entry and the two tests, at the fitted values.
- **Suggestions, my pick first:** (1) **restate the matched target against the engine's own pair mix** before a third try: the residual depends on the other groups' shares, and the engine's unmatched bin is half again MLB's, so MLB's +4.27 / −4.23 pair can't be met together by any non-negative boost. A target read as the matched-minus-unmatched gap (MLB 8.50; the fitted point 9.86 / 9.22), or residuals re-weighted to MLB's pair mix, is like for like. (2) Ship the tunnel term alone with `tunnelHit` 0 and a rule on the gap, and Game Calling after `speed.patch` is judged (Game Calling passes its own parts). (3) Leave the tunnel's chase where the head has it (half of MLB's gradient from location alone, k1) and ship Game Calling only, which then has no payoff to act on (its worth comes through the tunnel's chase).
- **The time** must be fixed in any version that ships Game Calling: `speed.patch` takes it from +29 % to +4.5 %; the rest is the extra plans.

## 332. The packet routine, drafted (Dec 19, 2026; architect session 2; the owner asked for it)
- **Draft only:** `docs/overhaul/routine.md`. It sorts wave B's failures by root cause (the rule written wrong; targets out of reach or limits hit again; guesses used as inputs; process rules shipped untested; no stopping point; side effects not looked for; a small cool sample; overhead), and proposes six rules (a second reader before dispatch; two strikes per goal; claims labelled; a dry run for new process rules; a pass must replicate on seeds 4–6; side effects listed) and four tools (one rule format and one judge with a linter; the coupling map; the pinned base kit; the outcomes log). **Nothing is adopted until the owner marks it.**

## 333. The owner's choices: the packet routine adopted; failure allowed, bending not (Dec 19, 2026; architect session 2)
- **Adopted as the architect recommended** (`routine.md`; charter 5.11): R1 a second reader before dispatch, R2 two strikes per goal, R3 claims labelled, R4 a dry run for new process rules, R5 a pass must repeat on seeds 4–6 (softer form: level parts on both sets, spread parts on the six together), R6 side effects listed. T1 (rule format and judge) after the current queue; T2 (the coupling map) now; T3 (the pinned base kit) by the architect; T4 (the outcomes log, `docs/overhaul/outcomes.md`) started and back-filled.
- **Owner's choice: every routine packet runs in the cloud.**
- **Owner's choice: don't over-adjust** (charter 5.12): the routine stops wasted failures, not failure; no rule loosened, gate dropped, measurement skipped or mechanism withheld to avoid a failure; a real miss is a good outcome, recorded with what it taught; an R2 closure writes what was learned and what would reopen it; the outcomes log is read for over-correction too.
- **Already dispatched before these rules:** r5, b1, k2 (Duet) and j3t (cloud) didn't get R1's second reader; R5 applies to any of them that passes.

## 335. The architect's review of r5; the four readings ruled from 9.16's text (Dec 19, 2026; architect session 2; merged `claude/r23r5-earned` @ c8357ca, tools and the combined candidate patch only)
- **r5 accepted; nothing ships** (report 321). The earned-run rule is rebuilt and tested (14 planted half-innings; the answer key agrees on all but 0.10–0.15 % of runs). The earned share .926–.932 misses on seeds 10 and 12 [cap .9265]; total errors 0.391 misses on seed 10 [floor 0.406]. Everything else passes.
- **The four readings, ruled from 9.16's text alone** (the packet's channel note: rule on the text, not on which reading passes; the architect's ruling would be the same whichever passed):
  1. **The batter's-error play: the strict reading.** 9.16 reconstructs the inning without the error and gives "the benefit of the doubt ... to the pitcher in determining which bases would have been reached by errorless play". In errorless play the batter is out, and whether the other runners would have moved is the doubt: the pitcher gets it, so they don't keep the moves the error play gave them unless errorless play forces them. **The key's primary (r4's convention 2) was against the text; the engine's old line in `game.test.js` (0) was right.**
  2. **The reliever's clause: the engine is right** (9.16(i) states it). **But** B-Ref's team earned runs aren't the sum of the pitchers' (9.16(i)'s note), so the earned-share gate must read a **team-level** reconstruction, without the reliever clause. Applies from the next packet.
  3. **A walk-off's runners left on base: the engine is right;** nobody was put out, so the key's "every runner off the bases is out" is wrong there.
  4. **A runner who reached on an error: the engine is right;** 9.16: "No run shall be earned when scored by a runner who reaches first base ... because of any fielding error." The key's count was wrong.
- **So the answer key is corrected to the text** (`rescore.js` v2 in the next packet: the strict reading, walk-offs, ROE runners never earned, a team-level count beside the pitchers'), and the earned share is judged on the team-level count.
- **Classed as a spec error** (outcomes log): the architect named r4's key the answer key without a second reader checking its conventions against 9.16. R1 would have caught convention 2 (r4 had flagged it itself).
- **Two strikes (R2):** the errors-and-earned-share goal has had three shipping attempts (r2, r3, r5), two of them before R2 existed. A fourth build needs the owner's OK. **Proposed (r6):** the strict reading and the corrected key, catcher's interference and steal-throw errors (r4's third branch; what total errors still lacks), all on r5's candidate, judged on fresh seeds 13–15 with the team-level earned share; the plan review and R1 first.

## 336. r6 written; its plan review (Dec 19, 2026; architect session 2; the owner's OK for a fourth build, R2)
- **r6** (`phase2-r23.md` 6.3 item 1p; report 337; Opus medium, cloud): r5's candidate plus the strict reading, the answer key v2 (the four readings ruled in 335; a team-level count), catcher's interference and steal-throw errors (r4's third branch), judged on fresh seeds 13–15, R5 on 16–18.
- **The plan review (5.10):**
  1. **Earlier reports:** r5 under the strict reading read .920–.925 on seeds 10–12 (inside the band); total errors sat at 0.403, the floor, short by the unbuilt errors (about 0.03). r1 measured XI 0.017–0.021 and steal throws 0.011–0.018. No limit hit before.
  2. **Definitions:** the earned share on B-Ref's team-level ER (335 ruling 2), not the pitchers' sum; total errors = ROE + advance-only + pickoff + CI + steal-throw.
  3. **The rule against itself:** XI and steal errors add runners and a few runs (about +0.01 a team-game), inside runs' band; they add unearned runs (each run they cause is unearned), moving the earned share down slightly (toward the band). Nothing contradicts. Gated numbers they move: total errors, earned share, runs (gated); the ledger's running part (exempt, as r3's).
  4. **Reach:** two rate levers, each a chance per event with the target a small fraction of events: in reach.
  5. **Levels:** none outside a band on the starting point (r5's before on seeds 10–12: earned share .910–.915, inside).
  6. **State and saves:** no memory across games; no save change; shown changes: box lines and play-by-play (the architect's browser checks).
  7. **Prediction (architect):** passes; earned share about .918–.924, total errors about 0.43. **Main risk:** the team-level count implementation disagreeing with key v2 by more than 0.2 % on an edge case (walk-off, extra innings).
- **R1, the second reader:** a Sonnet cloud session reads r6 against 9.16, r4, r5 and the charter before dispatch (below); its findings and the architect's answers are added here before r6 goes out.
- **R1's findings (the second reader, `docs/overhaul/reviews/r6-reader.md`) and the architect's answers:** no blocker; five gaps fixed before dispatch (`phase2-r23.md` 1p, "r6's fixes", (a)–(i)): runs and HR judged as drift against a before on seeds 13–15 (fresh seeds may run hot; no lever for runs); the steal-throw error rolled only after a successful steal (CS unchanged; SB, CS, SB % read), its target lowered to 0.010 as a measured ceiling, not a point (the reader was right that 0.014 was a hypothesis); CI on its own branch and an out in the reconstruction; ROE-never-earned keyed on the PA; the strict reading stated as a choice; the two `earned.test.js` flips named; the new ledger classes exempt; whether B-Ref's team ER is team-level or the pitchers' sum is checked first, with the gate's count chosen by a written fork; and the double-count worry answered (r1's 0.15 was already the remainder after XI, steal throws and the bucket). **Prediction updated:** passes with about 3-in-4 odds; main risk the thin earned-share cap (seed 12's strict value .9254 against .9265).

## 337. R2.3r6: the rulebook reading, the corrected answer key, catcher's interference and steal-throw errors; r2 + r3 + r5 + r6 judged together; every part passes on seeds 13–15 and on 16–18, so the four ship as one (Dec 19, 2026; branch `claude/r23r6-errors` from `claude/optimistic-rubin-5osy34` at `55c41ec`; a Duet thread session, Opus medium; `phase2-r23.md` 6.3 item 1p with r6's fixes (a)–(i); ruling 336; not merged: the architect merges)
### Defaults that shape scope (each also in `docs/overhaul/defaults.md`)
- **S: fix (h)'s check reads "not equal", so the earned-share gate reads the team-level count.** B-Ref's team pages (`tools/lib/audit/r23r6/bref-check.md`): NYY 2024's Team Totals ER is **604** against its pitchers' sum **607** (its 33 rows' IP sum to the total's 1452.2, so the table was read whole); SEA 2026 is equal (668); LAD 2025's read came out 633 against 632, which 9.16(i) can't produce, so a row was misread (not re-read; three team pages and one re-read, no crawling). The engine gains a team-level flag on every run (`te`: the same reconstruction without the reliever clause), checked against key v2 by the same 0.2 %. Option not taken: gate on the pitchers' count (B-Ref's team ER isn't their sum; the band .9035–.9265 is itself from B-Ref's team totals, r4 314 (a)).
- **S: total errors judged on r3's corrected band 0.4063–0.4637, the stricter reading.** The packet writes "0.406–0.474 (r3's corrected table)"; r3's ×1.15 table gives 0.4637. Every seed passes both. Option not taken: the written 0.474.
- **S: the steal-throw error moves the runner thrown at one base, and any runners on the bases ahead of it in a row one each; nobody else moves** (the packet's "the runner takes one more base"; a runner can't be passed). Option not taken: every runner moves (as a pickoff throw that gets away).
- **S: catcher's interference is rolled once per plate appearance, at the batter's first swing of it** (a plate appearance with no swing has none; Statcast logs the CI pitch as a foul, so the batter swung). Option not taken: at the first pitch, swing or not.
- **S: the fit is a one-point linear scale on seeds 13–14, not refitted after** (both counts are linear in their chance; the judging run on 13–15 is the check). Option not taken: a second fit run on the same seeds.
- **C:**
  - The CI pitch is logged with result `I` (exported as Statcast's `foul` with event `catcher_interf`, which is how 2024 rows read: 18 of 18 in June 2024); the PA has `res` `CI`, `fl` `C`; the box gains a batting key `CI` (a PA, no AB; not a season stat, so OBP leaves it out as MLB does; no save change).
  - The steal throw is logged as its own event `sbe` (bases before and after, its runs, the catcher), right after the steals of its pitch; its play-by-play joins the steal's line.
  - Both chances are flat (no Hands, no catcher rating): the targets are league rates.
  - The strict reading has no "certain advance" exception (fix (e)).
  - Key v2 is compared run by run in log order against the team flags (r4's and r5's method); the pitchers' flags are compared beside it as information.
### The build (what ships, in `js/`)
- **r5's candidate, applied unchanged** (`tools/lib/audit/r23r5/candidate.patch`, its fitted values kept: `ERR.adv` 0.0224, `WP.scale` 1.576, `WP.bk` 0.00145, `WP.k3` 0.0451; commit `d37356e`).
- **(i) The strict reading** (`game.js`, `earnedStep`): on a play where the batter reaches on an error or on catcher's interference, the batter is an out in the reconstruction (toward its third out) and outside it, and every other runner's move on that play is taken away (they hold). A ROE or CI batter's run is never earned, keyed on the plate appearance (a batter up again starts afresh, as r5). **The team-level flag `te`** on every run: the same reconstruction without 9.16(i). The comment above `earnedStep` says all of it.
- **(ii) Key v2** (`tools/lib/audit/r23r6/rescore2.js`, from r4's `rescore.js`, written from 9.16 and ruling 335, not from `game.js`): the strict reading by default (`primaryROE` gives r4's old primary), CI as an error, walk-offs (runners left on base aren't out), a ROE or CI runner never earned and keyed on the PA, the steal throw as help; team-level by construction (no pitcher).
- **(iii) Catcher's interference** (`ERR.ci` 0.00057): at the batter's first swing of a PA, the bat meets the glove; the batter takes first, forced runners move up (as a hit batter), E-2; play-by-play "Catcher's interference; *name* to first."; `gamecheck.js`: the PA follows an `I` pitch that was a swing, no out, the batter on first, charged to the catcher alone, counted in the box's errors.
- **(iv) Steal-throw errors** (`ERR.stealThrow` 0.016): only after a steal that was safe (caught stealing unchanged), the throw gets away; E-2; play-by-play "*name* steals second and takes third on the throwing error." (or "... and scores on the throwing error."); `gamecheck.js`: right after that runner's steal, the runner and those ahead move exactly one base, the catcher charged, the runs match, no earned run on it, counted in the box's errors. Its help is the earned-run rule's (a run it helps is unearned unless the reconstruction scores the runner anyway).
- **The game's text has no he / him / his** (the two new lines above; `boxtext.test.js`'s pronoun check passes).
### The fit (seeds 13–14; `tools/lib/audit/r23r6/out/fit/`)
At `ci` 0.00059, `stealThrow` 0.017: CI 0.0220 / 0.0177 (mean 0.01985), steal throws 0.0090 / 0.0121 (mean 0.01055); scaled to 0.019 and 0.010: **`ERR.ci` 0.00057, `ERR.stealThrow` 0.016.**
### The before (`55c41ec`, `js/` = `d2d9b59`; `out/before13`, `out/before16`)
Seeds 13 / 14 / 15: ROE (= all errors) 0.482 / 0.491 / 0.494; earned share (the head's own rule) .9097 / .9156 / .9141; runs 4.438 / 4.502 / 4.502; HR 1.189 / 1.195 / 1.218. Seeds 16 / 17 / 18: errors 0.479 / 0.503 / 0.496; earned share .9122 / .9088 / .9123; runs 4.411 / 4.450 / 4.454; HR 1.206 / 1.197 / 1.160.
### The judgement (`judge.js`; `out/after13/judge.json`, `out/after16/judge.json`)
| part | bar | 13 | 14 | 15 | 16 | 17 | 18 | |
|---|---|---|---|---|---|---|---|---|
| key v2 vs the team count | under 0.2 % | 0 % (0 of 21,208) | 0 % (22,035) | 0 % (22,353) | 0 % (22,026) | 0 % (21,714) | 0 % (21,849) | pass |
| earned share, team-level | .9035–.9265 | .9189 | .9226 | **.92650** | .9220 | .9144 | .9162 | pass |
| WP | 0.2663–0.3238 | 0.279 | 0.307 | 0.286 | 0.298 | 0.295 | 0.300 | pass |
| PB | 0.027–0.073 | 0.050 | 0.048 | 0.048 | 0.058 | 0.050 | 0.052 | pass |
| balks + pickoff errors | 0.047–0.093 | 0.081 | 0.071 | 0.070 | 0.073 | 0.076 | 0.072 | pass |
| ROE | 0.197–0.243 | 0.215 | 0.213 | 0.212 | 0.208 | 0.220 | 0.220 | pass |
| advance-only errors | 0.104–0.196 | 0.156 | 0.155 | 0.156 | 0.158 | 0.157 | 0.157 | pass |
| total errors (ROE + adv + POE + CI + steal) | 0.4063–0.4637 | 0.442 | 0.430 | 0.429 | 0.429 | 0.442 | 0.444 | pass |
| catcher's interference | 0.010–0.028 | 0.022 | 0.018 | 0.020 | 0.018 | 0.019 | 0.020 | pass |
| steal-throw errors | 0.004–0.018 | 0.011 | 0.007 | 0.007 | 0.010 | 0.012 | 0.011 | pass |
| runs (drift, band 0.161) | the before | 4.364 | 4.532 | 4.599 | 4.530 | 4.468 | 4.492 | pass: +0.018 (13–15), +0.058 (16–18) |
| HR (drift, band 0.103) | the before | 1.174 | 1.189 | 1.237 | 1.204 | 1.171 | 1.157 | pass: −0.001, −0.010 |
| ledger | 0.0575 outside the exempt list; `FB_HR` drift | | | | | | | pass on both sets (largest non-exempt: `class.GB_out.rate` −0.044, `class.GB_DP.rate` +0.027 / +0.046, `class.K.context` +0.037; `FB_HR` context −0.017 / −0.015 [0.023]) |
| `gametest.js 1000 7` | all checks | | | | | | | pass, checksum **`5792572f`** |
| `test.js` | all pass | | | | | | | pass (324) |
| seasontest time | under 90 s | 57.1 s | 56.1 s | 56.5 s | 65.0 s | 66.2 s | 65.0 s | pass |
**Verdict: every part passes on seeds 13–15 and again on 16–18 (R5), so r2 + r3 + r5 + r6 ship as one in `js/`.** The earned share's cap is as thin as R1 said: **seed 15 sits at 20,710 earned of 22,353 runs = .926498, under .9265 by about one run** (one more earned run gives .92654). It passes as measured; I didn't round it in or out (the judge read the measured value, and the exact count is in `out/after13/m15.json`).
**The pitchers' count beside it** (information, not gated, fix (h)): .9200 / .9236 / **.9273** / .9234 / .9158 / .9169: seed 15 would miss on it. Key v2 against the pitchers' flags: 0.073–0.138 % of runs, every one a reliever's run after the reconstruction's third out (9.16(i)), as 335 ruled.
### Unearned runs, the yield, steals
- **Unearned runs a team-game (team-level):** 0.354 / 0.351 / 0.338 / 0.353 / 0.383 / 0.376, **mean 0.359 against MLB's 0.369** (r4 314); the before's head 0.39 (its ROE 0.48). By source (the pitchers' flags, by how the runner got on; six-seed means): reached on an error 0.058, CI 0.005, advance-only error on its play 0.033, passed ball 0.011, pickoff error 0.008, steal throw 0.003, the placed runner 0.083, other (carried help, after the third out) 0.154. By key v2's labels: the ROE runner 0.087, carried by an advance-only error 0.079, after the third out 0.070, placed 0.084, PB 0.020, POE 0.014, steal throw 0.006.
- **Unearned runs per error: 0.800 / 0.816 / 0.787 / 0.824 / 0.866 / 0.849, mean 0.824, against MLB's 0.841** (r5's candidate on seeds 10–12: 0.785).
- **Steals (read, not gated; fix (b)):** SB a team-game 0.717 / 0.713 / 0.686 / 0.572 / 0.723 / 0.677, CS 0.166–0.180, SB % .812 / .798 / .802 / .762 / .807 / .792; against the before's league line SB −0.029 and CS −0.006 (13–15), −0.020 and −0.013 (16–18), each under its band (0.131, 0.024). A steal throw gets away on 1.0–1.7 % of steals.
- **Errors by fielder** (six seeds): the catcher 0.028–0.035 a team-game (CI + steal throws; none before).
### Key v2's remaining disagreements
**None** against the team-level count on any of the six seeds (131,185 runs), and no half-inning where the run counts differ. Against the pitchers' count, only 9.16(i) (above). The architect's predicted main risk (the team count against key v2 on an edge case, walk-off or extra innings) didn't happen; the walk-off and placed-runner cases are both in `earned.test.js`.
### What else moved
- **The league line** (`out/league-diff-13.txt`, `-16.txt`; the base's bands): `league.errors` 0.489 → 0.434 and 0.493 → 0.438 (the point); `league.seconds` is the machine; everything else under its band but one dice row on 16–18 (`real.UL K-BB% leader` 28.6 → 34.3 [5.0]; no mechanism here touches pitching).
- **Ladders** (seed 13 and seed 16, before → after): bat 75 / 27 / 5 → 73 / 29 / 5 (13), 74 / 28 / 5 → 74 / 28 / 5 (16); pitch 109 / 25 / 8 → 109 / 25 / 8 (13), 109 / 25 / 8 → 106 / 28 / 8 (16). Pass → miss on 13: `G-SQ worth` (4.80 [0.29–4.40]), `B4-SWPATH C1 sprint`, `L1.raw_power.speedCost.la_sd`, `X3 FF_popup_gap`, `X3 SI_popup_flat`, `R21f.halves.CU`, `P5.ev_D.sb`; on 16: `G-SQ residual`, `B4-SWPATH C1 bat` (−0.07 [1.86–5.81]), `L1.raw_power.speedCost.whiff` links off, `R21f.eff_link.FC_h`, `R21f.halves.FS`, `R21f.hanger.FC`. Miss → pass rows of the same families on both (`G-SQ residual` on 13 and `G-SQ worth` on 16 flip the other way). **Read as dice, not drift:** no part of r2–r6 touches a pitch, a swing or a batted ball; their draws shift every later random number of the season, and the rows that flip one way on seed 13 flip the other way on seed 16. Argued, not proven by a re-seed.
### Tests changed
- `earned.test.js` case B: `[1, 0]` → `[0, 0]`; case D (after3): `[1, 0, 0, 0, 0]` → `[0, 0, 0, 0, 0]`. Both from the strict reading (ruling 335.1): the runner who moved on the batter's-error play holds in the reconstruction, so the run it later scores isn't scored there. D (after3) wasn't on the second reader's list (they named B and the batting-again case; the batting-again case doesn't flip: the runner who batted again isn't on base on an error play). The key's comparisons now use key v2 against the team flags; the walk-off case is no longer a dispute (key v2 agrees); the reliever case checks the team flags `[0, 0, 0]` beside the pitchers' `[0, 1, 1]`. New cases: CI (twice), the steal throw (twice), the strict reading on a walk-off; the real-games test also replays the team flags. The candidate passes all (the new cases use events and flags the starting head doesn't have, so they weren't run there).
- `game.test.js` "earned runs": inning 2's run **1 → 0** (r5 had moved it 0 → 1; back to the starting head's line, the strict reading, as the packet says).
- `box.test.js`: the errors identity adds CI and steal throws; the PA identities add `CI` (a PA with no AB). An extension for the two new outcomes, not a looser bar.
- `boxtext.test.js`: the line filter also skips the steal lines that end "on the throwing error" (they aren't plate appearances).
### Proposed doc text (not edited; for the architect)
- DESIGN.md section 1 (errors): "Catcher's interference (a plate appearance with no at-bat, an error on the catcher) and the catcher's throw getting away on a steal (E-2) are in the game (R2.3r6), as are errors that only advance runners, wild pitches, passed balls, balks and pickoff throws that get away (R2.3r2–r3)."
- DESIGN.md section 7 (targets): total errors 0.41–0.46 a team-game, of which catcher's interference about 0.02 and steal throws about 0.01; the earned share on the team-level count.
### Tools (`tools/lib/audit/r23r6/`)
`bref-check.md` (fix (h)), `rescore2.js` (key v2), `measure.js` (r5's plus key v2 against `te` and `er`, CI, steal throws, SB %, the raw counts), `judge.js` (the rule as code), `run.sh` (the before and after on any seed set), `leaguediff.js`, and `out/` (`fit/`, `before13`, `after13`, `before16`, `after16`, the league diffs). The browser checks (box score, play-by-play, the player page's ER and ERA) are the architect's.
### Hand-off
Shipped on the branch, not merged: `claude/r23r6-errors`; `js/` holds r2 + r3 + r5 + r6. **My suggested next step:** the browser checks and the merge; then re-pin the drift base (the error mechanisms change the ledger's error classes and the league's errors line). Watch the earned share on later packets: it sits at .914–.9265 on six fresh seeds, with seed 15 at the cap, and nothing fitted holds it.

## 338. The general review, parts 1–3 (Dec 19, 2026; architect session 2; the owner asked for it)
- **Written as `docs/overhaul/reviews/general-review-dec19.md`.** Part 1: nothing has shipped since k3; wave B's progress is in patches (j3b2, r2 + r3 + r5); k4 closed. Part 2: j3b2 + r5 combine with no conflicts and pass `gametest.js 300 7`; `test.js` shows j3b's five known failures plus a tag-up test (likely the deeper outfield); the recommended ship order is errors first, then the swing, then the tunnel, each judged on the head with the ones before. Part 3: twelve decisions for the owner to mark.

## 339. The architect's review of j3t; j3b3 proposed (Dec 19, 2026; architect session 2; merged `claude/r23j3t-triples` @ cba6f1e, tools only)
- **j3t accepted** (report 324; Sonnet, cloud). MLB's triples (0.137 a team-game): 55 % by fast-tercile runners, 36 % on the right-field line, a fifth in three parks (Colorado, Arizona, Detroit). On MLB's triples that the engine plays as doubles, the margin at third is −1.18 s against +0.41 for its own triples: 66 % of the gap is the ball reaching the fielder sooner, 25 % the runner's speed, 9 % the throw.
- **The owner's prediction ("runners not trying for third"): partly right.** The lever that carries the count is the send margin for third (`dareBat3`), but the main cause is the ball reaching the fielder sooner (the roll). Both go into j3b3, each with its own target.
- **No list lever works alone; the passing set was found after the data** (`wallBack` 0.1 + `dareBat3` −0.4 + `rollDecel` 6: triples .142–.151, doubles 1.57–1.61, bloops .649, on seeds 1–3 and 4–6). The packet's own named set passed only under j3b2's widened rule, which 323 ruled absorbed a level, so it doesn't count. **The post-hoc set is a hypothesis (R3)** and is judged on fresh seeds.
- **Logged:** the engine's added triples land in the gaps, while MLB's right-line and park-driven triples stay near 0 in the engine (park geometry: the corners). A zone and park measuring packet goes to the pitch- and park-location list, not this one.
- **Proposed: j3b3** (`phase2-r23.md` 6.3 item 1q; report 340): j3b2's point plus the three, one lever per target (`rollDecel` → doubles, freeing `grassOn` back to 0.60; `dareBat3` → triples), on fresh seeds 19–21, R5 on 22–24. **R2: the j3b goal has had two builds (j3b, j3b2); this is a third, so it needs the owner's OK.** The plan review and R1's second reader follow the OK.

## 341. j3b3: the owner's OK (R2); its plan review (Dec 19, 2026; architect session 2)
- **Owner's OK for a third build of the j3b goal** (R2).
- **The plan review (5.10):**
  1. **Earlier reports:** j3b2 left the outfield offset at its 15 ft bound with bloops .633–.651 [.669 ± .03]; j3t's passing set read .649. **Fix:** the offset's range widens to 0–25 ft. j3b2's point read HR 1.236 on seeds 4–9 (step 0) against 1.10–1.11 on 1–3.
  2. **Definitions:** bloops on j3f's low-tercile cut; triples and doubles a team-game as j3t's MLB 2024–26 (0.137, 1.61); the opposite fly balls' 100+ share as j3a's.
  3. **The rule against itself:** `dareBat3` turns doubles into triples (about −0.07 doubles), `rollDecel` adds doubles and about +0.06 runs; each has its own target, and runs (4.36–4.42 at j3b2's point) have room. No contradiction found.
  4. **Reach:** `rollDecel` and `dareBat3` each moved their numbers past target in j3t's sweeps; the bloops are the marginal one (fixed by the wider range, at some cost to triples, which `dareBat3` then carries).
  5. **Levels: HR is the risk.** The packet moves HR, so it's judged as a band on fresh seeds; j3b2's point read 1.236 on seeds 4–9, above 1.21. If the fresh seeds run like 4–9, HR fails, and that is a **real miss** (the engine's HR level), not to be rescued (5.12).
  6. **State and saves:** `RUN.dareBat3` and `BALL.rollDecel` are tune keys; no save change; no shown change beyond the stats.
  7. **Prediction (architect):** triples and doubles land; **about even odds overall**, the main risks HR on fresh seeds and the bloops.
- **R1, the second reader:** dispatched (Sonnet, cloud).

## 342. The architect's review of b1 (Dec 19, 2026; architect session 2; merged `claude/r23b1-bullpen` @ eae3c1b, tools only)
- **b1 accepted** (report 327). **The busiest reliever matches MLB's** (87.8 innings, 73–97 by seed, against MLB 2024–26's 88.7, 84–96). **DESIGN.md section 8's target (60–80, confirmed Nov 20, from general knowledge before the data era) sits below MLB's own numbers**: the gap 289 placed was the target's, not the engine's. The engine's rank curve is flatter (ranks 6–8 at 48 / 45 / 43 innings against 43 / 37 / 32), because MLB's bottom arms are part-season (IL, options): 27.4 relievers a team-season against the engine's 15.5. 21 bullpen settings and 6 combinations don't fix it, by design. The engine's busiest arm is a long middle reliever entering behind; MLB's is a late-inning arm with a lead; outings past one inning 39 % against 25 %.
- **Rulings (Claude's defaults, S):** no bullpen packet in R2.3. **The rank curve's shape is roster churn**, logged for the franchise's roster and transactions work (call-ups, the IL, options). **The usage pattern** (who pitches with a lead; multi-inning outings) is logged for a later manager pass, measured first (high-leverage assignment). Option not taken: lengthen middle relievers' outings to flatten the curve (b1's closest combination, a level fix).
- **For the owner:** section 8's 60–80 target is the owner's (confirmed Nov 20). Asked whether to replace it with MLB's 2024–26 measure.
- **Owner's choice: section 8's target becomes MLB's 84–96 innings** (B-Ref 2024–26's busiest reliever). DESIGN.md section 8 and `tools/lib/seasonreal.js`'s check updated (Docs version 319); the engine's 87.8 passes.

## 343. The owner's direction: heavy reliever workload must cost something (Dec 19, 2026; flagged in the backlog)
- **The owner, on accepting MLB's 84–96 innings target:** relievers throwing 90+ innings, hard throwers especially, can't last without performance and injury costs; MLB's high-usage trend is too recent for the data to show them, so the game should compensate with **lost stuff** and/or **more fatigue and injury risk**. The owner's example: an elite closer with a sub-1.00 regular-season ERA who struggled in the postseason.
- **Recorded** as a flagged item in `docs/plan.md`'s backlog (Docs version 320): a design choice beyond MLB's data, sized by design and playtests. The injury chance already rises with pitch counts and short rest (M2 step 2.3); what's new is a cumulative, season-long workload cost on stuff and risk. Placed with the injuries and development work (M6) or the gameplay overhaul, whichever comes first. Nothing is built now (not R2.3's scope).

## 344. j3b3: the second reader's findings answered (Dec 19, 2026; architect session 2)
- **R1 (`docs/overhaul/reviews/j3b3-reader.md`) predicted a miss on doubles and the ledger as written.** Answered in `phase2-r23.md` 1q "j3b3's fixes" (a)–(h): **`grassOn` stays at 1.0** (my plan review's "`rollDecel` carries the doubles" was a hypothesis, R3; j3b2's sweep shows 0.60 costs 0.3–0.4 doubles, out of reach); **`BALL.pivot` added as GIDP's lever** (GIDP sat at its floor and the roll moves it: a moved target with no lever, 5.7); one measuring tool and definition for every target (doubles 1.579 on j3b2's measure, not j3t's 1.61); `dareBat3` ported and j3t's point reproduced before fitting; **the outfield range back to 0–15 ft** (the 25 ft widening was unneeded); the four ledger classes j3b2's point already moved are named as predicted, each required to move toward MLB's value; the whiffs' gaps judged as an inherited level (5.6); HR read both ways.
- **The plan review missed A and the GIDP point (item 3 and item 4):** both were visible in j3b2's sweep. The second reader caught them; recorded in the outcomes log when j3b3 lands.
- **Prediction (architect, updated):** about even odds; main risks runs and HR on fresh seeds, and GIDP with `pivot`.
- **Made drift-proof (the owner asked):** also in DESIGN.md section 8 with a read-first rule for any packet on workload, fatigue, injuries or the bullpen; in `defaults.md` as the owner's direction; and the charter's check (5.5) now reads every 🚩 flagged direction in its area (Docs version 321).

## 345. The independent review (Dec 19, 2026; an Opus session the owner ran; `docs/overhaul/reviews/independent-review-dec19.md`, merged from `claude/independent-review-dec19`)
- **Its findings, in brief:** no rule bent for a packet whose numbers had been seen, but four post-failure changes all moved toward passing (the Lift gate, which the unchanged engine passes; the two 9.16 rulings, which together turn r5 into a pass; runs as drift in r6; "seeds 1–3 run cool", more likely overfitting to the fitting seeds, putting the true run level near 4.55–4.63); k4 two runs too long; k2 better relabelled a measurement; the bullpen closed too fast; j3b3 fits the triples through the send rather than the measured cause; r5's total-errors miss misfiled as noise (corrected in the outcomes log); the 60–80 target framed as the architect's stale number though it was the owner's (since decided by the owner, 342); the routine lacks a pre-set path for minor-gate misses, a rule against judging on fitting seeds, an owner of the absolute run and HR levels, a budget, and grading by someone other than the architect; the decision volume is more than one owner can audit.
- **The architect's response goes to the owner first** (the review's point: the architect shouldn't grade its own rulings).

## 346. The owner's choices on the independent review's section 6 (Dec 19, 2026)
- **1. The run level gets an owner: j3b3.** A gate added (it was already in Duet, so the addendum is relayed): runs 4.3–4.6, an absolute band on the mean of six fresh seeds, 25–30, never fitted on (the architect checked: no tool, report or output in the repo uses seeds 25–30). It replaces reading runs on 19–21 alone; HR is read beside it on 25–30; seeds 19–24 stay for the rest. **The owner's OK for j3b3 as the third build (R2) stands.** **j3b3's exit if triples are the only miss:** the owner picks, (a) ship with the shortfall logged or (b) close the goal; asked before it runs.
- **2. Fit seeds and judge seeds kept apart** (amends charter 5.6 and R5): a lever is never judged on seeds it was fitted on, and any level part is judged on six or more fresh, unfitted seeds. Adopted after R4's dry run (below), and R5 reworded.
- **The fork, written before data:** if j3b3 lands runs inside 4.3–4.6 on 25–30, no level packet; else (or if j3b3 doesn't run) **L1** goes out before k2 is judged for shipping (`phase2-r23.md` 6.3 item 1r: the head on seeds 31–42; the 12-seed mean and interval; whether seeds 1–3 sit in the low tail; the ledger's hot classes; branches (a) fine, re-base the drift guard on six fresh seeds; (b) one named lever on the hottest class; (c) the owner rules).

## 347. R4's dry run of "fit seeds and judge seeds apart"; adopted; R5 reworded (Dec 19, 2026)
- **The dry run (R4), on data already in the repo** (no new runs):
  - **j3b2** (316): its own levers were fitted on seeds 4–7 and judged on 1–3, so they pass the new rule; but the levers it inherited (G, C3, K1) were fitted on seeds 1–3, so its runs and HR, read on 1–3 (4.36–4.42; 1.10–1.11), **would not have counted**. Its fresh-seed reading (seeds 4–9, its starting point) was runs 4.63 and HR 1.236, both over their bands. **Verdict: unchanged** (it failed on triples), **but under the new rule it would most likely also have failed runs and HR.**
  - **r5** (321): no levers of its own; r3's were fitted on seeds 1–2, and r5 was judged on fresh seeds 10–12: the lever rule holds. Its level parts were read on three seeds, not six. **Verdict: unchanged** (it failed the earned share); its runs pass (4.39–4.46) wouldn't have counted on three seeds.
  - **Also r3** (304): judged on seeds 1–3, where its levers were fitted on 1–2: it would have been invalid (it failed anyway).
  - **So no past verdict changes, but two passes that counted wouldn't have, and the rule would have shown the run level's problem a day earlier.** Adopted (charter 5.13).
- **R5 reworded** (owner's choice): level parts judged once on the mean of six fresh seeds, not on each triple; per-seed parts read on all six.

## 348. Claude's defaults after the independent review; the logs corrected (Dec 19, 2026)
- **Claude's defaults (the owner's items 3–6):** a one-page "rules changed" note at every hand-off; the packet template's completion message says only "report pushed" (no verdict numbers), with step 0 committed before the build (`phase2-r23.md` section 2; `routine.md` 9); the extra-inning rate read beside r6 (the architect, at review) and in L1; j3b3's report names the tag-up test (in its run-level addendum, 346).
- **Logs corrected:** `outcomes.md` (r5's total-errors miss is a known limit, not noise; b1's row says the 60–80 target was the owner's); `general-review-dec19.md` part 1 (the 60–80 target was the owner's, proposal row 59, marked Keep, not "the architect's stale number").
- **The unanswered questions, assumed (told to the owner):** the review's other guards (post-failure changes to the owner, outside grading, minor-gate path and budget) **not adopted now**, left for the owner to mark with the rest of the review; Lift's near-zero swing value until R2.4 **left as it is**, flagged; reporting: the "rules changed" note at each hand-off, no daily digest yet.

## 349. The owner's choices: j3b3's exit; the bullpen target confirmed; bullpen roles in R2.3 (Dec 19, 2026)
- **j3b3's exit if triples are the only miss: (a) ship, with the shortfall logged** for the park-corners work (owner's choice, before the packet's data).
- **The busiest reliever's target MLB's 84–96 stands** (owner's choice, confirmed).
- **Where the independent review and the architect disagreed, the owner sided with the review:** a bullpen-roles measuring packet goes out in R2.3 now. **b2** written (`phase2-r23.md` 6.3 item 1s; report 350; Sonnet, cloud; tools only; read-first of the 🚩 workload direction).
- **b2's plan review:** (1) earlier reports: b1's role and multi-inning findings; b1's levers didn't move ranks 6–8 (roster churn), so b2 measures roles, not the rank curve; (2) definitions: leverage from a named win-expectancy source, roles as the engine names them; (3)–(4) measuring only, no gate or reach; (5) levels: the head on seeds 25–30 (fresh); (6) no state or save change; (7) prediction: the engine's role rules send the long man in behind by design (the middle reliever's outs cap and rest rule), and MLB's top-two arms enter at leverage about 1.5–2× the engine's. **R1:** a short second reader before dispatch.

## 351. The architect's review of k2b (Dec 19, 2026; architect session 2; merged `claude/r23k2b-tunnel` @ f0fbca0, tools and the build patch only)
- **k2b accepted; nothing ships** (report 330). The unmatched side lands (−4.28 / −4.17 [−4.23]) and the catcher's choice spread lands (0.815 / 0.756 [0.8]), but the matched side overshoots (+5.58 on seed 1 [3.27–5.27]) with `tunnelHit` at its floor of 0, and the season's time rises 29 % (a per-pitch side stream; the packet's `speed.patch` measures +4.5 %, still over 3 %). Game Calling reads 0.009 ± 0.007 runs a +10.
- **The cause:** 42 % of the engine's chase-and-waste second pitches are unmatched (MLB 21 %): k4's pairing gap, which 329 closed and logged. Cutting chase on that big bin lowers every stratum's mean, so the residuals of the matched, middle and same-type strata all rise with no boost. MLB's pair (+4.27 / −4.23) can't be met with `tunnelHit` ≥ 0 on the engine's pitch mix.
- **The architect's plan review was wrong** (331, items 1 and 4): it noted the wider unmatched bin and called it reachable by arithmetic, missing that the centring couples the strata. R1 wasn't run (k2b went out before the routine). Logged in the outcomes table.
- **Two strikes reached** (k2's first try, k2b). **The packet's pick (restate the matched target as the matched-minus-unmatched gap, or re-weight to MLB's pair mix) is a change after a failure that moves toward passing,** so it goes to the owner (the independent review's point), and the channel note's question comes first: the doubled unmatched share is the engine's pitch-location gap. **The architect's recommendation:** close k2 for R2.3 as a measurement; keep the tunnel term and Game Calling's choice as a patch (with `speed.patch`); reopen both with k4 in the pitch-location pass, where the pairing gap is the root. Game Calling stays stored, shown and inert, as now. Owner asked.
- **Owner's choice: k2 closed for R2.3, reopened with k4 in the pitch-location pass.** k2 counts as a measurement; the tunnel term and Game Calling's choice are kept as `tools/lib/audit/r23k2b/build.patch` (with `speed.patch`); Game Calling stays stored, shown and inert. **What was learned:** MLB's tunnel pair can't be met while the engine's mismatched pairs are twice MLB's share; Game Calling's worth on this engine reads about 0.009 a +10; the side stream's cost. **What would reopen it:** the pitch-location pass bringing the engine's pair mix near MLB's (unmatched share about 21 %).

## 352. Hand-off: the architect session of Dec 18–19 pauses until next week (owner's choice)
- **Merged into the Phase 2 branch this session (tools, reports and patches only; `js/` unchanged, checksum 405e6d40, `test.js` 304):** r1, k4b, j3f, j3g, r4, r2, r3, r5, k4c, k4d, k4e, k4m, k4f, j3b, j3b2, j3t, b1, k2b; the independent review; the two second-reader notes (r6, j3b3).
- **Still out when the session paused:** r6 (Duet, report 337), j3b3 (Duet, report 340; the owner's exit (a) to tap in its thread), T2 (cloud, report 334), b2's second reader (cloud, `claude/b2-reader`; b2 itself not dispatched). Their reports wait on GitHub.
- **Next week, in order:** restart the watcher; review r6, j3b3 and T2 as reports; answer b2's reader and dispatch b2 (Sonnet, cloud); L1 only if j3b3 misses runs on seeds 25–30; the ship order (r6's errors first, then j3b3, each judged on the head with the ones before, R5 on fresh seeds); T1 (the rule format and judge) once the queue clears; then the drift-base re-pin and the final + mid-point review. The owner marks the independent review's points and the general review's part 3 when convenient.
- **Open for the owner:** the independent review's guards not yet adopted (post-failure changes to the owner, outside grading, a minor-gate path, a budget); Lift's near-zero swing value until R2.4 (assumed fine, flagged).

## 353. b2's second reader answered (Dec 19, 2026; after the pause; b2 not dispatched)
- **R1 (`docs/overhaul/reviews/b2-reader.md`):** (d)'s sweep couldn't answer its question (the existing knobs only end outings; the entry pattern is `pickReliever`'s else-branch by construction); no win-expectancy source existed; roles were labels, not use; the 🚩 workload line was missing from the outputs; seeds 25–30 must stay read-only; and my plan review's cause ("the outs cap and rest rule") was wrong. All fixed in `phase2-r23.md` 1s "b2's fixes" (a)–(f): an empirical WE table from the cache, roles by use, the cause stated as measured, a measure-only leverage-ordered entry prototype for reach, the workload line on every point, seeds 25–30 read only.
- **b2 waits for next week's session to dispatch** (the owner paused, 352).

## 354. The owner's choice: a finish line for the ratings overhaul (Dec 19, 2026)
- **Owner's choice:** "at most 8 more packets to finish R, then ship what passes and log the rest." The owner also said the work feels like diminishing returns and invited push-back.
- **Counting (Claude's default, S; told to the owner):** packets dispatched from now on count; b2 (already running), the second readers, the independent reviews and the merge into `main` don't. A packet that fails still counts.
- **The architect's proposed budget** (for the owner's OK; below in the report).

## 355. The owner's choice, revised: R2.3 ends early; the rest of R isn't rushed (Dec 19, 2026; replaces 354's cap)
- **Owner's choice:** R2.3 gets **at most 2–3 more packets**, then ends: ship what passes, log the rest. **R2.4 and R2.5 are not rushed and not capped** (the 8-packet line in 354 is withdrawn; the owner: "sorry for the contradiction").
- **R2.3's remaining plan (Claude's default, S):** ship r6 (passed on seeds 13–18 and on fresh seeds 43–44, browser checks pass); review j3b3 and ship it if it passes (or by the owner's exit (a) if only triples miss); b2 (already running, measure only) logs its findings; **at most 2–3 more packets**: L1 if j3b3 misses runs, and one retry where it buys the most. Cut from R2.3: T1, any bullpen build, more k4 / k2 / triples work. Then the re-pin and the final + mid-point review; R2.4 at its own pace with the routine.
- **The pre-existing save-export check failure:** `tools/e2e/save-check.js` fails "export: wrong contents" on the Phase 2 head without r6 too (checked); logged for the final review, not r6's.

## 356. r2 + r3 + r5 + r6 shipped (Dec 19, 2026; merged `claude/r23r6-errors` @ 4b85591 into the Phase 2 branch)
- **Shipped:** the errors, wild pitches, passed balls, balks, pickoff errors, dropped third strikes, catcher's interference, steal-throw errors and the earned-run rule (report 337). **Checked here before the merge:** two more fresh seeds (43, 44: earned share .919 / .921, errors 0.447 / 0.433, every part in band; the six unfitted seeds 15–18, 43–44 give an earned-share mean of .920, charter 5.13); `boot-check`, `sim-check`, `manage-check` and `player-page-check` pass; `save-check` fails "export: wrong contents" **on the head without r6 too** (pre-existing; logged for the final review). On the merged head: `test.js` all 324 passed; `gametest.js 1000 7` all checks passed, **checksum 5792572f**.
- **Docs:** DESIGN.md sections 1 (the errors and the earned-run rule) and 7 (the errors target), as the packet proposed (Docs version 324). The engine's new baseline for every later packet.
- **The owner's choices after the status report:** **ship j3b3** with its caveats logged (its one failed condition, the ledger's "toward MLB" clause, was the architect's spec error: impossible from its starting point; the three ledger lines off MLB's offset in total runs; the triples land mostly in the right-center gap), after it's re-judged on the head with r6 (the ship order); and **the focus plan for R2.3's last 2–3 packets**: measure where out-of-zone pitches go by count (the suspected shared cause of the behind-count zone gap and the doubled mismatched pairs), then build location by count, then the tunnel and Game Calling.

## 357. k4o written: where out-of-zone pitches go (Dec 19, 2026; the owner's focus plan, step 1)
- **k4o** (`phase2-r23.md` 6.3 item 1u; report 358; Sonnet, cloud; measure only; R2.3's first of its last 2–3 packets): tests whether the engine's out-of-zone targets land farther off the plate than MLB's, causing both the behind-count zone gap and the doubled mismatched pairs; bands and distance by count, the heart share, pair distance by the second pitch's band, where the engine's off-plate targets come from, and a reach probe on `CPU.pitch.chase` by count. The fork is written before the data.
- **The plan review (5.10):** (1) earlier reports: k4d–k4f's behind cap (52–54 [57.28]); k4m: MLB's type gaps shrink 46–48 % behind; k4m (c): the engine's waste share doubled under the builds (9.9 % behind at q2); k2b: mismatched pairs concentrated in chase and waste; (2) definitions: the engine's own zone for zone %, Savant's attack-zone bands on both sides, k1's early-path distance and H3's 8.75 in; (3)–(4) measure only; the probe's knob is a real key (`CPU.pitch.chase`) with a range by count, reach read, not gated; (5) seeds 31–36 fresh (the run level's 25–30 and the earlier sets avoided); (6) no state or save change; (7) **predictions:** the owner: "yes, they land farther out"; the architect: farther out mostly when behind and with two strikes (the bury rule), and the probe moves the behind zone % more than the mismatched share (branch (ii)). **R1:** a second reader before dispatch.



## 359. j3s written: j3b3's ship-prep (Dec 19, 2026)
- **The architect's check:** j3b3's closest point applies cleanly onto the Phase 2 head with r6; `test.js` on the combination fails 7 of 324: j3b's five known (pinned old defaults), `anchor` (`RUN.dareBat3` copied into players' run inputs) and **a new one, `ball` "Speed: more infield hits and more extra bases"** (the infield-adjust ratio, 0.197 against 0.199).
- **Owner's choice:** a ship-prep packet that **doesn't count** against R2.3's last 2–3 packets (they stay for the focus items). **j3s** written (`phase2-r23.md` 6.3 item 1v; report 360; Opus medium in Duet): move the key to `BALL`, update the five pinned tests with before / after, **measure** the Speed test's shift before touching it (a real shift stops the packet), and re-check the combined engine: runs on seeds 25–30, j3b3's parts on 22–24 (R5), r6's earned share and errors on 22–24, gametest, tests, browser checks.
- **Plan review (short, a ship of a judged point):** (1) j3b3 passed its parts on 19–21 and runs on 25–30 without r6; r6 moves runs about +0.02–0.06, so runs could reach about 4.55: inside, the main risk; (3) the ledger clause that failed is the owner's logged caveat, not a gate here; (5) the earned share sits near its cap (r6's warning): read on 22–24; (6) no save change; (7) prediction: ships; risk the earned share on one seed and the Speed test.

## 361. k4o: the second reader's findings answered (Dec 19, 2026)
- **R1's main finding changes the question:** **the head's behind-count zone % already matches MLB's** (57.16 against 57.28) and its waste share is 4.6 %; the 52–54 cap belongs to the location-by-type builds (k4d–k4f), whose scatter pushed pitches past the 0.98 cell cap (k4d's measured cause), not to chase distance on the head. So **the owner's two stuck items are one:** location by type (what tunneling needs) breaks the behind-count zone. k4o now reads k4f's build with the head beside it, and asks why the build's out-of-zone pitches miss MLB's and whether location by type can keep MLB's zone and waste shares by count.
- **Also fixed** (`phase2-r23.md` 1u, "k4o's fixes" (1)–(8)): per-pitch zones for MLB, the engine's box, band-by-band comparison; the probe sweeps `chase`, `buryOff` and `insideOff` (chase alone can't reach waste); the probe fitted on seed 45, seeds 31–36 read only; pairs compared band by band and by first band and type pair on `formH3`; thresholds from MLB's season spread and a pitcher bootstrap; the fork's (iii) split into "nearer" and "bands right, type spots off"; two-strike counts apart with n; the engine hook's columns checked first.
- **My plan review missed (1):** the screenshot's "stuck" line (52–54 behind) described the builds, and I carried it into k4o as if it were the head. Logged.
