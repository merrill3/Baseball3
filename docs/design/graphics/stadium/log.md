# Card 9, one finished stadium: log

## Where it stands (Dec 25, 2026, Korean time)
Montreal's Parc du Vieux-Port, day and night, from three places, large and phone size. The looks ran on without a yes between them, as the owner's lifted halt allowed. **Waiting for the owner's eye; nothing is in `gold/`.**

## How to remake it
```
python3.13 -m venv v; v/bin/pip install bpy==5.3.1 numpy scipy pillow scikit-image     # in a scratch folder
export PY=/full/path/v/bin/python; cd docs/design/graphics/stadium
./draft.sh OUT 12 high-day home-night                  # drafts, 960 wide, two at a time, under a minute each
./final.sh OUT "high-night home-day high-night-phone"  # finished pictures, 2560x1440, or 1440x1920 for phone
$PY pack.py OUT pictures                               # shrinks them for the repository
$PY check.py MTL OUT/check                             # the measurements, under a minute
PARK=ATL ./run.sh OUT high day --spp=8                 # the trial of a second park
```
Painted pictures are kept in `OUT/work_MTL`: delete the one you changed in `paint.py`, or it won't change.
**Files:** `plan.py` the ground plan; `paint.py` field, walls, signs, building fronts; `parts.py` Blender helpers, people, trees; `park.py` the park; `city.py` what is around it (two kinds: `harbor`, `rail`); `parks/ID.json` one park's choices; `check.py`; `sheet.py` puts pictures side by side.

## Measured (`check.py`: rays shot into the built park)
| | Built | Wanted |
|---|---|---|
| Fence, 32 places in `shapes.json` | within 0.4 ft (5 in) | the data |
| Wall height, 24 places | within 0.05 ft | 45, 9 and 7 ft |
| Mound | 10.1 in high, falls 1 in a foot, 18 ft across | 10 in, 1 in, 18 ft |
| Plate to rubber; bases; middle of second | 60 ft 6 in; 90 ft; 127 ft 3 3/8 in | the rule book |
| Backstop | 59 ft | 60 ft recommended |
- The 0.4 ft is the giant wall: the data rounds to whole feet, the wall is one straight line between its ends.
- At -24 degrees the data draws the step from 45 to 9 ft one degree wide. A real corner is a step, so it is measured just beside it.
- Boxes, coach's boxes, on-deck circles and chalk widths are painted to the rule book's numbers, not measured by a ray.

## Judged by eye only
Light, colors, grass, dirt, wear, crowd, city, how the players stand.

## What still looks wrong (worst first)
1. **People close to the camera are still simple**: plain faces, smooth skin, no prints on the shirts.
2. **Fielders are simple**: no numbers, no real faces, soft folds. They are stand-ins until piece 7 is done.
3. **By day the nearest seats are in deep shade**, so the crowd there is hard to see.
4. City fronts are painted, not carved: windows look flat from close by.
5. Upper-deck details (rails, small lamps, seats) are simple. It shows when you zoom in.
- One cheat: the lamps and flags on the roof throw no shadow by day, because they left black blobs on the grass.

## Claude's defaults (keep or change)
- **The story:** a grain elevator stood first and became the giant wall; the old steel grandstand grew beside it; the rail yard left a pocket that holds the bullpens; the concrete upper deck, the right-field seats and the board came later.
- "GRAINS" on the elevator, one letter to a silo; the club's banner; an iron stair on the wall; a clock tower.
- **Second round:** the old freight shed is now a market hall on a paved square; east of it a street with shops, awnings, iron balconies, a tram, cars and crossings. The tram's colors are invented.
- **The crowd:** 42 people, 17 ways of sitting. About 1 in 70 has both arms up. 1 in 10 is a child.
- French signs for invented shops. The Boston Harpoons are the visitors.
- Where the sun and the three cameras are; a purple-blue dusk for night, after the night picture the owner liked.
- The mowing pattern, the seat colors, the wear in the grass and dirt.

## How long it takes (4 processors, no graphics card)
- Painting the surfaces: about 2 minutes, once per park. Building: about 10 seconds. A draft: under a minute.
- A finished picture: 3 to 5 minutes. All 12 (three places, day and night, large and phone): **up to an hour a park**, so at most about 30 hours of computer time for all 30.

## What the other 29 need
- The owner's yes to this one first.
- One choices file each (`parks/ID.json`): colors, story, decks, signs, seat plan, cameras. The fence and wall come from `shapes.json` by themselves.
- More surroundings than the two there are (`harbor`, `rail`): hills, desert, river, downtown, suburb.
- One landmark each. Only the grain elevator is built.
- Pieces not made yet: a roof that covers the field, sloped ground in the outfield, water beside the fence.
- Atlanta was run through the same scripts as a trial: it builds, and its measurements pass. It is **not a design**; it has had no judging.

## Looks
`looks/look1-grey.jpg` grey shapes; `looks/look2-draft.jpg` the draft; `looks/kit-trial-atlanta.jpg` the second park's trial; `pictures/` the finished ones; `pictures/before/` the first finished set, kept to compare with.

## The owner's verdict
Dec 24, 2026, on the second round (through the ratings architect), to "is this the look for all 30 parks?": "Montreal looks good".
