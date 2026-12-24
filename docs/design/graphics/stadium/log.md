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
