# R2.4bm, question 1: every place in `js/` that holds or assumes a pitch type

Head 709832db. **SL fitted on:** *SL alone* · *pooled* (sweepers, and slurves, inside SL) · *engine* (an engine-made or design number, no MLB
population) · *not known*. "New ST" says what a missing ST entry does today.

## A. Per-type tables (ST needs its own entry)

| Where | Number | SL fitted on | Proof | New ST with no entry |
|---|---|---|---|---|
| `data.js:22` name, code | the pitch list | – | – | `game.js:75` refuses the pitcher |
| `data.js:22` `v: 0.915` | speed against the fastball | SL alone (matches) | L1's SL median 86.39 / FF 94.39 = 0.915; the script that first wrote it: not known | crash (`pitch.js:116`) |
| `data.js:22` `hx: 6, vz: 1` | what a hitter who reads it expects (`pitch.js:257, 511, 515`) | not known | a design number | crash |
| `tune.js:419` `devMean` 2.789 | mean break off the pitcher's usual, the read | engine | R2.3j3 runs | **falls back to 0: far more unread** |
| `tune.js:472` `model` (v, h, s, sd) | movement and residual SDs | **SL alone** | P2, re-run on v2 gives the engine's numbers | `norm` all 0, unit 1 (`tune.js:531`) |
| `tune.js:477` `at.speed` 86.39 | the norm's speed | SL alone | L1 (n 516) | norm undefined |
| `tune.js:478` `stepsSd` 1.182 | Mastery steps' SD | engine | generated leagues | `\|\| 1` |
| `tune.js:479` `eff` 0.313 | median active spin | **SL alone** | `breakscatter.js` 2025 median 31.3 | 0 |
| `tune.js:481` `bridge.type` 0.957 | Mastery's ladder size | SL alone | old grade step on MLB's "slider 20.0 to 47.5" = the leaderboard's SL rows alone, 2024-26, p5 / p95 (`mlb.py`, list below) | 1 |
| `tune.js:483` `speedSd` 1.5 | own speed spread | SL alone | L1's SL p5-p95 81.4-89.8 | none |
| `tune.js:491` `effP` | efficiency percentiles | **SL alone** | `breakscatter.js` 2025, exact | 0 |
| `tune.js:494` `effLink` | break per point of active spin | **SL alone** | the same, exact ([0.051, -0.111]) | [0, 0] |
| `tune.js:496` `scatter` (v 2.416, h 2.085, r 0.207, k 0.204) | each throw's own break | **SL alone** | `breakscatter.js` 2025 (MLB 2.451 / 2.116) less the engine's own spread; k = sdLog x sqrt(rPartial) | no scatter |
| `tune.js:511` `scType` 0.13 | how much of the scatter the hooks read | SL alone | fitted to `breakscatter.js`'s SL hanger 0.33 (R2.3s1 / s3) | 1 |
| `tune.js:512` `spinType` | – (SL not listed) | – | – | 1 |
| `tune.js:683` `TYPE.SL.miss` 33.8 | put-away tie-break only | **SL alone**, although `tune.js:635` says "with sweepers" | leaderboard 2024 SL rows mean 33.77 (pooled 33.0) | crash |
| `tune.js:683` `reach` 1.01 | contact on swings | **pooled** | R2.3s1/s2: `r23s1/mlb.js` folds ST and SV into SL | crash |
| `tune.js:683` `bite 0.64, surprise 0.15, lift 0, chase 2.3, breaking, moveSd [0.5, 0]` | whiff, launch angle, chase | not known (engine fits of Sessions 12-13, 30) | tune.js comments | crash (`pitch.js:248, 351, 448, 487, 527`) |
| `tune.js:1296` `use.SL` 1.6 | the CPU's mix | **pooled** | `tune.js:1291`: MLB 2024's mix, "sweepers and slurves with sliders" | 1 |
| `tune.js:1338` `zoneType.SL` -0.135 | zone targets | not known (one value for the four breaking / off-speed types) | "MLB 2024 zone %" | 0 |
| `tune.js:1385` `low.SL` 0.7 | targets kept low | not known | a design number | `r.chance(undefined)`: never low |
| `players.js:118-119` `second`, `rest` SL | who throws one | not known ("MLB's usage"; most likely pooled) | `players.js:115` comment | never drawn |
| `overall.js:149` `ARSENAL.types.SL` 0.781 | the type's value in the Overall | engine (replays) | `tools/overall.js --part=arsenal` | `\|\| 0` |

## B. Groups and lists (ST must join, or is rightly left out)
- `overall.js:150` `groups.breaking: ['SL','CU']`: add ST, or a sweeper counts in no group. `overall.js:265` and `tools/overall.js` build a fixed
  five-pitch arsenal for the grade scale (no change).
- `manager.js:59`, `overall.js:187` (fastball sets), `tune.js:901` `SWING.vaa.types` (FF SI FC): rightly without ST.
- `pitch.js:260` approach-angle term: fastballs only.
- `players.js:81` `masterySd {CU}`, `:120` `lefty {CH}`, `chGap` (`:85`, `:337`): per-type leans; ST none unless question 3 says so.

## C. Code that reads a type by name or falls back
- Crashes without an entry: `TYPE[type]` (`pitch.js:248, 351, 448, 487, 527`; `ratings.js:354`), `data.PITCH[type]` (`pitch.js:254, 509`).
- Silent fallbacks (play wrong, no error): `devMean` 0, `use` 1, `zoneType` 0, `low` never, `MOVE.model` none (no movement at all), `eff` 0,
  `effP` none, `effLink` 0, `scatter` none, `speedSd` none, `bridge` 1, `stepsSd` 1, `scType` 1, `ARSENAL.types` 0.
- `ratings.js:188-206, 300-325`: arsenal loops over `player.pitches`, no list of types. `residOf` draws from id and type code (ST gets its
  own draws without touching SL's).

## D. Names shown, pages and saves
- `pitchcard.js:57-84`: name from `data.js`; the league mark from `MOVE.model` and `at.speed`; usage from `CPU.use`.
- `library.js:649, 687`: names from `data.PITCHES` (arsenal list, location grid). `season.js:248` `S.loc` keys by code: no list.
- **`css/library-pages.css:157-158`: one color per code; ST needs one** (the look; not in `js/`, listed because the player sees it).
- `reference.js:106` "more sweep on a slider"; `:119-121` the arsenal entry's "Slider whiff % (MLB's)" ladder (SL alone already).
- Saves: no type list; `save.js` needs no step. An old save keeps its arsenals (no sweepers until new players are drawn). Claude's default for
  3.7: no conversion.
- `game.js:34` `TYPES` and `box.js` `'FC'` are game types and fielder's choice, not pitches.

## E. Outside `js/` (tools the ship packet will touch)
`tools/genleague.js:95`, `ratingstats.js`, `plate.js`, `worth.js`, `contact.js`, `overall.js` (fixed seven-type lists), `lib/testteams.js`,
`lib/bridge.js`, `breakscatter.js` (`ENGINE` leaves ST out of the halves and hanger reads), `r23s1/mlb.js` (folds ST into SL).
