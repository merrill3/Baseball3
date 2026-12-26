# R2.4 step 4b24: contact's leftovers, once (the brief)

*Dec 26, 2026; the architect, session 3; Claude's defaults. **On a copy only; nothing in `js/`.** Report 520. Branch `claude/r24-04b24-1`. A session that ships 4e runs beside you: start from this commit's `js/` and stay on it.*

**The question:** when a better contact hitter saves a swing, does the ball go where MLB's saved swings go, and are the last faults in how hard a ball is hit mended, with nothing else moved?
**Read:** `state.md` 517d, 517e, 517f, 516a (point 4), 518a; `js/core/pitch.js`, `place()`; `tools/lib/audit/r24arch/`: `contactwhy.js` and `.py`, `contactmlb.py`, `contactgem.py`, `contactgem2.py`, `laevdepth.py`, `whole.py`.

## In this order; stop adding when a gate would pay for it
1. **The recorder first.** Fouls that glance get no launch angle or speed; Statcast gives one to 88 of 100. Give ours theirs (as `contactgem2`'s check did: elevation from the collision, turned over when the ball goes on backward). Then read fouls by angle and speed again beside MLB. *Counted that way we have about 17 level ones in 100 swings, MLB 19.*
2. **The edge of the bell.** MLB: better contact hitters save bad swings, and their good ones are no better (517f point 1). So Contact should draw in the *edge* of how far off centre a touched ball is met, and leave the middle alone. Narrowing the whole bell was tried and overpays (517e point 2). **Never tie Contact harder against power** (495j).
3. **Swinging harder pays 1.30 mph a mph, MLB .98,** the same hitter and pitch. It decides Raw Power against Contact.
4. **Only if 2 and 3 leave room:** fastballs met farthest out 4 mph soft; fastballs met deepest too soft and too high; the average exit speed of four-seamers (-1.6) and curves (-2.5); sinkers 4.3 degrees too high; level glanced fouls too hard (MLB's soft ones are late swings, 517f point 2).

## Gates
- Of the misses a better contact hitter saves, 70 to 84 % go in play (MLB 77, ours 56). For 5 points fewer misses, level fouls +.6 to +1.4 in 100 swings and the others -.3 to +.6 (MLB +1.02, +.16; ours +.44, +1.77).
- The fifth of hitters who miss least strikes out 13.3 to 15.0 % (MLB 14.0, ours 16.4).
- Exit speed for 5 points fewer misses, with bat speed held: -.4 to +.1 mph; its 95th percentile no higher than +.1. Ten points of Contact add at most .009 to the average (now .0063; MLB's own exchange rate is in 517d point 2).
- Swinging harder: .88 to 1.10 mph a mph.
- 510c's season gates and whole curves as good as today's game (typical 2.1 x, 13 of 66 over 4 x or fewer); misses by inch and type (511) unmoved; strikeouts and walks read, not gated.
- Hits MLB's hitters would get on our balls within .4 for 100 of MLB's 32.5.
**Seasons:** fit on 104 to 127 and 333 to 340; whole curves on 104 to 106; judge once on 341 to 344. Seasons 353 to 400, 425 to 472 and 537 up stay unplayed. Never Montreal's park.
**Stop and write to me** if the edge alone can't reach the first gate without the exit-speed gate failing: that is an answer, not a failure.
**Not here:** the field, the wall and the parks (hard flies that stay in are caught too often: 518a point 2, step 4b25), double plays, swings by height, what hitters expect.
**The report:** verdict first; the lever as a patch for the port; what failed; defaults; what isn't verified; next prompt. Short and plain. No model names.
