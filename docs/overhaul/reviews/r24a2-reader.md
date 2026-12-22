# R2.4a re-run (3.4b): second reader

**Verdict: not ready.** Gate 8 compares two different measures, the hanger rule for gate 6 is a lottery, and the manager's rule is misstated. 3 blockers, 5 fixes, 3 notes.

*Measured here* = scratch copy outside git: head seeds 104-112, candidate (point E) 104-106, the packet's own `season.js`/`reads.py` with each unit's mean rpm added.

**The four gates:** 3 is a fair fix (tighten, 4). 6 is a loosening, and unreliable both ways (2). 8 is rightly added but mis-measured (1). 9 is a real guard with a loose, one-sided width (5). Charter 5.8 allows a re-run on unread seeds because the first rule was unchecked; it does not license easier lines.

1. **Blocker: gate 8 is not the MLB measure.** MLB is whiff points per SD of the pitch's **rpm**. `read.py` reads the engine per SD of the **Spin rating**; the two correlate 0.66 (*measured here*; `spinLoad`).

| FF, seeds 104-106 | per SD rating | per SD rpm |
|---|---|---|
| head | 1.04 | **0.79** |
| E | 0.33 | **0.20** |

MLB: 0.93 [0.72, 1.23]. So 420's engine column is on the wrong scale, and a build reading 0.72 on the rating would have about 0.5 on rpm.
**Change:** "8: per SD of the unit's mean rpm (velocity, arm angle held), inside [0.72, 1.23]; `season.js` writes `rpm`. 8b: with ivb and hb also held, inside MLB's [0.04, 0.52]" (head 0.06, E -0.22; stops the whole effect going through either movement or the unseen link). Widen `spinPlay.FF` to 0-0.05: *hypothesis*, from V1/V4, that 0.93 on rpm needs about 0.03, the present ceiling. Print the paired Spin worth, which may pass the head's. (Alternative for the architect: put the link on the pitch's rpm residual instead of the rating.)

2. **Blocker: gate 6's hanger clause.** CH head: 2.31, seed SD 0.37, so SE 0.15 over six; limit 2.359.
- Whether CH is judged depends on the judge seeds' head mean. Above 2.359 (about 37 %) it is "head outside" under `gates.py`, and **any** CH value passes. Below 2.21 (about 26 %) there is no exception, and a build near 2.45-2.50 likely fails.
- "Paired" is not paired: CH build less head was +1.04, +0.09, -0.94 (*measured here*). "2 of its SEs" is then 0.4-0.8 and never binds; only the 0.15 cap does.
- The build may really be higher: 418's near-identical points read 2.50 over 12 seasons against 2.31.
- FC (head 1.28, limit 1.221) can also flip into or out of judgment.

**Change:** fix the rows and limits now from head 104-112: all, FF, SI, SL, CU, FS inside MLB's interval; FC not judged; **CH: build at most 2.51 and build less head (same seeds) at most +0.20**, both on 12 seeds (113-124, build and head; first check 119-124 are unused). No row's status may depend on a judge-seed head value. Say how the reach check on 104-106 reads this.

3. **Blocker: the manager's rule contradicts its test.** The test asserts "about as often": |good - base| < 0.03. On the candidate, base SL 0.199, Mastery-75 SL 0.231: **more** often, by 0.032 (*measured here*). "At least as often" already holds in the code, yet the test fails and may not be changed, and no mechanism is named. The cause (seam draw or refilled own draws entering `moveExpect`, so `usePull`) is a *hypothesis*.
**Change:** quote the rule as the test has it, and say which way out: (a) the CPU mix's `moveExpect` leaves out the seam part (then re-read the mix), or (b) the 0.03 is a fixture-id artefact: average over several ids, listed as a test change.

4. **Fix: gate 3 means.** Same-pitcher differences were at most 0.07 in over A-H, so 0.2 no longer binds. **Change:** 0.10 in; and, because this read no longer sees who is counted, add "each type's share of pitches within 0.5 points of the head's" (E: within 0.25).

