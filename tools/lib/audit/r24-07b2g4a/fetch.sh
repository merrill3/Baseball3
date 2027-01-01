#!/bin/sh
# 7b2g4a (728): MLB's balls in play (Savant's search, ten days a file, 2024 to 2026) and the tracked infield plays (a team-season a file) into /root/w, never committed.
# One request at a time, curl's own User-Agent, stops at the first refusal or page that isn't data. Nothing of a file is printed.   sh fetch.sh
W=/root/w; S=https://baseballsavant.mlb.com; mkdir -p $W/bip $W/oaa
get() { # file, mark the first line must hold, url
  [ -s $1 ] && return 0; c=$(curl -s -m 175 -o $1.t -w '%{http_code}' "$3"); if [ "$c" = 000 ]; then sleep 10; c=$(curl -s -m 175 -o $1.t -w '%{http_code}' "$3"); fi
  if [ "$c" = 200 ] && head -c 300 $1.t | grep -q "$2"; then mv $1.t $1; sleep 1; else rm -f $1.t; echo "stopped: $(basename $1) code $c"; exit 1; fi; }
python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t,y); s=t+D.timedelta(1)" > $W/ranges.txt
while read a b y; do get $W/bip/bip-$a.csv pitch_type "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=$y%7C&player_type=batter&game_date_gt=$a&game_date_lt=$b&hfPR=hit%5C.%5C.into%5C.%5C.play%7C&min_pitches=0&min_results=0&type=details"; done < $W/ranges.txt
echo "bip files $(ls $W/bip | grep -c 'csv$')"
for y in 2024 2025 2026; do for t in 108 109 110 111 112 113 114 115 116 117 118 119 120 121 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 158; do get $W/oaa/$y-$t.json '^\[' "$S/visuals/oaa-data?type=Fielder&playerId=$t&startYear=$y&endYear=$y"; done; done
echo "oaa files $(ls $W/oaa | grep -c 'json$')"
