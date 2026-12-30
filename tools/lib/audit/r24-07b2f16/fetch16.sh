#!/bin/sh
# 7b2f16 (679): MLB's balls in play (Savant's search, ten days a file, 2024 to 2026) and the sprint pages, one request at a time, into /root/w (never committed). Files there are kept; a refusal stops it.   sh fetch16.sh
cd "$(dirname "$0")/.."; W=/root/w; mkdir -p $W/bip
python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" > $W/ranges.txt
while read a b; do sh r24-07b2f/fetch.sh _bip $a $b < /dev/null; [ -s $W/bip/bip-$a.csv ] || { echo "stopped at $a"; exit 1; }; done < $W/ranges.txt
echo "bip $(ls $W/bip | grep -c csv$)"
for y in 2024 2025 2026; do [ -s $W/sprint-$y.csv ] || curl -sL -m 90 -A Mozilla/5.0 -o $W/sprint-$y.csv "https://baseballsavant.mlb.com/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; sleep 2; done; wc -l $W/sprint-*.csv; head -1 $W/sprint-2024.csv
