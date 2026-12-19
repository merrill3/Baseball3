# The pinned base kit for the head 709832db (R2.3x2, `state.md` 379; routine T3)

**The head:** r6 (errors) + j3b3 on `claude/optimistic-rubin-5osy34` at `50d17df` (js/ as `fafc2d8`); `node tools/gametest.js 1000 7` checksum **709832db**, `test.js` all 324 passed.
**The seeds:** 58–63, never fitted or judged (charter 5.13; none appears as a used seed in `state.md` or `tools/lib/audit/`; `r23j3m/run.js` records "seeds 58+ are untouched"). **Cache:** `audit-cache-v2` (hashes verified, 2,141,219 rows). Machine: a 4-core cloud container, jobs three at a time, so the season times (about 47–52 s) are loaded times.

## What is here (every file is a run of the head, made once)
| Files | What | Made by |
|---|---|---|
| `bat-s58..s63.json/.txt` | batter ladders, `--links=both`, two seasons from each seed | `batladder.js --links=both --seed=S --json` |
| `pitch-s58..s63.json/.txt` | pitch ladders, one season | `pitchladder.js --seed=S --json` |
| `season-s58..s63.json/.txt` | six seasons, the league line | `seasontest.js --seed=S --json` |
| `ledger-s58-n3.json/.txt` | the run ledger on an engine cache of three seasons (seeds 58, 59, 60) against cache v2: the **pooled ref**. **Re-made in R2.4t (`state.md` 384) on the fixed exporter** (it replays wp/pb/bk/poe/sbe: the score columns now read 4.472 against transitions 4.529; the running row 0.138 against MLB's 0.123) | `r23i/ledgers.sh` job `58:3` |
| `ledger-s58..s63-n1.json/.txt` | the ledger, one season a seed (the ledger base's spread); re-made in R2.4t | `ledgers.sh` jobs `S:1` |
| `ledger-pre-fix/` | x2's ledgers from the old exporter (history; the between-pitch runs were missing) | `ledgers.sh`, R2.3x2 |
| `reshuffle/` | R2.4t's two reshuffle runs on seeds 64–66 and 67–69 (ladders on 64 and 67, six seasons, ledgers `64:3`, `67:3`; `run-*.json`) and `reshuffle.txt` (the tables) | `driftcheck.js make` / `reshuffle` |
| `league/` | per seed: `mS.json` (`r23r6/measure.js`: errors, earned share, SB), `bS.json` (`r23j3b2/measure.js`: GIDP, doubles, triples, K %); `mlb.json` MLB's on cache v2 by year | `r23x2/league.sh` |
| `league-summary.md/.json` | the six seeds' league line against MLB and seeds 1–3 | `r23x2/summary.js` |
| `seeds1-3/` | the head on the old base's seeds (ladders seed 1, seasons 1–3, ledger 1:3) and its drift check against `base-r23.json` (`drift-vs-r23.txt/.json`) | `r23x2/head13.sh` |

The ladders and the league line here are unchanged by R2.4t (the fixed exporter gave the same ladder values on seed 58). The base itself is `../base-r24.json`: ladders on all six seeds (reference seed **58**, band 4.7 × the range: the 7 × of base-r23's three seeds, scaled by the expected range of six samples against three, 2.53 / 1.69), the league line on all six (band 3.5 × SD × sqrt(2/3), the mean of **run seeds 58, 59, 60** compared), the ledger one season a seed (band **7** × SD × sqrt(2/3) since R2.4t, was 4), floors as base-r23's (4 %, 0.001). `driftcheck.js` of the kit's own reference run against it reads 0 moves (the self-check).

## How a packet reuses it
- **The before:** read these files instead of re-running the engine. A packet that only needs "the head's value" takes it from `season-sN.json` (`.line`), the ladders' JSON or `league/`. Nothing here depends on the packet's branch; stale the moment `js/` changes play (a new checksum from `gametest.js 1000 7`): then the architect (or a packet like x2) makes a new kit.
- **The after, for `driftcheck.js`:** run the packet's engine on the **base's own seeds**, then compare:
  ```
  node tools/batladder.js --links=both --seed=58 --json=bat.json      # ladders on the reference seed
  node tools/pitchladder.js --seed=58 --json=pitch.json
  for s in 58 59 60; do node tools/seasontest.js --seed=$s --json=season-s$s.json; done
  node tools/audit.js engine-cache --seasons=3 --seed=58 --out=EC && node tools/runledger.js --mlb=$CACHE_V2 --engine=EC --json=ledger.json
  node tools/driftcheck.js tools/lib/audit/drift/base-r24.json --bat=bat.json --pitch=pitch.json \
    --season=season-s58.json,season-s59.json,season-s60.json --ledger=ledger.json --ledger-seeds=58,59,60 [--named-file=...] [--skip-time]
  ```
  (`--ledger-seeds=58,59,60` is needed: without it the run ledger reads as seeds 1–3 and is not compared.) These seeds are the base's, so they are **not** fresh for a judge: a packet's own judge seeds must be others (charter 5.13).
- **The noise check:** the spread of the six seeds' values (`league/`, `season-s*.json`, `league-summary.json`) is the head's seed-to-seed noise on seeds nobody fitted; use it for a pre-set rule's band (spread only, charter 5.6).
- **Season times:** `league.seconds` is the machine's; compare on the same machine or pass `--skip-time`.
