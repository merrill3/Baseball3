#!/bin/sh
# 7b2g4d (737): MLB's pitches, swings, misses, fouls and balls in play a game, from the league's own team totals (three requests, one a season). Team rows are summed; nothing of a file is printed.
for y in 2024 2025 2026; do f=/root/w/tot-$y.json; [ -s $f ] || { c=$(curl -s -m 120 -o $f -w '%{http_code}' "https://statsapi.mlb.com/api/v1/teams/stats?season=$y&sportIds=1&group=hitting&stats=season,seasonAdvanced&gameType=R"); [ "$c" = 200 ] || { rm -f $f; echo "stopped: $y code $c"; exit 1; }; sleep 1; }; done
python3 -I - <<'P'
import json
o={}
for y in (2024,2025,2026):
    d=json.load(open('/root/w/tot-%d.json'%y)); t={}
    for b in d['stats']:
        n=b['type']['displayName']
        for s in b['splits']:
            for k,v in s['stat'].items():
                if isinstance(v,int): t[n+'.'+k]=t.get(n+'.'+k,0)+v
    if y==2024: print('fields',sorted(k for k in t if any(w in k.lower() for w in ('swing','pitch','play','foul','games'))))
    g=t['season.gamesPlayed']/2; p=t.get('season.numberOfPitches'); s=t.get('seasonAdvanced.totalSwings'); m=t.get('seasonAdvanced.swingAndMisses'); x=t.get('seasonAdvanced.ballsInPlay'); print(y,g,p,s,m,x)
    if None not in (p,s,m,x): o[y]=[g,p,s,m,s-m-x,x]
json.dump(o,open('/root/w/mlbtot.json','w'))
P
