# Graphics: the map (one place for order, status and rules)

*Dec 23, 2026. The owner asked "Shouldn't we do a packet system like the engine overhaul?" and said yes to this lighter one ("Yup, set it up that way"). `brief.md` keeps the rules (nothing outside this folder, nothing in the game yet, no real player's or club's likeness, no motion from general memory); this file wins on order.*

**What a player is, and who holds each trait:** `docs/overhaul/player-model.md` on `claude/optimistic-rubin-5osy34`, kept by the ratings architect. Cards 2c, 4, 5 and piece 6 follow it. In short: the engine decides, the art shows; a trait the engine has is read from it; an art-only trait comes from the player's id; a new trait or a link to results is the owner's to decide.

## How a piece runs
**One piece, one fresh session, one card** (`cards/NN-name.md`, a page: what it is, what comes in, what is already decided, what done means). Three looks, and the owner says yes before the next:
| Look | What is shown | The owner decides |
|---|---|---|
| 1. Sketch | stick figures, flat plans, grey shapes; minutes to make | is the idea right? |
| 2. Draft | a small, rough render or a short clip | does it look and move right? |
| 3. Final | full quality | does it go into `gold/`? |

**Measured, before anything is shown:** feet don't slide, joints stay inside their limits, the ball leaves and the bat meets where asked, file sizes at phone size. **The owner's eye decides the rest:** no pass chances, no second reader, no count of tries.
**Every session ends with** its log entry, the exact commands, what is still wrong, and what the owner said in their words. A session that has summarized itself once finishes its look and hands over.
**Repeat work is different:** once a look is in `gold/`, making more of it (30 parks, 30 uniforms) goes out as real packets, several at once, each compared with the gold one.

## How to show the owner anything
*The owner, Dec 23: "Im also worried bc I have no idea how to supervise graphics ... graphics are completely novel to me." Their eye has caught what the measurements missed (no load, the dead wait, hips and chest together, crossed arms), so make looking easy. With every picture or clip, the architect's included:*
1. One line: what it is meant to show, and what is unfinished on purpose.
2. Two or three plain yes-or-no things to look for ("do the feet stay put?"). No jargon.
3. Put it beside something: the last version, or a reference the owner sent.
4. What was measured, what was judged by eye, and what you are least sure of.
5. "It looks weird" is enough. Finding out why is our job.

## The pieces
**Where it stands (Dec 25, 2026): paused, nothing running, nothing waiting for the owner.** Everything shown so far is approved and merged here. **Next when the owner says go:** the ways of batting that need clips (leg kick, toe tap, no stride), 6 (linked to the engine: height first, it closes the release gap), 7 (uniforms, home and away, once the colors are approved), then the other 29 parks.

**After piece 5, graphics halts** (the owner, Dec 23, 2026: "After pitching is done, let's halt graphics", then "Lets stop at step1"). On Dec 24, asked in the pitching session "Next would be the six different deliveries ... Should I start them?", the owner said "Yup! Thx bud", so piece 5 goes on to the delivery types. Start nothing after it (2c, 4, the last page of 8, or anything else) until the owner says so.
**Lifted for one stretch, Dec 24** (through the ratings architect: the owner asked for "heavy graphics work" until their usage resets at 19:00 UTC): piece 9 (`claude/graphics-09-stadium`) and 2c (`claude/graphics-02c-stance`) run beside 5. Then graphics waits again. **Merged Dec 24**, 5's pitch and 2c's swing: swing and pitch come out the same as on their own branches. **One page with everyone:** `python live/pack.py OUT.html all.html`. (Before the merge: both touched `motion.py`, `view.js`, `pack.py` and `log.md`: keep 5's pitch and 2c's swing.)
**A kind of delivery holds** leg lift, tempo, arm path, posture and finish; **the engine holds** arm angle, Extension, release height and side, and the time from first move to release with a runner on (the ratings architect; `state.md` 488c on `claude/optimistic-rubin-5osy34`).

