# 7b2g4f part 2: exit speed for each mph of bat speed over the hitter's own mean, in three pieces.   python3 -I -B -W ignore part2.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib750 import *
m,o=full(M()),full(U()); m=m[m.bs>=50].reset_index(drop=True); o=o[o.bs>=50].reset_index(drop=True)
def mk(q,mode='touched'): # dv from the unit's mean
    g=q.groupby('unit').bs; q=q.assign(dm=q.bs-g.transform('mean'),nu=g.transform('size'),b=np.digitize(q.dep,CUT)); return q[(q.nu>=50)&(q.dm.abs()<=10)].reset_index(drop=True)
def hold(q): return [(q.b==j).values for j in (0,1,2,4,5)]+[q.ins.values,q.z.values,q.ins.values**2,q.z.values**2,(q.kind==1).values,(q.kind==2).values]
def three(q,mlb_,y='ev',v='dm',t=''):
    d=q[v].values; b,e,Y=fit(q[y],[np.minimum(d,2),np.clip(d-2,0,2),np.maximum(d-4,0),q.mph.values]+hold(q),q.unit,q.cl,mlb_)
    if mlb_: Y=[fit(q[y][q.y==k],[x[(q.y==k).values] for x in [np.minimum(d,2),np.clip(d-2,0,2),np.maximum(d-4,0),q.mph.values]+hold(q)],q.unit[q.y==k],q.cl[q.y==k],True)[0] for k in (2024,2025,2026)]
    print('%-46s below +2 %+.2f (%.2f) | +2 to +4 %+.2f (%.2f) | past +4 %+.2f (%.2f) | n %d, past +2 %d, past +4 %d |'%(t,b[0],e[0],b[1],e[1],b[2],e[2],len(q),(d>2).sum(),(d>4).sum()),'each:',' ; '.join('%+.2f %+.2f %+.2f'%tuple(x[:3]) for x in Y))
air=lambda q:q[q.la.between(10,25)].reset_index(drop=True)
mf=mk(m[m.fair].reset_index(drop=True)); three(air(mf),True,t='PROOF MLB fair 10-25 (+.91 +.85 +.15)')
M1,O1=mk(m),mk(o); print('SD of speed over own mean: MLB %.2f, ours %.2f; SD of our dv %.2f, of it inside units with bs %.2f (correlation)'%(M1.dm.std(),O1.dm.std(),O1.dv.std(),np.corrcoef(O1.dm,O1.dv)[0,1]))
for nm,A in (('10 to 25',air),('all launches',lambda q:q)):
    a,b=A(M1),A(O1); print('\n==',nm,'all touched'); three(a,True,t='MLB'); three(b,False,t='ours, bs over own mean, losses paid'); three(b,False,'evw',t='ours, bs over own mean, as written'); three(b,False,v='dv',t='ours, engine dv, losses paid'); three(b,False,'evw','dv',t='ours, engine dv, as written')
    g=b[~b.gl].reset_index(drop=True); three(g,False,t='ours, bs, unglanced balls only'); three(g,False,v='dv',t='ours, engine dv, unglanced only')
    three(mk(o[o.fair].reset_index(drop=True)).pipe(A),False,t='ours, FAIR only, bs'); three(mf.pipe(A),True,t='MLB, FAIR only')
    BN=((-99,-2),(-2,2),(2,4),(4,99))
    for t,q,y,v in (('MLB',a,'ev','dm'),('ours paid, bs',b,'ev','dm'),('ours written, bs',b,'evw','dm'),('ours paid, dv',b,'ev','dv')): print('  ev mean | 25th 75th 90th, under -2, to +2, to +4, past: %-17s'%t,' ;  '.join(pq(q[y][(q[v]>l)&(q[v]<=h)]) for l,h in BN))
print('\nDepth of fast swings: share by band 1 to 6 of 100 (error on bands 5 and 6 together)')
for nm,A in (('all launches',lambda q:q),('10 to 25',air)):
    for t,q,v,ml in (('MLB',A(M1),'dm',True),('ours, bs',A(O1),'dm',False),('ours, dv',A(O1),'dv',False)):
        for c in (-99,2,4): x=q[q[v]>c]; z=ce(100.*(x.b>=4),x.cl,ml); print('  %-12s %-9s past %+d: '%(nm,t,c),T(100*np.bincount(x.b,minlength=6)/len(x)),'| 5 and 6: %.1f (%.1f) | mean depth %.1f, 25th 75th 90th %s'%(z[0],z[1],x.dep.mean(),T(np.percentile(x.dep,[25,75,90]))))
x=O1; print('our dv inside units by depth band:',T([x.dv[x.b==j].mean() for j in range(6)],'%.2f'),'| our bs over own mean',T([x.dm[x.b==j].mean() for j in range(6)],'%.2f'),'| MLB',T([M1.dm[M1.b==j].mean() for j in range(6)],'%.2f'))
