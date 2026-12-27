#!/bin/sh
# 7b2f: fetches every Savant page this step used, into /root/w (or $W), from nothing. About 1.3 GB, never committed. Files already there are kept, so a stopped run goes on; ends with a count and names what is missing.
#   sh fetch.sh                 all: bip oaa pos hp          sh fetch.sh bip oaa    only those (hp needs bip: it lists the hitters)
#   then: python3 -I prep.py; python3 -I oaaprep.py; python3 -I join.py; python3 -W ignore shift.py     (the scripts read /root/w)
# bip: the search files, every ball in play, ten days a file, 2024 to 2026.  oaa: the infield plays, a team-season a file (oaa-data).
# pos: the positioning pages' averages (r24arch/spots.sh).  hp: every plate appearance's positions, hitter-seasons of 200 balls in play or more from a side, 2024 and 2025.
W=${W:-/root/w}; export W; S=https://baseballsavant.mlb.com; export S; H=$(cd "$(dirname "$0")" && pwd)
case "$1" in
_bip) o=$W/bip/bip-$2.csv; [ -s $o ] && exit 0
  for i in 1 2 3 4; do curl -s -m 170 -o $o.t "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=${2%%-*}%7C&player_type=batter&game_date_gt=$2&game_date_lt=$3&hfPR=hit%5C.%5C.into%5C.%5C.play%7C&min_pitches=0&min_results=0&type=details" && [ "$(head -c 300 $o.t | grep -c pitch_type)" = 1 ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: bip $2"; exit 0;;
_oaa) o=$W/oaa/$2-$3.json; [ -s $o ] && exit 0
  for i in 1 2 3; do curl -sL -m 170 -A Mozilla/5.0 -o $o.t "$S/visuals/oaa-data?type=Fielder&playerId=$3&startYear=$2&endYear=$2" && [ "$(head -c 1 $o.t)" = '[' ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: oaa $2 $3"; exit 0;;
_hp) o=$W/hp/$2-$3-$4.json; [ -s $o ] && exit 0
  for i in 1 2 3; do curl -s -m 100 -A Mozilla/5.0 -o $o.t "$S/visuals/position_data?type=player_at_bat&player_id=$3&teamId=&opponent=&firstBase=&shift=&season=$2&attempts=10&batSide=$4" && [ "$(wc -c < $o.t)" -gt 5000 ] && mv $o.t $o && exit 0; sleep 3; done; rm -f $o.t; echo "missing: hp $2 $3 $4"; exit 0;;
esac
[ $# = 0 ] && set -- bip oaa pos hp
for k in "$@"; do mkdir -p $W/$k; case $k in
bip) python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" | xargs -P 6 -L1 sh "$H/fetch.sh" _bip;;
oaa) for y in 2024 2025 2026; do for t in 108 109 110 111 112 113 114 115 116 117 118 119 120 121 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 158; do echo $y $t; done; done | xargs -P 6 -L1 sh "$H/fetch.sh" _oaa;;
pos) sh "$H/../r24arch/spots.sh" $W/pos;;
hp) python3 -I -c "
import glob,sys,pandas as pd
d=pd.concat([pd.read_csv(f,usecols=['batter','stand','game_date']) for f in glob.glob(sys.argv[1]+'/bip/bip-202[45]*.csv')]); d['y']=d.game_date.str[:4]; g=d.groupby(['y','batter','stand']).size()
print('\n'.join('%s %d %s'%k for k in g[g>=200].index))" $W | xargs -P 6 -L1 sh "$H/fetch.sh" _hp;;
*) echo "not known: $k"; exit 1;; esac; echo "$k: $(find $W/$k -name '*.csv' -o -name '*.json' | grep -c "/$k/") files"; done
