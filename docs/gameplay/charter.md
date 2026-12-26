# The gameplay overhaul: charter

*Written Dec 18, 2026 by the design session, from the owner's ground rules for the design talks (Dec 15) and the decisions since (`decisions.md`). Labels: **owner's choice**, or **proposed** (Claude's suggestion, waiting for the owner's OK). Every section is the owner's choice as of Dec 18. Nothing here is decided by Claude alone.*

**Every gameplay-overhaul session reads this file first.** It does the same job as the engine overhaul's `docs/overhaul/part1-charter.md`: it holds what is locked, so no session drifts. A session that thinks a rule here is wrong says so once, to the owner, and goes on following it until the owner changes it.

## 1. What the gameplay overhaul is (owner's choices, Dec 18)
- **The problem:** the engine works, but Diamond Dash isn't a game yet. Nobody has written down what you do each day, series, season and winter, or why you come back. The overhaul's job is to find that.
- **How:** by playing. Prototypes come first. Paper plans and studying other games are filler, used only if prototypes stall (the owner worried that studying other games first would bias the design).
- **Shape:** sequential tab overhauls, in this order: **Player Development, then Manage Team, then Front Office**. It starts after milestone R (the engine and ratings overhaul) is finished.
- **Each tab's seeds** are in `decisions.md`.
- **What's open:** everything the player sees, including the Dec 12 navigation and screens, the winter's shape and the Dec 15 brainstorm file.
- **What's not open:** the pillars (section 3), CLAUDE.md's hard rules, and a realistic world (section 4).

## 2. Priorities when they conflict (owner's choice, Dec 18)
1. **The most fun.**
2. **Realism.**
3. **Saving usage.**

So a step that costs usage but protects fun or realism is worth it. A step that only saves usage at fun's expense is not.

