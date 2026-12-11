# A5 · The engine's own cache
Packet A5 · built 2026-12-11 · commit 64f73e9 · manifest sha256:c7b24c0d4d0e… · seed 7 · runtime 94 s for 2 season(s) (seasontest.js 38 s)

**Answer.** Parity holds. For seed 7 the engine cache gives the league 4.29 runs a team-game, K 22.3 % and BB 8.3 %; `node tools/seasontest.js --seed=7` prints runs 4.29 and its saved season gives K 22.3 %, BB 8.3 %. The totals are equal (cache: 2430 games, 20857 runs, 183943 PA, 40986 K, 15334 BB; seasontest.js: 2430, 20857, 183943, 40986, 15334). Every season against its own lines in the exporting process: 2027 (seed 7, 4.29 runs, K 22.3 %, BB 8.3 %) equal; 2028 (seed 8, 4.29 runs, K 22.7 %, BB 8.4 %) equal. The log's own consistency checks (runners on base, outs, a PA right after its pitch): 0, 0 problems by season. One season exports in 46.8 s (the budget is 2 minutes): 710643 pitches.

| Gate | Rule | 2027 | Verdict |
|---|---|---|---|
| A5-parity | games, runs, PA, K and BB totals equal; the printed runs a team-game equal | equal | pass |

**2026 (H4).** A5-parity: none (engine check); engine 2028 also equal.

| Key number | Engine cache | seasontest.js / MLB | Note |
|---|---|---|---|
| runs a team-game | 4.29 | 4.29 | seasontest.js's league line |
| K % | 22.3 | 22.3 | seasontest.js's saved season (it prints no K %) |
| BB % | 8.3 | 8.3 | the same |
| whiffs per swing | 24.8 % | about 24–25 % (A3's smoke days) | engine now |
| heart share | 27.3 % | 27.6 % | real.attack, 12 days |
| shadowIn share | 22.6 % | 22.7 % | real.attack, 12 days |
| shadowOut share | 19.8 % | 19.9 % | real.attack, 12 days |
| chase share | 23.5 % | 21.8 % | real.attack, 12 days |
| waste share | 6.8 % | 8 % | real.attack, 12 days |

**The columns the engine fills** (49 of 81). From the log: `game_pk` `game_date` `at_bat_number` `pitch_number` `inning` `inning_topbot` `batter` `pitcher` `stand` `p_throws` `balls` `strikes` `outs_when_up` `on_1b` `on_2b` `on_3b` `pitch_type` `release_speed` `plate_x` `plate_z` `sz_top` `sz_bot` `description` `type` `bb_type` `events` `launch_speed` `launch_angle` `bat_speed` `n_thruorder_pitcher` `n_priorpa_thisgame_player_at_bat` `pitcher_days_since_prev_game` `batter_days_since_prev_game` `home_team` `age_pit` `age_bat`. Derived as the MLB cache derives them: `zone` `count` `swing` `whiff` `contact` `foul` `inplay` `bunt` `pc`. Engine-only, after them: `bat_score` `post_bat_score` `spray` `timing` (the batting side's score before and after the pitch, the spray angle in degrees with plus toward right field, the swing's timing in ms). Always blank (MLB-only): `effective_speed` `release_extension` `release_pos_x` `release_pos_z` `arm_angle` `release_spin_rate` `spin_axis` `pfx_x` `pfx_z` `vx0` `vy0` `vz0` `ax` `ay` `az` `hc_x` `hc_y` `estimated_woba_using_speedangle` `woba_value` `woba_denom` `delta_run_exp` `swing_length` `miss_distance` `attack_angle` `attack_direction` `swing_path_tilt` `intercept_ball_minus_batter_pos_x_inches` `intercept_ball_minus_batter_pos_y_inches` `ivb` `hb` `vaa` `haa`. Each season's players (ratings, tendencies, hands, ages, positions; names dropped) are in `ECACHE/players-YYYY.json` for the packets that join ratings (E2).

**What it changes in Phase 2.** Nothing directly: every later packet can run with `--engine=$ECACHE` and report "engine now" from the same columns, and Phase 2's Layer 3 re-exports the new engine the same way.

**Claude's defaults (A5).**
- Season k is a new league from seed S + k (or "S:k" when S is not a number), so season k is exactly `seasontest.js --seed=S+k`; it is dated in year 2027 + k (B3.calendar's dates), so seasons never share a month file. `game_pk` is year × 10000 + the game's order of play.
- The wrapper captures games B3.season plays with type 'regular' (the schedule and any tiebreakers, which seasontest.js also counts); no postseason games are played by `B3.season.sim`.
- Player IDs are the engine's without the "p" (p524 → 524). A switch-hitter's `stand` is the side opposite the pitcher's hand.
- Results map to Statcast descriptions B ball, C called_strike, S swinging_strike, F foul, X hit_into_play, H hit_by_pitch (`type` B, S or X; hit batters B); PA results to events (K strikeout, BB walk, HBP hit_by_pitch, 1B–HR, GO/FO/LO/PO field_out, DP grounded_into_double_play on a grounder else double_play, FC fielders_choice_out or fielders_choice, E field_error, SF sac_fly), on the PA's last pitch; batted-ball types ground/line/fly/popup to Statcast's.
- `sz_top`, `sz_bot` are the engine's zone (B3.data.ZONE, which includes the ball's radius) less the ball's radius, so the cache's attack zones use the engine's own in-zone edge.
- `n_thruorder_pitcher` is 1 + the batter's finished PAs against this pitcher in the game (the engine's familiarity count); `at_bat_number` counts PAs, a PA cut off by a third out on the bases ending at the half. Days since the previous game count from the last game the player batted (or pitched) in.
- The packet asks for a JSON and a brief (packets' rule 5), so A5 writes `tools/lib/audit/out/A5.json` too; its one gate is the parity check.

**Caveats.**
- seasontest.js prints the league's runs but not K % or BB %; those come from the season it saves with `--save` (run here as its own process), summed over every batter's line as B3.stats.constants sums them.
- Fouls carry exit speed and, on the engine's tracked fouls, launch angle; Statcast's search leaves most fouls blank, so readers should take launch angle from balls in play only.
- `bat_speed` is on every swing (whiffs and fouls included); Savant's is on competitive swings only.
- Every pitch's location is exact, so no pitch lacks a zone (MLB's cache has 0.2 % blank).
- Engine now, not this packet's job: the engine throws more chase-zone pitches (23.5 %) and fewer waste pitches (6.8 %) than real.attack (21.8 %, 8 %); P4 reads this.
- Size: `tools/lib/audit/engine.js` is about 200 lines and `tools/audit.js` grew by about 150, most of it this brief's text; within the packets' budget by logic, past it with the prose (as A3).
- This branch starts from A3's (`claude/amazing-edison-wkjxu7`), which lacks main's later docs-only commit (backlog item 9, docs version 227); nothing here touches those docs.
- The cache this brief was built from lived in this session's scratch folder (gone when the session ends); re-run the command to rebuild it (about 47 s a season).

**Reproduce.**
```
ECACHE=/some/scratch/folder   # outside the repo
node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE --report
node tools/audit.js check
node tools/test.js
```
