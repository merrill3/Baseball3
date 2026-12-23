# Phase 2, R2.5: the last calibration (draft plan, Dec 22, 2026; the architect, session 3)

*Written while R2.4a is still open. Everything here is Claude's default unless marked. The numbers, gates and bands are written after R2.4 ships, from step m's scoreboard. It replaces the single prompt P-25 in `playbook-r24-r25.md`.*

**The question R2.5 answers:** with every part in place, does the whole league play like MLB, and is each rating worth what it should be?

**What it doesn't do:** no new ratings, no new screens. Goals A and B of the contact pass stay closed (owner's choice): their limits are read and reported, not reopened.

## 1. The steps
| Step | What | Kind | Effort |
|---|---|---|---|
| **R2.5m, the scoreboard** | Every target in the ledger (331 rows) read once on the shipped R2.4 engine. Each miss sorted: **level** (an existing dial fixes it), **mechanism** (no dial does), **known limit** (closed before) or **noise**. Nothing is changed | measure | medium |
| **R2.5a, liners and doubles** | Goal C (owner's choice: folded in here). Liners fall in too often, .662 against MLB's .627, and the league leans on them for its doubles (398, 409: read again in m, since R2.4 moves it) | ship, own two tries | medium |
| **R2.5b, the levels** | `PIT.soft` (0.89) retired or refitted, then runs, HR, K, BB and the run value by pitch type and by batted-ball type, fitted **together, once** | ship, own two tries | medium |
| **R2.5c, what ratings are worth** | The influence map (each rating stepped alone, every stat's response, beside MLB), then the Overall priced on it, once (R2.4d moved here: owner's choice, Dec 22; its content is `phase2-r24.md` 3.1 item 4 and 3.2's R2.4d bullet) | ship, own two tries | medium |
| **R2.5d, the book** | DESIGN.md 10.4 to 10.11 rewritten to what was built; ARCHITECTURE.md; the named limits in one list | docs | medium |
| **R's final review**, fixes, the owner's OK, `main` | `phase1-plan.md` row 2 | review | extra high (owner's choice, Dec 22; it was high, Dec 12) |

**Why this order:** a changes how balls land, so the levels come after it; the levels change what every rating is worth, so the worth comes after them. The Overall is priced here and not in R2.4, because a and b would move it again (owner's choice, Dec 22). Until then it keeps today's stopgaps, so R2.4c's generation must not be tuned on it.

## 2. The stops (`spec.md` section 9, signed off by the owner, Dec 11)
Runs 4.3 to 4.6 a team-game; each rating's worth inside MLB's interval or at the floor; run value by pitch type and by batted-ball type; Stuff and Location r about -0.1; the strikeout mix by time through the order; Velocity's whiff and K slopes; the batter ladders. All other rows are read and reported. **Dropping a stop is the owner's call.**

## 3. Rules carried from R2.4a
1. **Bands are numbers in a file,** with the judge script tried on old seasons, before a judge seed is played.
2. **The chance that a good build passes is worked out first,** and the number of judge seasons set from it (80 % or more).
3. **A stop that no lever moves, near its limit, is settled before the judge:** a lever, or the owner's decision.
4. Only the stops a step can move decide its try. The others are guards: they must not get worse than the head by more than noise.
5. The third-try rule (charter 5.11 R2), and one measuring pass per goal after two misses (435).

## 4. Risks to settle in m
- **The run value by pitch type may be out of reach** (*hypothesis*): goal A closed with four-seamers hit too softly against changeups at the same bat speed (-2.3 mph against MLB's +5.3). If m shows the stop can't be met because of that closed limit, it goes to the owner **before** b is built.
- **a's trade:** the earlier fix reached the liners' number but cost doubles (398). They have to come from somewhere else; if m names no source, a doesn't start.
- **Movement closed without shipping** (439): ride is worth about twice MLB's and spin efficiency about eleven times. m reads and names them as known limits. If b changes the changeup's level, one chance read on `r24a2/build2.patch` with a blind changeup is allowed (439), nothing more.
- **One number, two jobs:** `PIT.soft` holds runs down today; taking it out moves all of b's levels at once.

- **Targets from one season:** m lists every row whose target comes from 2025 alone and reads it on all the seasons we have (447: the splitter's hanger was fitted to the one odd year).

## 5. Finished when
Every stop passes or has the owner's decision, the misses left over are named in one list with their sizes, the docs match the engine, the final review has no blocker, and the owner says yes to `main`.
