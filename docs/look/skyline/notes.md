# Home: the skyline (Session 42a design proposal)

Idea 3 from Session 41 (`docs/look/session41/seis5.html`), developed into a full proposal as docs/plan.md asks ("The look's sub-sessions" under M3). Nothing in the game's code changed. **Every decision below is Claude's default** (the owner's choice, Session 41: no interviews; the owner keeps or changes any of them). Where Claude weighed options, the first one considered was not taken (the no-first-idea rule) and the ones set aside are named.

**Files**
- `index.html`: the proposal: every frame side by side, each one live (open it in a browser from disk).
- `home.html`: the page itself, one responsive page (phone layout below 900 px wide, desktop above). Frames are chosen by the address: `?s=nyb-mid | slc-day | ind-losing | lv-open | nyb-over`, plus `&page=leaders`, `&popup=date`, `&freeze=sim`, `&preview=week|month|end`, `&pick=<game index>`.
- `skyline.css`: the tokens and components. `skyline.js`: the skyline's drawing, the pages, the popup, the sim's motion, the 30-park cards and the explorer, with sample data. `scene.js`: the scene engine (the 30 scenes, the day clock with each city's sun, the layers behind the deck, the moving life, fireworks).
- `explore.html`: the park explorer: any of the 30 parks on any of six dates; drag the time, play the whole day (about 16 s), jump to your clock, set off fireworks.
- Clock modes for `home.html`: `&at=21:40` (a fixed time), `&clock=1` (your own clock, moving every minute); without either, the light at today's first pitch. `&fw=1` sets off fireworks.
- `shoot.js`: `node docs/look/skyline/shoot.js` loads all 20 frames (10 views at 390 × 844 and 1280 × 800) from `file://`, checks for console errors and sideways scroll, and writes `screens.jpg`. Last run: all pass.
- `screens.jpg`: the whole proposal in one picture, at twice the pixels (3520 px wide).
- `shots/`: each frame on its own at twice the pixels (phones 780 × 1688, desktops 2560 × 1600), 42 pictures named by what they show (`home-phone.jpg`, `fireworks-desktop.jpg`, `explore-austin-bats-at-dusk-desktop.jpg`…).
- `home.html?…&layers=0` shows Home without the layers behind the deck (the first version), for comparison.

## The concept in one paragraph
The top of Home is the sky over your ballpark **at the hour of today's first pitch**. The ballpark is one dark mass under that sky. Its upper deck's roofline is the season's seismograph: one column a game, a win rising above the deck as tall as the run margin and a loss hanging under it as deep. Light towers stand at the start of each month, and a crane over today's column lifts the next piece of the deck into place. Everything below the deck is "inside the ballpark": a plain, quiet page with Today and the sims, your alerts, the league's news and your division. The seismograph is one band across Home, not its center; the center is today (the sky and the game in it).

## Decisions (all Claude's defaults)

### The sky
1. **The sky follows the clock: the light at today's first pitch** (minutes before or after sunset for that date). Set aside: a fixed dusk (Session 41's sample), a sky in the team's colors, a sky that follows the calendar (spring to fall). Why: Home looks different from day to day, a Sunday 1:35 game *feels* like an afternoon, and the sky carries real information (day or night game).
2. **Five skies, blended smoothly:** afternoon (5 h before sunset), golden hour (2 h), sunset (20 min before), dusk (35 min after), night (100 min after). The light towers light up from 90 minutes before sunset; stars fade in after sunset, the moon after 50 minutes.
3. **Sunset comes from one curve for 40° north** (local daylight time: about 7:15 PM on Opening Day, 8:25 PM in late June, 7:00 PM at the end of September). Every park uses it; real cities and time zones are ignored. Why: close enough for the feel, no data to maintain.
4. **Night while a sim runs, and when the season is over.**
5. **The sky never takes the team's colors.** Why: a green or pink sky looks sick, and the clock is the sky's job.

### Team colors (works for all 30)
6. **The deck's fascia always shows both colors** (a primary band with a secondary trim line), whatever they are: it's decoration, so it needs no contrast.
7. **Fills** (the Sim button, the crane's load, the active tab's lamp, your row's edge) use the **first color that stands 3:1 against the night**: the primary, else the secondary, else the primary lightened. **Text in the team's color** (links, the picked game) is that color lightened to 4.5:1. The text on a fill is white or near-black, whichever reads better. Checked on all 30 teams: 22 fill with their primary, 6 with their secondary (Indianapolis, Los Angeles 405s, Boston, Virginia, Pennsylvania, Austin), 2 with a lightened primary (Michigan's cherry, Montreal's blue). Set aside: always the primary (asphalt and dark reds vanish on the night); the page background in the team's color (that is the seam's idea, 42b).
8. **The ballpark and the page are one near-black (#0b0d14)** for every team. Why: the silhouette must be dark against any sky, and the content sits "inside" it.

### The seismograph as the upper deck
9. **Wins rise from a solid deck body** (9 px tall on phones, 11 on desktops) instead of from a bare line. Why: the body makes the bars read as a building, not a bar chart. A win's column is 4 + 4.2 × the run margin px tall on a phone (1.3 times that on a desktop), capped below the sky's top.
10. **Losses hang under the fascia** as deep as 2 + 2.4 × the margin px, in the horizon's color, dimmed (like the sky reflected on the deck's underside). Set aside: losses as gaps in the roofline (a 1-run loss and a 10-run loss would look the same).
11. **Games not played yet are scaffolding:** a faint tick a game along the deck.
12. **Light towers at the start of each month** (and taller ones at both ends), with the month's name on the concourse below. Why: they turn the band into a calendar you can read at a glance. Set aside: towers only at the ends (Session 41's sample), date ticks.
13. **Today is a crane** standing over today's column, lifting a piece in your team's color, labeled "tonight", "today" or "Opening Day". Set aside: a lit pole (the sample), a searchlight beam. Why: "a good season builds a taller ballpark" becomes literal, and it marks today without another line on the chart.
14. **When the season is over** the crane is gone and the season's biggest win flies a small flag in your color.
15. **The caption under the deck** names the last game ("Last game · Thu, Jul 8 · L 1-5 at Swans"); point at (desktop) or tap (phone) any column and it names that game, which turns your color. Set aside: a tooltip popup (popups are for choices, DESIGN.md section 9). Later: tapping a game could open its box score in the Library.

