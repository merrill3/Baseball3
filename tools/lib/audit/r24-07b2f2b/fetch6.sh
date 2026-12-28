#!/bin/sh
# 7b2f2b, 544b: 2021 to 2023 beside fetch.sh's three seasons, into /root/w21 (never committed): every ball in play, sprint speeds, arm strength, the extra-bases page's play lists.   sh fetch6.sh   (which hand an outfielder throws with is on MLB's own player list, a host this session's network refuses)
W=/root/w21; export W; S=https://baseballsavant.mlb.com; cd "$(dirname "$0")"; mkdir -p $W/bip $W/br $W/lb /root/w6
python3 -I -c "
import datetime as D
for a,b in (('2021-04-01','2021-10-03'),('2022-04-07','2022-10-05'),('2023-03-30','2023-10-01')):
    s=D.date.fromisoformat(a); e=D.date.fromisoformat(b)
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" | xargs -P 5 -L1 sh ../r24-07b2f/fetch.sh _bip
for y in 2021 2022 2023; do g() { [ -s "$1" ] || curl -sL -m 90 -A Mozilla/5.0 -o "$1" "$2"; }; g $W/sprint-$y.csv "$S/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; g $W/lb/arm-$y.csv "$S/leaderboard/arm-strength?type=player&year=$y&minThrows=0&pos=&team=&csv=true"; done
python3 -I -c "
import csv
for y in (2021,2022,2023):
    for r in csv.DictReader(open('$W/sprint-%d.csv'%y,encoding='utf-8-sig')): print(r['player_id'],y)" | xargs -P 6 -L1 sh fetch.sh _br; echo "bip $(ls $W/bip | wc -l) br $(ls $W/br | wc -l)"
