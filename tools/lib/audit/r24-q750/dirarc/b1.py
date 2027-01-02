import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); m['cl']=m.who; o['cl']=o.y
CUT=[17.8,24.0,28.4,32.9,39.6]; SC=[-.304,.168]; SN=('outside','middle','inside'); ED=np.arange(12,49,3)
def prep(q): q=q[q[['bs','dep','ins','mph','z']].notna().all(axis=1)].reset_index(drop=True); q['side']=np.digitize(q.ins,SC); q['v']=np.digitize(q.mph,[86,93]); q['k']=np.digitize(q.dep,ED)-1; return q
M,O=prep(m),prep(o); print('n with bat and depth: MLB %d (fair %d) ours %d'%(len(M),M.fair.sum(),len(O)))
def slope(q,mlb_): # within-unit OLS of bs on dep, dep within 17.8..39.6
    q=q[(q.dep>=CUT[0])&(q.dep<CUT[4])]
    if len(q)<50: return np.nan,np.nan,len(q)
    u=pd.factorize(q.unit)[0]; n=np.bincount(u); x=q.dep.values-(np.bincount(u,q.dep.values)/n)[u]; y=q.bs.values-(np.bincount(u,q.bs.values)/n)[u]; b=(x*y).sum()/(x*x).sum()
    if mlb_: e=y-b*x; c=pd.factorize(q.cl)[0]; s=np.bincount(c,x*e); return b,np.sqrt((s**2).sum())/(x*x).sum(),len(q)
    Y=[]
    for s in np.unique(q.cl): i=(q.cl==s).values; Y.append((x[i]*y[i]).sum()/(x[i]*x[i]).sum())
    return b,np.std(Y,ddof=1)/np.sqrt(len(Y)),len(q)
f3=lambda r:'%+.3f(%.3f)'%r[:2]
for fl in (50,0,60):
    print('\n== floor on bat speed %d mph: within-batter slope, mph an inch, depth 17.8 to 39.6: MLB | ours'%fl)
    a,b=M[M.bs>=fl],O[O.bs>=fl]
    for t,fa,fb in [('all',a,b)]+[(SN[s],a[a.side==s],b[b.side==s]) for s in range(3)]:
        print('  %-8s all speeds %s | %s'%(t,f3(slope(fa,True)),f3(slope(fb,False))),' '.join('; %s %s | %s'%(('under 86','86-93','93 up')[v],f3(slope(fa[fa.v==v],True)),f3(slope(fb[fb.v==v],False))) for v in range(3)))
    print('  MLB fair only %s, foul only %s | ours fair(6) %s, line fouls %s, glanced %s, unglanced %s'%(f3(slope(a[a.fair],True)),f3(slope(a[~a.fair],True)),f3(slope(b[b.route==6],False)),f3(slope(b[b.route.isin([3,4,5,7])],False)),f3(slope(b[b.route<=2],False)),f3(slope(b[b.route>=3],False))))
    print('  by kind (fast, breaking, offspeed): MLB',' '.join(f3(slope(a[a.kind==k],True)) for k in range(3)),'| ours',' '.join(f3(slope(b[b.kind==k],False)) for k in range(3)))
    print('  by hand R, L: MLB',' '.join(f3(slope(a[a.R==r],True)) for r in (True,False)),'| ours',' '.join(f3(slope(b[b.R==r],False)) for r in (True,False)))
    print('  years: MLB',' '.join('%+.3f'%slope(a[a.y==y],True)[0] for y in (2024,2025,2026)),'| under 50 of 100: MLB %.2f ours %.2f ; at 12-18 in: %.2f %.2f ; at 39-48: %.2f %.2f'%(100*(M.bs<50).mean(),100*(O.bs<50).mean(),100*(M.bs<50)[M.dep.between(12,18)].mean(),100*(O.bs<50)[O.dep.between(12,18)].mean(),100*(M.bs<50)[M.dep.between(39,48)].mean(),100*(O.bs<50)[O.dep.between(39,48)].mean()))
    pm=lambda q,mlb_:' '.join('%.1f'%q.bs[q.k==j].mean() for j in range(12))
    print('  plain means by 3-in step from 12: MLB',pm(a,1)); print('                                     ours',pm(b,0)); print('   n MLB',[int((a.k==j).sum()) for j in range(12)],'ours',[int((b.k==j).sum()) for j in range(12)])
    for v in range(3): print('   %-8s MLB'%('under 86','86-93','93 up')[v],pm(a[a.v==v],1),'| ours',pm(b[b.v==v],0))
