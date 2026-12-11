# Ratings overhaul, Phase 2: R2.0 (the schema reset), plan and packets

*Written by the architect session of Dec 11, 2026 (branch `claude/optimistic-rubin-5osy34`, from `main` at docs version 235), from `spec.md` (signed off) and `phase1-plan.md` section 3. Every choice here is Claude's default unless marked otherwise. Nothing here is built yet.*

## 1. Plan check against the code (docs version 235: matches the hand-off)

| # | Finding | What R2.0 does about it |
|---|---|---|
| 1 | None of the new keys exists (`barrel`, `vision`, `spin`, `mastery`, `extension`, `armSlot`, `craftiness`, zone intent). The old ones reach far: each of `contact`, `timing`, `recognition`, `deception`, `aim`, `rawPower` is read in 6–13 core files, 1–3 UI files, 5–15 tools and 3–8 test files. | R2.0b renames by a full sweep, not by hand-picking files; a grep guard in the contract test (section 3) proves no old key is left in `js/`. |
| 2 | **Backlog item 9 (ratings move to 50, owner's choice) is assigned to R2.0** but `phase1-plan.md`'s R2.0 line doesn't list it. Today 60 is the anchor everywhere: every step table in `tune.js` (`RATE.steps`, rows `[60, 0]`), the top-end curve (`from` 85), `overall.js`'s tables, generation (`players.js`, `- 60`), the reference text, the UI's rating colours. About 130 literal `60`s in `tune`, `players`, `overall` alone, and not all are the anchor (60 ft 6 in, 60 s). | Its own packet, R2.0a, first: a pure relabel that must leave every game identical (section 2). |
| 3 | **Pushback on item 9's wording.** "Same spread (about 12 points an SD)" and "20 is about the worst, 99 the best" can't both hold at 50: 20 becomes −2.5 SD (about 1 % of players pinned at 20, roughly 10 in the league) and 99 becomes +4 SD (nobody; the league's best lands about 88–90). | **Decided (owner's choice, Dec 11): the spread kept** (option A; the others were a wider spread and two slopes), to leave room for player development. **The floor drops to 1: ratings run 1–99** (owner's choice, Dec 11, so prospects have room below the big leagues; minor leagues come after the release): big leaguers are still drawn at 50 ± 12.2, so 20 stays about the worst big leaguer and the few weaker ones spread below it instead of piling up at 20; the rating tables below 20 are a placeholder (the 20–30 slope extended) until R2.4 or the minor leagues size them. Built in R2.0b (accepted range, tables) and R2.0c (the contract); generation's lower tail in R2.4. |
| 4 | The save rule conflicts: `ARCHITECTURE.md` (Adding a version) says keep `save-v1.json.gz` loading forever with upgrade steps; the charter (owner's, Part 1 item 7) says a clean reset, no converter, regenerate the fixture. | The charter wins (newer, owner's). `B3.save.VERSION` → 2 with no `STEPS[1]`; a version-1 save is refused with a plain message (new code `preOverhaul`: "This franchise was saved before the ratings overhaul and can't be opened. Start a new franchise."). The fixture becomes `save-v2.json.gz`, made by a script so later Phase 2 steps can remake it in one command until the merge. **The owner's own franchise save stops loading.** ARCHITECTURE's rule restated: upgrade steps start after the overhaul. |
| 5 | Removing Deception (`pit.deception`, `pit.soft`) and Aim (`pit.aim`) in R2.0 leaves the engine without their jobs until R2.3 re-points Gate 1 and zone intent. | Their hooks are pinned at today's league-average value (every pitcher plays like a 60-Deception, Balanced pitcher), so the league's runs stay put and only their spread is gone until R2.3. Phase 2 merges into `main` once, at the end (plan section 3). |
| 6 | The five synergy pairs name keys that vanish (Timing, Deception, Recognition) and the owner retired all five (spec 6.2). | Removed in R2.0b (moved up from R2.3); the cap stays for the curve extras alone. |
| 7 | The arsenal's `grade` is today's per-pitch quality (movement = type base × grade). The spec's per-pitch Mastery is that quality's successor. | R2.0b renames `arsenal[t].grade` → `mastery` (same numbers, same job until R2.1 drives movement from Spin + Mastery). `shape` stays (hidden, owner's choice). |
| 8 | Swing Path and Aggressiveness are buckets today ('Ground-ball' / 'Level' / 'Lift'; 'Patient' / ...); the spec makes them continuous in R2.2. | Stored continuous now (20–99 like a rating, 50 = Level / Balanced) so the save changes shape once; the engine reads them through today's bucket cut-offs until R2.2. |
| 9 | `GEN.hitLinks` keys `contact,recognition` etc. | Renamed in R2.0b; sizes cut in R2.4 (6.5). |

## 2. R2.0's packets

All four run as **Claude Code sessions**, each on its own branch from this one; the architect (this session or its successor) reviews and merges each into `claude/optimistic-rubin-5osy34`. Order: **a → b → (c ∥ d)**.

| Packet | Model, effort | Depends on | Size |
|---|---|---|---|
| **R2.0a The 50 anchor** | **Opus, high** (wide mechanical change where a missed `60` is a silent physics change) | — | 1 session |
| **R2.0b The key reset** | **Opus, high** (touches generation, hooks, overall, save, every reader of the old keys) | a | 1 session, may spill |
| **R2.0c The contract and the test swap** | Sonnet, medium | b | 1 session |
| **R2.0d The screens and the Library's words** | Sonnet, medium | b | 1 session |

Every packet ends green on: `node tools/test.js`, `node tools/gametest.js 1000 7`, `node tools/e2e/boot-check.js`, `node tools/seasontest.js` (under 60 s), a season's save near 3.6 MB. Commit and push midway and at the end. Label each small decision "Claude's default" in the commit message and in `state.md`.

### R2.0a The 50 anchor (backlog item 9)
- **Job:** an average big-leaguer's rating moves from 60 to 50, with the spread kept (12.2 points an SD; owner's choice). Pure relabel: every rating-point table and threshold moves down 10 (`RATE.steps` rows, `RATE.top.from` 85 → 75, `B3.ratings.stamina`, `B3.tune.POS` grading, `overall.js`'s tables and its 60 references to *ratings*; Overall's own 50 anchor is unchanged), generation draws at 50, and the clip stays [20, 99].
- **One constant:** `B3.ratings.AVG = 50`, used wherever code means "the average rating"; no bare `50`/`60` for it.
- **The proof (required):** (1) for a set of hand-made players with every rating in [30, 99], `inputs(new at r − 10)` equals today's `inputs(r)` to 1e-12 (build the old outputs once into a small JSON in `tools/tests/fixtures/`, then delete the old code path); (2) `gametest.js 1000 7` and one season's standings come out identical to before *except* where a generated rating fell below 30 under the old draws (count those; expect about 0.05 %). Any other difference is a missed `60`.
- **Also:** the UI's rating colours and the reference pages' "60 is average" text (DESIGN.md 10's scale paragraph; `reference.js` `ratings/scale`; backlog item 1's wording fix folds in here, since the two anchors now agree).
- **Not:** any key change.

### R2.0b The key reset
- **Renames:** `contact` + `timing` → **`barrel`** (owner's choice 6.1: Barrel drives every hook Contact and Timing drove: `contactSd`, `timingSd`, `timingTop`, `track`'s Contact share, `sprayNoise`, `bat.square`; each hook keeps its own step table, now read on Barrel's points; the hidden early/late spread is R2.2's); `recognition` → **`vision`**; `arsenal[t].grade` → **`mastery`**.
- **Removed:** `deception` (hooks pinned: `pit.deception` = 1, `pit.soft` = 1 or today's 60-Deception value, whichever is today's neutral), the tendency `aim` (`pit.aim` = 0, Balanced), the five synergy pairs (`RATE.pairs` or equivalent, and `B3.ratings.synergy`), Overall's Deception and Timing tables.
- **Added, stored, inert** (generated, saved, shown, no hook until the step named): **`spin`** (pitcher, R2.1), **`extension`** (pitcher, R2.1), **`armSlot`** (pitcher tendency 20–99, low = sidearm, R2.1), **`craftiness`** (pitcher, R2.3), **`zoneIntent`** (pitcher, hidden, R2.3). Continuous **`swingPath`** and **`aggressiveness`** (section 1, item 8). Placeholder generation: independent draws at 50 ± 12.2 (R2.4 fits the joint distributions); `extension` and `armSlot` drawn from P3's / P6's MLB spreads if the brief has them handy, else the placeholder.
- **Overall:** Barrel takes Contact's and Timing's tables added together (so a player's Overall is unchanged when Contact = Timing); the pitchers' scale drops Deception and is re-anchored so the league's average stays 50 (re-pricing is R2.4).
- **Save:** section 1 item 4. `tools/makefixture.js` writes `tools/tests/fixtures/save-v2.json.gz` (league `fixture-v2`, 3 days played); delete `save-v1.json.gz`; `save.test.js` checks v2 loads and plays on and v1 is refused as `preOverhaul`.
- **The 1–99 range** (owner's choice, section 1 item 3): `B3.ratings` accepts 1–99 (was 20–99); every rating-point table (`RATE.steps`, `overall.js`, `POS`, Stamina) gains rows down to 1, extending its lowest segment's slope (Claude's default, a placeholder: no MLB player is that bad); generation's clip becomes [1, 99] (its lower tail sized in R2.4). The Library's scale text says 1–99, 20 about the worst big leaguer.
- **Stamina joins the 50 scale** (Claude's default, from R2.0a's review): R2.0a kept Stamina on its own scale (`B3.ratings.STAMINA_AVG` 60; relievers about 20–30) because relabelled by 10 the relievers fell under the old floor of 20. With the floor at 1 that reason is gone: relabel Stamina by 10 like the others (an average starter 50, relievers about 10–20), drop `STAMINA_AVG` and Stamina's own bounds, and extend R2.0a's proof fixture to it.
- **Sweep:** every reader of an old key in `js/core/`, `js/ui/`, `tools/` (the audit's frozen Phase 1 tools under `tools/lib/audit/` keep their old names: they read MLB data, not the engine's ratings; leave them).
- **Tests:** only what's needed to stay green; the real test swap is R2.0c.
- **Expect:** league runs and K/BB within noise of before (`calibrate.js --quick` if it exists, else one season's totals beside the last `seasontest` numbers); report the spread changes (Deception's and Aim's spread gone).

### R2.0c The contract (`ratings.test.js`) and the legacy test swap
- **The contract** (a table in the test, one row per key, from spec sections 2–3): stored or not; range (1–99 for every rating and tendency); group (hitting, pitching, defense, tendency, hidden); **the hooks it may move** and the phase each becomes live. One test steps each key 50 → 70 alone and asserts it moves exactly its live hooks and nothing else (today's "each rating moves its own hooks, and no others", generalised); inert keys must move nothing. Later packets flip a key from inert to live by editing its row, so the contract tracks Phase 2.
- **Guards:** no old key (`contact`, `timing`, `recognition`, `deception`, `aim`, `grade`) appears as a rating key in `js/`; every generated player carries exactly the contract's keys; `pit.deception`, `pit.soft`, `pit.aim` are neutral for every pitcher.
- **The swap:** `pitch.test.js` ("Recognition and Deception mirror", Deception's contact job), `manager.test.js` (the Deception chase test; the Aim block, lines ~171–190), `players.test.js` (Deception's mean; Aim's 1 : 2 : 1 mix and leans), `overall.test.js` (Deception's table), `ratings.test.js` (Deception's `pit.soft` step, the synergy-pair test, Aim's tendency map). Each is replaced by the Vision-side test that still holds, a neutral-hook guard, or deleted with a one-line note naming the step that brings the behaviour back (R2.3: Gate 1 from movement; zone intent).

### R2.0d The screens and the Library's words
- The player page and every list that shows ratings: Barrel, Vision, Spin, Extension, Arm Slot, Craftiness in the existing layout (no new layout; tiers wait for R2.4); per-pitch Mastery where the grade was; zone intent hidden. Bat Control and Movement as display rollups if a slot exists today, else wait for R2.4.
- The Library (`reference.js`): entries for the new ratings, Deception, Timing, Recognition and Aim removed (or a one-line "retired in the ratings overhaul" note), the 50 scale text checked.
- DESIGN.md section 10's rating list and ARCHITECTURE.md's save and key lists.
- A Playwright check of the player page (a hitter and a pitcher) at 1280×800 and 390×844, no console errors, added to `tools/e2e/`.

## 3. The architect's review after R2.0 (before R2.1)
All gates green; the a-proof attached; the contract table matches spec sections 2–3; the league's runs within noise of the pre-R2.0 season; the owner pinged at the milestone.
