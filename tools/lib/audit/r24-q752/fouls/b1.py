import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/fouls'); from vlib import *
if __name__=='__main__':
    m=mlb(); o=ours(True)
    mt=m[(m.res>0)&m.bs.notna()&m.dep.notna()&m.ins.notna()].copy(); SI=np.nanpercentile(m.ins,[100/3,200/3]); print('side thirds (ft toward batter):',SI)
    ED=np.arange(9,52,3)
    for q in (mt,o): q['k']=np.digitize(q.dep,ED); q['sd']=np.digitize(q.ins,SI); q['f']=100.*(q.res==1)
    def e_m(x,c='f'):
        # error by batter cluster: linearised
        y=x[c].values; mu=y.mean(); r=np.bincount(pd.factorize(x.who)[0],y-mu); return np.sqrt((r**2).sum())/len(y)
    def e_o(x,c='f'):
        g=x.groupby('y')[c].mean(); return g.std(ddof=1)/np.sqrt(len(g))
    SN=('ALL','outside','middle','inside')
    for s in range(-1,3):
        a=mt if s<0 else mt[mt.sd==s]; b=o if s<0 else o[o.sd==s]
        print('\n== %s : depth step | MLB n, foul of 100 touched (err) | ours n, foul (err), of them glanced | MLB foul ev 10 25 50 75 90, 95up of 100, squared>=.8 | ours foul same | ours lines-only fouls 10 50 90 | fair ev median MLB, ours'%SN[s+1])
        for k in range(len(ED)+1):
            x=a[a.k==k]; y=b[b.k==k]
            if len(x)<300 or len(y)<300: continue
            fx=x[(x.res==1)&x.ev.notna()]; fy=y[y.res==1]; ly=fy[fy.route>=3]
            lab='under 9' if k==0 else '%d-%d'%(ED[k-1],ED[k-1]+3) if k<len(ED) else '51 up'
            print('  %-7s | %6d %5.1f (%.1f) | %6d %5.1f (%.1f) gl %4.1f | %s %5.1f %5.1f | %s %5.1f %5.1f | %s | %5.1f %5.1f'%(lab,len(x),x.f.mean(),e_m(x),len(y),y.f.mean(),e_o(y),100*(y.route<=2).mean(),T(pct(fx.ev)),100*(fx.ev>=95).mean(),100*(fx.sq>=.8).mean(),T(pct(fy.ev)),100*(fy.ev>=95).mean(),100*(fy.sq>=.8).mean(),T(pct(ly.ev,[10,50,90])) if len(ly)>50 else '   ..',x.ev[x.res==2].median(),y.ev[y.res==2].median()))
    # does MLB's deep foul go soft and the far-out one hard? mean bat speed by depth for fouls
    print('\n== MLB fouls by depth: bat speed mean, bat direction mean, launch mean/SD, la>50 share, la<-20 share ; ours fouls same')
    for k in range(len(ED)+1):
        x=mt[(mt.k==k)&(mt.res==1)&mt.ev.notna()]; y=o[(o.k==k)&(o.res==1)]
        if len(x)<300: continue
        lab='under 9' if k==0 else '%d-%d'%(ED[k-1],ED[k-1]+3) if k<len(ED) else '51 up'
        print('  %-7s MLB bs %5.1f ad %+5.1f la %5.1f (%4.1f) >50: %4.1f <-20: %4.1f | ours bs %5.1f ad %+5.1f la %5.1f (%4.1f) >50: %4.1f <-20: %4.1f'%(lab,x.bs.mean(),x.ad.mean(),x.la.mean(),x.la.std(),100*(x.la>50).mean(),100*(x.la<-20).mean(),y.bs.mean(),y.ad.mean(),y.la.mean(),y.la.std(),100*(y.la>50).mean(),100*(y.la<-20).mean()))
