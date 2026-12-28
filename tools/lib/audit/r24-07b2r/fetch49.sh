#!/bin/sh
# 7b2r (549): Savant's leads (feet off the bag at the pitcher's first move and at release), a season and a base a page, all runners and those who held: /root/w/lead (never committed).   sh fetch49.sh
S=https://baseballsavant.mlb.com; mkdir -p /root/w/lead
for y in 2024 2025 2026; do for b in 2B 3B; do for m in All Hold; do o=/root/w/lead/lead-$y-$b-$m.html; [ -s $o ] || curl -sL -m 90 -A Mozilla/5.0 "$S/leaderboard/basestealing-run-value?game_type=Regular&n=1&pitch_hand=all&runner_moved=$m&target_base=$b&prior_pk=All&season_end=$y&season_start=$y&split=no&team=&type=Run&with_team_only=1" -o $o; done; done; done; ls /root/w/lead | wc -l
