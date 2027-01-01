#!/bin/sh
# 7b2g4d (737): MLB's pitches, swings and misses a game: Savant's custom leaderboard (three requests, one a season), summed over hitters; fouls and balls in play from 734's files. Nothing of a file is printed. (statsapi.mlb.com is closed to this environment.)
for y in 2024 2025 2026; do f=/root/w/tot-$y.csv; [ -s $f ] || { c=$(curl -s -m 120 -o $f -w '%{http_code}' "https://baseballsavant.mlb.com/leaderboard/custom?year=$y&type=batter&filter=&min=1&selections=pa,pitch_count,swing_percent,whiff_percent&csv=true"); [ "$c" = 200 ] || { rm -f $f; echo "stopped: $y code $c"; exit 1; }; sleep 1; }; done
python3 -I -B -W ignore - "$(cd "$(dirname "$0")"; pwd)" <<'P'
import sys; sys.path.insert(0,sys.argv[1]); sys.argv=['x']; from lib737 import *
m,f=mlb(),fouls(); o={}
for y in (2024,2025,2026):
    t=pd.read_csv(W+'/tot-%d.csv'%y,encoding='utf-8-sig'); num=[c for c in t.columns if c in('pa','pitch_count','swing_percent','whiff_percent')]
    if len(num)<4: print(y,'columns found',num); continue
    p=t.pitch_count.sum(); s=(t.pitch_count*t.swing_percent/100).sum(); w=(t.pitch_count*t.swing_percent/100*t.whiff_percent/100).sum(); g=m[m.y==y].game.nunique(); print(y,len(t),'hitters, plate appearances a game %.1f'%(t.pa.sum()/g)); o[y]=[int(g),float(p),float(s),float(w),int((f.y==y).sum()),int((m.y==y).sum())]
json.dump(o,open(W+'/mlbtot.json','w'))
P
