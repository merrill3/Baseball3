#!/bin/sh
# 7b2q6: Savant's leads off second, runners who held, a season a page, into /root/w/lead (never committed; the page is public).   sh fetch641.sh
S=https://baseballsavant.mlb.com; mkdir -p /root/w/lead
for y in 2024 2025 2026; do o=/root/w/lead/lead-$y-3B-Hold.html; [ -s $o ] || curl -sL -m 90 -A Mozilla/5.0 -o $o "$S/leaderboard/basestealing-run-value?game_type=Regular&n=1&pitch_hand=all&runner_moved=Hold&target_base=3B&prior_pk=All&season_end=$y&season_start=$y&split=no&team=&type=Run&with_team_only=1"; done
