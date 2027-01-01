#!/bin/sh
# 7b2h7a: the files of 602 and 612, one request at a time, a generic User-Agent; stops at a refusal (not a 200, or not the file's own form).  sh fetch.sh bip | range
S=https://baseballsavant.mlb.com; W=/root/w; U="Mozilla/5.0"
if [ "$1" = bip ]; then python3 -I -c "
import datetime as D
for y,a,b in ((2024,'03-20','09-30'),(2025,'03-18','09-28'),(2026,'03-25','09-28')):
    s=D.date.fromisoformat('%d-%s'%(y,a)); e=D.date.fromisoformat('%d-%s'%(y,b))
    while s<=e: t=min(e,s+D.timedelta(9)); print(s,t); s=t+D.timedelta(1)" | while read a b; do o=$W/bip/bip-$a.csv; [ -s $o ] && continue
  c=$(curl -s -A "$U" -m 170 -w '%{http_code}' -o $o.t "$S/statcast_search/csv?all=true&hfGT=R%7C&hfSea=${a%%-*}%7C&player_type=batter&game_date_gt=$a&game_date_lt=$b&hfPR=hit%5C.%5C.into%5C.%5C.play%7C&min_pitches=0&min_results=0&type=details")
  if [ "$c" = 200 ] && [ "$(head -c 300 $o.t | grep -c pitch_type)" = 1 ]; then mv $o.t $o; else echo "stop: bip $a code $c"; rm -f $o.t; break; fi; done; ls $W/bip | wc -l; fi
if [ "$1" = range ]; then while read k; do o=$W/range/$k.json; [ -s $o ] && continue
  c=$(curl -s -A "$U" -m 60 -w '%{http_code}' -o $o.t "$S/player-services/range?playerId=${k#*-}&season=${k%%-*}")
  if [ "$c" = 200 ] && [ "$(head -c 1 $o.t)" = '[' ]; then mv $o.t $o; else echo "stop: range code $c"; rm -f $o.t; break; fi; done < $W/ids; ls $W/range | wc -l; fi
