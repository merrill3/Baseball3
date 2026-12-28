# 7b2r6, the opening (state.md 632): the runner's clock sized again, and the outs in the air. Paper and scratch (Dec 28, 2026)
**Brief:** `docs/overhaul/r24/07b2r6-opening.md`. Everything here is written and pushed before the part it names is read. Told = what I expect.

## Part 0, the rebuild: what the hand-off lacked (so far)
- **Its engine is mine:** off `7aa3cff8`; `hbf` `d6d13505`, seed 8 `b2d7bfc8`; `hbf` seasons 619 to 622: 12 of 12 files (`.gb`, `.run`, `.hit`) match 628's hashes.
- 🚩 **`copy61.sh` no longer runs on today's `js/`** (its hook looks for a line 7b2r5m changed). In its place: `copy75.sh` alone. The switches `copy61.sh` adds (7b2f3's `scratch.py`) aren't read by `g4`, and the one it is needed for (spots as two numbers) is in `js/` since 560.
- `build97.py` and `build100.py` are not to be run: both are in `js/` now. Only `build98.py` (the recorder's hook).
- `mlb.py` runs without 2021 to 2023 and gives the same rows for the gates. `fetch.sh`'s player pages (`br`) aren't needed by any reader here.
- Check on MLB's hits: 78,045 to toss, which is 89,907,840 bytes at 12 draws, the hand-off's own number: **12 draws is confirmed.**

## Controls, on our own seasons, before any row of MLB's is read with these readers
Scratch levers: `build632.py` (absent: no draw moves). Arms on `hbf`, spent seeds 591 to 598:
- **`cF`** (the clock moved in six places at once): home .53 to .70, the turn .45 to .30, unseen .34 to .50, seen .33 to .45, `plate` .23 to .35, `third` .15 to .30.
- **`cS`**: on a hit in the air under two out, first to third: his error .2 to .5. **`cL`**: the same place: unseen .34 to .70.
**Pass, the clock's reader (part 1):** on `hbf` each number within two of its own errors of what is in the game; `cF` less `hbf` within two errors of what was put in, and within a third of it where the error allows.
**Pass, the reader in the air (part 2):** zero (`hbf`): error .23 and unseen .34 within two errors; `cS` and `cL` read apart from `hbf` and from each other, on tries and outs together.
**Told:** `cF`: turn, home and `third` come back; seen and unseen come back but trade with `plate` (7 in 10 that all six pass at two errors). `cS` passes (7 in 10). `cL`'s size is read only to a third or worse, because no throw is made at .4 s or more (1 in 2 that it passes at MLB's number of outs).

