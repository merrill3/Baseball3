#!/bin/sh
# 7b2f2b: Savant's leaderboards and its extra-bases page's own play lists, into /root/w/lb and /root/w/br (never committed). After r24-07b2f/fetch.sh bip oaa pos.   sh fetch.sh
W=${W:-/root/w}; export W; S=https://baseballsavant.mlb.com; export S; mkdir -p $W/lb $W/br
if [ "$1" = _br ]; then o=$W/br/$2-$3.json; [ -s $o ] && exit 0
  for i in 1 2 3; do curl -s -m 60 -A Mozilla/5.0 -o $o.t "$S/leaderboard/services/baserunning/$2?game_type=Regular&season_start=$3&season_end=$3&n=0&key_base_out=All&type=Run" && [ "$(head -c 8 $o.t)" = '{"data":' ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: br $2 $3"; exit 0; fi
for y in 2024 2025 2026; do g() { [ -s "$1" ] || curl -sL -m 90 -A Mozilla/5.0 -o "$1" "$2"; }
  g $W/sprint-$y.csv "$S/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"
  g $W/lb/split-$y.csv "$S/leaderboard/running_splits?type=raw&bats=&year=$y&position=&team=&min=0&csv=true"
  g $W/lb/jump-$y.csv "$S/leaderboard/outfield_jump?year=$y&min=0&csv=true"
  g $W/lb/arm-$y.csv "$S/leaderboard/arm-strength?type=player&year=$y&minThrows=0&pos=&team=&csv=true"; done
python3 -I -c "
import csv
for y in (2024,2025,2026):
    for r in csv.DictReader(open('$W/sprint-%d.csv'%y,encoding='utf-8-sig')): print(r['player_id'],y)" | xargs -P 4 -L1 sh "$0" _br; echo "br: $(ls $W/br | wc -l) files"