| # | Piece | Status |
|---|---|---|
| 1 | The ball | **in gold** (owner, Dec 23: "keep this ball ... Looking beyond my expectations so far!") |
| 2 | The player, first session: one swing, one windup, the body | **handed over and merged** (f309034, Dec 23; three faults fixed, load now follows the studies, swing settings in `player/params.py`). The owner, Dec 23: "Yup, combine them and start the parks": the swing goes onto the live body (`live/export.py`) and is judged there, moving |
| 2b | **Players drawn live, a small test** (`cards/02b-live.md`) | **done** and merged (owner, Dec 23: "done well"). **60 pictures a second on the owner's phone** ("Oh 60 pictures a second BTW"). It carries on as card 3 |
| 2c | **The stance after MLB's data** (`cards/02c-stance.md`) | after 5 (the owner, Dec 23: "Yup, do the pitchers before the batting stances"). **Running** Dec 24; the owner: "Looks fine tbh. Add the additional changes you want, though". **Stopped and merged** (bb757153, Dec 24): the stance has the owner's yes; the new finish, grip and ways of striding too: "I think the batters and pitchers look pretty darn good." (Dec 25, through the ratings architect) |
| 3 | **The body, hips first** (`cards/03-body.md`) | **done**: look 1 (the shape) has the owner's yes, "Yes, add the uniform"; "Neck looks right"; the uniform and the new swing are on the live page, the owner on look 3: "For batters, back arm glitches into body a bit, otherwise fine", moved up: the owner asked for a new session because the render is "kinda inhuman, especially at the hips". **Done** Dec 23, merged at 90e7d9a: "Back arm looks fixed", then "Wrists look fixed, start pitching again". Left for later: a small step behind a sharply bent knee, a faint crease at the slugger's wrist, sleeves that don't flatten |
| 4 | **Swings:** the one great one, then the different types (`cards/04-swings.md`) | after 5 |
| 5 | **Deliveries: pitching, on its own** (`cards/05-deliveries.md`) | **started** Dec 23, before 2c and 4 (the owner: "Yup, do the pitchers before the batting stances"); three clips measured (`log.md` on `claude/graphics-05-pitching`); **running again** Dec 23: "Wrists look fixed, start pitching again". **Look 0, one plain pitcher, approved and merged** (5b05f8d, Dec 24: "Yes, better. Lets fix the other issues", then "Yup! Thx bud"); look 1, the six types as stick figures, is running. Still short: release 5.8 ft out (MLB median 6.5). Six kinds shown (102ad16); a third-party review the owner asked for: five believable with changes, the submarine show only. Being fixed: finishes too alike, release half a foot short, standing too near the middle of the rubber, stretch versions. **Stopped and merged** (0f77b121, Dec 24): **approved**, the six kinds and their endings: "I think the batters and pitchers look pretty darn good." (Dec 25, through the ratings architect). Known faults: the high arms let go 3 to 5 in lower than the engine says; Quick's throwing arm |
| 6 | Linked to the engine's numbers | outline below |
| 7 | Uniforms and looks | outline below. The owner, Dec 23 (through the ratings architect): "Teams also have different uniforms for home and away. Flag it for a later graphics session". Team names are settled, 16 of them new (`docs/gameplay/decisions.md` on `claude/optimistic-rubin-5osy34`); colors are not approved yet (`docs/look/teams/` there). No old nicknames or colors in new pictures |
| 8 | **30 park shapes** (`cards/08-parks.md`, `parks/log.md`, data in `parks/shapes.json`) | **all 30 approved** Dec 23 ("Yup, redraw those two and keep the rest", then "Yup, yes to both"; "Run increase are fine, part of the game. Big walls too."). Ready for the engine's step 12c. Left, small: one page of all 30 and a rerun of the rough effects; **paused** to save usage |
| 9 | **One finished stadium, day and night: Montreal** (`cards/09-stadium.md`, `stadium/log.md`) | **approved and merged** (ec1690fd). The owner, Dec 24 (through the ratings architect), asked "is this the look for all 30 parks?": "Montreal looks good". Not to be used for engine tests, because of its shape. The other 29 come later, one choices file each |
| 10 | The other 29 parks | packets, after 9 is in gold |

