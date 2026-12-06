# Diamond Dash (Baseball3)

A browser baseball game for friends to play on a phone or computer: bat and pitch against a CPU team, or run one of 30 teams through 162-game seasons, a postseason and an offseason. "Diamond Dash" is the working title. The repo is Baseball3, a fresh build that takes its plans (not its code) from the earlier Baseball1.

**Status:** the headless game engine (M1) is built and calibrated: the rules and the game loop work in Node, with real pitches, swings, fielding and running, every rating (hitting, pitching, defense and running), and CPU choices built on them. M2 (the league and season) is built: 30 teams of generated players with names, ages, potential and an overall rating, ballparks, a 162-game schedule, and a full season with standings, tiebreaker games, season stats (standard and modern), pitching decisions, leaders, bullpen rest, injuries, the CPU's roster moves, WAR and saving. M3 (the screens) is under way: opening the page goes straight to your franchise's Home (a first visit shows a welcome page), with the four tabs (Home, Manage Team, Front Office, Library), Settings (⚙: a drawer of sliding panels for the saves, Home style, the season graph, Light and dark, How to play and About), and the shared look in your team's colors (light or dark as your device is set, or as chosen in Settings). Home has four styles, chosen in Settings under Home style: the skyline (the default: your ballpark under the sky at your own time of day, with each city's real sunset, the season drawn as the upper deck's roofline), the seam (a poster in your two team colors, your season drawn as the edge where they meet), the pinstripes (your home whites, each pinstripe one game, woven up for a win and down for a loss) and the jersey (the back of your jersey, today's game as the number, the season as the piping down the side seam); and its sims: today, a week, a month, to a date and to the end, with progress and Stop. The Library and Manage Team are built; the Front Office (trades, free agency, the draft, development and Finances) is a placeholder until M6 and M7. There is no game to play by hand yet (M4). The roadmap is in `docs/plan.md`.

## Open it
Open `index.html` in a browser. There's no build step and nothing to install, and it works straight from disk (`file://`). Later it will be published on GitHub Pages.

Saves stay in your browser under Baseball3's own names, separate from Baseball1's. The game keeps one franchise and one backup copy; Settings (⚙) has New franchise and, under Saves, Export (a compressed file), Import, Delete and Restore backup. The game saves itself after every sim and when you leave the page.

