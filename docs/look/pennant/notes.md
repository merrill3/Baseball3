# The pennant: three more ideas (Session 42c)

Idea 5 from `docs/look/session41/seis5.html` (a felt pennant in the team color with the season stitched along it). **The owner redirected this sub-session** (Session 42c): instead of one full proposal (docs/plan.md, M3, "The look's sub-sessions"), the owner asked for **three further ideas** grown from the pennant, without the first idea. So this folder holds three phone Homes, not the full deliverables list (desktop, other teams, the season's moments, a dense page and a popup wait until the owner picks). **Every choice here is Claude's default.** Nothing in the game's code changed.

## How to look at it
- `screens.jpg`: the three ideas side by side, at twice the pixels.
- `index.html`: the same board, live (open it from disk).
- The content is real: `gen-data.js` reads the game's own code (without changing it), plays seasons 1, 12 and 3 and writes `data.js` here and in `../jersey/`. The main moment is the Bodegas before game 96 (51-44, 2nd in the UL East, 2.5 back), Saturday, July 10, at the Los Angeles 405s. `model.js` turns the data into Home's content (the same file sits in `../jersey/`). `ideas.js` draws the three ideas. `../shoot42c.js` takes the screenshots and checks for console errors and sideways scroll (none).

## The brainstorm (the no-first-idea rule)
- **Set aside, the first idea:** the division's standings as a wall of pennants, each as long as its team's wins. It is a bar chart in costume.
- **Also weighed and set aside:** a pennant on a stick waving in the stands (cliché); the whole page cut as a pennant that narrows toward the bottom (hard to use); felt appliqué for every card (a texture, not an idea).
- **Built:** the three below.

## The three ideas
**A · The rafters.** Every season gets its own pennant, and they hang side by side from a steel truss: past seasons with their final records and verdicts, this season's still being sewn (the needle at tonight's game), and an empty hook for next season. In a franchise, Home shows the club's history at a glance. The pennants hang point-down, and the seismograph runs down each one's middle: wins stitched to the right, losses (fainter) to the left, as long as the run margin, held inside the felt as it narrows. Dark (the arena's ceiling). *In the mockup:* the past seasons are seeds 12 (66-96, 2027) and 3 (85-77, the third wild card, 2028); this season is seed 1, labeled 2029.
- What it adds: the franchise's past on Home. What it costs: in a new franchise's first season the rafters hold one pennant and empty hooks; after many seasons only the last few fit (the rest would live in the Library).

**B · The sewing table.** Home is the worktable where this season's pennant is being made. The pennant lies on a cutting mat with its letters getting smaller toward the point (as old felt pennants' letters do); the season runs along the lower hem, wins stitched up into the felt and losses down; tailor's chalk marks the 67 games to come and the threaded needle sits at today's game, with a spool beside it. The cards are tissue sewing-pattern pieces pinned to the mat ("Piece A · Today · cut 1"). The longer sims sit on a **tape measure**, each at the number of games it would play (on a square-root scale so a week isn't crowded next to the end); the tape's case is "To a date".
- What it adds: the sims show their length as a length. What it costs: the most decoration of the three; the mat's grid sits behind every card.

**C · The garland.** The season as bunting: six strings, one per month, with a small pennant for each series (52) in the opponent's colors. A series you won hangs in full color, a lost series turns to the felt's pale back, a split is half-faded, and series to come are chalk outlines; a small ring marks road series. Each pennant carries its own games stitched in thread, so the seismograph comes cut into series. A line above counts the series won, lost and split (13, 14 and 3 here). Light (a plaster wall).
- What it adds: series and opponents, which no other idea shows. What it costs: a full pennant of a series you swept and one you won 2-1 look alike from a distance; teams whose two colors are pale get a thin outline.

## Small choices (Claude's defaults)
- The thread: the second team color when it stands 2:1 against the felt, else the felt's own near-white or near-black (so all 30 teams have a visible thread).
- Losses are fainter stitches than wins in A and B (the up-or-down already says which; the fade stops a bad stretch from looking like a busy one).
- Teams in the news and the standings are named with a tiny felt pennant in their colors (the game has no logos).
- Sim today is a felt patch with a stitched edge; the other sims are outlined with stitches (A), sit on the tape (B), or are plain buttons with Sim today cut as a pennant (C).
- System fonts only, no images (the felt's texture is an SVG filter), works from `file://`, no sideways scroll at 390 px.

## Not done
Desktop (1280×800), another team's colors, Opening Day and the season over, a dense page and a popup, motion. They follow once the owner picks an idea (or keeps several as choices of a customizable Home).
