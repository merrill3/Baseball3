#!/bin/sh
# 7b2g4c (734): MLB's foul balls (Savant's search, ten days a file, the ranges of 728's fetch.sh) into /root/w/foul, never committed. One request at a time, curl's own User-Agent, stops at the first refusal. Nothing of a file is printed.   sh fouls.sh (after ../r24-07b2g4a/fetch.sh)
W=/root/w; S=https://baseballsavant.mlb.com; mkdir -p $W/foul
while read a b y; do f=$W/foul/foul-$a.csv; [ -s $f ] && continue
  c=$(curl -s -m 175 -o $f.t -w '%{http_code}' "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=$y%7C&player_type=batter&game_date_gt=$a&game_date_lt=$b&hfPR=foul%7C&min_pitches=0&min_results=0&type=details")
  if [ "$c" = 200 ] && head -c 300 $f.t | grep -q pitch_type; then mv $f.t $f; sleep 1; else rm -f $f.t; echo "stopped: $a code $c"; exit 1; fi; done < $W/ranges.txt
echo "foul files $(ls $W/foul | grep -c 'csv$')"
