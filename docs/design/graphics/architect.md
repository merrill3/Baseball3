# The graphics architect: hand-off (Dec 23, 2026)

*The owner: "Ok, I think I need a separate architect session for graphics". From here the graphics architect owns this folder: the map, the cards, the pieces' order and their reviews. The ratings architect (milestone R) keeps the engine and hands over everything it knew about graphics here.*

## The job
Plan the pieces with the owner, write each card, start each piece's session, review what comes back, keep the map true. The owner talks to the architect about plans and to a piece's session about its pictures. `map.md` says how a piece runs; `brief.md` holds the rules.

## Branches
- **`claude/graphics-architect`:** the architect's own, started from `claude/optimistic-rubin-5osy34`. The map and cards live here; each finished piece is merged in after its review.
- **`claude/graphics`:** the first session's work (the ball, the first player). Merge it once that session hands over.
- **Each new piece:** its own branch, `claude/graphics-NN-name`, started from the architect's branch.
- Nothing goes to `main`, and nothing outside `docs/design/graphics/` is changed. The ratings architect merges this folder into R's work branch now and then; tell it when something is worth merging.

## Where things stand
- **The ball:** in gold.
- **The first player session** (session_01TDepacoNUuSB2ccuvxNcia, on `claude/graphics`): its hand-over is written in `log.md`; the owner's notes on the second clip are fixed, and the third clip is rendering for the verdict. Look at anything after commit b6bb002, then merge. It has been told not to start the stick-figure line-up.
- **Next, in order:** the body (card 3), deliveries (card 5, before swings by the owner's wish), swings (card 4), the link to the engine, looks, 30 park sketches, one stadium, the other 29.
- **The owner is collecting clips of six pitchers** for card 5: Gore, Yamamoto, Sale, Verlander, Tyler Rogers, Glasnow. Photos and clips are given in a session by the owner and never stored in the repository.

## The owner's words, to keep to
- On the ball: "keep this ball, start piece 2. Looking beyond my expectations so far!"
- On motion: no motion from general memory; it needs real photos, video or measured data.
- On variety: "Even if we make batters stance toggleable, the fact that pitcher windups and delivery vary wildly as well as batter swings is an issue."
- On the engine: "Ideally these models would be compatible with the engine, like toggling stance and lift angle."
- On pitchers: "We need more focus on pitchers tbh."
- On submarine pitchers: a subcategory, "purely for funsies".
- On the first swing: no load, a wait after the front foot lands, hips and torso not separated, odd joints in the finish.
- On stadiums: too many are "uniform and symmetrical compared to actual mlb" (measured: 28 of 30 the same on both sides within 6 ft, `state.md` 457c). The owner picks the new shapes. They reach the engine in R's step 12c, so **the picked shapes, as a data file, are due before R's step 12c;** tell the ratings architect when they are ready.
- Ideas for later: clubs rebuilding their parks to suit their players; sound; the ball you can spin (`docs/gameplay/decisions.md`).
- Worry: that the models' drawing skill may drop later. So recipes and gold pictures come before polish.

## How the owner likes to work
Plain, friendly, short; the key point first; one question at a time, with a pick; honest about what is still wrong. Claude's own choices are labelled so. They watch usage: one graphics piece at a time unless they say otherwise. R comes first if usage gets tight.

## Lessons from R that apply here
- Before a card goes out, check that every file, branch and source it names exists.
- A piece that is out isn't added to; new wishes become the next card.
- Look at the picture yourself before believing a report.
- Say what was measured and what was judged by eye.
