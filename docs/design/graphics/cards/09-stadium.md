# Card 9: one finished stadium, day and night
*Written and started Dec 25, 2026 (Korean time). The owner lifted the graphics halt for a stretch of heavy work, so the looks run on without waiting for a yes between them; the owner judges at the end.*

**The owner:** "Realistic ... (like creases and dirt)", and of the night picture in `docs/design/renders/`: "I love thisss". Parks shouldn't be "uniform and symmetrical".
**What:** Montreal's park, Parc du Vieux-Port, day and night, made by a kit that can make the other 29.
**Why Montreal:** the giant wall (the architect's default). Its shape, wall and reason are in `parks/shapes.json`: an old grain elevator on the harbor stands right behind left field, and nobody may knock it down.
**Comes in:** `brief.md`; card 8 and `parks/shapes.json`; the names and colors in `docs/look/teams/teams.json` on `claude/optimistic-rubin-5osy34` (Montreal Owls, #1B2F6E and #F3F1E6); `docs/design/renders/park.py` for how that picture was lit.

**The park's story, which every part follows (Claude's defaults):**
1. The grain elevator came first. Its concrete base is the left-field wall, 45 ft; its silos stand over the field.
2. The old steel grandstand, with posts and a roof, sits behind home and runs toward first base.
3. The old rail yard past the elevator's corner became the deep pocket in left-center and the bullpens.
4. A later concrete upper deck, with no roof, runs down the right side. On the left side the upper deck stops short, because of the quay.
5. The newest part: low seats in right field, which brought that fence in, and the video board.

**Do:**
1. **A kit in `stadium/`:** the fence, walls and reason come from `shapes.json`; one small file of choices per park (`stadium/parks/MTL.json`): seating plan, roof, surroundings, colors, lights, signs.
2. **The field from the rule book:** bases, plate, boxes, mound, rubber, lines, dirt; then wear on top.
3. **What a real park has:** track, dugouts, bullpens, poles, batter's eye, net, decks with beams, rails, aisles, tunnels, suites, press box, a crowd of different people, scoreboard, lights, and a city that explains the shape.
4. **Three views, day and night each:** high over home, a seat behind home, the outfield toward the giant wall. A large and a phone-size picture of each.

**Looks:** 1 grey shapes, 2 draft, 3 final. Each is saved and judged at full size, worst fault first.
**Measured by script (`check.py`):** fence distance and wall height at every point of `shapes.json`, bases, mound, plate to rubber, backstop.
**Done when:** six final pictures; the checks pass; the log says how to remake them, what is still wrong, how long a park takes and what the other 29 need. **Nothing goes into `gold/` without the owner's yes.**
**Not here:** the other 29 parks, anything in `js/`, players' motion, the open question of where the game would show it.
**Rules:** no real ballpark, club, brand or advertiser copied; invented signs only; no big working files in the repository.