## Part 1, the clock sized again, how
- One fit of everything the clock's numbers touch: tag-ups home and to third (one mark for both, MLB's catches as read, and at the glove: 602's 7 5 4 4 3 3 ft by launch off Savant's distance), and two-out singles, first to third and second to home (our own outfield's pick-up on MLB's ball: the glove doesn't move those).
- Free together: `home`, the turn, `pick`, seen and unseen, the asks at home (`plate`) and at third (`third`). Held: the runner's curve (.74: 90-ft splits, no catch in it), `round`, his error.
- 2024, 2025, 2026 each alone, 2024-25 (which sizes), all three. "Moves" = at the glove less as read, in errors of the number.
- Then the words on hits that rest on them (`care`, `wait`, `front`, `see`, `dear`, `clean`, `jump`, `quick`, `tight`): read as MLB less ours on the old clock and on the re-sized one.
- 608's proof 3, both ways, with the re-sized numbers beside the old.
**Told:** `home` .53 to .60 (.6 of an error), `plate` moves less than .05, the turn, seen and unseen under half an error, `pick` and the words on hits not at all (under .02 s). **No number by more than two of its errors** (8 in 10). Proof 3 at the glove with the new numbers: all flies within 1 of 82.2, the row behind by 3 within 2 of 78.8 and 82.4.

## Part 2, outs in the air under two out, how
MLB's plays first to third under two out, in the air and on the ground apart, through the built rule on the re-sized clock: his error and the throw's unseen luck, one at a time and together, with the start and ask as built and free, on tries and outs together; then tries and outs of 100 by seconds to spare (under -.4, -.4 to 0, 0 to .4, .4 to .8, .8 up), MLB, ours, and the rule told on MLB's own balls. Each year.
**Told:** his error in the air is larger than ours, .35 to .60 for .23 (6 in 10), and does most of it; the unseen luck isn't told apart from ours (6 in 10); on the ground both inside their errors of ours. With the error sized, the rule tells 2.6 to 3.4 outs of 100 tries on MLB's balls, tries within 1. The band under -.4 s goes from 2.4 to 5 or 6, not the whole 7.3.
**If the control fails:** no size is taken and part 4 has no candidate from here.

## Part 3, the named faults, how (written before any of it is read)
**Reading:** each fault as one extra on the asking at the same seconds to spare (`faults.py`), MLB with catches at the glove less our own seasons read by the same reader (the zero), each year; then the raw rows and how many plays a league season they put wrong. Raw rows alone don't name a cause: speed, field and depth all change the seconds to spare too.
**Sorting rule, set now (Claude's default):** *mend in this step* = the extra is over two errors in all years together, the same sign each year, and the row is a gate or is 40 plays a season or more. *Too small* = under 40 plays a season and not a gate, or inside two errors. *Another step's* = a real one whose mend is a new rule, not a size.
**Told:**
- **Speed, third to home:** MLB asks *more* seconds of a fast runner at the same true margin, .02 to .05 s a ft/s, over two errors (7 in 10). Part may be the reader's: sprint speed is a season's best, and a fast runner may not run at it on a tag-up.
- **By field:** center asks less, right more, in ours than in MLB; .03 to .08 s each, center over two errors (5 in 10). **Depth 260 to 300 ft:** goes when the catch is put at the glove (6 in 10).
- **Second to third with one out:** MLB asks more than ours by .1 to .25 s (8 in 10): the biggest of the tag-up faults, about 100 plays a season. **Third's outs:** MLB's come with no throw home in our reach, half of them the `clean` and `luck` a tag-up to third lacks (6 in 10).
- **Across:** MLB asks less by .05 to .1 (6 in 10). **Ahead by 3 or more:** nothing over two errors (6 in 10).
- **Outs with more than .8 s to spare:** MLB 2 to 4 of 1,000 such plays, ours none by rule; under 25 a season; half of them runners who fell or were caught off the base, not this race (6 in 10).
- **First to home on a double:** 46 against 42.9 is the ask at home under two out, not the clock; 3 of 100 is about 50 plays a season.
- **`quick` cut short:** under .3 of 100 tries on any row: too small (8 in 10). **The infielder's catch:** under 10 tries a season: too small (9 in 10). **Only the lead runner tags up:** MLB moves both on 8 to 15 of 100 flies with men on second and third or first and third, where ours never does: another step's (a new rule).

## The controls' answer (Dec 28), before any row of MLB's
**Part 1's control FAILS as set.** `out/ctl1.txt`. `home`, seen, unseen and `plate` pass, on the zero (all within 1.1 errors) and on the known difference (within .4). **The turn (.406 for .450, 4.5 errors), `pick` (.364 for .330, 3.6) and `third` (.131 for .150, 2.1) miss on the zero; the turn (2.9) and `third` (3.0) miss on the difference.** I told 7 in 10 that all six pass: wrong.
- **So no number of MLB's is sized with this reader as it stands.** Next, on our own plays only: is there a named thing it lacks? Suspect, written before looking: the reader takes the outfielder's *rule* spot for where he started, the game turns him from where he *truly* stood. A turn read off a blurred start comes out too small, and `pick` takes up what is lost.
- **Test:** the same fit with his true start. If the turn, `pick` and `third` then come back, the cause is named. A mended reader needs both arms to pass the same rule again before MLB is read.

## The mend to part 1's reader, named, before it is tried (our own plays only)
- **Found** (`truth.py`, `secs.py`): on tag-ups, with his true start, the reader's seconds are the game's within .01 s at every size of turn. With the true start the fit's turn goes .406 to .426 and `third` .131 to .143: half the miss. The other half is on hits: our tosses put a ball that got by the outfielder too late, 0 s off at no turn, +.23 at half, +1.5 at a full one, so the hits' turn isn't his turn.
- **Mend 1, the scatter of where he stood:** each tag-up is read over eight starts round the rule's spot, with the game's own scatter (`BALL.spot.of`, itself sized on MLB). **Mend 2:** on hits the slope by turn is its own free number (`tH`), so the turn comes from tag-ups alone, and `pick` is read where he hardly turns.
- **Price:** larger errors on the turn and `pick`. **Rule unchanged:** `hbf` within two errors on all of the seven, `cF` less `hbf` within two. Zero read again on the eight `hbf` seasons not used to find the cause (603 to 606, 619 to 622). **If it fails, part 1 stops**, and only what passed both times is reported.
- **Told:** all pass, 6 in 10.
**Part 2's control FAILS as set too** (`out/ctl2.txt`): in the air his error reads .346 (.013) for .23 on `hbf`; error and luck free together run apart (.39 and .02). The known differences come back one at a time: error +.304 (.022) for +.283, luck +.19 (.11) for +.36. On the ground all pass. **Suspect, before looking:** the reader's own blur (.75 s, one number for all hits) is larger in the air; what it lacks there goes into his error. The game's own seconds say how large it is, without any fit of his error. One look, one mend, the same control again.
- **Found** (`blur.py`, `hbf` 603-606 and 619-622): the blur itself is the same in the air as on the ground (.71 and .73 s once the tosses' own spread is taken out). What differs is his *start*: 14 of 100 runners in the air went from halfway, waiting to see the ball drop, and the reader gives them only a .31 chance of it. Those are 1.2 s later than the reader thinks. Named thing it lacks: **the runner's error in judging whether it will drop** (`dropJudge`, .14 s: `clock.py` says it leaves it out).
- **The mend:** each toss read both ways, weighed by the chance the game's own rule gives (short by .4 s, error .14). Same control, same rule. **Told:** it helps but isn't enough: error comes to about .30, still over two errors from .23 (6 in 10). **If it fails, no size of his error or the throw's luck is taken from MLB in the air**; what is left is MLB beside ours through the same reader, as shapes, and no candidate from there.

## Both mended controls: FAILED. Parts 1 and 2 stop here
- **Part 1** (`out/ctl1b.txt`): `pick` misses by 3.4 to 4.6 errors every time; on the eight fresh seasons `home` (+.060, 3.4), unseen (+.053, 2.6) and `plate` (+.051, 2.5) miss as well; the turn and `third` come back short or long in the difference. Only what he sees (`clean`) passes everywhere. **`size.py` and `words.py` are not run. No clock number is read from MLB's plays.**
- **Part 2** (`out/ctl2b.txt`): his error .310 (.013) for .23, 6 errors. **`air.py`'s fits are not read.** Left: MLB beside ours in the same bands of the same reader, as shapes only (what is wrong with the seconds is wrong for both), without a size.
- **Part 4: no candidate, as written above.** Seeds 623 to 630 are not played and stay clean.

## Part 3's own control, before MLB
`faults.py` is another fit (one base's tag-ups, one extra at a time), so it gets its own. **Zero:** each extra on our own plays, two sets of eight `hbf` seasons, within two errors of 0 in both. **A known difference:** arm `cD` (`legs` .03 s a ft/s, `one3` +.15 s), 591 to 594, read back within two errors. An extra that fails its zero isn't read on MLB; the raw rows still are. No planted difference for field, depth, across or score: said in the report. **Told:** speed and one out pass both (7 in 10); center, right and across are the likely ones to miss the zero (the scattered starts).

## Part 2, what is still read: shapes (written before it is read)
`shapes.py`: MLB and our sixteen `hbf` seasons in the same bands of the same reader (the first one, as built); tries and outs of 100 tries, MLB less ours, with the error of the made plays; each year; then the row in the air by launch, field, depth and speed, no reader in it. **Told:** in the air MLB tries less than ours nowhere by more than 3 of 100; outs of tries over ours in the two bands under 0 s (by 3 to 5), level above .4 s (6 in 10).
- **Found by looking, not told:** in the air the miss is all in left field (outs 8.5 of 100 tries, ours 2.3; center 2.4 and 2.4; right 1.3 and 1.4). One of twelve splits, so it needs a second leg: each year alone, and left field on balls it wasn't found on (the ground, two out, second to home). **Told:** all three years over ours in the air (7 in 10); on the ground left field is over ours too, but by less (5 in 10).

**Part 3's control PASSES** (`out/ctl3.txt`): speed +.035 (.014) for +.03, one out +.127 (.019) for +.15; zeros hold but for *caught 260 to 300 ft* and *one out, home*: those two aren't read on MLB.

## A chain in place of the joint fit? (the architect's question; our own seasons only, told first)
**Links, each on its own cause, the links before it held at what they read:** 1, second to third: the turn and `third` (nothing else acts there). 2, third to home: `home`, seen, unseen, `plate`, with link 1's turn. 3, two-out hits had with little turn (under .2 on average): `pick` alone. The reader is the one mended for the scattered starts; no new mend. Same rule, two errors, on `hbf` twice and `cF`; each link's error is its own only.
**Told:** link 1 passes (6 in 10), link 2 passes (5 in 10), link 3 passes (6 in 10); all three at once 1 in 4. This reads no MLB row.