## Tests
- `node tools/test.js`: every Node test (Node 18 or newer). Prints `all tests passed`.
- `node tools/gametest.js 1000 7`: plays 1,000 seeded games and checks every rule on each. Prints `all checks passed`. Add `--show` to see the first game's box score and play-by-play.
- `node tools/seasontest.js`: plays one full season of a new league and checks that it adds up (records, stats, the postseason teams, rosters, rest, injuries, WAR), then prints how realistic its leaders, workloads, injuries and WAR are. About 40 s. Prints `all checks passed`.
- `node tools/eraspread.js`: plays 6 seeded seasons (`--seeds=1,2,...` for others) and prints the starters' ERA and ERA+ spread, their workloads, the qualified hitters' ladders and the league's level beside MLB 2022-2026's range. About 80 s for 8 seasons. It checks nothing.
- `node tools/doubles.js DIR`: compares the engine's doubles with MLB's, using Statcast balls in play saved in `DIR` (CSV downloads from Baseball Savant's search): MLB's balls through the engine's fielding, the spray near the lines, and doubles by exit speed and launch angle. It checks nothing.
- `node tools/seasonpage.js --out=DIR`: writes a web page of a simmed season (standings, leaders, sortable player and team tables with WAR, injuries, transactions) into `DIR`; open it through a local web server (`python3 -m http.server`), since it loads its data file.
- `node tools/contact.js 300`: prints pitch and contact numbers (whiffs, fouls, exit speed, launch angle, spray) by pitch type, speed, timing and matchup. It checks nothing.
- `node tools/hits.js 300`: prints hit types, where hits land, steals, tag-ups and the league batting line. It checks nothing.
- `node tools/worth.js 1000`: "10 points are worth": what +10 points of each rating does to runs and to its own stats (add `--styles` for the tendencies, `--pairs` for pairs of ratings). It checks nothing and takes a few minutes.
- `node tools/batted.js 1000`: the league's batted balls against Statcast (exit speed, launch angle, the batted-ball mix, spray, squared-up contact, and what each type and exit-speed band becomes). It checks nothing.
- `node tools/plate.js 400`: plate discipline by pitch group (fastballs, off-speed), zone and count against MLB 2024: swing, whiff and foul %, the pitch mix, zone shares; add conditions such as `recognition=40 recognition=80`. A few seconds; it checks nothing.
- `node tools/ratingstats.js`: each rating from 20 to 99 against real 2024–2026 players (its own stat, each unit's effect, and a population of generated players against real regulars, with how common stars are); `--html=page.html` writes a chart page. About 2 minutes (`--part=pop` alone about 40 s); it checks nothing.
- `node tools/genleague.js`: a generated league of 1,200 players: ratings by tier, hands, ages, potential, countries and names, arsenals, tendencies, and sample players. Instant; it checks nothing.
- `node tools/overall.js`: a generated league's overall ratings (by tier, position and role), the Arsenal numbers and the best ten players. Instant; `--part=worth` re-measures what each rating is worth (about 14 minutes) and `--part=check` checks the overall against the game's own replays (about 6 minutes). It checks nothing.
- `node tools/parks.js`: each ballpark's runs, home runs and hits against the standard park (about 4 minutes). `node tools/leaguecheck.js --seasons=4`: builds a new league and plays its 162-game schedule four times (wins against expected wins, runs in each park, a season's time; about 2 minutes). Both check nothing.
- `node tools/runningdefense.js`: running and defense against real players (Speed's and Baserunning's running by level, Range's outs above average, Framing's strike rate); about 150 s. `node tools/running.js` prints extra bases taken against 2024's rates.
- `node tools/replay.js DIR`: real 2024 batted balls (Statcast days downloaded into `DIR`, the curl line is at the top of the file) through the engine's flight and fielding (with 2024's ball; the league's is livelier), and the engine's own balls with real directions; about 20 s. It checks nothing.
- `node tools/calibrate.js`: the calibration report: the target table (DESIGN.md section 7), the equal-value check for every rating, defense and running at their key spots, the tendencies, the pitch shape and the rating pairs' payoffs. About 10 minutes; `--part=targets` (about a minute) or `--part=speed` run one part.
- `node tools/e2e/save-check.js`: drives the saves in Chromium from disk at desktop and phone sizes (a new franchise, Home's sims, reload, and from Settings Export, Import, Delete, Restore backup, refused files, among them a team color with markup; Back after Restore) and sims a whole season for the save's size. Add `--quick` to skip the season. Needs Playwright.
- `node tools/e2e/settings-check.js`: Settings in Chromium from disk at both sizes in light and dark, before a franchise and with one: each panel slides in and closes by ‹, Escape and Back, Light and dark and Less motion take, How to play's addresses open. About 2 minutes. Needs Playwright.
- `node tools/e2e/manage-check.js`: Manage Team in Chromium from disk with a mid-season (the Library sample's) at both sizes in light and dark: every page opens with no errors, no sideways scroll and readable text; Auto-manage's popup; a swap on Lineup, Pitching and Roster is saved and makes that part yours; a refused move says why; "Let the staff set it" hands a part back. About 2 minutes (`--quick`: light only). Needs Playwright.
- `node tools/e2e/nav-check.js`: drives the pages in Chromium from disk at both sizes: every address (the Front Office's, and #/improve and #/finances sent on), the tabs, Back, the popups (Escape and Back close the top one only; a page change closes them all) and switching the Home style in Settings (the page stays, no reload). Needs Playwright.
- `node tools/e2e/home-check.js`: Home in Chromium from disk in each of the four styles for two teams at both sizes in light and dark: screenshots of Opening Day, mid-season, Sim to a date, a paper page and (with `--full`) the season over, and every text's contrast as drawn. About 8 minutes (`--styles=jersey`, `--teams=DET,LV`, `--scheme=dark` to narrow it; `--clock=21:00` sets the skyline's clock). Needs Playwright.
- `node tools/e2e/teams-check.js`: every Home style for all 30 teams at both sizes in light and dark, mid-season and the season over: every text's contrast, the record, no sideways scroll; it writes a board of the 30 Homes for each into `tools/e2e/out/teams/`. About 4 minutes. Needs Playwright.
- `node tools/e2e/sim-check.js`: drives Home's sims in Chromium from disk (today, a week, to a date, a month stopped partway, a reload, to the end) and checks the finished season against the same season played straight through in Node. About 2 minutes. Needs Playwright.
- `node tools/e2e/library-check.js`: every Library address in Chromium from disk with a mid-season (the Library sample's) at both sizes in light and dark: no errors, no sideways scroll, contrast as drawn; then every header's "?" against the Reference, sorting and flipping, a filter, search and Find, Back (to where you were scrolled), Home's links into the Library, a pitcher's locations card and the Reference with no franchise. About 4 minutes (`--quick`: light only). `node tools/e2e/look.js '#/library/...'` screenshots any addresses on the same season. Needs Playwright.
- `node tools/e2e/boot-check.js`: opens the page from disk in Chromium at desktop and phone sizes and checks for errors. Needs Playwright.

## Code layout
```
index.html            the page; loads every script in a fixed order
css/style.css         the shared look: paper pages, cards, tables, buttons, the top bar and tabs, popups
css/home-skyline.css  Home in the skyline style
css/home-seam.css     Home in the seam style
css/home-pinstripes.css  Home in the pinstripes style (jersey B)
css/home-jersey.css   Home in the jersey style (jersey A, the back)
js/core/              game logic, no DOM (Node-testable)
  b3.js               the B3 namespace, version, save names
  rng.js              seeded random numbers
  data.js             positions, pitch types with speed and movement, the strike zone
  tune.js             every engine setting, the placeholder values of the rating hooks, the rating scales, the CPU's numbers
  ratings.js          ratings into the physics' inputs (the steep curve, the pair synergies, the cap, Stamina, the arsenal, tendencies)
  names.js            invented player names (never a real MLB player's)
  realnames.js        real MLB names the lists could build, as hashes (generated)
  teams.js            the 30 teams: leagues, divisions, names, colors, markets, rivals, ballparks, cities' places and scenes
  color.js            colors: contrast, readable fills, a team's color tokens
  calendar.js         the season's days as dates, first pitches
  sky.js              each city's sun and sky at any moment, the skyline's colors
  pinstripes.js       the pinstripes style's colors
  jersey.js           the jersey style's colors and its drawn numerals
  schedule.js         the 162-game schedule
  players.js          player generation: ratings, positions, hands, arsenals, tendencies, ages, potential
  overall.js          the overall rating and the Arsenal numbers (each rating by its measured worth)
  league.js           a new league: 30 organizations, the starting balance, roles, the team overall
  pitch.js            pitches, the two-error swing and contact
  ball.js             balls in play: flight, fielders, throws, runners, steals, tag-ups, the play script
  manager.js          the CPU's choices: swing or take, the pitch, pitching changes
  game.js             game state, rules and decision points
  box.js              box score, play-by-play, pitching decisions and fielding lines
  injury.js           injuries: the chances, named injuries, the injured lists
  staff.js            rosters, the day's lineup and pitchers, rest, the CPU's roster moves, your hand (Auto-manage's parts)
  season.js           the season: days, records, standings, season stats, tiebreaker games
  stats.js            rate and modern stats (OPS+, wOBA, wRC+, ERA+, FIP), park factors, leaders
  war.js              FanGraphs-style WAR
  library.js          the Library's data: tables, standings, scores, leaders, player and team pages (step 3.2)
  reference.js        the Library's Reference: every rating, stat and rule (short text; M8 finishes it)
  home.js             everything Home shows on a morning (shared by every Home style)
  manage.js           Manage Team's figures: the areas ranked, the record against the runs, strengths and needs, today
  save.js             the save: pack, checks, upgrade steps
js/view/              canvas drawing (from M4)
js/ui/                screens and startup
  store.js            browser storage: the slot, the backup, Export and Import files
  dom.js              small DOM helpers
  look.js             the team's color tokens on the page, light or dark, the Home styles
  franchise.js        the franchise in the browser: load, save, the sim in slices, Export, Import
  popup.js            the popup stack
  router.js           page addresses and Back
  shell.js            the top bar, the tabs, the saves' actions, the message line
  settings.js         Settings (a drawer of sliding panels) and How to play
  homesim.js          Home's sim controls and Sim to a date
  skyline-scene.js    the skyline's scene: the sky, each city's horizon and park, what moves, fireworks
  home-skyline.js     Home in the skyline style: the sky's clock, the upper deck, the header band
  home-seam.js        Home in the seam style: the poster, the seismograph, the header band
  home-pinstripes.js  Home in the pinstripes style: the cloth (a pinstripe a game), the chest script, the header band
  home-jersey.js      Home in the jersey style: today's game as the number, the piping, the patches, the header band
  paper.js            the paper page (header band, the style's band, the body), shared
  table.js            the sortable table every Library table uses
  pages.js            the pages: welcome, New franchise, Home
  library.js          the Library: its addresses, the main page, search, the subject bar
  library-archive.js  Standings, Scores, box scores, Transactions, the Reference
  library-players.js  Leaders and Players (the tables)
  library-pages.js    the player page, the team page, Teams
  manage.js           Manage Team: its addresses, the page bar, Auto-manage, the overview
  manage-roster.js    Roster (the shared roster component) and Injuries
  manage-lineup.js    Lineup and Pitching (tap-to-swap)
  office.js           the Front Office's placeholder (with Finances) and the old addresses sent on
  boot.js             starts the page
tools/test.js         runs tools/tests/*.test.js
tools/gametest.js     plays and checks many seeded games
tools/contact.js      prints pitch and contact distributions
tools/hits.js         prints hit types, where hits land, steals and tag-ups
tools/worth.js        prints what 10 rating points are worth (and the stats each moves)
tools/batted.js       prints the league's batted balls against Statcast
tools/plate.js        prints plate discipline by pitch group, zone and count against MLB 2024
tools/calibrate.js    the calibration report; fits the rating step tables
tools/genleague.js    prints a generated league's make-up
tools/overall.js      measures what each rating is worth, checks the overall, prints a league's overalls
tools/parks.js        measures each ballpark's runs and home runs against the standard park
tools/leaguecheck.js  plays a new league's seasons: wins against expected, park runs, a season's time
tools/seasontest.js   plays and checks a full season, prints its realism
tools/eraspread.js    starters' ERA spread and the league's level over seeded seasons, against MLB 2022-2026
tools/doubles.js      where doubles come from, against Statcast balls in play
tools/seasonpage.js   writes a web page of a simmed season
tools/fielding.js     measures the fielding table WAR's fielding runs read
tools/realnames.js    builds js/core/realnames.js (real MLB names, as hashes) from the Chadwick Bureau register
tools/lib/value.js    paired plate-appearance replays (the precise value measure)
tools/lib/load.js     loads js/core/ into Node in index.html order
tools/lib/            test teams and the game checker
tools/tests/          Node tests
tools/e2e/            browser checks (Playwright)
```

## Docs
- `DESIGN.md`: what the game does, and who decided each part
- `ARCHITECTURE.md`: how the code is organized
- `docs/plan.md`: the roadmap, the current milestone and where work stopped
- `docs/proposal.md`: the Session 1 proposal
- `CLAUDE.md`: working notes for Claude
