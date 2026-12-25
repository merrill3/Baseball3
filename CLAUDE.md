# Diamond Dash (Baseball3): notes for Claude

Diamond Dash (working title, owner's choice) is a browser baseball game built from scratch in merrill3/Baseball3. It will have a watch-and-manage game view (a top-down field and a strike-zone pitch plot; you make the dugout calls, no manual batting or pitching), an Exhibition mode (one managed game between any two teams) and a franchise mode (30 teams, 162-game seasons, postseason, offseason), run like a real club: the manager, the front office and the coaches (`docs/feel/pillars.md`, owner's choices, Dec 12, 2026). The goal is a public web page friends open on a phone or computer (GitHub Pages). The owner directs and makes design decisions; Claude designs, codes, tests and ships.

## Read first
1. `docs/plan.md`: the **Stopped at:** line, the roadmap and the current milestone. Do only the current milestone or step.
2. `state.md`: the session log for the current step (sections 82 on); read the last hand-off.
3. `DESIGN.md`: every product decision, labeled by who made it. Section 10 (ratings) is long: it has subheadings 10.1–10.11, so read only the part you need.
4. `ARCHITECTURE.md`: folders, load order, the engine and saving designs, testing.
5. `README.md`: how to open the game and run the tests.
6. `docs/proposal.md`: the Session 1 proposal the owner confirmed (history; the reasons behind DESIGN.md).
7. **Gameplay overhaul sessions** (owner's choice, Dec 18, 2026): read `docs/gameplay/charter.md` first, then `docs/gameplay/decisions.md`. The charter holds the owner's ground rules for that overhaul (the pillars, fun before realism before usage, the research rules, the guards against drift, how each tab overhaul runs), and it wins over any planning chat's hand-off.

`node tools/docs-index.js` prints every doc's headings with line numbers (`--grep=word`, `--depth=N`, or name files), so you can read one part with an offset instead of a whole file.

**History lives in `docs/archive/`** (moved there unchanged in the docs-restructure session, Dec 4): the detailed plans of the done milestones M1 and M2 (`plan-M1-M2.md`), `state.md` sections 1–81 with their numbers kept (`state-sections-1-81.md`), and the older Docs version notes (`docs-versions.md`). Read them only when you need the reason behind a past decision; search them first.

## Hard rules (carried from Baseball1 as Claude's defaults; the owner chose to keep them, Session 3)
- No build step and no dependencies. Plain scripts on one global namespace, **`B3`**, loaded by `index.html` in a fixed order. It must work opened straight from disk (`file://`): no ES modules, no web workers, no fetching local files.
- Logic files (`js/core/`) never touch the DOM, so Node can test them.
- Names: teams use real North American cities and U.S. states with invented nicknames (owner's choice, Nov 20, 2026, widened by the owner's new team list in Session 31; the list is in DESIGN.md section 6). Players, coaches and logos are invented. No real MLB team or player names.
- Saves use keys unique to Baseball3 (`baseball3`), so they don't collide with Baseball1 on `merrill3.github.io`.

## Working rules (owner's choices, every session)
- Work on a branch. Commit and push after every task. Keep the **Stopped at:** line in `docs/plan.md` current, because the owner rests for hours between sessions.
- **One session changes the engine at a time**; at most one more, which only measures, may run beside it (Claude's default, Dec 25, 2026; it replaces "one coding session at a time"). Merge to `main` after each finished, tested step, each time with the owner's OK (owner's choice, Session 3); the next session starts from `main`. **Until milestone R is done, nothing goes to `main`** (owner's choice): work stays on the architect's work branch (`claude/optimistic-rubin-5osy34`), and new sessions start from there. Milestones that span more than one session end with one independent review agent. Parallel agents are allowed (owner's choice, Session 24; it replaces the earlier "no parallel building agents"): a session may split a job among sub-agents that work at the same time. Claude's defaults with it: use them when the work splits cleanly (they spend usage faster); give each agent its own files or its own worktree; have each commit often so a stop loses nothing; Claude reviews and tests the combined result before it counts as done.
- In the game's text, never call a player "he", "him", "his" or "a man": leave the pronoun out or say "player" (or the role: batter, pitcher, fielder) (owner's choice, Session 61; DESIGN.md section 9).
- Label every decision "owner's choice" or "Claude's default". Never present your defaults as the owner's choices. Text marked "suggested" is not decided.
- **How Claude decides** (owner's choice, Dec 18, 2026): the four tiers (the fourth: decided while the owner is away), the running list `docs/overhaul/defaults.md`, the tie-breakers and the rules-before-data rule are in `docs/overhaul/part1-charter.md` section 5. Scope-shaping defaults go at the top of every report.
- 🚩 **Match MLB; discuss the rest** (owner's rule, Dec 23, 2026, for the ratings overhaul): where MLB's data answers a question, Claude matches MLB and reports it. **Any big decision MLB's data can't answer comes to the owner for a discussion** before it's built on. Details: `docs/overhaul/r24/map.md` section 2, rules 7 and 7b.
- **Small decisions are Claude's own** (owner's choice, Session 26): Claude makes them without an interview, labels each "Claude's default" in the docs, and lists them all in the end-of-session report so the owner can keep or change them. Small means inside what is already decided: numbers, sizes and formulas; how a mechanism works; which candidates from a list are built; the order of tasks inside a step; tools, tests and code structure; calibration trade-offs within the realism rules (DESIGN.md section 10); bug fixes; doc wording. **Ask the owner** (one short question; no interviews unless absolutely necessary, owner's choice, Session 41) only for big decisions that truly block the work: a new area or feature, changing or dropping an owner's choice, the roadmap, a milestone's scope or order, what the player sees as product design (screens, names, rules of play, the look), and anything hard to undo or costly (merging to `main`, deleting, publishing, reading large old pages). When unsure which it is, decide, label it, and flag it at the top of the report.
- In any commit that changes `CLAUDE.md`, `README.md`, `DESIGN.md`, `ARCHITECTURE.md` or `docs/plan.md`, add 1 to the **Docs version** at the top of `docs/plan.md`, and update its date and note.
- Don't build past the current milestone or step.
- End every session with: what's done, the decisions Claude made on its own (a list, each with a line on why), how the owner can test it, what's next, the branch name, and the exact prompt for the next session.

## Carried from Baseball1 (the owner's way of working there; Claude's default to keep)
- **No interviews unless absolutely necessary** (owner's choice, Session 41, to save usage; it replaces "interview the owner on a new area's big decisions"): Claude decides, labels each decision Claude's default (or "needs the owner" when it truly can't be decided without them), and lists them in the report for the owner to keep or change. Ask one short question only when work can't go on without the answer.
- Give plain, honest updates: what changed, what was tested, what isn't verified, and what needs the owner's decision.
- The owner watches usage limits. Work efficiently, and make every stop safe (committed and pushed).
- Every milestone opens with a plan check against the code. When a hand-off from a planning chat says "Based on: docs version N", compare it with the current Docs version and report any mismatch or stale assumption before building.
- The owner plans in a claude.ai project. After changing any of the five docs above, remind the owner to sync the project's copies (click **Sync now**, or re-upload).

## Baseball1 (merrill3/Baseball1) is a reference only
- Its plans (DESIGN.md, docs/plan.md, docs/blueprint.md, docs/longplan-draft.md, the briefing at the end of docs/transcript.md) are inputs for features, order and lessons. `docs/longplan-draft.md` is a light reference for plans (owner's choice); it was written for Baseball1's code, so it is not Baseball3's milestone list.
- Its code is a very light reference: look to learn what worked or failed; never copy code or files.
- Never change anything in Baseball1.
- The rating system (DESIGN.md section 10) and the screens and menus (section 9) must be Baseball3's own designs, not Baseball1's (owner's choice, Session 3).
- The owner's earlier "Baseball2" plan (copying Baseball1's code) is dropped.

## Test after changes
- `node tools/test.js` must print `all tests passed`.
- `node tools/gametest.js 1000 7` must print `all checks passed` (1,000 seeded games, every rule checked from the log).
- `node tools/e2e/boot-check.js`: the page loads from `file://` at 1280×800 and 390×844 with no console errors.
- From M1: `node tools/calibrate.js` (about 10 minutes on 4 processes), aiming for about 4.3–4.6 runs per team per game, and the rest of the target table in DESIGN.md section 7. **MLB's worth of each skill replaced the equal-value check** (owner's choice, Dec 25, 2026; `state.md` 495g): don't tune ratings toward equal worth. **Look at the whole curve, not only the average:** `docs/overhaul/r24/gap-scan.md`, "Checkpoints" (owner's rule, Dec 25, 2026). After a physics change, re-fit the rating step tables with `node tools/calibrate.js --part=fit` (about 10 minutes). From M2: `node tools/seasontest.js`.

## Git
- The working branch is named by the session environment. `main` gets work only with the owner's OK.
- End commit messages with the Co-Authored-By and Claude-Session lines your environment provides.
