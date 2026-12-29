#!/bin/sh
# 7b2o: every pitch Savant lists, four days a file, regular seasons 2024 to 2026, into /root/w/all (about 1.5 GB, never committed). Files already there are kept; names what is missing.   sh fetch.sh
W=/root/w/all; mkdir -p $W
if [ "$1" = _one ]; then o=$W/p-$2.csv; [ -s $o ] && exit 0
  for i in 1 2 3 4; do curl -s -m 170 -o $o.t "https://baseballsavant.mlb.com/statcast_search/csv?all=true&hfGT=R%7C&hfSea=${2%%-*}%7C&player_type=batter&game_date_gt=$2&game_date_lt=$3&min_pitches=0&min_results=0&type=details" && [ "$(head -c 300 $o.t | grep -c pitch_type)" = 1 ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: $2"; exit 0; fi
python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(3)); print(s,t); s=t+D.timedelta(1)" | xargs -P 6 -L1 sh "$0" _one; ls $W/*.csv | wc -l; wc -l $W/*.csv | awk '$1>24900 && $2!="total"{print "at the limit:",$0}'
