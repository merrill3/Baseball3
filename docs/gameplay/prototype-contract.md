# Finding the game: the prototype contract

*Read `charter.md` first. Written Dec 18, 2026 by the design session. The owner chose to find what makes Diamond Dash a game by playing three throwaway prototypes, built in three separate sessions at the same time, after the ratings overhaul's wave A (owner's choices, Dec 18). Everything else here is Claude's default unless marked.*

All three prototypes follow this contract, so that you compare the ideas, not how polished each one is. A prototype is a question in a form you can play, not a feature. None of them is merged into the game.

## The three bets (owner's choice: build all three)
| Folder | Name | What it tests | The decision the player must care about |
|---|---|---|---|
| `lab/` | **The Lab** | Is changing how one player plays fun? | Keep a change that helps one thing and hurts another, or roll it back |
| `park/` | **Built for the park** | Is fitting a club to its own park fun? | Build for 81 home games and suffer on the road, or stay balanced and give up the edge |
| `plan/` | **The Series Plan** | Is planning how to attack a lineup, then seeing it play out, fun? | Keep or change the plan against a CPU manager who adjusts in a way you can read |

The briefs for each one are at the end.

## Where and how to build
- **Branch:** start from `claude/optimistic-rubin-5osy34` (the ratings overhaul's engine) at its head when the session starts. Work on your own branch: `claude/proto-lab`, `claude/proto-park` or `claude/proto-plan`. Never merge into anything.
- **Files:** write only inside `docs/design/proto/<folder>/`. Don't touch `js/`, `tools/`, `index.html`, `state.md`, `docs/plan.md` or any other folder. The ratings overhaul is changing that branch while you work.
- **The engine:** load the game's own `js/core/` scripts with `<script>` tags, in `index.html`'s order, the way `docs/design/savant-proto/spin-lab.html` does. Don't load `js/ui/`.
  - You may change player, team and league data in memory: ratings, pitches, rosters, parks.
  - If the idea needs something the engine doesn't do, you may hook an engine function at runtime from your own script, but never edit its file. List each hook in `NOTES.md`, and label any faked part on screen with a small "faked for this prototype" note.
- **The usual rules:** no build step, no dependencies, works opened straight from disk (`file://`), no web workers, no network, no fetching local files. Randomness goes through `B3.rng`, with a seed shown and a "new seed" button. Invented names only (the engine makes them). Never call a player "he", "him", "his" or "a man".
- **No saving:** nothing goes into `localStorage`. Each visit starts fresh.

## The same rough look for all three
- **Phone first:** 390 × 844 upright, with no sideways scroll. It must still work at 1280 × 800.
- **The shell:** a top line with the prototype's name and one line saying what it tests. Then the play area. Then one main button at the bottom, reachable with a thumb.
- **Plain on purpose:** the system font, black on white with one accent color (the player's team's first color), and light and dark following the device. No illustrations, logos or decorative animation. Charts and plots only where the decision needs them (the pitch plot, a spray chart, a park outline).
- **Words:** short and plain, in the voice of the pillars' Morning Notes. No exclamation marks, no hype words, no "you should".

## Length: one sitting, about 10 minutes
- **A start screen:** what you're about to do, in three lines at most, and a Start button.
- **The middle:** 3–4 rounds of decide → the engine plays → see what happened and why.
  - A round is one series (or, in the Lab, one stretch of games).
  - Each round has to give the player at least one real decision.
- **An end screen:** a short summary of what happened, then the three questions for the owner (below).
- **Sim speed:** a series should take about 5 seconds or less on a phone. Show progress while it runs. If the engine is too slow, play fewer games per round, and say so in `NOTES.md`.

## The pillars (owner's choice to keep them)
- **No hidden moods or meters.** Everything that affects the result is on screen or one tap away.
- **Only real causes.** Every "why" points to something that actually happened in the engine's play: a pitch, a batted ball, the park, a rating, a pitch count. Nothing invented after the fact.
- **No difficulty setting.** Market and roster are the difficulty; Park can use market size, the others don't need it.
- **No grinding.** No currencies, unlocks or repeated chores.
- **Realistic world.** Rules and results stay MLB-like. If a hook pushes results far from MLB (runs, home runs, strikeouts), say so in `NOTES.md`.

## What each session delivers
1. `docs/design/proto/<folder>/index.html`, plus any `.js` and `.css` it needs, all inside the folder.
2. `NOTES.md`, covering:
   - what it tests
   - what's real engine and what's faked, with every runtime hook listed
   - the decisions the player makes
   - how long one sitting took when you played it start to end
   - measured series sim times
   - known gaps
   - one paragraph on what you think worked and what didn't. Be honest; a prototype that shows its idea is weak is a success.
3. **Checks:** load the page with Playwright from `file://` at 390 × 844 and 1280 × 800 with no console errors. Play one full sitting through to the end screen. Save screenshots of the start, a mid-round result and the end, at both sizes, in `shots/`.
4. **Commit and push after every step**, so a stop at the usage limit loses nothing.

**Budget:** one session. If time runs short, cut breadth, never the core decision: one well-made decision beats five thin ones.

## How the owner judges them (owner's choices, Dec 18)
- All three in one sitting, in a shuffled order the design session gives.
- Right after each one, before playing the next:
  1. Would you play this again tomorrow?
  2. Which moment did you actually care about?
  3. What bored you?
- Compare only after all three. The design session publishes each one as a private claude.ai page so it opens on the owner's phone.

## The briefs

### The Lab (`lab/`)
- **The loop:** pick one of your club's players. Make one real change:
  - a pitcher's grip (spin efficiency, so more or less sweep or ride), arm slot, or pitch mix
  - a hitter's swing path (more lift or more ground balls) or aggressiveness

  The engine plays a stretch of games with the change. You see it in the pitch plot, the movement chart and the batted balls, set against the player's own "before".
- **The decision:** every change has a real cost, and the player keeps it or rolls it back. Only one change per player per round.
- **Real:** the engine's pitch and batted-ball physics, and the Spin Lab's way of throwing a pitch (`savant-proto/spin-lab.html`).
- **Watch out:** the Spin Lab found that spin efficiency barely moves some pitches' inches (`savant-proto/README.md`). Choose changes whose effect the engine really shows. If a change does almost nothing, the prototype has to say so honestly, not exaggerate it.

### Built for the park (`park/`)
- **The loop:** you get one real park from the engine (its fences, walls and altitude, `B3.teams` and `ball.js`). Each round, choose who plays from a pool with a small budget. Then play a home series, then a road series in a park shaped differently. Show where the balls went against each park's outline.
- **The decision:** fit the home park or stay balanced. The budget is the market (small, middle or big). Salaries are faked and labeled as faked.
- **Real:** park physics, batted balls, the hitters' spray and launch.
- **Watch out:** if every park rewards the same hitters, the idea is weak. Report the home and road split you measure.

### The Series Plan (`plan/`)
- **The loop:** before a series, one screen with the other club's three most dangerous hitters. For each one, pick how to attack: a zone (heart, edge, chase) and a lead pitch from your staff. The engine plays the series. Then show where your pitches went and what happened, hitter by hitter. The CPU manager adjusts by one pattern you can see on screen. The next series is against the same club, or one with the same manager.
- **The decision:** keep the plan or change it, against a CPU that adjusts.
- **Real:** pitch-by-pitch physics and the zone system (heart, shadow, chase, waste).
- **Hooks:** the pitcher's aim. Zone Intent is a hidden rating today, so here the plan makes it visible and the player's to set. Hook the aim at runtime, list the hook, and keep the batter's side untouched.
- **Watch out:** if one plan beats every hitter, say so. That's the abuse case.
