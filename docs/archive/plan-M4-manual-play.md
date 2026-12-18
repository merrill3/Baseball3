# The old M4 plan (manual play), superseded Dec 12, 2026

Moved here unchanged from `docs/plan.md` when the owner chose watch and manage (`docs/feel/pillars.md`). Kept for its plan check (Session 67), which still describes the engine's decision interface.

### M4: Playable game view
**Status:** planning: the plan check done (Session 67); the short interview's questions below wait for the owner; M3's gate (the owner clicks around) is open.
**Goal:** You play a game yourself: bat by timing, pitch by picking a pitch and a spot, send runners, change pitchers, watch the ball in a top-down field view, then the box score. From Quick Game (any two of the 30 teams, 1, 3 or 9 innings) and from Home (Play or Quick play today's game in your franchise).
**Why now:** The next roadmap step; M3's pages are where the game view starts and ends.
**Based on:** docs version 207 (Session 67's plan check; the roadmap's M4 row, DESIGN.md sections 2–4 and 9, `docs/look/settings/notes.md`).

**Plan check** (Session 67, Claude's reading of the plan against the code; nothing built):
- **Ready in the engine:** `B3.game` is driven by decisions (`g.pending`: change, steal, pitch, swing, tag-up; `B3.game.answer`), so a person answers the same questions the CPU does. A swing takes only a timing in ms and the batter's ratings roll the rest (DESIGN.md section 2: batting is timing only); a pitch takes a type and a target (x, z); each pitch carries its flight time (`ms`), and each ball in play a play script (`play.script`: the ball's path, throws, runners) for the field view. Quick Game's rules (1, 3 or 9 innings, up to 3 extra innings, the mercy rule, no placed runner) are built and tested. Changes between any two pitches for you, between batters for the CPU: built.
- **Missing, M4 adds it:** (1) **Difficulty** is nowhere in the code (DESIGN.md section 2: pitch speed on screen, the swing's timing window, the CPU's hitting and pitching, hints); it must change only games you play. (2) **A franchise game you play:** `B3.season.playDay` plays the whole day at once; it needs your game to be played by hand and then recorded the same way (`playGame`'s steps: WAR counts, injuries, the staff's after-game, the box, records, lines, diagnostics). (3) **Quick Game's own page** (owner's choice, Session 49: its records and personal bests live there) and its place on the welcome page and in Settings. (4) **Settings' Playing group** (difficulty, sound, the game view's pace; owner's choices, Sessions 45 and 51) does not exist yet. (5) The figures: only the starting idea is in DESIGN.md section 3 ("the final look is settled at the interview before M4").
- **Doc drift found:** DESIGN.md section 2 says sound effects are built in M8 [14], but the roadmap's step 4.3 and the Settings plan (Session 51) put sound in M4. Claude's reading: simple code-made effects (bat, glove, crowd) in 4.3; the umpire's voice and polish in M8. Until the owner says otherwise this is Claude's default.

**In scope** (the roadmap's row)
- 4.1 the batter's view (behind the batter), batting, pitching, the HUD, Quick Game's setup.
- 4.2 the top-down field view, steals, tag-ups, the bullpen, Play and Quick play from Home.
- 4.3 feel, simple figures, sound, the autopilot check, the per-pitch arsenal stats (owner's choice, Session 62).

**Out of scope** (on purpose): the postseason (M5), the umpire's voice (M8), a jointed skeleton, replays and follow cam (after the release, section 3), hints beyond Easy's (section 2), rpm and spin (parked).

**Decisions**
- Everything in DESIGN.md sections 2–4 and 9 for the game view: owner's choices (full screen, tabs hidden, then the box score page; difficulty one setting for every game you play; sound off until turned on).
- **The game view's code** (Claude's default): one canvas page `#/game` in `js/ui/` (the drawing apart from the controls), a logic file `js/core/play.js` (no DOM) that owns a played game: it creates the game, answers the CPU's side with `B3.manager`, hands your side's decisions to the UI and, in a franchise, records the finished game as `playGame` does (one shared recording function, so a played and a simmed game count the same).
- **Difficulty** (Claude's defaults, numbers fitted in 4.1): Medium is the engine as calibrated; Easy slows the pitch on screen and widens the timing window and lowers the CPU's ratings by a few points in your games; Hard the reverse. Simulated games never use it.
- **Quick play's key moments** (Claude's default): you take over at the plate and on the mound from the 7th inning on when the game is within 3 runs, and for any plate appearance with a runner in scoring position; the rest is simmed with the CPU managing your team.
- **Leaving a game part way** (Claude's default): leaving asks to sim the rest (the CPU manages your side), so a save never holds a half-played game. A Quick Game left part way is not recorded.
- **Your team's lineup and pitcher** come from Manage Team and the staff as in a simmed game (game prep before Play stays out of M4, as step 3.3 left it).

**Tasks** (step 4.1; 4.2 and 4.3 get their tasks at their own sessions' start):
1. [ ] `B3.play` (logic): a game with one or two human sides; difficulty's three settings; tests in Node (a played game answered by a script ends with a valid log; gametest's checks pass on it). Done when: `node tools/test.js` covers it.
2. [ ] The behind-the-batter view on a canvas: the zone, the pitch's flight from its `ms`, the count, the HUD (score, inning, outs, bases, your pitcher's energy). Done when: a pitch draws at 60 fps on a phone-sized page.
3. [ ] Batting: tap, click or Space swings with the timing the engine wants. Done when: an early swing pulls, a late one goes the other way, as the log shows.
4. [ ] Pitching: pick a pitch, tap a spot; the pitch lands near it (Command). Done when: the log's locations scatter around the targets.
5. [ ] Quick Game's setup (two teams, home or away, 1, 3 or 9 innings) from the welcome page and Settings, and its page (records and personal bests). Done when: a browser check plays a 1-inning game from disk at both sizes.
6. [ ] Settings' Playing group (difficulty now; sound and pace when they exist). Done when: the setting is saved and a played game reads it.

**Testing**
- [ ] `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`
- [ ] A new browser check that plays a short Quick Game by script at 1280×800 and 390×844 with no console errors.
- [ ] Owner playtest (M4's gate): a full game by hand.

**Open questions** (the short interview; one each, only where the work needs the owner)
1. **The figures' look** (DESIGN.md section 3 says it is settled at this interview): keep the starting idea (near-black silhouettes with team-color trim, a few key poses), or see two or three samples first in 4.3? Claude's recommendation: the starting idea, with one sample screen shown before 4.3 builds it.
2. **Sound in M4 or M8** (the doc drift above): Claude's recommendation: simple effects in 4.3, the umpire's voice in M8.

**Risks**
- Timing on phones (touch latency) can make batting feel unfair; 4.1 measures it and Easy's window covers it.
- Graphics cost was Baseball1's biggest problem: simple shapes, no per-frame allocation, a frame-time check in the browser test.

