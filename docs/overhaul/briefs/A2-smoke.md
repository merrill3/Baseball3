# A2 · The audit CLI, the source registry, and the smoke test
Packet A2 · built 2026-12-10 · commit 69e605a · no manifest (raw smoke files) · no seed · runtime 1 s to read (the fetch: about 3 s a file)

**Answer.** Every required pitch-level column is present on 2024-07-10, 2025-07-09, 2026-07-08 (4742, 3906, 4442 pitches). 34 of 36 sources usable as fetched.

- **FanGraphs (Stuff+, Location+, Pitching+):** not usable: a Cloudflare challenge page, not JSON (the site blocks scripted requests).
- **MLB Stats API (debut dates):** not usable: no file (not fetched, or empty reply); statsapi.mlb.com was refused (HTTP 403) by this cloud session's network policy, not by MLB; fetch it from a session or computer that allows the host.

| Source | Kind | Rows | Columns | Required | Missing / why |
|---|---|---|---|---|---|
| sc_2024-07-10.csv | sc | 4742 | 119 | 64/64 | ok |
| sc_2025-07-09.csv | sc | 3906 | 119 | 64/64 | ok |
| sc_2026-07-08.csv | sc | 4442 | 119 | 64/64 | ok |
| bat_2025.csv | bat | 309 | 35 | — | ok |
| pit_2025.csv | pit | 339 | 31 | — | ok |
| battrack_2025.csv | battrack | 366 | 18 | — | ok |
| sprint_2025.csv | sprint | 579 | 10 | — | ok |
| arm_2025.csv | arm | 395 | 26 | — | ok |
| oaa_2025.csv | oaa | 256 | 16 | — | ok |
| frame_2025.csv | frame | 57 | 21 | — | ok |
| pop_2025.csv | pop | 84 | 14 | — | ok |
| arsenal_2025.csv | arsenal | 1253 | 20 | — | ok |
| move_FF_2025.csv | move | 597 | 24 | — | ok |
| ev_bat_2025.csv | ev_bat | 389 | 18 | — | ok |
| ev_pit_2025.csv | ev_pit | 447 | 18 | — | ok |
| ofjump_2025.csv | ofjump | 92 | 12 | — | ok |
| swingtake_2025.csv | swingtake | 300 | 11 | — | ok |
| brv_2025.csv | brv | 253 | 18 | — | ok |
| s_all_2025.csv | s_all | 673 | 77 | — | ok |
| s_95_2025.csv | s_95 | 663 | 77 | — | ok |
| s_off_2025.csv | s_off | 670 | 77 | — | ok |
| s_offout_2025.csv | s_offout | 669 | 77 | — | ok |
| s_fbout_2025.csv | s_fbout | 669 | 77 | — | ok |
| bref_baserun_2025.html | bref_baserun | 901 | — | — | 2 tables |
| bref_starter_2025.html | bref_starter | 499 | — | — | 2 tables |
| bref_pitches_2025.html | bref_pitches | 901 | — | — | 2 tables |
| bref_bat.html | bref_bat | 326 | — | — | 2 tables |
| bref_field.html | bref_field | 326 | — | — | 2 tables |
| bbt_ground_ball_2025.csv | bbt | 30 | 77 | — | ok |
| grid_ground_ball_0_80.csv | grid | 30 | 77 | — | ok |
| spray_ground_ball_Pull.csv | spray | 30 | 77 | — | ok |
| armangle_2025.csv | armangle | 287 | 10 | 1/1 | ok |
| activespin_2025.csv | activespin | 717 | 12 | — | ok |
| swingpath_2025.csv | swingpath | 524 | 13 | 1/1 | ok |
| fg_2025.json | fg | 0 | — | 0/5 | playerid, xMLBAMID, sp_stuff, sp_location, sp_pitching |
| mlbapi_2025.json | mlbapi | 0 | — | 0/3 | id, mlbDebutDate, birthDate |

**Columns found** (header names only; the files stay outside the repo).

