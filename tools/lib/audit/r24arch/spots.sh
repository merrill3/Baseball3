#!/bin/sh
# Where MLB's fielders stand (Savant's fielder positioning page; needs builds.mlbstatic.com only to find this address). Raw files into DIR; data/mlb-spots.csv is their sum by season, batter's side, runners (0 none, 1 first only, 27 other), shaded, position: feet from home, degrees (+ right field).   sh spots.sh DIR
# Read the player rows (positionData) weighted by n: leagueAvg ignores the filters, and a blank filter ignores batSide too (state.md 506b).
mkdir -p "$1"; cd "$1" || exit 1
for y in 2024 2025 2026; do for b in R L; do for f in 0 1 27; do for h in 0 1; do echo $y $b $f $h; done; done; done; done | xargs -P 4 -L1 sh -c 'curl -s -m 60 -A Mozilla/5.0 -o p-$0-$1-$2-$3.json "https://baseballsavant.mlb.com/visuals/position_data?type=player&teamId=&firstBase=$2&shift=$3&batSide=$1&season=$0&position=&attempts=10"'
