# Design session decisions (Dec 15–18, 2026)

*Read `charter.md` first. This file is the running record of the owner's decisions; the charter holds the rules that don't change.*

*The design session's running record of the owner's decisions on finding the game. They aren't in DESIGN.md or `docs/plan.md` yet. The backlog item they change lives on the overhaul branch (`claude/optimistic-rubin-5osy34`, `docs/plan.md` backlog, Docs 278), so it gets updated when this branch meets that one, with the owner's OK.*

## Decided (owner's choices)
- **The design overhaul becomes a gameplay overhaul** (Dec 18). It will later be split into one overhaul per tab. The process starts by finding the game, not by drawing screens.
- **How to find the game:** a small audit of today's core tasks, then playable prototypes. Paper plans and studying other games are only filler if needed (Dec 18).
- **What's open to change:** everything the player sees, including the Dec 12 navigation and screens and the brainstorm file. What stays: the pillars' principles (no hidden meters, real causes only, no difficulty setting, no grinding, the phone size limits, a realistic world) and CLAUDE.md's hard rules (Dec 18).
- **The brainstorm file** (Dec 15) is an input, not the source of truth (Dec 18).
- **The winter's six chapters are reopened** (Dec 18). The owner doesn't like the chapter system. The winter's shape is undecided.
- **A shared league for friends** is a second mode, after the release. Single-player comes first, and CPU clubs fill the rest. Hosting is parked (Dec 18).
- **Ideas must be fundamentally different from each other**, not variations of one (Dec 18).
- **The seeds of each tab** (Dec 18):
  - **Player Development:** the Lab, grown into the career version (look after 4–5 young players across several winters, one change each winter).
  - **Manage Team:** the Series Plan (a plan for attacking the other club's hitters each series) together with "The ones you let go" (the 40-man squeeze, with castoffs followed wherever they go).
  - **Front Office:** all three of the fresh ideas (Dec 18):
    - **Their problems:** the other 29 clubs' visible problems; you get what you want by solving theirs.
    - **The wall:** the next six seasons of control years, contracts and free agency on one board; the decision is timing.
    - **Your record:** a visible list of how you've dealt with players, which agents and players cite. It needs MLB research first, and may shrink to what the evidence supports.
- **Sequential tab overhauls** (Dec 18): this is too big for one session, so the gameplay overhaul runs as one tab overhaul after another, each in its own sessions. **Order (owner's choice, Dec 18): Player Development, then Manage Team, then Front Office.** The talk resumes after the engine and ratings overhaul (milestone R) is finished.
- **Home styles: three full themes** (Dec 20; for the shell pass after the three tabs): **the skyline** (a night ballpark: dark and lit, tables like a scoreboard), **the seam** (a print poster: paper and ink, bold blocks of team color) and **the uniform** (the pinstripes and the jersey merged: fabric, stitched card edges, felt-letter headings). Each style reaches every tab through the same set of parts (the page surface, a heading and number font pair, the tables, card edges, the tab bar, the header band's pattern, the season graph's drawing), over one shared layout. Replaces M3's four Home-only styles (DESIGN.md, "Home's look").
- **Player Development, what the Lab can change** (Dec 20, planning session 1; the premise check in `dev/audit.md`): **big leaguers: the trade-offs only** (a pitch's shape, swing path, aggressiveness, the pitch mix; grip joins once R2.4a makes it real); **the farm: the trade-offs plus a growth focus** (this brings training forward for the farm, replacing DESIGN.md section 11's "training after the release" there). *Proposed, not decided:* the farm line by roster (anyone not on the 26), one focus per farm player per winter with its result shown as a range, and lift and the ground-ball shape measured for the players they should suit before the brief relies on them.
- **Adjusting is a key part of the game** (owner, Dec 22): tuning pitches and swings the way the toys do (`claude/toys`: spin lab, batting practice). The engine side is R2.4e (`state.md` 419); how it looks and plays is for this tab's sessions.
- **The Lab's prototype waits for milestone R to end** (Dec 20), so grip and the sweeper are real; planning (the pass rule, the brief, the shared-league line) goes on meanwhile.
- **The Lab's pass rule** (Dec 20, set before playing): **the story test**: "After three winters I can tell the story of one player's career, and it turned on a choice I made." Open for later sessions: a pitch's summary number (show one or not), the shared-league line, and the three proposals above.
- **The order from here** (Dec 20): finishing milestone R is the current priority; then design and gameplay (the Player Development planning resumes there).

## Parked
- **A scorebook style** (Dec 20): pencil on graph paper with box-score marks, as a later fourth Home style.
- **"Where the scout sits":** choosing which club or series your advance scout watches. It could become its own tab once minor and foreign leagues exist. That would make a fourth tab.

- **Rendered pictures from Blender** (Dec 22, the owner asked for a test and loved it): a night view of the Bodegas' park built from its real fences and walls, wide and phone (`docs/design/renders/`, with its script). A candidate look for the skyline Home style; the design pass decides.
- **Picked by the owner from the ideas offered with it** (Dec 22; to be designed after milestone R, nothing built): **the ball you can spin** (in the Lab: turn it, change the grip, see the seams move; goes with adjusting, R2.4e), **sound** (bat, mitt, a crowd that follows the moment) and **a picture of every club's park**.
- **Offered, not picked** (Claude's, Dec 22): a few short highlight clips; cards to share; an icon on the phone's home screen (**since picked**, owner, Dec 23, with the installable website: `docs/plan.md` step 8.2).

- **An art library is being made beside R** (owner's choice, Dec 23): the ball, one player with a swing and a windup, 30 park shapes to pick from, one finished stadium (`docs/design/graphics/brief.md`, branch `claude/graphics`). Not in the game yet.
- **Players must move differently from each other** (the owner, Dec 23): windups, deliveries and swings vary as much as stances, so a stance switch isn't enough; the models should follow the engine (stance, lift). Suggested, not decided: several whole base motions, dials from the player's own numbers (arm slot, Extension, Velocity, Swing Path, bat speed), and small habits drawn from the player's id.
- **Submarine pitchers, a rare kind of their own** (the owner, Dec 23, "purely for funsies"): an extra delivery in the art, and later a rare pitcher in the league. The engine's lowest arm angle is -18 degrees (MLB's true submariner about -62), so the league part needs a small engine step; not in R.
- **Changing a player's job** (the owner asked, Dec 23: starters to relievers and back, new fielding positions). Suggested, not decided: not a project of its own, but a part of Player Development (learning the new job over a winter), with Manage Team for using a player there today and the Front Office's coaches for advice. The position rules exist already (DESIGN.md section 5, owner's choice, Session 6). **Missing in the engine:** a starter moved to the bullpen gains no speed, because relievers' extra speed is given at birth (`GEN.relieverVelocity`); and nobody learns a position over time. MLB answers the first: the same pitcher throws 0.83 mph harder in relief (`state.md` 468). **The owner (Dec 23):** "Model mlb and maybe milb is the answer to a lot of these questions"; and injuries should count for more: pitchers pace themselves, and throwing harder should carry a risk. Tested and rewritten (`state.md` 468a, suggested, not decided): effort is the pitchers' own and the manager sets the length of the outing; wear builds over the season; **a drop in speed is the visible warning** before an injury. **The owner likes this direction** (Dec 23: "I like your idea lol"); sizes, and what the player sees and decides, are still open. Joint strain is one line in it (throwing harder than one's own usual), never a simulation (468b). **Luck stays the largest part** (the owner: "Part of injuries is still luck tho"; 468c), beside proneness and a past injury raising the risk for a while (suggested).
- **Web for now, possibly an app in the long run** (owner's choice, Dec 23: "mark down possible app in long run, web for now ... I dont want you to limit the engine and graphic complexity because of web"). In DESIGN.md's goal.
- **Leagues already started don't matter** (the owner, Dec 23: "Rlly, dont care about previous leagues"), so a change to them needs no asking.
- **Clubs change their own ballpark** (the owner's idea, Dec 23, to be designed for the Front Office): move the fences in or out or change a wall, as a building project that suits the club's players (deeper for a pitching club, shorter in right for left-handed power). It takes up part of the dropped "Built for the park", as one feature and not a core idea (Claude's reading).

## Dropped
- **"Built for the park"** as a core idea.
- **"The long bet"** (contracts as signed forecasts).

## Prototypes
- `prototype-contract.md` (first written as `docs/design/proto/CONTRACT.md`, da95237) was written for Lab, Park and Plan as a contest of ideas. It is **replaced in spirit**: each tab overhaul writes its own prototype brief, keeping the contract's shared rules (where to build, the rough look, one sitting, the pillars, what each session delivers, how the owner judges). The scheduled build check was deleted (Dec 18). Nothing has been built.

## Merging this branch
- **Held until milestone R ends** (owner's choice, Dec 18).  **Merged early, Dec 20 (owner's OK)**, to start the Player Development planning session while R finishes. `claude/zen-bohr-ozsh2n` (the charter, this file, the prototype contract, CLAUDE.md's Read-first line 7 and the `design-partner` skill) merges into the overhaul branch after the ratings overhaul's final review, before the first gameplay-overhaul session, with the owner's OK. Expect a one-line conflict on `docs/plan.md`'s Docs version.
