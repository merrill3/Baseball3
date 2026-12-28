# 7b2g1b: the bat's direction and climb on the place, inside one hitter (hitters' own middles taken out): the slopes the sandbox uses.   python3 -W ignore inside.py [2026]
from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=mlb(Y); d=d[(d.c>0)&d[['ins','z','ad','aa','v']].notna().all(axis=1)&(d.ad.abs()<60)].copy(); d['id']=d.batter*2+d.R
d['f']=(d.front-28.8)*(d.v/88)**.85; d['f1']=d.front-30.; d['zz']=d.z-2.4
def w(D,y,X): D=D[D.groupby('id').f.transform('size')>=100]; g=D.groupby('id')[[y]+X].transform('mean'); Q=D[[y]+X]-g; b=np.linalg.lstsq(Q[X].values,Q[y].values,rcond=None)[0]; r=Q[y].values-Q[X].values@b; return b.round(3),r.std().round(2)
print(Y,'direction, touched (place x (mph/88)^.85, inside, height):',*w(d,'ad',['f','ins','zz']),'| climb, fair (place, inside, height):',*w(d[d.c==2],'aa',['f1','ins','zz']))
