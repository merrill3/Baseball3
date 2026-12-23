# The graphics session: an art library (Dec 23, 2026)

*Started by the ratings architect on the owner's yes ("Yup, start the graphics session in that order"). It runs beside milestone R and touches nothing of it. The owner talks to this session directly. Branch `claude/graphics`; its log is `log.md` in this folder.*

## Why now
The owner wants game graphics (player movements, stadiums), and wants the best work made and kept early. So **the recipe is the deliverable**: every picture and motion comes from a script in the repository that makes it again. Pictures the owner loves go into `gold/` with the exact command that made them, to compare later work with.

## The order (owner's choice, Dec 23)
| # | Piece | Done when |
|---|---|---|
| 1 | **The ball**, with real seams: turned to any axis, held in the usual grips, lit for close-up | the owner says it looks right, still and spinning |
| 2 | **One player**, with a swing and a windup | both motions read as baseball at full speed and stopped at any frame |
| 3 | **Sketches of 30 new park shapes** (flat plans, no rendering), to pick from | the owner has picked, park by park or all at once |
| 4 | **One finished stadium**, day and night, on a shape the owner picked | the owner loves it |

**Stop after each piece and show it.** The next one starts when the owner says so. All 30 parks, more motions and anything in the game are later decisions.

## What exists
- `docs/design/renders/park.py` (Blender as a Python module, `bpy` 5.3.1; the install lines are in its header) and its two pictures of The Corner Lot at night, which the owner loved.
- The toys, on branch `claude/toys`, folder `prototypes/`: batting practice (five cameras, a windup, the engine's own flight), the spin lab (pitch views, tunnel), season in our park (a hitter's batted balls in another park). The owner wants them used. Read from that branch; don't merge it.
- The parks: `js/core/teams.js` (fence points by spray angle, wall heights, elevation), DESIGN.md section 6 (names, the five odd parks).
- Looks already chosen: three Home styles, the skyline, the seam and the uniform (`docs/gameplay/decisions.md`). A render that suits the skyline is wanted; the design pass decides the rest.

## Piece 3, the parks
- **The problem** (measured, `state.md` 457c): 28 of our 30 parks are the same on both sides within 6 ft, and most are one shape. Nearly every MLB park is uneven.
- **First measure MLB's variety:** distances at the lines, alleys and center, left against right, wall heights, corners and angles. Say where each number comes from. Baseball Savant and Baseball Reference are reachable; `audit-cache-v2` and `-v3` (releases of this repository) hold every batted ball with its park.
- **Then draw 30 invented shapes,** each with a reason that fits its city or its building (a street, a river, an old grandstand, a wall moved in). **Never a copy of a real park.** Keep the five odd parks' ideas unless the owner changes them.
- Print the spread of ours beside MLB's, and a first guess of each park's effect on runs and home runs with `tools/parks.js` or the season-in-our-park method, on a scratch copy.
- **Only drawings and a data file here.** The engine takes the shapes in its own step (R2.4's 12c), which fits the park effects.

## Rules
1. **Nothing outside `docs/design/graphics/`** is changed: no `js/`, `css/`, `index.html`, `state.md`, `docs/plan.md` or R's documents. No `main`, no pull request.
2. The game has no build step and no downloads, opens from disk and runs on phones. So plan for finished pictures and short frame strips. Report each piece's size at the size a phone would show, and don't put big working files (`.blend`, raw frames) in the repository: the scripts remake them.
3. Teams, parks, players and logos are invented. No real club, player or park is named in a picture or a script, or copied. Never call a player he, him, his or a man in any text.
4. A generic player built from shapes, not a real person's likeness.
5. **Motion is checked against how the body moves:** feet planted when they should be, hips before hands, the bat's path through the ball, the release point at the arm's slot. Look at every fourth frame before showing it.
6. Look at your own picture at full size before showing it, and say what is still wrong with it.
7. What the player will see is the owner's to choose. One question at a time, with a pick. Label your own choices "Claude's default".
8. The owner watches usage: draft small and rough, get a yes on the direction, then render once in full. Commit and push after each piece and before any long render.

9. Show things the way `map.md` says under "How to show the owner anything".

**Log (`log.md`):** for each piece what was made, the command that remakes it, the time it took, what the owner said, what is still wrong.
