#!/bin/sh
# 7b2g14 (758): MLB's balls in play and fouls of 2021 to 2023 (Savant's search, ten days a file, as ../r24-07b2g4a and 4c fetch 2024 on) into /root/w/early, never committed.
# One request at a time, curl's own User-Agent, stops at the first refusal or page that isn't data. Nothing of a file is printed.   sh fetch.sh
W=/root/w/early; S=https://baseballsavant.mlb.com; mkdir -p $W/bip $W/foul
python3 -I -c "
import datetime as D
for y,a,b in ((2023,'03-30','10-01'),(2022,'04-07','10-05'),(2021,'04-01','10-03')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t,y); s=t+D.timedelta(1)" > $W/ranges.txt
get() { [ -s $1 ] && return 0; c=$(curl -s -m 175 -o $1.t -w '%{http_code}' "$2"); if [ "$c" = 000 ]; then sleep 10; c=$(curl -s -m 175 -o $1.t -w '%{http_code}' "$2"); fi
  if [ "$c" = 200 ] && head -c 300 $1.t | grep -q pitch_type; then mv $1.t $1; sleep 1; else rm -f $1.t; echo "stopped: $(basename $1) code $c"; exit 1; fi; }
while read a b y; do for k in 'bip hit%5C.%5C.into%5C.%5C.play' 'foul foul'; do set -- $k
  get $W/$1/$1-$a.csv "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=$y%7C&player_type=batter&game_date_gt=$a&game_date_lt=$b&hfPR=$2%7C&min_pitches=0&min_results=0&type=details"; done; done < $W/ranges.txt
echo "early files: bip $(ls $W/bip | grep -c 'csv$'), foul $(ls $W/foul | grep -c 'csv$'), of $(wc -l < $W/ranges.txt) each"
