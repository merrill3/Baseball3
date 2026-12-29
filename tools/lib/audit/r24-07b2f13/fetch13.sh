#!/bin/sh
# 7b2f13 (667): the Savant pages this step reads, one request at a time, into /root/w (never committed); then prep.py, join651.py, defl7.py, met11.py. Files there are kept.   sh fetch13.sh
cd "$(dirname "$0")/.."; export W=/root/w; mkdir -p $W/bip $W/oab $W/log
python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" | xargs -P 1 -L1 sh r24-07b2f/fetch.sh _bip
echo "bip $(ls $W/bip | grep -c csv$)"
for y in 2024 2025 2026; do [ -s $W/sprint-$y.csv ] || curl -sL -m 90 -A Mozilla/5.0 -o $W/sprint-$y.csv "https://baseballsavant.mlb.com/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; done; wc -l $W/sprint-*.csv
(cd r24-07b2f && python3 -I prep.py)
python3 -I -c "
import pandas as pd
b=pd.read_pickle('/root/w/b.pkl'); print('\n'.join('%d %d'%k for k in b.groupby(['y','batter']).size().index))" | xargs -P 1 -L1 sh r24-07b2f9b/fetchb.sh _b
echo "batters $(ls $W/oab | grep -c json$)"
(cd r24-07b2f9b && python3 -I -W ignore join651.py && python3 -I -W ignore defl7.py) > $W/log/join.txt 2>&1; tail -3 $W/log/join.txt | cut -c1-300
(cd r24-07b2f11 && python3 -I -W ignore met11.py MLB) > $W/log/met.txt 2>&1; tail -2 $W/log/met.txt | cut -c1-300
