# Card 8: 30 park shapes
*Written Dec 23, 2026. Not started: it waits for the swing session's hand-over, so that at most two graphics sessions run at once, and for the owner's go.*

**The owner:** too many stadiums are "uniform and symmetrical compared to actual mlb". Through the ratings architect (Dec 23): "Yup, start the park shapes session once the swing is handed over", and "we need a talk on the team names, some of them are kinda weird, like taco trucks lol".
**What:** 30 invented park shapes as flat plans, picked by the owner, and one data file. No renders.
**Comes in:** `brief.md`, piece 3; `js/core/teams.js` and `tools/parks.js` (read only); `state.md` 457c on the engine's branch. 28 of our 30 parks are the same on both sides within 6 ft.

**Do:**
1. **The owner's ideas** (Dec 23, asked by the architect; don't ask again): "Smth like the green monster maybe? We could either use the skill /antialgorithm:antialgorithm or go witht he simpler method of going with your second or third idea instead of your first every once in a while. Plus we could draft the stadium then add asymmetrical fixes like irl".
   - **A giant wall:** one park with a very tall wall close behind left field, with its own reason, height and distance, not Fenway's. The Corner Lot already has a tall wall in right (26 ft), so make this one clearly different.
   - **Draft, then fix, like real parks:** start each park as a plain field on its plot of land, then let the city push back (a street that can't move, a rail line, a warehouse) and add the changes made over the years (seats put in, a fence pulled in, a wall raised). The log keeps each park's short history; the asymmetry comes from it and is never sprinkled on. A few parks stay nearly even, as in MLB.
   - **Not always the first idea** (the architect's pick of the owner's two ways, because it costs less): write three reasons for each park in one line each, and for about every third park build the second or third. No two parks share a reason. If the first three parks still feel samey to the owner, run the antialgorithm skill once on the list of reasons.
2. **Measure MLB's variety** (`brief.md` says from where): both lines, both alleys, center, left against right, wall heights, corners, angles. Say where each number comes from. If the numbers can't be reached, stop and say so.
3. **Draw 30 shapes,** each with one plain reason: a street, a river, an old grandstand, a wall moved in. Never a copy of a real park. Keep the ideas of the five odd parks (marked `odd` in `teams.js`).
4. **Tie each shape to its city or its building, never to the nickname,** and write no nickname in a drawing: names may change.
5. **Print our spread beside MLB's,** and a first guess of each park's effect on runs and home runs, on a scratch copy (Claude's guess until the engine's own step).

**Looks:** 1, three very different parks, the giant wall one of them, each shown as the plain draft and then after its fixes, to settle how the plans look. 2, the rest, a few at a time: yes, no, or change this. 3, the full set on one page, with the spread beside MLB's.
**The data file** (`parks/shapes.json`): for each team id: `fence` as `[[spray, feet], ...]` from -45 (left-field line) to 45, 0 is center; `wall` as one height in feet or `[[spray, feet], ...]`; the reason in one line; the owner's yes with its date. Same terms as `teams.js`, so R's step 12c can take it as it is.
**Done when:** the owner has said yes to all 30; the spread is like MLB's or the log says where not and why; the file loads in Node. Then message the architect, who tells the ratings architect: it is due before step 12c.
**Work only in** `docs/design/graphics/parks/`. **Not here:** stadium renders (piece 9), team and park names, changes to the engine.
