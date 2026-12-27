# Hand-off to the next architect (Dec 27, 2026)

*Taken up the same day (`state.md` 535b, 536a). Sections 2 to 4 are history now; `map.md` and `state.md` have the order.*

The owner is moving the architect's seat to another model, in the same session. Builders stay as they are. This page holds what isn't written down elsewhere; where it and `state.md` differ, `state.md` wins.

## 1. The job
Finish milestone R: MLB's data decides, whole curves and not averages. You plan, brief, dispatch, replay, rule, merge to the work branch and report. **You don't build**: every build is a cloud session. You finish R, then hand over to a new architect.

**Read, in this order:** `state.md` 533 to 535a (and 536 when it lands) · `map.md`, the first page and section 1 · charter section 5, points 9 to 13 · `07b2c-steep-speed.md`, as the model for a brief. The rest only when a step needs it.

## 2. Where things stand
- Work branch `claude/optimistic-rubin-5osy34`, mirrored to `claude/modest-mccarthy-4jpi5x`. Docs version 480. Everything from 7b2 is in the code **switched off**; checksum `7aa3cff8`, 370 tests.
- **Running: 7b2c**, how fast a mishit leaves the bat (branch `claude/r24-07b2c`, report 536). It has pushed its paper, two levers (`whole`, `slip`) and try 1, which put homers *over* the gate. Its session messages the architect when done.
- **Base for the next step:** `tools/lib/audit/r24-07b2b/arms/e.json` (535a), or 7b2c's arm if it is accepted.
- **Then, one engine build at a time:** 7b2d (the third baseman's and shortstop's reach; hits by launch from -10 to 8) · 4c's last try · 4d, the home edge (sizes in 525a) · 5 and 6 · the rest as in `map.md`.

## 3. When 7b2c reports
1. Read 536. Write what you expect before you look at your own replay.
2. Copy its code to a fresh folder and play 104 and 105 yourself. Read `evcurves.py`, `dircheck.py`, `whole.py --where`, `hitspread.py`, `value.py`.
3. Rule in 536a: accepted or not, tries used, your prediction scored, what passes on. A failed gate is carried on by name, never loosened.
4. Merge with `git merge --squash --no-commit`, levers off; in `state.md` keep both sides; no `.whl` or `__pycache__`. Run `CLAUDE.md`'s tests.
5. Update `map.md` and `plan.md` (Docs version, **Stopped at**), push both branches, brief 7b2d, dispatch.

## 4. 4c's last try (it is the third, so charter 5.11 R2)
Door B. The design is 533b's: the hand shifts where the bat meets the ball by about .07 ft a degree of crossing angle and .01 ft an inch of movement toward the batter, plus at most three small flat numbers for the hand. It must pass every gate on paper first; a second reader is asked "is this the same wall?"; fresh seeds; the first try's gates.

## 5. Working facts
- **Seeds.** Spent: 281 to 424 except 397 to 400 (7b2c's judging), 473 to 536, 901 to 908. Fitting: 104 to 127. Unplayed: 425 to 472, and 537 up.
- **Play a season:** `sh $S/ec/one.sh NAME COPYDIR ARM.json SEED`, `S=/tmp/claude-0/s/436410762147/scratchpad`; about 90 s, four at most at a time. `$S/wE` with `$S/ec/e7.json` is arm e, `$S/ec/none.json` is today; `d7e-104`, `d7e-105` and `d7n-104` are played.
- **MLB's data** is outside the repository in `/root/b3-audit/` (`ruled/` 2024 to 2026, `cache-v3/` 2021 to 2023, `minors/`, `opencommand/`, which is non-commercial). It must stay outside. Run Python on it with `-I`. If the folder is gone, the container is new: tell the owner before downloading it again.
- **Gates that hold across steps:** runs 4.35 to 4.54, homers 1.104 to 1.185, whole curves at most 2.1 times MLB's own year-to-year change (510c); how much hitters differ (527a); by level of use, and prices within one player (527b).
- **A builder:** `create_session` on this repository, from the work branch, one outcome branch, medium effort; the prompt names the brief, the report number, the seeds, the stop rules, "merge nothing". One stopped by a usage limit needs a message to wake.
- `test.js` takes about 7 minutes and prints only at the end: run it in the background.

## 6. The owner's standing rules
- **Never to `main`** before R is done and the owner says so. No pull requests unless asked.
- **Third tries by the written rules; a fourth needs the owner's OK.**
- **No known cause, or three failures: stop and write one Gemini question** (`gemini/`), with lots of context: whole curves, the engine's own numbers. One problem at a time; test the answer before the next.
- **The full distribution, and survivor bias,** in every check, brief and question.
- **MLB decides.** A big decision MLB can't answer is a talk with the owner. MLB's price is the limit for any rating's worth (495g), priced once, at R2.5 (496t).
- Accuracy over speed; reviews by simmed seasons; BABIP a little low stops nothing (505d); Montreal's park stays out of engine tests; graphics is paused.
- Reports: phone-sized, plain, honest. The answer first, one question at a time with a pick. The owner asks for pushback, and likes to predict a result before seeing it.

## 7. Loose ends
- **Real or fake:** 20 stat lines are with the owner. Don't open `tools/lib/audit/r24-review1/out/real-or-fake-key.md` until they've picked.
- Later Gemini questions: double plays (.56 to .62 a game, MLB .73 to .75) and walks with the bases full (9.8, MLB 6.6).
- Hitters differ too little in fouls a touch (1.80, MLB 3.50; 528a).
- Before step 8, a talk with the owner on adjusting. Before step 9, two MLB readings: whether a changed pitch is located worse for a while, and how much pitches change in a year.
- The rest is in `map.md` section 3.

## 8. Where I'd look for my own mistakes
A second model is useful because it finds holes in the first one's logic (the owner's words, roughly). The places I trust least:
- **Is 7b2 mending causes, or trading one miss for the next?** Direction upset fouls, fouls upset homers, speed now pushes homers over. Each had a reason; the chain wasn't foreseen.
- **My predictions keep leaving something out:** 532b's "half of it is direction" was wrong, and 534a missed how softly the kept balls leave.
- **`keep` and `broad`** (7b2b) are curves fitted to MLB, not a mechanism. Do they still hold once the collision changes?
- **4c's shift:** a cause, or a good fit on the balls it came from?
