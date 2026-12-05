# Settings: planning session (c) (Session 51)

M3's third planning session (docs/plan.md, "M3's planning sessions"): Settings' page map, its open questions, and phone and desktop samples. **Every decision here is Claude's default** unless it says "owner's choice". Nothing in the game's code changed.

**The owner's brief for this session** (owner's choice, Session 51): Settings works like a phone's Settings app (the owner sent two screenshots of one as the reference): **follow its mechanics, not its design**. Pressing a row **slides a new panel in** with that setting's details; **related settings are grouped under one header**.

## How to look at it
- `screens.jpg`: every sample on one sheet: phones at 390×844 and desktops at 1280×800, light and dark, the list, six panels, Settings before a franchise, and How to play.
- `sample.html`: the game's own shell on the Library sample's real season (`../library/data.js`: seed 1, the New York Bodegas on Sunday, July 4, 2027). Open it from disk and press the gear (⚙). `?open=list` opens Settings at once, `?open=<panel>` opens a panel (team, saves, difficulty, gameview, style, graph, screen, about), `?nofranchise=1` shows it before a franchise, `#/how-to-play` opens How to play, `?style=` picks the Home style. Home style and Season graph really restyle the page (for that visit only); the saves' buttons and Light and dark only say they are not in the sample. It never touches your saves.
- `node docs/look/settings/shoot.js` takes the 13 shots, checks for console errors and sideways scroll, and writes the board.
- Files: `settings.js` and `settings.css` (a draft of step 3.3's `js/ui/settings.js`), `sample.html`, `shoot.js`, `screens.jpg`.

## What Settings is (DESIGN.md section 9, owner's choices so far)
The gear (⚙) at the left of the top bar opens it (Session 45). It holds New franchise, Quick Game, Home style and the saves (Session 45), the difficulty (Easy, Medium, Hard: one setting for every game you play, Session 45), **How to play** (Session 49) and **your team's name and colors** (Session 50; built later). Today (step 3.1) it is one popup from the left with everything in one list; the season graph and the skyline's sky were added to it in Session 48.

## The mechanics (from the owner's reference; the look is the game's own)
1. **One list in groups.** Each group has a small header over a rounded card of rows. A row shows an icon, its name, its **current value** in a second line (so you rarely need to open it to know), a tag when it comes later ("M4", "later"), and **›** when it opens a panel or **↗** when it leaves Settings for a page.
2. **A row slides its panel in** from the right over the list; the list moves a little left and dims behind it (the reference's feel). **‹**, Escape, the browser's Back or a phone's back gesture slides the top panel out and returns to the list, focus back on the row. A change in a panel is saved at once (no Save button) and the list's value line follows it.
3. **Mechanically, a panel is one more popup on the existing popup stack** (DESIGN.md section 9: one stack, Back closes the top one only), laid inside the Settings drawer. No new history rules.
4. **The drawer:** the whole screen on phones; a 420 px panel from the left on desktops, so the page beside it stays in view and a Home style pick can be watched happening.
5. **Choices of one** are radio rows (a dot, the chosen one in the accent); choices with something to see carry a picture: each Home style as a miniature in your colors drawn from your season, each season graph drawn from your own season so far.
6. **Rows for things not built yet are hidden in the game** until their milestone builds them (no dead rows). The sample shows them, tagged, so the whole map can be judged.

## The page map
| Group | Row | Opens | What it holds | Built |
|---|---|---|---|---|
| **Your franchise** | Your team (your two colors as its icon; "New York Bodegas · name and colors") | panel | A live preview of the header band; the nickname (up to 18 letters) and short name (3); the first and second color from a palette of 20, with a check that the two stand apart and that text reads on them (the game's 4.5:1 rule); "Back to New York's own". The city stays | later (owner's choice, Session 50) |
| | Saves ("Saved after every day · export, import, backup") | panel | Your franchise's card (team, record, date, where it lives); Export, Import, Restore backup (with the backup's team, record and day); Delete this franchise, apart and in red. Before a franchise: Import and Restore only. While a sim runs: off, with the reason | 3.3 (moves the popup's buttons) |
| | New franchise | page ↗ `#/new` | As built (asks only for the team) | built |
| **Playing** | Difficulty ("Medium") | panel | Easy, Medium, Hard, each with a line on what it changes; sims and the CPU's games never change with it | M4 |
| | Game view ("Pace: Normal · Sound: Off") | panel | Pace (Quick, Normal, Broadcast) and Sound (off until you turn it on) | M4 |
| | Quick Game | page ↗ (M4's Quick Game page) | — | M4 |
| **Look** | Home style ("The skyline") | panel | The four styles, each a card with its miniature and its line; the current one checked; the skyline's "The sky follows" under it once chosen (as today) | 3.3 (moves the popup's list) |
| | Season graph ("Games over .500") | panel | The three choices, each drawn from your season so far | 3.3 (moves the popup's choice) |
| | Light and dark ("Follow the device") | panel | Light or dark: Follow the device, Light, Dark; Motion: Follow the device, Less motion; a line on Samsung Internet's own setting | 3.3 (new: owner's choice, question 2) |
| **Help** | How to play | page ↗ `#/how-to-play` | Below | 3.3 (the page and chapter list; M8 writes the text) |
| | Words and numbers | page ↗ `#/library/reference` | The Library's Reference (a link; its home stays the Library) | 3.2 |
| | About ("Version 0.0.1") | panel | The name and version; every nickname, player and logo is invented; your franchise and settings stay in this browser and nothing is sent anywhere | 3.3 |

**How to play** (owner's choice, Session 49: it lives in Settings; its form is Claude's default): a paper page with its own address that opens with or without a franchise, "Settings ›" as its crumb. It is a numbered list of short chapters, each with its own address (`#/how-to-play/<chapter>`) that opens it in place: Your first day, Home and the sims, Managing your team, Playing a game (M4), The season and the postseason (M5), Improving your team (M6–M7), Money (M7), Finding things (the Library). Each term in it links to the Reference. M8 writes the text; 3.3 builds the page with a line per chapter. The first-run guide (M8) can open its first chapter.

**Not in Settings** (one home each): sim speed (the sims already run as fast as they can, with Stop; no setting, Claude's default); the Auto-manage switch (Manage Team's page bar); the Reference's text (the Library); Quick Game's records (Quick Game's page).

**Without a franchise** (the welcome page's gear): Saves (Import, Restore backup), New franchise, the Look group (it applies to the welcome page's next franchise), Help. Your team is hidden.

## The open questions (all four answered by the owner in the session, each with Claude's recommendation)
1. **The form**: the grouped list with sliding panels as sampled (four groups: Your franchise, Playing, Look, Help), a full-screen sheet on phones and a 420 px drawer beside the page on desktops. **Owner's choice: as sampled.**
2. **Light and dark**: a new choice (Follow the device, Light, Dark; and Less motion). Today the game only follows the device. *Recommended*: friends on phones set to dark may want the paper look, and the reverse. **Owner's choice: add it** (Follow the device stays the default).
3. **How to play's form**: a page of short numbered chapters, each with its own address, opened from Settings' Help group. **Owner's choice: as sampled.**
4. **Sound and the game view's pace** are planned for M4 under Playing (sound off until turned on). **Owner's choice: yes.**

## What the code has for it (the plan check)
- `js/ui/shell.js`' `menu()` draws today's Settings in one popup (`kind: 'menu'`) with the saves' actions (`doExport`, `doImport`, `doDelete`, `doRestore`), the Home style list (`B3.look.styles()`, a style's `setting`) and the season graph (`B3.look.graph/setGraph`). All of it moves into the panels; the actions stay as they are.
- `js/ui/popup.js` has the one stack with history entries; a panel is a new `kind: 'panel'` laid inside the drawer, plus a slide-out on close (today a closed popup is removed at once).
- `js/ui/look.js` follows the device only (`prefers-color-scheme`, and the CSS's tokens sit in a media query): Light and dark needs a stored choice (`baseball3.scheme`) and the dark tokens reachable by a class as well as the media query; Less motion (`baseball3.motion`) a class that the motion rules check beside `prefers-reduced-motion`. Every Home style's dark drawing already follows `B3.look.scheme()`.
- `tools/e2e/nav-check.js` and `save-check.js` press the popup's buttons by `data-act` (`menu`, `export`, `import`, `delete`, `restore`, `style-*`, `setting-*`, `graph-*`); 3.3 keeps those names inside the panels and opens the panel first.
- There is no difficulty, sound or pace anywhere yet (M4). There is no How to play page.

## The build (step 3.3's Settings tasks; docs/plan.md has them)
Settings as a drawer of panels (`js/ui/settings.js`, `css/settings.css`, the popup's `panel` kind with a slide-out), the panels built now (Saves, Home style, Season graph, Light and dark, About), the How to play page with its chapter list, and `tools/e2e/settings-check.js`. Your team's panel is built later (owner's choice); Difficulty, Game view and Quick Game's rows appear with M4.
