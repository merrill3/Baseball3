# Diamond Dash (Baseball3): the game-feel pillars

*Decided Dec 12, 2026. Drafted by a Neon planning chat (based on docs version 235), reviewed against docs version 244 by the architect session, which pushed back on five points; the owner agreed to all five and decided the navigation ("coaches, front office and manager, like a real MLB team"). Labels: **owner's choice** (the owner decided it), **Claude's default** (easy to change). DESIGN.md and `docs/plan.md` carry these from docs version 245. No `js/core/` change is planned here: milestone R goes on untouched.*

## Ground rules (owner's choices)
1. Short, concrete rules; no filler.
2. No contradictions with `CLAUDE.md` (never "he", "him", "his" or "a man" for a player; works from `file://`; no web workers), DESIGN.md or each other.
3. Playability first, on a real phone (390 px) and a desktop: no nagging stops, no click-fests, no walls of columns on first open.

## 1. Who it's for (owner's choice)
Diamond Dash is for baseball fans who want to build a club, live inside a 162-game season series by series, and understand *why* a pitcher's arsenal plays or a hitter is slumping, without gacha packs, grind currencies or a 40-tab desktop spreadsheet. It puts Statcast-grounded physics and real front-office decisions into a phone-ready browser game where the season has weight: read the club's morning sheet, step into the dugout for tense innings, live with your market and your franchise's history, and chase the Diamond Series because winning is the point.

