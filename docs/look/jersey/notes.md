# The jersey: three more ideas (Session 42c)

Idea 6 from `docs/look/session41/seis5.html` (the home uniform: pinstripes, script name, jersey numbers, with the seismograph as the side-seam piping). **The owner redirected this sub-session** (Session 42c): instead of one full proposal, the owner asked for **three further ideas** grown from the jersey, without the first idea. So this folder holds three phone Homes, not the full deliverables list (that waits until the owner picks). **Every choice here is Claude's default.** Nothing in the game's code changed.

## How to look at it
- `screens.jpg`: the three ideas side by side, at twice the pixels.
- `index.html`: the same board, live (open it from disk).
- The content is real: `data.js` is written by `../pennant/gen-data.js` from the game's own season sim; `model.js` (the same file as `../pennant/model.js`) turns it into Home's content; `ideas.js` draws the three ideas. The moment: the Bodegas before game 96 (51-44, 2nd, 2.5 back), Saturday, July 10, at the Los Angeles 405s. `../shoot42c.js` takes the screenshots and checks for console errors and sideways scroll (none).

## The brainstorm (the no-first-idea rule)
- **Set aside, the first idea:** home whites on home days and road grays on the road, with the jersey framed in a shadow box when the season ends. It is a costume change, and close to the seam's home-and-road swap (42b).
- **Also weighed and set aside:** your locker in the clubhouse (a jersey on a hanger plus shelves: a picture more than a page); sleeve patches for everything (too small on a phone); everything set in tackle twill (a typeface, not an idea).
- **Built:** the three below.

## The three ideas
**A · The back.** Home is the back of your jersey: the team name arched across the shoulders, and as the number, **today's game** (1 on Opening Day, 162 on the last day), in twill with an outline in the second color and a stitched edge. Under it: the date and time, the matchup, the sims (Sim today as a twill patch), the alert count on a round sleeve patch, the news and the division. The seismograph is the piping down the left side seam: game 1 at the top, wins to the right and losses (fainter) to the left, as long as the run margin, dots for the games to come and a small arrow at tonight's.
- What it adds: the season's progress as a number you can't miss. What it costs: the record moves to the top bar; the number dominates the screen.

**B · The fabric is the season.** The page is the pinstriped home white, and **each pinstripe is one game**: 162 stripes across the page. A played game's stripe is woven bold, up in the first color for a win and down in the second for a loss, as long as the run margin; games to come stay plain pinstripe; tonight's stripe runs bright from the top of the page to the bottom, behind the cards. The chest script ("Bodegas", italic, white with an outline and a drop shadow in the second color, with a swash under it) sits above the band, and the month names under it.
- What it adds: the seismograph isn't drawn on the page, it *is* the page. What it costs: the stripes behind the cards are faint so text stays readable; about 2.3 px a game on a phone.

**C · The labels inside.** Home is the inside of the jersey: the fabric's reverse (the team's first color, darkened, with a mesh texture), the chest script showing through backwards as stitching, and what you need sewn in as labels. The **collar label** gives your size, which is your record ("Size 51–44"); a **woven jacquard ribbon** in the second color carries the seismograph, its heights in whole threads; the **care label** holds today's instructions (the matchup, Sim today and the four longer sims with care-label symbols and their game counts, plus a joke line of fine print); the **inspector's slip** carries the alert count; the standings are the **size chart**.
- What it adds: the most surprising of the three, and the labels give each kind of content its own clear box. What it costs: the jokes (the size, the fine print) may wear thin over a 162-game season; uppercase text on the care label reads slower.

## Small choices (Claude's defaults)
- The uniform's two inks: lettering in whichever team color reads better on the white (moved to 3:1 at least), trim in the other (at least 1.6:1), so all 30 teams work (Salt Lake's white letters on white would vanish otherwise).
- Teams in the news and the standings are named with a small square in the first color with a bar of the second (the game has no logos).
- System fonts only (the script is an italic black weight with a drawn swash, not a script font, so it looks the same on every device), no images, works from `file://`, no sideways scroll at 390 px.

## Not done
Desktop (1280×800), another team's colors, Opening Day and the season over, a dense page and a popup, light or dark, motion. They follow once the owner picks an idea (or keeps several as choices of a customizable Home).