5. **Fix: gate 9.** 1.0 comes from neither MLB nor drift, and allows -0.79. **Change:** "inside [-0.10, 1.21]" (MLB's low end to 0.21 + 1.0), labelled Claude's default. E 0.70 passes; head 2.58 fails.

6. **Fix: undefined levers.** Write: `f`: `TYPE.FF.usualSd` = f x [0.3, 0.8]. Changeup: `TYPE.CH.usualSd` = g x [0.5, 0], g 0 to 1. `spinPlay`: z = (Spin - 50)/12.2, FF only, level taken by `playC.FF`; `tweak.js` must apply it. "k": `seamPlay` FF 0 to 0.15, SL -0.15 to 0.

7. **Fix: the noise factor.** *Measured here*, without gate 3's means and with 8 (rpm) and 9: factor **1.30** (driven by gate 3's SI ivb SD), so the 1.5 stop should not fire. Say whether MLB's intervals (1, 4, 8) widen by it; 8 alone never left its band, so keep it unwidened.

8. **Fix: reach stop.** "1 to 6" includes the ladders. Name which parts run on 104-106 (as `fork.md`: not the ladders), and that gate 5 means worth plus all seven directions.

9. **Note: gates 5 and `play.FF`.** V1 (play .08) read Mastery's worth 0.548 against the head's 0.453 (+21 %, two seeds): the top of .05-.10 likely fails gate 5.

10. **Note: 420's ride interval** reads [0.74, 1.07]; the gate's is [0.75, 1.12] (`out/mlb.txt`). Gate on the latter.

11. **Note: side effects.** R2.4b must refit SL's `mIn`, `play`, `playC`, `seamPlay` when sweepers leave it. R2.4e: a rating-based `spinPlay` won't respond to a per-pitch rpm adjustment.

## Second read: 3.4d

**Verdict: go, after writing edits 1 and 2 into `fork2.md`.** No blocker.

**The formula is right** (*read*): `breakOf` scales `qr + fade` = Mastery's steps by `mk - 1` about `mid`, as `sys.js` does; the fade cancels. Left out: the seam part and refilled own draws (mean zero over draws, not in any one set of ids), the CPU mix's selection on those draws, and park air (negligible).

**It passes elsewhere** (*measured*: `sys.js`, new `mMid`, my head seasons): by pitches thrown, at most 0.028 in on 107-112 (triples: 0.047).

1. **Fix: the 0.05 line cannot see other shifts.** It recomputes only `mk` and `mid`, and `mMid` was set by the same formula. A changed norm, quality line, constant or sign passes it; only the 0.30 in check remains. **Change:** add "both sides also played with own draws zeroed (`residOf` all 0, efficiency at the median) on 113-118: same pitcher and type, weighted by the head's pitches, each axis within 0.05 in". If it reads high from scatter noise, report that; don't widen it.

