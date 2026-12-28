# 7b2g1b: is what a kind keeps of its own (place, direction, climb), with the gap held, its movement? MLB touched.   python3 -W ignore move.py [2026]
from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=mlb(Y); d=d[(d.c>0)&d[['ins','z','pfx_x','pfx_z','ad','aa','v']].notna().all(axis=1)&(d.ad.abs()<60)]
arm=np.where(d.p_throws=='R',-1,1)*d.pfx_x.values*12; up=d.pfx_z.values*12; inn=np.where(d.R,-1,1)*d.pfx_x.values*12; g=d.gap.values.clip(-3,18); s=(g>4)*1.
B=steps(g,GB)+[d.ins.values,d.z.values-2.4,d.ins.values*s,(d.z.values-2.4)*s,d.same.values*1.]
for l,X in (('gap, height, inside',B),('... rise (inches of break up)',B+[up]),('... rise and break toward him',B+[up,inn]),('... rise and toward him, by hand',B+[up,inn,inn*d.same.values,arm]),('... and squares',B+[up,inn,up*up/100,inn*inn/100,up*inn/100,arm]),('... kinds instead',B+[(d.k==k)*1. for k in range(1,6)])):
    o=[]
    for c in ('front','ad','aa'): b,r=fit(d[c].values.astype(float),X); m=np.array([np.median(r[(d.k==k).values]) for k in range(6)]); o.append('%s %s left %.2f'%(c,T(m-m.mean(),'%+5.1f'),r.std())); bb=b[len(B)+1:]; o[-1]+=(' b '+' '.join('%.2f'%x for x in bb)) if len(bb)<5 else ''
    print('%-36s'%l,' | '.join(o))
print('direction and climb on the place, height and inside (what the bat does given the place): slopes'); f=(d.front.values-28.8)
for c,q in (('ad',d.c>0),('aa',d.c==2)):
    q=q.values; b,r=fit(d[c].values[q].astype(float),[(f*(d.v.values/88)**.85)[q],d.ins.values[q],(d.z.values-2.4)[q]]); print('  ',c,b.round(2),'left',r.std().round(2),'kinds left',T([np.median(r[(d.k.values[q]==k)]) for k in range(6)],'%+5.1f'))
    b,r=fit(d[c].values[q].astype(float),[(f*(d.v.values/88)**.85)[q],d.ins.values[q],(d.z.values-2.4)[q],up[q],inn[q]]); print('    + rise, toward him',b.round(2),'left',r.std().round(2),'kinds left',T([np.median(r[(d.k.values[q]==k)]) for k in range(6)],'%+5.1f'))
