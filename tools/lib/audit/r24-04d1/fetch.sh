#!/bin/sh
# 4d1 (739): every MLB pitch, 2021 to 2026 (Savant's search, five days a file; its limit is 25,000 rows), cut at once to the columns we count (ids, no names, no play text) into /root/w/all, never committed.
# One request at a time, curl's own User-Agent, stops at the first refusal or page that isn't data. Nothing of a file is printed.   sh fetch.sh [years]
W=/root/w; H=$(cd "$(dirname "$0")"; pwd); S=https://baseballsavant.mlb.com; mkdir -p $W/all $W/raw
for y in ${*:-2024 2025 2026 2022 2023 2021}; do python3 -I -c "
import datetime as D,sys
y=int(sys.argv[1]); a,b={2021:('04-01','10-03'),2022:('04-07','10-05'),2023:('03-30','10-01'),2024:('03-20','09-30'),2025:('03-18','09-28'),2026:('03-25','09-28')}[y]
s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
while s<=e: t=min(e,s+D.timedelta(4)); print(s,t); s=t+D.timedelta(1)" $y > $W/r-$y.txt
while read a b; do o=$W/all/$a.pkl; [ -s $o ] && continue; f=$W/raw/$a.csv
  get() { curl -s -m 290 -o $f -w '%{http_code}' "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=$y%7C&player_type=batter&game_date_gt=$a&game_date_lt=$b&min_pitches=0&min_results=0&type=details"; }
  c=$(get); [ "$c" = 000 ] && { sleep 20; c=$(get); }
  if [ "$c" != 200 ]; then rm -f $f; echo "stopped: $a code $c"; exit 1; fi
  python3 -I -W ignore $H/slim.py $f $o || { rm -f $f; echo "stopped: $a isn't data"; exit 1; }
  rm -f $f; sleep 1; done < $W/r-$y.txt; echo "$y done"; done
