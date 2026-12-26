# Step 4b10, the port: arm C2 into the game (the brief)

*Dec 27, 2026 (Korean time); the architect, session 3; Claude's defaults. Report 532, 60 lines at most. Branch `claude/r24-04b10-port`. You are the only session changing `js/`. The owner's usage is nearly spent: read only what is named here, keep outputs short, **change no numbers**, look into nothing else.*

**The question:** does the game play C2 ball for ball with no levers, with every test green for a stated reason?
**Read:** `CLAUDE.md`; `state.md` 531, 531a, 530a, 529a, 528a, 527a (rulings only) and the "Checks" lines of 527 to 531.
**The arm:** `tools/lib/audit/r24-04b10e/arms/c2.json` (it holds everything from 4b10b to 4b10h). All its levers already exist in `js/`, switched off.

1. **Turn it on:** C2's values become `tune.js`'s own, each with a short line on what it does. Code that C2 replaces and nothing else reads goes; measuring levers that stay off go too, unless 531a names them for later. Hidden draws that were made only with a lever on are now made for every new player. Older saves may change; they must still load.
2. **Prove it:** seasons 104 and 901 are the lever copy's, ball for ball (the way of 517's proof: `tools/lib/audit/r24-04jb2/proof.js`). Push before anything else.
3. **The 17 or so tests that fail.** For each: what it guards, why it moved, and the new expectation. A test that guards a *rule of baseball or of the design* keeps the rule; one that holds an *old number* gets the new one. Never skip, loosen or shrink one without saying so. **Not looked into yet:** *poorer Mastery gets thrown less, the put-away pitch with two strikes, fastballs when behind* (new with C2), and *Swing path's pull* (new with H2). If one shows a real fault, or the cause isn't plain in 15 minutes, stop on that one, write it down with its numbers and go on with the rest.
4. **Add small tests** for what is new: a mistimed fastball and a mistimed slow pitch cost what 527 to 529 say (direction and rough size); a wide-missing pitcher aims nearer the middle; `PITCH.miss.regular.share` at 1 switches the stand-in off.
5. **All checks:** `node tools/test.js --jobs=4`, `node tools/gametest.js 1000 7` (the new checksum), `node tools/e2e/boot-check.js`, `node tools/seasontest.js` alone on the machine, and the time a game takes beside today's.
6. **Parks' run effects:** `node tools/parks.js` as 522 ran it; update `B3.stats.PARK_RUNS` and the tests that read it.
7. **Docs:** `ARCHITECTURE.md` and `DESIGN.md` section 10 where they describe pitchers' aim and miss, what hitters see, timing, contact and the umpire. Mark what is a stand-in. Not the Docs version: the architect does that.

**Not here:** the ratings' worth and `calibrate --part=fit` (once, at R2.5, 496t); low balls (530b, their own step); any refit. Seasons 385 to 400, 425 to 472 and 537 up stay unplayed.

Commit and push after each point. Merge nothing. Then the report (verdict first; the tests in a table; what isn't verified) and a message to the architect in ten lines or fewer.