## 2. The club's three jobs: navigation (owner's choices)
The game is run like a real club: **the manager, the front office and the coaches.**
- **Three tabs:** **Manage Team** (the manager: lineup, rotation, bullpen, the 26), **Front Office** (Trades, Free agency, Draft, Finances; Finances already folded in, Session 56), **Player Development** (the coaches: your 40, prospects, the league's top 100, veterans' development; moved out of the Front Office). Until M6 builds development, the tab holds the Development page as built in step 3.3.
- **Home is an icon** beside the tabs (the phone's bottom bar; the desktop's top bar), not a labelled tab. In winter it opens the Offseason Calendar (Claude's default).
- **The Library** is one tap away from every screen, beside the ⚙ gear in the top bar.

## 3. Pacing: the series heartbeat
- **Pull, not brakes** (owner's choice): slowness comes from each 2–4 game series feeling like a chapter. No daily sim cap, ever. Sims are never slowed on purpose.
- **Home's sim buttons** (owner's choice): **Sim today** (main) and **Sim series** (plays through the current series). Off day: **Sim next series**; All-Star break: **Sim break** (Claude's defaults).
- **Sim to…** (Claude's default): a week, a month, a date and the end move into one popup.
- **Stops only for decisions** (Claude's default): Sim series never stops except at a calendar gate; Sim to… stops at calendar gates (draft day, the trade deadline, your postseason games, offseason decision days) and at roster holes only when roster moves are yours. Gates ahead are shown before it starts; after a stop, a **Resume** chip. During a long sim, notable club events show as quiet one-line notes above **Stop**. Settings' **Sim stops** panel: decisions only by default, opt-in stops for a star's injury, trade offers, the month's review.
- **The Series card** (owner's choice): Home's today card becomes the series: the opponent (to its team page), the park (its altitude or quirk where it matters), the series score, the probable starters (to their pages), homestand or road-trip line, and against your natural rival the all-time record. No "big series" tags.
- **Series Wrap and Month in Review** (owner's choices): the first Morning Note after a series (result, runs, the bullpen's rest, the next series) and on the 1st of May–September (last month's record, the biggest riser and slider from that morning's growth step, the front office's sell / hold / buy read). No popups.
- **Player lock 🔒** (owner's choice): lock single players in Manage Team; the staff keeps managing the rest and covering injuries.

## 4. Morning Notes and simpler views
- **Voice** (owner's choice): a clubhouse chalkboard, a wire-service ledger. No assistant character, no "you should", no hype words, no exclamation marks, never "he", "him", "his" or "a man".
- **Format** (Claude's defaults): 3–5 items a day (2–3 on quiet days, never padded); 3 shown on a phone with "Show N more". Picked in three tiers: (1) act today: an IL or lineup gap, fewer than 4 rested relievers, an open trade offer, a calendar gate within 3 days; (2) the club's story, 1–2 items: last night's standout or blown game, a 10-day run of results, an IL return, a bench player outplaying a regular, a rising prospect, a watched player; (3) the league, 0–1: a race swing, a record chase, a notable move. A note doesn't repeat until its subject changes.
- **Only real causes** (owner's choice, the architect's pushback 1): the engine has no hidden hot or cold state (spec, G-FORM failed in MLB data), so a run of results is reported as results (".150 over 10 days"), and a "why" is given only when a real cause exists: an injury, aging, a rating change, a platoon matchup, a pitch count, the park. The 🔥 / ❄️ icons label recent stats, not a hidden state. **This replaces DESIGN.md section 8 [62]–[63]'s form** and relaxes its "nothing goes to the news" for your own club.
- **Words** (owner's choice, pushback 6): fixed templates with a few variants each, so the notes don't repeat word for word (backlog item 15 stays for the richer phrases after the release).
- **No new saved data** (owner's choice, Dec 12): runs of results and "a bench player outplaying a regular" are worked out from your club's box scores, which the save already keeps; notes about other clubs use standings and transactions. No rolling stat tables in the save (the charter's save-size rule).
- **Deep links** (owner's choice): a note opens its context (the player page at its stats; the bullpen with the tired arms marked; the lineup with the swap ready).
- **Home** (owner's choice): Morning Notes replaces Home's alerts and news in all four Home styles; the alert badge counts tier-1 items.
- **Ratings, the overall and potential are hidden for a trial** (owner's choice, Dec 26, 2026; `docs/gameplay/decisions.md`): where the next line shows them, it holds only if they come back.
- **Default views** (owner's choices; the table details Claude's defaults): Library tables open **Compact** (6–7 columns), with Standard, Advanced and Diagnostics one tap away. The player page's top shows who the player is, the overall and potential bar, the contract chip, the recent-stats icon, a 6-stat line and the **2 highest and 1 lowest ratings** as plain chips (no archetype labels); full ratings, the arsenal and the movement chart below; diagnostics and the career collapsed. **‹ Prev · Next ›** walks any list from the player page; **vs. your [position]** compares with your starter. A **★ watchlist** (about 15–20 players) as a filter in the Library and the Front Office. Each box score opens with a **3-line game pivot** (the biggest swing, the pitching turn, a contact or park moment when earned).

## 5. Incentives without grinding
- **No rewards outside MLB's** (owner's choice): no currencies, packs or unlocks. You play to win games and the Diamond Series.
- **No difficulty levels** (owner's choice; replaces DESIGN.md section 2's Easy / Medium / Hard): difficulty is your market (big, middle, small), your roster and your franchise's history.
- **No fan-interest or reputation meters** (owner's choice).
- **The team picker shows the difficulty** (owner's choice, Dec 12): with no difficulty setting, picking a club is picking the challenge, so the new-franchise picker shows each club's market, its projected strength (or last season's record) and its title drought, with one plain line ("Small market, rebuilding, 31 years without a title"). Built in M4a.
- **Legacy, in the release** (owner's choices; when, Claude's defaults): M5: the season-by-season ledger (champions, standings, awards), natural rivals' all-time records (team pages, the Series card), each season's **keepsake sparkline** in the History (games over .500, under 200 bytes a season, with its top 3 WAR and the finish). M6: the record books (chases and broken records in Morning Notes), a **franchise timeline** of career milestones on player pages, the **Hall of Fame** (five years after retiring, by career WAR and awards) and **retired numbers** (you decide when a legend retires).
- **Real stakes** (M7.1): free agents already weigh winning a little (Session 52); one plain ownership sentence each spring (no firing, no grade, no meter; Claude's default); a **postseason run's budget bump** (owner's choice): +5–10% the next winter inside the market's rules, the same for CPU teams and yours.
- **Starting league history** (owner's choice, pushback 4: **after the release**): 25 generated years of champions, droughts, records and Hall of Famers before your first season. It needs development, contracts and the record books first.
- **M6's interview revisits** the +15% everyday playing-time growth boost under 27 (`docs/look/develop/notes.md`) before it is built (owner's flag).

## 6. The game: watch and manage
- **No manual batting or pitching** (owner's choice): no behind-the-batter camera, no timing swings, no aimed pitches, no figures' poses. **No difficulty** (section 5).
- **The game screen** (owner's choices): a **top-down field** with each park's real fence and landmarks, optional **spray dots** (off by default); a **strike-zone pitch plot** (type, mph, location, break) with the at-bat's previous 2–3 pitches as faint numbered ghosts. It **auto-advances like a broadcast** at a chosen pace (pitch, at-bat, half-inning), never a click per pitch. Before a high-leverage at-bat, a one-line **matchup strip** (pitch count, times through the order, the batter's hand and recent stats).
- **The Mound Visit** (owner's choice): tap your pitcher for live numbers instead of an energy meter: fastball speed now against the 1st inning, pitch count and times through the order, the next 3 batters' hands, the rested arms below with a one-tap hook. Replaces DESIGN.md section 4's energy meter [28].
- **Dugout calls** (owner's choice): bullpen, steal, tag-up (the engine has them). No per-pitch nudges. A bullpen call in a managed game is for that game only.
- **From Home:** **Manage** (the whole game) and **Key Moments** (fast-forwards to the high-leverage spots). After a managed game, its box score with a bottom bar (**Next game · Back to Home**).
- **The win table** (owner's choice, Dec 12): one small fixed table of the chance to win from any inning, score, outs and runners, generated from the engine's own games (Claude's default: a tool writes it into `js/core/`, refreshed after calibration changes). Key Moments, the matchup strip's "high leverage", the game pivot's biggest swing and the "blown game" note all read it. M4a's first task.
- **Pace by leverage** (owner's choice, Dec 12; later, when is not decided): a Settings option for Key Moments and the Exhibition: the broadcast speeds through low-leverage at-bats and slows to pitch by pitch when the game is tense (the win table).
- **Exhibition** (owner's choice, the architect's pushback 2: Quick Game kept, as watch and manage): pick any two of the 30 teams and manage one game (1, 3 or 9 innings), no franchise needed: a friend's first ten minutes. It keeps Quick Game's extra-inning and mercy rules; no personal-bests page (nothing to grind).
- **For M4b's plan check:** intentional walks as a dugout call (parked after the release in DESIGN.md section 2); **pinch hitters are in** (owner's choice, Dec 25, 2026); the per-pitch arsenal stats now include spin (milestone R).

## 7. Sim time
- **The cap** (owner's choice, Dec 12): a season in Node under **90 s** (`tools/seasontest.js`), up from 60.
- **Phone goals** (Claude's default; goals, not rules, until measured on a phone, pushback 6): Sim today about 1.5 s or less, Sim series (3 games) about 4–5 s.

## 8. The roadmap (owner's choice, the architect's pushback 3)
- **M4a has a core and extras** (owner's choice, Dec 12): the core is the 3-tab shell, the win table, the team picker, Home's sim buttons and stops, the Series card and Morning Notes; the extras (‹ Prev · Next ›, compare, the watchlist, the player lock, the game pivot) may slip to M8's polish without hurting the loop.
- **The offseason's rhythm** (owner's flag, Dec 12): winter needs a heartbeat like the season's (a few stops, each with a decision: re-signing, the draft, free agency, spring), so it isn't the one place left to sim straight through. **A separate discussion before M6's plan.**
- **M4 splits in two:** **M4a, the season loop** (the 3-tab shell with the Home icon, Home's Series card and sim buttons, Sim to… and its stops, Morning Notes, Compact tables and the player page's top, Prev / Next, compare, watchlist, player lock, the game pivot); **M4b, the game screen** (watch and manage, Key Moments, the Exhibition). M4a stands alone if M4b slips.
- **M5** adds the history ledger, rivals' records and the keepsake sparklines; **M6** the record books, timeline, Hall of Fame and retired numbers; **M7.1** the ownership sentence and the postseason bump. Starting league history goes after the release.
