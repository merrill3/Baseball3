# R2.4a, on to the judge: what changes in `fork.md`, written before any new number

`phase2-r24.md` 3.4d with its additions (`state.md` 423; the second reader's second read). Still **try 1 of 2**. Everything in `fork.md` stands
except the lines here. No gate or band changes after this file is committed. **(D)**: a detail this file settles (Claude's default).

## 1. The build
Point P2 (`candidate.patch`: `mIn.FF` 0, f .15, `play.FF` .07, `spinPlay.FF` .016, `seamPlay` FF .018 / SL -.028, g 1) with
**`MOVE.mMid` centred on the pitches thrown:** FF -0.097, SI -0.012, FC -0.203, SL -0.037, CU -0.245, CH -0.059, FS -0.142 (each type's mean Mastery z
by pitches thrown at the head on 104-106, `r24arch/spinworth/sys.js`).

**One last fitting round, once,** on 104-106 over the three sets of own draws of 422 (`-`, `salt1-`, `salt2-`): `seamPlay.SL` (-0.15 to 0), `spinPlay.FF`
(0 to 0.05) and `playC`, toward the middle of their lines. Nothing else moves. **(D)** The values are set from P2's nine seasons before the new
point is played; playing it is the reach check itself. There is no second look.

## 2. Own draws: the salt
Own draws come from ids that repeat in every league. Every season of the **noise check (107-112) and the judge (113-124)** runs on a copy whose
`residOf`, and nothing else, puts a prefix before the id: **(D)** the seed and a dash (`113-`), the same on the head and the build; `season.js`
gets it as `SALT` for its seam read. Gate 5's replays, the tests, the ladders and the drift check are not salted.

## 3. Gate 3's mean line, replaced by three lines (the SD and pitch-share lines stand)
- **3a, the build's own shift:** Mastery's part of each type's break, build less head, from the formulas (`sys.js`'s), weighted by the pitches the head
  throws: at most **0.05 in** on each axis, on 113-118.
- **3b, own draws zeroed:** head and build also played with `residOf` all 0 (efficiency at the median) on 113-118; the same pitcher and type,
  weighted by the head's pitches: each axis within **0.05 in**. If scatter noise makes it read high, that is said; it isn't widened.
- **3c, as played** (a check on bugs): the mean over all pitches thrown, build less head, within **0.30 in or 2 standard errors**, whichever is
  wider. **(D)** The error: 1,000 bootstrap draws over pitchers (seed + id), the same pitchers drawn on both sides. Mean and error printed for every line.

## 4. The reach check, once more, on 104-106
The new point must pass `fork.md` section 5's lines on **each of the three sets of own draws** (each set's build against the same set's head):
gates 1, 2, 3 (SD, share, 3a, 3c), 4, 6 (league lines, hanger rows but FC and CH, which are printed), 8, 8b, 9. Once, not per set: gate 3b (zeroed
draws), gate 5's worth (three samples) and seven directions. 3a is zero by construction here and proves nothing. All pass -> the
build. Any miss -> the reach stop, no `js/` change, no strike.

## 5. The noise check
As `fork.md` section 6, on salted seasons. 3a, 3b and 3c are left out of it, as gate 3's means were; MLB's intervals never widen; a factor over 1.5 stops it.

## 6. The judge
113-118 salted, build and head, once, no refit; CH's hanger row on 113-124; gate 5 on the six samples `r24a-113` to `r24a-118`. All of `fork.md` section
4 with the lines above. **The fork is `fork.md` section 7's:** all pass -> ship on the branch; any miss -> try 1 used, `js/` back at the head, each miss explained.

## 7. The architect's ruling on 3b, and one line more (`state.md` 425; written before the build and before any seed from 107 on)
- **3b's weights are the normal head's pitches** (on the judge: the salted head's, 113-118), as 3a's: `fork.md` section 4 defines "head". No band moves. By it the
  reach check of 424 passed (the splitter's ride -0.017 in; all 14 lines inside).
- **Added, 3b's rest:** the zeroed-draws difference less the formula's part under the same weights (`zero.js`) is within **0.05 in** on every line too.
- **No refit:** the build is `candidate2.patch` as it is.
- For the rest of this packet, a wording with two readings: the one the committed definitions support, both printed; if they don't decide it, the
  stricter one counts and is said.

## 8. The noise factor and its bands (`state.md` 427; written before any judge seed)
The noise rule uses each line's measured paired noise (`out/paired.txt`), so the common factor is **1.1** (`out/exact.txt`). `gates.py` runs with `FACTOR=1.1`:
- **2, spread:** 1.1 x the wider of 15 % of MLB's SD and 2 standard errors of the difference.
- **3, SD of break:** within **5.5 %** of the head's, or 2.2 standard errors of the difference (said when used).
- **6, the league:** runs **4.285 to 4.615**, HR **1.040 to 1.240**, K % **21.785 to 23.215**; build less head on six seeds: BB % **0.3025**, whiff % **0.9848**,
  BABIP **0.0057**.
- **Not widened:** MLB's intervals (1, 4, 8, 8b, 9, the hanger rows with CH's 2.51), 3a, 3b and its rest, 3c, the pitch shares, gate 5, the ladders, time.
- **(D)** Gate 5's six samples are not salted (section 2). Spin's and efficiency's worths are read on the same six, not gated.
- The judged code is `build.patch`; the salted copies differ from it in `residOf`'s two salt lines only.