2. **Fix: "salt" is undefined.** 423 lists break, spin, efficiency, release, timing and Game Calling; the P2s copies salted `residOf` (per `season.js`'s comment). **Change:** "`residOf` only, prefix = the seed; `season.js` runs with `SALT` = that seed on both sides", or its seam read takes the wrong draws and gate 4 is garbage. Say whether gate 5's replays are salted.

3. **Note: `mMid`.** Only `breakOf` reads `mid`, so nothing else breaks. It moves mean breaks by up to 0.2 in; the one `playC` refit covers level. Update `tune.js`'s "every pitch type" comment.

4. **Note: the limits under salt.** Head CH read 2.31 on all three draw sets; builds 2.21, 2.41, 2.37. CH's 2.51 holds. The thin line is SL's seam: -1.06, -1.12, -1.12 against -1.13. A real risk at the judge; leave it.

5. **Note:** the reach check reads the formula line on 104-106, where it is zero by construction. It is no evidence there.

## Third read: 3.4e

**Verdict: go after edits** (1-4). As planned, the run will probably stop below 80 % (finding 3): no strike, but know it going in.

1. **Fix: `h` is wired wrongly unless added, and has little reach.** The split is generic in `pitch.js`, but `build.patch` gives CH no `usualSd`: lowering `moveSd` alone also scales the usual changeup. With `usualSd: [0.5, 0]` added (*measured here*, 12 spent seeds, unsalted): hanger 2.31 at h 1, 2.34 at h 0.5, difference **+0.03 ± 0.20**. No quarter drop. The hang also costs through `bite`, `fool` (surprise, chase) and the read, all on `pitch.move`; at 2 in, `moveSd` is only about 5 % of spread. **Change:** drop `h`. CH needs none: with build about head (428, fitting seasons) it passes about 9 in 10 (*estimate*).

2. **Fix: 3a/3b band.** A widening, but 5.8 allows it: the noise check never covered these lines. Only noisy lines move (FS ivb to about 0.12). **Change:** "cap 0.15 in; 3b uses 3a's standard error per line; all 14 bands written in `fork3.md` before the judge; 3b's rest stays 0.05". The fitting-league 3a mean is zero by construction after item 3 of the plan: not evidence.

3. **Fix: gates 8/8b/9 limit the chance to about 0.7** (*hypothesis*: slopes from 420 and 422, SE 0.09 from 428). `spinPlay` moves 8 and 8b alike, about 0.04 per 0.001. Only `f` separates them, about +0.03 on 8 per 0.1, and it raises 9 about 0.15. At 21-season means (8 0.83, 8b 0.46), no setting is more than about 1.2 SE from both edges; at f .30, 9 reads about 1.18 of 1.21. `spinPlay` 0.006 fails gate 8. **Change:** compute the share at `build.patch`'s point first, before any fitting round, and report 8, 8b, 9 jointly. Don't move the 80 % after seeing it.

4. **Fix: the 80 % check is undefined where it matters.** **Change:** "Each round's final point is played on all 21 salted seasons, both sides. Each of 10,000 trials first resamples the 21 seasons (the fitted mean's own error), then draws six (twelve for CH) **with replacement**; the same seeds for build and head. Pooled statistics are recomputed on each set's units, not averaged by season. Bands are fixed beforehand. 3b is included (zeroed runs on 21)." Without replacement, 12 of 21 understates CH's error by about a third. Drop "with each season left out": undefined.

5. **Note: 125-136.** No earlier use found (grep of `state.md`, `docs/`, `tools/lib/audit/`); only 3.4e names them.

6. **Note:** 107-112 are now fitting seeds. Write that the factor stays 1.1 and isn't recomputed.

## Fourth read: 3.4g

**Verdict: go after edit 1** (the judge has no tool that applies 3.4g); 2-3 are wording. All *read* from code; nothing replayed.

1. **Blocker: write the bands and the judge script first.** Neither tool fits. `gates.py` holds 3a/3b at a flat 0.05 (FS needs 0.140), has no gate 10 or CH 2.51 line, recomputes 2, 3-SD and 3c from the judged seasons, and scales the BB %, whiff % and BABIP bands by `sqrt(6/n)`, **halving them** at 24. `chance.py`'s `judge()` has the right lines, but works out its standard errors from whatever seasons it is given, and reads CH on 6 + 6. **Change:** print every band as a number from round 2's 104-124 run into `fork4.md` (gate 2's per type, 3-SD's in %, 3c's in inches); the judge script loads them, reads CH on all 24, and doesn't rescale. Commit before seed 125.

2. **Fix: drop "the wider of the fixed width and 24-season standard errors".** 24-season errors are about half of six's, so the clause never binds; 3c invites a narrower misreading. The widths are unchanged and no line is looser; none is narrower either. Keep gate 5 on `r24a-125` to `-130`.

3. **Note: the 87 %** is computed rightly: 21 resampled, then 24 with replacement, widths held, CH on the same 24. Optimistic as said.

**`spinRide` is sound.** More spin gives more ride; `sr²` comes out of the vertical own draw; `breakOf`, both hooks (`moveOwn`), `moveExpect` and the card all carry it; other types have `sr` = 0.

**Could an off build pass? Yes. Weakest: gate 9**, [-0.10, 1.21] against MLB's 0.21 [-0.10, 0.50]: the build's 1.08, five times MLB's, passes about surely on 24. Next: gate 2's "no farther than the head" (FS could read 11 against 8.68) and 3a's FS ride (a real 0.12 in passes). Don't change them now; say so in the report.

**125-148 are unused** (grep: only the plan and `fork3.md` name them as a judge; 125-136 unread).
