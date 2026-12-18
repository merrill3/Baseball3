# Archive: done or used-up backlog items

Moved here unchanged from `docs/plan.md`'s Backlog (Dec 18, 2026, Docs version 307).

- **After the ERA recalibration** (Session 64; Claude's suggestions, not scheduled; DESIGN.md section 7, "Starters' ERA spread"):
  1. ~~Starters with better Command than relievers.~~ Done in Session 65 (DESIGN.md section 7, "Four gaps calibrated").
  2. ~~A CPU rotation leash by results.~~ Tried and removed in Session 65: it found almost no one to promote; the cause is the next item 5.
  3. ~~The cruising leash.~~ On in Session 67 (owner's choice, with a veterans' boost; DESIGN.md section 7).
- **After Session 65** (Claude's suggestions, not scheduled; DESIGN.md section 7, "Four gaps calibrated"):
  4. ~~Doubles: a physics refit of the spray and the corner fielders.~~ Done in Session 66 by the fielders (the corner infielders off the lines, the outfielders' read; DESIGN.md section 7, "The doubles session"). Left: the engine's own spray still bunches toward the middle (air balls to center 45.0% [39.0]) and fly balls' singles are half MLB's: a spray refit, not scheduled.
  5. **Roster churn.** Pitchers outside the rotation's regulars throw .088 of starters' innings [MLB .235–.284], and 200 hitters qualify for the batting title a season [129–145]: MLB's teams use more call-ups, openers and fill-ins for starters and fewer for regulars. It drives the bad starters' share (.196 [.119–.158]) and part of the low SLG ladder. Injuries' rates by role, reserve depth and the CPU's call-ups, measured together with `tools/eraspread.js`.

- **Input for the design interview before M3** (the owner's summary of an earlier Baseball2 design chat for Baseball1's M5, shared in Session 2; ideas, not decisions):
  - Three parts: workspaces ("what am I trying to do?"), the Library ("what am I looking for?") and contextual access (one canonical version of each tool, opened from any workspace). "Consistent design language, flexible information architecture." A modern sports-game look, team colors, dark and light modes; which is the default was open.
  - Manage Team: Strengths, Concerns and Opportunities with explanations; quality, condition and performance kept apart; a Management Agenda without duplicate alerts; detail in levels (summary, explanation, evidence, action); suggestions easy to dismiss. Roster and personnel work count equally, with specialized tools for lineups, rotations and transactions.
  - Improve Team: the overview and direct workflows weigh the same; moderate proactivity; development matters as much as acquisition, hands-on or delegated (designed early, built later).
  - Library subjects proposed there: Players, Teams, Leagues, Stats, Transactions, Tools.
  - Offseason: a seasonal hub (not a permanent workspace); a real calendar drives the world and stages organize the screens; a week per step by default; no deadline is ever skipped silently. Open: how busy it should feel (that chat leaned to busy key periods and quiet stretches, scaled to each team's situation).
  - Already answered in Baseball3 (DESIGN.md section 9): game prep lives in Manage Team and Home is the daily hub, so "Prepare for Games" and "Manage Season" are not tabs.
  - Questions it raises (Claude's notes): where alerts live (Home or the Agenda, not both); what "Tools" in the Library would hold without breaking "each feature lives in one area"; and player development's priority (that chat calls it major; Baseball3 has training and coaches after the release), for the re-plan checkpoint after M4.