- `sc_2024-07-10.csv` (119): `pitch_type` `game_date` `release_speed` `release_pos_x` `release_pos_z` `player_name` `batter` `pitcher` `events` `description` `spin_dir` `spin_rate_deprecated` `break_angle_deprecated` `break_length_deprecated` `zone` `des` `game_type` `stand` `p_throws` `home_team` `away_team` `type` `hit_location` `bb_type` `balls` `strikes` `game_year` `pfx_x` `pfx_z` `plate_x` `plate_z` `on_3b` `on_2b` `on_1b` `outs_when_up` `inning` `inning_topbot` `hc_x` `hc_y` `tfs_deprecated` `tfs_zulu_deprecated` `umpire` `sv_id` `vx0` `vy0` `vz0` `ax` `ay` `az` `sz_top` `sz_bot` `hit_distance_sc` `launch_speed` `launch_angle` `effective_speed` `release_spin_rate` `release_extension` `game_pk` `fielder_2` `fielder_3` `fielder_4` `fielder_5` `fielder_6` `fielder_7` `fielder_8` `fielder_9` `release_pos_y` `estimated_ba_using_speedangle` `estimated_woba_using_speedangle` `woba_value` `woba_denom` `babip_value` `iso_value` `launch_speed_angle` `at_bat_number` `pitch_number` `pitch_name` `home_score` `away_score` `bat_score` `fld_score` `post_away_score` `post_home_score` `post_bat_score` `post_fld_score` `if_fielding_alignment` `of_fielding_alignment` `spin_axis` `delta_home_win_exp` `delta_run_exp` `bat_speed` `swing_length` `miss_distance` `estimated_slg_using_speedangle` `delta_pitcher_run_exp` `hyper_speed` `home_score_diff` `bat_score_diff` `home_win_exp` `bat_win_exp` `age_pit_legacy` `age_bat_legacy` `age_pit` `age_bat` `n_thruorder_pitcher` `n_priorpa_thisgame_player_at_bat` `pitcher_days_since_prev_game` `batter_days_since_prev_game` `pitcher_days_until_next_game` `batter_days_until_next_game` `api_break_z_with_gravity` `api_break_x_arm` `api_break_x_batter_in` `arm_angle` `attack_angle` `attack_direction` `swing_path_tilt` `intercept_ball_minus_batter_pos_x_inches` `intercept_ball_minus_batter_pos_y_inches`
- `sc_2025-07-09.csv`: the same 119 columns as `sc_2024-07-10.csv`.
- `sc_2026-07-08.csv`: the same 119 columns as `sc_2024-07-10.csv`.
- `bat_2025.csv` (35): `last_name, first_name` `player_id` `year` `pa` `k_percent` `bb_percent` `batting_avg` `slg_percent` `on_base_percent` `isolated_power` `babip` `b_home_run` `exit_velocity_avg` `launch_angle_avg` `sweet_spot_percent` `barrel_batted_rate` `hard_hit_percent` `z_swing_percent` `oz_swing_percent` `iz_contact_percent` `oz_contact_percent` `whiff_percent` `swing_percent` `pull_percent` `straightaway_percent` `opposite_percent` `groundballs_percent` `flyballs_percent` `linedrives_percent` `popups_percent` `f_strike_percent` `avg_best_speed` `avg_hyper_speed` `xwoba` `woba`
- `pit_2025.csv` (31): `last_name, first_name` `player_id` `year` `pa` `k_percent` `bb_percent` `p_era` `batting_avg` `slg_percent` `on_base_percent` `exit_velocity_avg` `hard_hit_percent` `barrel_batted_rate` `groundballs_percent` `flyballs_percent` `oz_swing_percent` `z_swing_percent` `whiff_percent` `iz_contact_percent` `edge_percent` `meatball_percent` `in_zone_percent` `ff_avg_speed` `fastball_avg_speed` `p_game` `p_formatted_ip` `p_starting_p` `n_ff_formatted` `p_home_run` `xwoba` `woba`
- `battrack_2025.csv` (18): `id` `name` `swings_competitive` `percent_swings_competitive` `contact` `avg_bat_speed` `hard_swing_rate` `squared_up_per_bat_contact` `squared_up_per_swing` `blast_per_bat_contact` `blast_per_swing` `swing_length` `swords` `batter_run_value` `whiffs` `whiff_per_swing` `batted_ball_events` `batted_ball_event_per_swing`
- `sprint_2025.csv` (10): `last_name, first_name` `player_id` `team_id` `team` `position` `age` `competitive_runs` `bolts` `hp_to_1b` `sprint_speed`
- `arm_2025.csv` (26): `fielder_name` `player_id` `team_name` `primary_position` `primary_position_name` `total_throws` `total_throws_1b` `total_throws_2b` `total_throws_3b` `total_throws_ss` `total_throws_lf` `total_throws_cf` `total_throws_rf` `total_throws_inf` `total_throws_of` `max_arm_strength` `arm_1b` `arm_2b` `arm_3b` `arm_ss` `arm_lf` `arm_cf` `arm_rf` `arm_inf` `arm_of` `arm_overall`
- `oaa_2025.csv` (16): `last_name, first_name` `player_id` `display_team_name` `year` `primary_pos_formatted` `fielding_runs_prevented` `outs_above_average` `outs_above_average_infront` `outs_above_average_lateral_toward3bline` `outs_above_average_lateral_toward1bline` `outs_above_average_behind` `outs_above_average_rhh` `outs_above_average_lhh` `actual_success_rate_formatted` `adj_estimated_success_rate_formatted` `diff_success_rate_formatted`
- `frame_2025.csv` (21): `id` `name` `pitches` `rv_tot` `pct_tot` `rv_11` `pct_11` `rv_12` `pct_12` `rv_13` `pct_13` `rv_14` `pct_14` `rv_16` `pct_16` `rv_17` `pct_17` `rv_18` `pct_18` `rv_19` `pct_19`
- `pop_2025.csv` (14): `entity_name` `entity_id` `team_id` `age` `maxeff_arm_2b_3b_sba` `exchange_2b_3b_sba` `pop_2b_sba_count` `pop_2b_sba` `pop_2b_cs` `pop_2b_sb` `pop_3b_sba_count` `pop_3b_sba` `pop_3b_cs` `pop_3b_sb`
- `arsenal_2025.csv` (20): `last_name, first_name` `player_id` `team_name_alt` `pitch_type` `pitch_name` `run_value_per_100` `run_value` `pitches` `pitch_usage` `pa` `ba` `slg` `woba` `whiff_percent` `k_percent` `put_away` `est_ba` `est_slg` `est_woba` `hard_hit_percent`
- `move_FF_2025.csv` (24): `year` `last_name, first_name` `pitcher_id` `team_name` `team_name_abbrev` `pitch_hand` `avg_speed` `pitches_thrown` `total_pitches` `pitches_per_game` `pitch_per` `pitch_type` `pitch_type_name` `pitcher_break_z` `league_break_z` `diff_z` `rise` `pitcher_break_z_induced` `pitcher_break_x` `league_break_x` `diff_x` `tail` `percent_rank_diff_z` `percent_rank_diff_x`
- `ev_bat_2025.csv` (18): `last_name, first_name` `player_id` `attempts` `avg_hit_angle` `anglesweetspotpercent` `max_hit_speed` `avg_hit_speed` `ev50` `fbld` `gb` `max_distance` `avg_distance` `avg_hr_distance` `ev95plus` `ev95percent` `barrels` `brl_percent` `brl_pa`
- `ev_pit_2025.csv`: the same 18 columns as `ev_bat_2025.csv`.
- `ofjump_2025.csv` (12): `last_name, first_name` `resp_fielder_id` `year` `outs_above_average` `outs_per_play` `rel_league_burst_distance` `rel_league_reaction_distance` `rel_league_routing_distance` `rel_league_bootup_distance` `f_bootup_distance` `n` `n_outs`
- `swingtake_2025.csv` (11): `year` `last_name, first_name` `player_id` `team_id` `pa` `pitches` `runs_all` `runs_heart` `runs_shadow` `runs_chase` `runs_waste`
- `brv_2025.csv` (18): `player_id` `entity_name` `team_name` `start_year` `end_year` `runner_runs_tot` `runner_runs_XB` `runner_runs_SBX` `N_runner_moved` `runner_runs_XB_swipe` `runner_runs_XB_snipe` `runner_runs_XB_freeze` `N_runner_moved_XB` `runner_runs_SB2` `runner_runs_SB3` `simple_stolen_on_running_act_SB2` `simple_stolen_on_running_act_SB3` `N_runner_moved_SBX`
- `s_all_2025.csv` (77): `pitches` `player_id` `player_name` `total_pitches` `pitch_percent` `ba` `iso` `babip` `slg` `woba` `xwoba` `xba` `hits` `abs` `launch_speed` `launch_angle` `spin_rate` `velocity` `effective_speed` `whiffs` `swings` `takes` `eff_min_vel` `release_extension` `pos3_int_start_distance` `pos4_int_start_distance` `pos5_int_start_distance` `pos6_int_start_distance` `pos7_int_start_distance` `pos8_int_start_distance` `pos9_int_start_distance` `pitcher_run_exp` `run_exp` `bat_speed` `swing_length` `miss_distance` `pa` `bip` `singles` `doubles` `triples` `hrs` `so` `k_percent` `bb` `bb_percent` `api_break_z_with_gravity` `api_break_z_induced` `api_break_x_arm` `api_break_x_batter_in` `hyper_speed` `bbdist` `hardhit_percent` `barrels_per_bbe_percent` `barrels_per_pa_percent` `release_pos_z` `release_pos_x` `plate_x` `plate_z` `obp` `barrels_total` `batter_run_value_per_100` `xobp` `xslg` `pitcher_run_value_per_100` `xbadiff` `xobpdiff` `xslgdiff` `wobadiff` `swing_miss_percent` `arm_angle` `attack_angle` `attack_direction` `swing_path_tilt` `rate_ideal_attack_angle` `intercept_ball_minus_batter_pos_x_inches` `intercept_ball_minus_batter_pos_y_inches`
- `s_95_2025.csv`: the same 77 columns as `s_all_2025.csv`.
- `s_off_2025.csv`: the same 77 columns as `s_all_2025.csv`.
- `s_offout_2025.csv`: the same 77 columns as `s_all_2025.csv`.
- `s_fbout_2025.csv`: the same 77 columns as `s_all_2025.csv`.
- `bbt_ground_ball_2025.csv`: the same 77 columns as `s_all_2025.csv`.
- `grid_ground_ball_0_80.csv`: the same 77 columns as `s_all_2025.csv`.
- `spray_ground_ball_Pull.csv`: the same 77 columns as `s_all_2025.csv`.
- `armangle_2025.csv` (10): `pitcher` `pitcher_name` `pitch_hand` `n_pitches` `team_id` `ball_angle` `relative_release_ball_x` `release_ball_z` `relative_shoulder_x` `shoulder_z`
- `activespin_2025.csv` (12): `entity_name` `entity_id` `pitch_hand` `active_spin_fourseam` `active_spin_sinker` `active_spin_cutter` `active_spin_changeup` `active_spin_splitter` `active_spin_curve` `active_spin_slider` `active_spin_sweeper` `active_spin_slurve`
- `swingpath_2025.csv` (13): `id` `name` `side` `avg_bat_speed` `swing_tilt` `attack_angle` `attack_direction` `ideal_attack_angle_rate` `avg_intercept_y_vs_plate` `avg_intercept_y_vs_batter` `avg_batter_y_position` `avg_batter_x_position` `competitive_swings`