**6, the link:** `players.py` `from_engine` exists already (batting side, bat speed, Swing Path as attack angle, arm angle). Missing: Extension, release height and side (all from `B3.tune.releaseOf`), each ball's contact depth and direction (the engine has both, ball by ball), Velocity as tempo, where the pitch is (every swing meets one spot today). Done: 20 engine players drawn from their own numbers, each releasing within an inch and meeting pitches in nine places.
**Effort shown (the owner, Dec 23):** "im curious if we can make the batter and pitcher animations relate with engine stuff like how hard the bat is swung and how much torque is applied to the elbow when throwing". One way only: engine to picture.
- *Bat, ready to use:* the engine gives every swing its own bat speed, misses too (`pitch.js` `resolve`, `bat`; about 3.8 mph either way around the batter's usual). That is only 5 % faster to the eye, so a hard swing also needs a bigger load, more separation and a wilder finish; an easy one less.
- *Throw, half there:* each pitch has its speed, but a pitcher's own pitches differ by only about 0.7 mph; effort as such isn't in the engine yet (the ratings architect's idea, `state.md` 468a, for after R). When it is, it drives the leg drive, arm speed and finish.
- *Elbow torque:* not worked out from our motion (parts of it are by eye, so the number would look exact and be a guess). An estimate would come from the engine: a pitcher's usual speed and how far above it this pitch is. Studies: within one pitcher speed explains nearly all of it, between pitchers almost none (Slowik 2019); about 90 N m for a professional's fastball. Whether the game has or shows such a number is the owner's, with the bullpen and injury talk.

**7, the looks:** the three Home styles, the clubs' colors and `js/core/jersey.js` come in; the owner picks.

## The review of the first session (Dec 23, the architect)
- **Good:** nothing outside its folder; every piece remade from scripts; the swing sits on measured professionals on all but one number, the pitch on published averages at landing and release; no reference picture was kept.
- **The owner's worry, measured** (`tools/lib/audit/r24arch/gfx/distinct.py`; mean distance between three invented players' joints, hips lined up):
| | Early | Middle | Contact or release | After |
|---|---|---|---|---|
| Swings, inches | 5.3 in the stance | 1.9 at -100 ms | **1.7** | 7.7 in the finish |
| Deliveries, inches | 1.6 at the leg lift | **0.0** at -400 ms | 6.8 | 2.9 |
So batters differ in stance and finish and share one swing between; pitchers share everything but the arm's height.
- **To fix, by card:** wrists bend up to 85 degrees just after contact (3); the pitcher's back foot slides 1.5 in, the leg stays up without moving for about half a second or more, the chest peaks 52 ms after the hips against about 13 in one study, and everything before the front foot lands is by eye (5).

## The second look (Dec 23, the graphics architect, at commit b6bb002)
*Before the hand-over, so not merged yet: whatever comes after this commit still gets a look. `motion.py check`, `audit.py` on all four batters and `distinct.py` rerun; stick figures looked at from the side and front (swing) and the side (pitch). No Blender render was made or judged here.*
- **The swing holds up.** Every number sits on the measured professionals but one (the bat's peak, 4 ms late). By eye the load, stride, turn and finish run on without a dead moment.
- **Fixed since the first review:** the wrist after contact (85 degrees then, 75 at most now).
- **Better, not solved:** batters sharing one swing (4.0 in apart at -100 ms and 3.9 at contact, from 1.9 and 1.7; mostly posture).
- **Not touched, all in card 5:** the pitcher's sliding back foot, the hanging leg, the late chest, the identical deliveries before landing.
- **New, in card 3:** the pitcher's neck turns 120 degrees from the chest at the end of the leg lift, and the front knee folds to 152; the low croucher's front elbow jolts just after contact. `audit.py` doesn't cover the pitch, so nobody had seen the first two.

## Open, for the owner: where players are seen, and how they get there (Dec 23)
*Raised by the ratings architect. To be settled before card 3 goes out, because it decides what the body is for.* The agreed game view is a top-down field and a strike-zone plot; no close-up of a batter or pitcher is decided. Ready-made clips for hundreds of different players would be too much to store in a page that opens from disk.
| | What | For | Against |
|---|---|---|---|
| a | Players drawn live in the browser from the motion scripts, with a simple body | every player moves in their own way; tiny files | a simpler look; speed on a phone not measured |
| b | A small set of ready-made clips, by type | the best look in motion | players share clips; size grows with each type and uniform |
| c | Finished pictures in a few places (a player page, a big moment) | the best look, small | no motion of their own |

The graphics architect's pick: **a for motion, c for stills**, after a small test of a with simple shapes on a phone-sized page. The owner said yes to the test (Dec 23); the choice itself waits for its result.

## The owner on the third swing clip (Dec 23)
*In this session:* "The swing still needs some more work though. I told it the finish is weird, and afterwards I think we need to add a bit of load before the swing and leg- upper body separation." *In the player session, on the finish:* "Its unnatural, the arms criss-cross and the wrists would break in a real person."
**Measured at b6bb002, the plain player** (front foot lands at about -160 ms; hips and chest in degrees, more is more open to the pitcher):
| ms | -500 | -350 | -200 | -160 | -120 | -80 | -40 | 0 |
|---|---|---|---|---|---|---|---|---|
| Hips | -2 | -10 | -14 | -12 | -1 | 21 | 52 | 77 |
| Chest | -4 | -17 | -27 | -29 | -25 | -5 | 37 | 75 |
| Gap | 2 | 7 | 13 | 17 | 24 | 26 | 15 | 2 |

So the hips are still closed when the front foot lands, and the chest starts to turn about 40 ms after them: legs and chest go nearly together, as the owner sees. The averages in the study can hide this, as they hid the load. The review above called the swing good on its numbers; the owner's eye saw more.

## The load-and-separation sketch, reviewed (commit 950e9899, Dec 23)
*Joints measured every 4 ms; stick figures looked at from the side and front. The owner asked how to fix the chest's speed and for one more look at oddities.*
- **The chest turns too fast** (1,369 degrees a second by this count, 1,470 by the player session's) **because the hips' head start is taken back before contact.** It also puts the order wrong: the chest peaks at -48 ms, the hips after it, at -32.
- **A fix that works on the turning** (tried in scratch, not yet on wrists and arms): start the hips' own measured turn 0.05 s early and don't take it back; let the chest go a little sooner and more slowly. Chest 1,129 (measured hitters 1,007 to 1,165); hips peak at -92 ms, then chest at -44; the most separation stays (51 against 49 degrees). Cost: 27 degrees at landing instead of 36, and the hips 83 degrees open at contact (measured 77, give or take 6).
- **Other oddities:** the forearms still twist too far for about 0.05 s just after contact (up to about 170 degrees front, 135 back; the arms are nearly straight, so part of it is the shoulder rolling); the finish almost stops from 0.35 s on, with the front toe held up; the low croucher's bat is closer to the back than before (4.7 in, was 5.5; limit 6.5).
- **The owner:** "Apply these fixes. Lets work on separation around foot landing." **A second recipe, passed on:** the hips run 0.08 s early at landing, easing to 0.05. Tried on all four batters with `audit.py` and `check`: the plain player goes from 36 to 40 degrees at landing, 54 at most, chest 1,128, hips peaking before the chest; bat speed and contact point unchanged. Left for the player session: the high kicker reaches 60, and the hips brake hard at contact.

## Look 1 of the live test, and the app idea (Dec 23)
**The owner, in the live test's session:** "So uh I think this style is a bit too...cartoonish? Idk. Realistic uniforms(like creases and dirt) and proportions would be nice. Im a bit worried tho bc how much data will be needed. Tell the graphics session im considering making this an app." Not a yes; that session redoes the still once.
- **Data is not the obstacle so far** (that session's numbers): the drawing code is about 34 KB for everyone, one player's motion 52 KB (24 zipped), and nothing per player if the page works the motion out from the dials (not built). Creases and dirt can be made by code. Phone speed is the open question.
- **The app, answered** (the owner, to the ratings architect, Dec 23): "mark down possible app in long run, web for now. Making it an app wouldn't fundamentally change the engine. Although I dont want you to limit the engine and graphic complexity because of web." So: a web page now, and **nothing is simplified because of it.** Keep measuring speed and size on a phone-sized page; when something good doesn't fit, bring the owner the choice, with numbers, before cutting it.
