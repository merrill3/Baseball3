#!/bin/sh
# 7b2f54 (742): Savant's public tables beside the balls in play: sprint pages and MLB's season totals (steals tried). One request at a time, generic User-Agent, stops at a refusal; outside the repository.   sh fetch54.sh
W=/root/w; mkdir -p $W/st; S=https://baseballsavant.mlb.com/leaderboard
get() { [ -s $1 ] && return; c=$(curl -sL -m 90 -A "Mozilla/5.0" -o $1.t -w '%{http_code}' "$2"); [ "$c" = 200 ] && grep -q player_id $1.t && mv $1.t $1 || { echo "STOPPED: $1 $c"; exit 1; }; sleep 1; }
for y in 2024 2025 2026; do get $W/sprint-$y.csv "$S/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"
get $W/st/tot-$y.csv "$S/custom?year=$y&type=batter&filter=&min=1&selections=pa,r_total_stolen_base,r_total_caught_stealing&csv=true"; done; ls $W/st
