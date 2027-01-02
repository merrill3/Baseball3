import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
def wq(v,w,p):
    i=np.argsort(v); v=v[i]; w=w[i]; c=np.cumsum(w)-w/2; c/=w.sum(); return np.interp(np.array(p)/100,c,v)
P=[5,25,50,75,95]
def desc(name,q,c,w=None):
    v=q[c].values.astype(float); ok=~np.isnan(v); v=v[ok]; w=np.ones(len(v)) if w is None else w[ok]
    mu=(v*w).sum()/w.sum(); sd=np.sqrt((w*(v-mu)**2).sum()/w.sum())
    print('  %-22s n %7d mean %6.2f SD %5.2f | %s'%(name,len(v),mu,sd,T(wq(v,w,P),'%6.1f')))
if __name__=='__main__':
    m=mlb(); oa=ours(False)
    # own mean of bat speed over all tracked swings >=50
    def own(q,unit):
        b=q[(q.bs>=50)]; g=b.groupby(unit).bs; mu=g.mean(); n=g.size(); d=q.bs-q[unit].map(mu); d[(q[unit].map(n).fillna(0)<50)|(q.bs<50)]=np.nan; return d
    m['unit']=m.who*2+m.R; m['dbs']=own(m,'unit'); oa['dbs']=own(oa,'unit')
    o=oa[oa.res>0].copy()
    # tilt for ours: engine's dir.tilt
    mt=m[(m.res>0)&m.ev.notna()&m.la.notna()&m.bs.notna()&m.dep.notna()&m.mph.notna()].copy()
    print('MLB touched with ev, la, bat tracking: fair %d foul %d ; ours fair %d foul %d'%((mt.res==2).sum(),(mt.res==1).sum(),(o.res==2).sum(),(o.res==1).sum()))
    # cells for same-pitch weighting
    SI=np.nanpercentile(m.ins,[100/3,200/3]); HT=np.nanpercentile(m.z,[100/3,200/3])
    def cell(q): return q.kind*100+np.where(q.kind==0,np.digitize(q.mph,[93,96]),np.digitize(q.mph,[80,86]))*10+np.digitize(q.ins,SI)*3+np.digitize(q.z,HT)
    for q in (mt,o): q['cell']=cell(q)
    def wts(fair,foul):
        a=fair.cell.value_counts(normalize=True); b=foul.cell.value_counts(normalize=True); return fair.cell.map(b/a).fillna(0).values
    G=[('MLB fair',mt[mt.res==2],None),('MLB fair, fouls\' pitches',mt[mt.res==2],'w'),('MLB foul',mt[mt.res==1],None),
       ('ours fair',o[o.res==2],None),('ours fair, fouls\' pitch',o[o.res==2],'w'),('ours foul all',o[o.res==1],None),('ours glanced (1,2)',o[o.route<=2],None),('ours by lines (3-5)',o[(o.route>=3)&(o.route<=5)],None),('ours route2 back',o[o.route==2],None),('ours route3 beaten',o[o.route==3],None)]
    wm=wts(mt[mt.res==2],mt[mt.res==1]); wo=wts(o[o.res==2],o[o.res==1])
    for c,lab in (('la','launch angle'),('ev','exit speed'),('sq','exit speed / most (1.23 bat + .2116 pitch)'),('bs','bat speed'),('dbs','bat speed less own mean'),('ad','bat direction (+ pull)'),('aa','attack angle / climb'),('dep','depth out front, in'),('tl','swing path tilt'),('sl','swing length'),('ix','intercept x')):
        print('\n== %s : mean SD | 5 25 50 75 95'%lab)
        for n,q,w in G:
            if c not in q: continue
            ww=None if w is None else (wm if n.startswith('MLB') else wo)
            desc(n,q,c,ww)
    print('\n== shares of 100')
    for n,q,w in G:
        if w: continue
        print('  %-22s la<-20 %5.1f | la>50 %5.1f | la outside -20..50 %5.1f | sq>=.8 %5.1f | sq>=.8 & la in -20..50 %5.1f | sq<.8 & la in %5.1f | sq>=.8 & la out %5.1f | ev>=95 %5.1f'%(n,100*(q.la<-20).mean(),100*(q.la>50).mean(),100*((q.la<-20)|(q.la>50)).mean(),100*(q.sq>=.8).mean(),100*((q.sq>=.8)&(q.la>=-20)&(q.la<=50)).mean(),100*((q.sq<.8)&(q.la>=-20)&(q.la<=50)).mean(),100*((q.sq>=.8)&((q.la<-20)|(q.la>50))).mean(),100*(q.ev>=95).mean()))
