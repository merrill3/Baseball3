# The 30 teams' new names, colors and parks, put into the game

*A small job beside R2.4, one Sonnet session; branch `claude/r24-team-names`; report `state.md` **475b**. Every name, color and park name is the **owner's choice** (Dec 23): `docs/gameplay/decisions.md`. The one source is `docs/look/teams/teams.json`; retype nothing by eye.*

## Do
1. **`js/core/teams.js`:** each team's nickname, two colors and park name from `teams.json`, matched by `id`. **Nothing else in a row changes:** id, city, home, metro, elevation, rival, fences, walls, the odd parks' descriptions, scenes' other parts, order.
2. **Scenes** (Claude's default): elements drawn for a dropped nickname go. Atlanta's peach orchard becomes `trees: 'leafy'` without `fruit`; Virginia loses `'smokehouse'`; Chicago's Gales (CHD) lose `'oven'`. Michigan keeps its orchard (its park is Old Orchard Field). The drawing code stays.
3. **DESIGN.md section 6:** the two team tables (a plain color word with each hex), and every sentence that names an old team or park. Say the owner chose them on Dec 23, 2026, and that ids don't change. Comments in `teams.js` too.
4. **Tests and page checks** that name an old team, color or park (`tools/tests/`, `tools/e2e/`): change the expected text only. If a test fails for another reason, stop and say so.
5. **Search** `js/`, `css/`, `index.html`, `tools/tests/`, `tools/e2e/`, `DESIGN.md`, `ARCHITECTURE.md`, `README.md` for each old nickname and park (`was` in the json), and for text or art that describes one. **Leave** history alone: `state.md`, `docs/archive/`, `docs/look/` prototypes, `docs/overhaul/`.
6. **An old save:** find out whether it stores team names or colors or reads them from `B3.teams`. Report it; build no migration (the owner doesn't mind about older leagues).
7. **Docs version +1** in `docs/plan.md` with a short note.

## Check
- A small test in `tools/tests/` that all 30 rows equal a table typed into the test's file from the json by script (not read from `docs/`), that nicknames and park names are unique, and that no two teams of one city share a nickname.
- `node tools/test.js --jobs=4`, `node tools/gametest.js 1000 7` (**the checksum must stay 0f63df97**; if it moves, stop: a name has reached play), `node tools/e2e/boot-check.js`, and the page checks that name teams.
- **Look at it:** screenshots of the home screen at 1280x800 and 390x844 for Seattle (pale ice blue first), Las Vegas (near black first), Indianapolis (black and white) and Salt Lake (orange), light and dark if the game has both. Unreadable text is reported with its picture, not redesigned. Save the pictures under `docs/look/teams/shots/`, under 200 KB each.

## Not here
Home and away uniforms (graphics, flagged), rivals, minor-league names, park shapes (step 12c), logos.

End with a short report in `state.md` 475b: what changed, what was checked, what wasn't, the old save's answer, anything left that still names an old team.