### Home's layout and content
16. **Phone:** the top bar (☰, team, record and place) sits in the sky; then the hero (when, the matchup large, the park and the series); the skyline; the caption; then inside: Today (a full-width Sim button, then a four-part row: a week, a month, to a date, to the end, and "N games left"), the alert count, Around the league, your division's standings. The five tabs sit at the bottom with short names (Home, Manage, Improve, Finances, Library).
17. **Desktop:** the tabs move into the top bar with their full names; the sky is taller and the race (record, place) stands large in the sky's open right side; inside, three columns: Today, alerts and news, the division.
18. **The Sim button says "Sim tonight"** for a first pitch at 5 PM or later, "Sim today" before.
19. **Hovering or focusing a sim** (desktop, keyboard) lights the scaffolding it would build and says "Plays 23 games, through Sunday, August 8." On phones a tap runs it (no preview; "To a date" opens the popup).
20. **The alert count** is a number in a ring of your color, with "Manage Team ›"; with none it reads "✓ Nothing needs you".
21. **Standings:** all five teams with W, L and GB, linking to the Library's standings (one home).
22. **The active tab** wears a small lit lamp (a light tower's lamp) instead of an underline or a filled pill.
23. **Type:** system fonts; the matchup 34 px black on phones, 52 px on desktops; labels in spaced small capitals; numbers tabular.

### The season's moments
24. **Opening Day:** no columns, the scaffolding across the whole season, the crane at the first column; the caption reads "162 games to build. Each win raises the deck; each loss hangs below it."
25. **A losing season:** nothing in the style changes (no rain, no gloom); the low skyline and the long losses say it.
26. **The season over:** night, the moon, the final record as the hero, "See the final standings" in place of the sims, a note that the postseason comes with M5.

### Light or dark
27. **This style is dark only.** The page is the ballpark at night; the light lives in the sky, which already goes from afternoon to night with the game. Set aside: a light page (it breaks the silhouette, which needs a dark mass). If the owner picks the skyline and still wants a light mode, a "day game" token set (concrete gray page, a dark-gray silhouette) is possible but not designed here.

### Motion
28. **When a sim runs:** Sim becomes Stop; the sky turns to night over 0.6 s (the lamps come on); each game's column rises (or hangs) over 0.24 s, easing out, as its day finishes; the crane walks right; the hero shows the game being played; the record, the caption, "N games left" and the standings count along. **Stop** ends it after the current day. When it ends, the sky turns over 0.9 s to the next first pitch's light (a Sunday 1:35 game brings the afternoon back).
29. **The drawing never holds the sim back.** In the game each finished day raises its column (about 65 ms a day on a desktop, so a month's sim takes about 2 s and the columns rise in a continuous wave); the sample fakes a game every 170 ms.
30. **Reduced motion** (the device's setting): no tweening; everything jumps to its end state.

### How it carries: a dense page and a popup
31. **Every other page keeps a slim slice of the same sky** as its header (the time of day included), with the skyline in miniature along its foot. Below it, plain night with hairline rows. Set aside: plain headers (then only Home would wear the style); the full sky on every page (it costs too much height).
32. **Tables:** spaced small-capital headings, the sorted column in your text color with ▾, your players' rows with a fascia-colored edge. On phones a wide table scrolls sideways inside itself and the name column stays put; the page never scrolls sideways.
33. **The popup, "Sim to a date":** a bottom sheet on phones, a centered dialog on desktops, over a dimmed page. You choose where to stop **on the same skyline** (tap the scaffolding) or with a quick pick (end of this series, next off day, the All-Star break, the end of this month and next, to the end); it says how many games that is and which game Home stops before. Escape, Cancel or a click outside closes it.

### Sample data (only for the proposal)
34. The calendar uses Session 41's default, Opening Day on Thursday, March 25, 2027, with the All-Star break on days 109–112 as in the game, but its off days (every ninth day) are the sample's own; the real Home will read `B3.schedule`'s days. Records, scores and standings are invented; player names come from the game's own name generator (`B3.names.pick`, which never returns a real MLB player's name).

### Behind the deck: the layers and the icons (added at the owner's request, Session 42a's second part)
The owner asked for more than lamps (a stadium silhouette behind the skyline), a brainstorm of other elements, themes and icons, and a higher resolution. The brainstorm (the first idea in each group, a plain stadium bowl, set aside as the obvious one):
- **Behind the deck:** (a) a generic bowl (set aside); (b) a far-side grandstand with a floating roof canopy and lit seats, hazier than the deck; (c) the park's own quirk (the odd five: the Corner Lot's apartments and water towers, Loop Field's elevated tracks and a passing train, Incline Field's hillside, the Prairie's grain elevator, the Ravine's trees); (d) the home city's horizon as the farthest layer, one motif a team.
- **Information:** (e) the division's standings flags on the grandstand's roof; (f) championship banners on the facade as seasons pass (needs franchise history); (g) the crowd's lights by attendance (needs Finances).
- **The sky:** (h) the moon's real phase; (i) soft clouds lit by the sky; (j) gulls around the lamps at waterfront parks, a plane blinking across during a sim, fog rolling into Fogline Park; (k) fireworks after a Friday-night home win.
- **Icons:** (l) five tab icons drawn in the style.
- **Themes inside the skyline:** (m) park eras (classic brick arches, modern cantilever); (n) event dressing (team-color bunting on Opening Day and in a September race); (o) city weather (Seattle drizzle, San Francisco fog, Phoenix heat shimmer).

35. **Built: b, c (the Corner Lot only), d, e, h, i, l.** Not built yet, kept as ideas: c for the other four odd parks, f, g, j, k, m, n, o. Why: these make the page a place (depth, your city, your park) and add one piece of real information (the flags), without new data or heavy motion.
36. **Three layers, hazier with distance:** the city's horizon is the sky's colors mixed (`--far`), the grandstand halfway from the sky's lower color to the night (`--mid`), the deck the night. Every color comes from the sky, so the layers follow the hour (bright blue-gray at a day game, brown at golden hour, navy at night).
37. **The city's horizon is a motif chosen per team** (`towers`, `mountains`, `plains`, `neon` drawn here; `mesas`, `hills`, `water` to come for the rest of the 30). It stands on a line 16 px above the deck's roof so it shows over the grandstand. Neon tops take the team's primary color at night. Shapes are generated, never a real skyline's landmarks.
38. **The grandstand** is a shallow bowl (24 px tall at the middle, 46 at the ends, times the scale), with a roof canopy floating on struts every 24 px and two rows of seat lights when the lamps are on.
39. **The standings flags** fly at the grandstand's left end: one pole a division team, in standings order, the leader's pole the tallest, each flag in the team's two colors. They change as a sim runs.
40. **Clouds:** four soft ellipses, blurred, placed by the game's date, colored by the sky (fainter at night).
41. **The moon** shows its real phase for the game's date (from a known new moon and the 29.53-day month); still only after sunset.
42. **Tab icons** on phones only, over the short names; desktops keep the full names without icons. Home plate (Home), a lineup card (Manage Team), the crane (Improve Team: building your team, the same crane that builds the deck), a ticket stub (Finances), an open scorebook (Library). 24-unit grid, 1.6 lines, the text's color. Set aside: a baseball, a bat, a glove (clichés the owner ruled out), a dollar sign (Finances isn't only money).
43. **Resolution:** the frames are now shot at twice the pixels (`shots/` and `screens.jpg`), and the proposal page shows the desktop frames at two-thirds size instead of half. The drawing itself is vector (SVG), so it is sharp at any pixel density on a real screen.

### The scenes and the day clock (the owner's notes: more aesthetic elements, develop and enhance the ones there, go deeper, customize each park, change with the time of day; Session 42a's third part)
44. **Every park gets its own scene from ingredients** (`SKS.SCENES` in `scene.js`), not 30 hand drawings: the city's horizon (downtown towers at a height per city, snowy mountains, mesas, hills, plains, desert ridges, the Blue Ridge's layers, evergreen forest), landmark-type elements, the grandstand's style, its trees, and the odd five's quirks. Why: 30 distinct parks for a small, consistent amount of code, and a new team (or a renamed one later) is one line. The list of every park's ingredients is in the explorer and under each card on the proposal page.
45. **The landmark-type elements:** water (a lake, a river, a harbor with masts and a container crane), a suspension bridge (San Francisco), a steel truss bridge (Pittsburgh), a low arch bridge (Austin), smokestacks (Detroit), a smokehouse (Richmond), the oven's chimney (the Deep Dish), rowhouses (Philadelphia, Boston), honky-tonk signs (Nashville), a barn and silos (Milwaukee), a race track's timing tower and a water tower (Indianapolis), a freeway interchange (the 405s), yellow cabs (the Cabbies), string lights (the Taco Trucks), a volcano (Seattle), a roller coaster (Ohio), a storm's anvil (Oklahoma City), wind turbines (Oklahoma City, Dakota), the neon Strip (Las Vegas). **Shapes are generic and generated: never a real building's likeness** (a suspension bridge, not that bridge).
46. **The far grandstand has five styles:** a classic arcade of arches (glowing from the concourse at night), a modern cantilever roof that swells in the middle, open stands, a retractable roof's arch with its ribs, and stepped bleachers (the Prairie). It is lower than before (10-22 px at the middle, 14-34 at the ends), and the city's horizon now starts at its middle roofline, so each city shows. **Its seats are tinted in the team's primary color** (14% by day, 22% under the lights), the way real parks paint their seats.
47. **Trees:** palms, pines, saguaros, shade trees, and orchards that blossom pink in April and early May (Grand Rapids's cherries) and fruit in summer (Atlanta's peaches).
48. **The odd five, drawn for real:** the Corner Lot's apartments and rooftop water towers; Loop Field's El on its girders, with a train crossing (windows lit at night); Incline Field's hillside with the incline railway, its car climbing and coming back; the Ravine's straight walls to a deep point and its trees (a raccoon's eyes blink there at night); the Prairie's low bleachers and lone grain elevator.
49. **Each city has its own sun** (replaces decision 3's one curve): sunrise, sunset and the sun's height come from the city's latitude and longitude and its time zone's meridian (Phoenix stays on standard time all year), by the usual declination and hour-angle formula. In late June at 8:50 PM: Phoenix night, Orlando dusk, New York dusk, Seattle and Detroit sunset. Checked: Phoenix 7:39 PM, Seattle 9:08 PM, New York 8:29 PM sunsets on June 25, as in reality.
50. **The sky by the sun's height,** blended through deep night, night, dusk, sunset, golden hour, afternoon and midday; **mornings use their own colors** (cooler, pinker) from the evening's at the same height. The scene names its moment (dawn, sunrise, midday, golden hour, sunset, dusk, twilight, night).
51. **The sun is drawn** with a glow when it's below 32°, rising on the left (east) and setting on the right; **its last light rims** the top of every column and the deck's roof (strongest about 5° up).
52. **The stadium keeps hours:** its lights burn from 90 minutes before the first pitch to 200 minutes after, whenever the sun is below 25° (real parks light up for an evening game before sunset); outside those hours the lamps are dark. **The city's windows** light up after sunset and thin out after 11:30 PM; neon and signs light at dusk.
53. **What changes with the hour** (and where): birds by day, more in the morning (gulls by the water, herons in Orlando, pheasants on the prairie); clouds as cumulus heaps by day and lit streaks at sunset and night, placed by the date and the city; balloons over the mesas at dawn (Albuquerque); heat shimmer on a Phoenix afternoon; bats at dusk (a whole river of them from Austin's bridge, a few elsewhere); fog rolling in at Fogline Park in the evening and the morning, mist in Seattle's mornings; fireflies on summer nights (Atlanta, Philadelphia, Nashville, Grand Rapids, Richmond); a plane's blinking lights at night; a shooting star now and then after twilight; lightning in Oklahoma City's storm after dark; headlights and taillights on the 405s' freeway and yellow cabs in New York after sunset; the coaster's string of bulbs at night; the crane's red warning light after sunset; twinkling stars; the moon's glow.
54. **What changes with the season:** cherry petals drifting in Grand Rapids in spring; the orchards' blossom and fruit; bunting on the grandstand on Opening Day and the Fourth of July.
55. **Fireworks** in the team's colors and the lamps' gold: after a sim ends with a home win on a Friday night or on the Fourth of July, and when the season ends in first place. Reduced motion: none.
56. **The light towers grew up:** a bank of eight lamps on a frame with a catwalk, a halo when lit, and after real darkness (the sun 6° down) soft beams down into the park and a dome of light over it. The tall columns' suites are lit during a game.
57. **A sim is a time-lapse:** the clock runs forward to 9:30 PM (through whatever hours lie between) while the games are played under the lights, then runs forward again to the next moment Home shows. Set aside: a full day-night cycle for every simmed day (a month's sim would strobe).
58. **Which clock Home's sky follows: your clock** (the viewer's own time of day, moving every minute) is Claude's proposed default for the game, since the owner asked for a Home that changes by the time of day: open it in the morning and the park is quiet in the sun, at night the lights are on (if there's a game) or off. The light at today's first pitch (what the earlier frames show) stays as a setting ("Sky: your clock / first pitch") in the ☰ menu. **Flag for the owner:** this is a product choice; the frames on the proposal page use fixed times so they stay comparable.
59. **The park explorer** (`explore.html`) is a design tool for this proposal, not a game page: it shows any park at any time on six dates, and lists the scene's ingredients.
60. **Not built, still ideas:** rain or snow (the game has no weather, so the sky shouldn't suggest a rain delay); real constellations; a different crowd size by attendance (needs Finances); championship banners (needs franchise history); event days beyond Opening Day and the Fourth (Mother's Day pink, a throwback night).

## What a customizable Home would need (if the owner wants one)
- **A style = three parts:** a token set (the `:root` block in `skyline.css`), a seismograph-drawing function (`drawSkyline(svg, season, options)`) and a header (here the sky, `skyAt(minutes from sunset)`). The style's own extras (the crane, the towers, the flag) live inside its drawing function.
- **Shared by every style:** Home's content and its order, the view model it reads (today's game, the season's games with their margins and dates, the record and place, the alert count, the news, the division), the tabs, the popups, the router and the dense pages' structure. A style changes only tokens and drawings, never what Home shows.
- **Team tokens computed once** (`teamTokens(color 1, color 2)`): every style needs the same accent rule, so it belongs to the shared layer, with each style free to use the colors differently.
- **The dense pages:** each style supplies a slim header for them (here the sky band); the tables stay the same component in every style.
- **Light and dark:** if one style is dark only (this one) and another light only, a "light or dark" setting would belong to the style, not the app. That is a product decision for the owner.
- **Each team needs a few small facts for the backgrounds:** its scene's ingredients (`SKS.SCENES`) and its city's latitude, longitude and time zone (`SKS.GEO`). They belong in `B3.teams` beside the colors, so every style can use them (the seam or the jersey could also follow each city's sun).
- **Motion:** each style supplies its own "a game finished" animation, called by the same sim loop.

## Not verified
- Only Chromium (Playwright) at 390 × 844 and 1280 × 800; no real phone, Safari or Firefox. The moon's crescent and `env(safe-area-inset-bottom)` were not seen on an iPhone.
- The sim's motion was checked by running it (a week, to the end, Stop, the popup's sim) with no console errors, but its feel at the game's real speed (about 65 ms a day) is estimated, not seen.
- The moving life (SMIL animations) was seen in Chromium only; a phone's battery cost with all of it running was not measured (a real build would pause it when Home isn't visible).
- Contrast was computed for the accent colors on the night; text drawn over the brightest afternoon sky relies on a soft shadow and was only checked by eye.

## Session 42a's record (Nov 29, 2026; branch `ccr-285ec169-zxg6ex`, started from `main`)
- **Merge first:** `main` didn't hold Session 41's branch yet, so, as the prompt said, `ccr-5d20d2fe-na0t5e` was fast-forwarded into `main` (9e6ff46) and pushed; this branch started there.
- **Done:** the skyline's full proposal in this folder (the files above). Nothing outside `docs/look/skyline/` changed, so docs/plan.md's "Stopped at:" line, state.md and the Docs version were left alone (Claude's default: "The look's sub-sessions" says each one works only in its own folder, so 42a, 42b and 42c can run side by side without touching the same files). The session after 42a–42c folds the three records into docs/plan.md and state.md.
- **Tests:** `node tools/test.js` all 155 pass; `node tools/e2e/boot-check.js` passes (the game's code is unchanged); `node docs/look/skyline/shoot.js` all 20 frames load with no errors and no sideways scroll.
- **Next:** 42b (the seam) and 42c (the pennant and the jersey), if not already done; then the owner compares the four (or keeps several as Home choices), and step 3.1 is planned and built.