**What it changes in Phase 2.** Nothing directly: A3 (the reducer) reads the columns confirmed here; a source marked not usable is dropped from the packets that wanted it (X2 runs on its own pitch model without FanGraphs; H3 needs the debut dates).

**Claude's defaults (A2).**
- The sets `sc2024`–`sc2026` name each day `sc_YYYY-MM-DD.csv`, Mar 15 to Oct 5 inclusive (205 days a season), with `realdata.js`'s pitch-level search (regular season only).
- The smoke set: one midsummer Wednesday a season (2024-07-10, 2025-07-09, 2026-07-08) for the pitch level, then the 2025 file of every other kind (the first file for the kinds without a year). Movement boards count as one kind (`move_FF`), as do the batted-ball grids and sprays.
- New leaderboard URLs (arm angles by season, active spin by year as `YEAR_spin-based`, the bat-tracking swing-path board by season) copy the query strings of Savant's own CSV buttons; the bat-tracking board by season is `realdata.js`'s `battrack_Y`, reused.
- The swing-path board asks by season with a 100-swing minimum: its date form with `minSwings=q` returned a header only on Dec 10.
- FanGraphs through its leaderboard JSON API (`type=36`, the pitch-model board); MLB Stats API `sports/1/players?season=Y`. Both JSON; their required keys are the pitch-model columns and IDs, and the debut and birth dates.
- Required columns outside the pitch level are only the ones a later packet needs by name (arm angle `ball_angle`, swing path `attack_angle`); the rest are recorded, not required.

**Caveats.**
- `fg_2025.json` (fg): a Cloudflare challenge page, not JSON (the site blocks scripted requests).
- `mlbapi_2025.json` (mlbapi): no file (not fetched, or empty reply); statsapi.mlb.com was refused (HTTP 403) by this cloud session's network policy, not by MLB; fetch it from a session or computer that allows the host.
- One day a season shows the columns exist, not that they are filled every day (bat tracking and arm angle can be blank on some pitches); A3's manifest counts blanks.

**Reproduce.**
```
RAW=/some/scratch/folder   # outside the repo
node tools/audit.js urls --set=smoke --dir=$RAW | while IFS=$'\t' read f u; do
  [ -s "$f" ] || { curl -s -A Mozilla/5.0 -o "$f" "$u"; sleep 3; }; done
node tools/audit.js smoke $RAW
```
