# 7b2g1c: does a degree an inch depend on the pitch's speed? the exponent that makes the slope the same at every gap, inside a hitter.   python3 -W ignore fast.py
from lib import *
for Y in ((2024,2025),(2026,)):
    d=mlb(Y); d=d[(d.c>0)&d[['ins','z','ad','v']].notna().all(axis=1)&(d.ad.abs()<60)].copy(); d['id']=d.batter*2+d.R; d=d[d.groupby('id').v.transform('size')>=100]; o=[]
    w=lambda x:x-x.groupby(d.id).transform('mean')
    for p in np.arange(-.6,1.21,.2):
        d['f']=(d.front-28.8)*(d.v/88)**p; X=[w(d.f),w(d.ins),w(d.z)]; b=np.linalg.lstsq(np.column_stack(X),w(d.ad),rcond=None)[0]; e=w(d.ad)-np.column_stack(X)@b; o.append((p,b,e.std()))
    print(Y,' | '.join('%.1f: %.3f left %.4f'%(p,b[0],s) for p,b,s in o)); k=min(o,key=lambda x:x[2]); print('  best exponent %.1f: inch %.3f, foot inside %.3f, foot up %.3f'%(k[0],*k[1]))
