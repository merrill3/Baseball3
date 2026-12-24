# Step 4b's second reader

*An independent review, its own session; Opus medium; branch `claude/r24-04b-reader`; report `state.md` **476b**. Nothing in `js/` changes. The builder's trial is 476, the architect's rulings 476a, the brief `04b-strikes.md`. Your job is to find what is wrong, not to confirm it. The owner's word: accuracy over speed.*

## Answer first: READY, READY WITH CHANGES or NOT READY

## 1. MLB's numbers, from the raw data, without the step's scripts
- Zone % in each of the 12 counts, 2021 to 2026, from the cache, in your own code. Compare with `r24-04b/out/mlb.json`. Is leaving 2026 out right, and is 2024-25 for ten counts and 2021-25 for two right?
- **Is it like for like?** MLB's zone is each batter's; the engine's is one fixed box (0.83 ft each side, 1.6 to 3.5 ft) said to hold the ball already. Check that claim in the engine and say how many points of zone % a wrong definition would cost. This is the step's biggest risk: every target rests on it.
- MLB's first-pitch strike %, walk % (with and without intentional walks: 8.20, 8.30 and 8.49 all stand in our files; say which is what) and strikeout %.

## 2. The trial, again
- Replay two of the stored seasons and compare. Then **seeds 122 to 127**, head and build, which this build hasn't seen: every season line of the rule.
- Count zone % by count from the pitches yourself, not with `rule/count.js`.
- The patch changes only the 12 numbers: check.

## 3. The three rulings of 476a: attack them
Each was made after a miss was seen and moves toward passing. For each: is the reason true, does a bad build now get in (today's engine, half-way, the level right but the counts wrong), and what would you do instead? For the old test: do four pooled draws at the same bar still fail an engine whose starters are pulled too quickly after runs?

## 4. What the step may break
- Whose strikes change: by pitch type, by Command (sharp and wild pitchers), by Aim. Does Command still earn what it did?
- Walks 8.43 to 8.23: which counts do it? (The builder's reason is a hypothesis.)
- 476's nine ladder checks that go pass to miss: noise of one seed, or the build? Two more seeds on those nine only.

## 5. Rehearse the judge
In a throwaway clone with two spent seeds standing in for judge seeds: does the order run to a verdict? Every script the rule names exists and runs.

**Never play 209 to 232, 79 to 90 or 97 to 99.** Commit and push after each part. Label causes measured or hypothesis. No model names in pushed files. Heading `## 476b. DRAFT ...` until finished.
