# 7b2r4 (561), part 5: the batter's third on the new clocks (unsure .5, the price, care .3), by direction and launch: went (and reached) of 100 doubles and triples, MLB > build > ours; and the balls our field cuts off short of the wall in most tosses, which MLB made doubles and triples of. Then fielders: how much later or sooner than the rest one is, at the same seconds and arm (men61.py's way).   python3 -W ignore trip61.py
from build61 import *
D3=(('left line',-60,-38),('left 24-38',-38,-24),('left gap',-24,-12),('center',-12,12),('right gap',12,24),('right 24-38',24,38),('right line',38,60),('all',-60,60))
def job(ys):
    q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind=='b3')&q.y.isin(ys)].sort_values('id').copy(); x['m']=new(x); x['mo']=spare(x,P0); W=(x.wall*x.w).groupby(x.id).transform('sum'); s='\n%s: %d doubles and triples, %.0f%% off the wall on our field, %.0f%% of MLB\'s triples there'%(ys,x.id.nunique(),100*(W>.5).groupby(x.id).first().mean(),100*(W>.5).groupby(x.id).first()[x.groupby('id').out.first().eq(0)&x.groupby('id').tried.first().eq(1)].mean()); e=.5; ask=np.hypot(e,.12)*zz(.73)+.3
    for t,m in (('off our wall',W>.5),('cut off by ours',W<=.5)):
        for l,h in ((-90,14),(14,20),(20,28),(28,60)):
            s+='\n  %-16s launch %3d to %d'%(t,l,h)
            for n,a,b in D3:
                z=x[m&x.la.between(l,h,inclusive='left')&(x.dirr if 0 else x.p).between(a,b)]
                if z.id.nunique()<30: s+=' | %s .'%n; continue
                d=Data(z); r=d.rate(curves(0,1.1,e,ask,0,.01)); o=Data(z,'mo').rate(curves(0,1.1,.14,.35,0,0)); p=d.t.mean(); s+=' | %s %d: %.0f (%.1f) > %.0f > %.0f'%(n,d.n,100*p,100*(p*(1-p)/d.n)**.5,r[0],o[0])
    return s
def fld(k):
    x=pd.concat([frame((y,),k) for y in (2024,2025,2026)]).sort_values('id'); x['m']=new(x); d=Data(x); b=max((d.ll(curves(0,LUCK(k),E,a,0,.01)),E,a) for E in (.17,.25,.35,.5,.7) for a in np.arange(-.6,1.6,.1)); f=lambda g:1-np.bincount(d.inv,d.w*curves(g,LUCK(k),b[1],b[2],0,.01)[0][d.k],d.n); e=f(0); g=x.groupby('id').first(); return pd.DataFrame(dict(who=g.fid.values,r=d.t-e,v=e*(1-e),s=(f(.1)-e)/.1))
if __name__=='__main__':
    KK=[k for k in KIND if k!='f12']
    with Pool(4) as p: T=p.map_async(job,[(2024,2025),(2026,)]); D=pd.concat(p.map(fld,KK)); print(''.join(T.get()))
    a=D.dropna().groupby('who').sum(); a=a[a.s>3]; t=a.r/a.s; w=1/(a.v/a.s**2+.01); mu=np.average(t,weights=w); T=max(0,(w*((t-mu)**2-a.v/a.s**2)).sum()/w.sum())**.5; print('\n%d outfielders: runners get this much more or less time against one at the same arm and ball: sd %.3f s (10th to 90th %.2f), luck out'%(len(a),T,2.56*T))