## 3. The pillars (owner's choice to keep them; full wording in `docs/feel/pillars.md`)
- **No hidden moods or meters.** Anything that affects play is shown.
- **Only real causes.** Every "why" the game gives points to something that actually happened in the simulation.
- **No difficulty setting.** Your club's market, roster and history are the difficulty.
- **No grinding.** No currencies, packs or unlocks; you play to win games and the title.
- **Phone first.** Menus work upright at 390 px wide; the game screen works sideways at about 320 px tall.
- **Playability first.** No nagging stops, no click-fests, no walls of columns on first open.
- **Ratings are exact.** *(On trial from Dec 26, 2026, owner's choice: ratings fully hidden from the user and the computer clubs, until the owner and friends have played it; `decisions.md`.)* Anything a club has to *judge* carries fog: injury outlooks, park fit, an agent's read, contract estimates. Fog is usually right in direction and sometimes completely wrong.

## 4. Realism and creativity (owner's rule)
- **Realism governs the world:** rules, the calendar and outcomes match real MLB, checked with numbers.
- **Creativity governs the lens:** what you see, which decisions reach you, how they feel.
- **The test for every idea:** does it really happen in MLB, and is it shown in a way other games don't? If an idea changes what happens in the world, it must still match MLB's numbers.
- **Realism means MLB, not other games.** Other games' habits are things to question, not copy. Never recreate another game's system wholesale.
- **Go past the first instinct.** Name the obvious idea, then look for the second or third. When you offer options, make them fundamentally different, not variations of one (owner's choice, Dec 18).

## 5. Research (owner's rules)
- Research on the web when a question touches real MLB rules, dates, numbers or club behavior. Skip it for pure screen or flow questions.
- **Sources:** official MLB and CBA material, MLB Trade Rumors, FanGraphs, Baseball Prospectus (including Cot's Contracts), Baseball-Reference, The Athletic, and acclaimed baseball YouTube creators. Rules and numbers come from official or data sources. Videos and columns are for ideas, examples and how fans feel.
- **Link every fact.** Say plainly if you couldn't open a source (a paywall counts). Never describe a video you didn't actually watch.
- **Check labor news first.** An offseason during a lockout isn't typical. The 2026–27 winter may be shaped by one, so use a normal winter such as 2024–25 as the reference.
- **Say plainly when you're unsure** of a fact.

## 6. Guards against the usual failures (owner's rules)
1. **Drift:** one topic per session. Off-topic ideas go into a "Parking lot" list, undesigned.
2. **Reopening:** never change a decided item unless the owner asks. If you think one is wrong, say so once and move on.
3. **Agreeing too much:** when you agree, name what you checked it against (a pillar, a decision, a source, the code). Push back when an idea breaks a pillar or is easy to exploit, and offer an alternative.
4. **Bloat:** every mechanic must create a decision the owner cares about. Say how much real time and how many screens it adds, and flag anything that makes the winter longer.
5. **Exploits:** for each mechanic, name how a skilled player could abuse it and how to stop that.
6. **Invented decisions:** mark your ideas as proposals. Only the owner decides.
7. **Copying:** don't recreate another game's systems wholesale.
8. **No code before the go-ahead:** planning sessions don't build until the owner says go. Read the code to check what exists, and say roughly how big a change would be.
9. **Verification:** every design names a check. Where MLB has a number, name what to measure in a simulated league and the real number to compare. For screens and flow, name a playtest check instead (for example, taps or minutes per winter).

Before designing around a system, check whether it exists in the code and say what you found. If it doesn't exist, say so and ask.

## 7. Working with the owner (owner's rules)
- Start each session by restating, in a few bullets, what's already decided on the topic. List the open questions, then go through them one at a time.
- **One question at a time,** with two or three options and your pick.
- **Keep replies short.** The owner reads on a phone and watches usage.
- **The owner's wording can be rough.** Say what you didn't understand instead of guessing.
- **End every session with a Decisions block:** Decided; Proposed (not yet decided); Parked (discussed, deferred on purpose); Dropped; Parking lot (off-topic ideas raised). Then add the decided items to `decisions.md`.
- **Modes:** a message starting with "Mode:" sets the output format until the owner says "normal mode". Section 6's guards still apply.

## 8. How each tab overhaul runs (owner's choice: signed off as written, Dec 18)
Built from what worked and what didn't in the engine overhaul (`state.md` 225–240).
1. **Planning:**
   - a small audit of the tab today (taps per core task, screenshots at 390 × 844 and 1280 × 800)
   - a **premise check**: measure that the engine really shows each seed's effect before writing a prototype (the engine overhaul lost whole packets to wrong premises, such as h and f5)
   - a **research gate** for any seed that changes the world (for example "Your record", or "Their problems" with the luxury tax)
   - prototype briefs under `prototype-contract.md`'s shared rules
2. **A pass rule set before playing:** for example, "I'd play it again tomorrow, and I can name one decision I cared about." A prototype that misses is dropped or merged into another, not polished until it passes (the engine overhaul's pre-set ship rules, applied to fun).
3. **Prototypes:** one session per seed, started at the same time by the planning session itself. No relays from the owner. Check-ins are scheduled around the usage limit.
4. **The owner plays** them in one sitting, in shuffled order, and answers three questions after each: Would you play this again tomorrow? Which moment did you care about? What bored you? Each prototype and spec is published as a private claude.ai page that opens on a phone.
5. **A spec the owner signs off,** which includes one line on whether it still works in a shared league where time runs on a clock (the second mode, after the release).
6. **The build:** roadmap packets after milestone R, reviewed as the engine overhaul's were (tests, an independent final review).

After the three tabs: one playtest of the whole loop (a season and a winter), then a **shell pass** for Home, the navigation, the game screen and anything else that doesn't belong to one tab. **The winter goes with the Front Office overhaul.**

**Less paperwork** (signed off with this section; it changes CLAUDE.md's working rules, so CLAUDE.md is updated when this branch merges, with the owner's OK to merge): the gameplay overhaul's record lives in `decisions.md`; the docs version moves only when the five tracked docs truly change; **Stopped at** stays one line.

## 9. Files
- `charter.md`: this file, read first.
- `decisions.md`: the owner's decisions, the tab seeds, what's parked and dropped.
- `prototype-contract.md`: the shared rules every prototype follows (written for the first three bets; each tab writes its own briefs under these rules).
- Prototypes are built in `docs/design/proto/<name>/`.
