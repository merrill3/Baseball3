# 7b2g1k job 1: the three cells without a cause, for outside question 12: right-handed hitters v left-handers' sliders, left-handed hitters v right-handers' curves, right-handed hitters v right-handers' curves. m8's swings beside MLB's.   python3 -W ignore q12.py m8
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Q7=[.05,.1,.25,.5,.75,.9,.95]; Q=[.1,.5,.9]; q=setup(json.load(open('out/door-%s.json'%sys.argv[1]))); rng=np.random.default_rng(12); PN=['RvR','RvL','LvL','LvR']; NE=6; AR=pd.read_pickle('/root/w/arm.pkl')[['game_pk','at_bat_number','pitch_number','arm_angle']].drop_duplicates(['game_pk','at_bat_number','pitch_number'])
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&d.k.isin([3,4])].reset_index(drop=True).merge(AR,on=['game_pk','at_bat_number','pitch_number'],how='left'); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'qz'+os.path.basename(W))) for s in range(1,NE+1)]; T_=d.c.values>0; OA=[np.where(e.c>0,e.ad,np.nan) for e in ES]; OF=[np.where(e.c>0,e.front,np.nan) for e in ES]; MA=np.where(T_,d.ad,np.nan); MF=np.where(T_,d.front,np.nan); MI=np.mean([(e.c==0).values for e in ES],0); pr=((~d.R)*2+(~d.same)*1).values; tw=(np.where(d.R,-1,1)*d.pfx_x*12)
    f=lambda j,A=MA,O=OA,qq=Q:np.mean([np.nanquantile(o[j],qq) for o in O],0)-np.nanquantile(A[j],qq)
    def er(j,qq=Q,n=100):
        V=0
        for key in ('pitcher','batter'): c=pd.factorize(d[key].values[j])[0]; G=np.split(j[np.argsort(c,kind='stable')],np.cumsum(np.bincount(c))[:-1]); V=V+np.var([f(np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]),qq=qq) for _ in range(n)],0)
        return np.sqrt(V)
    print('##',Y,'types in the cells:',d.groupby('k').pitch_type.value_counts().to_dict())
    for k,p,nm in ((3,1,'RvL slider'),(4,3,'LvR curve'),(4,0,'RvR curve')):
        J=np.flatnonzero((d.k==k).values&(pr==p)); n=T_[J].sum(); print('#### %s %s: touched %d of %d swings, %d pitchers, %d hitters; missed MLB %.1f ours %.1f of 100'%(Y,nm,n,len(J),d.pitcher.values[J].size and len(np.unique(d.pitcher.values[J])),len(np.unique(d.batter.values[J])),100*(~T_[J]).mean(),100*MI[J].mean()))
        o7=lambda O:np.mean([np.nanquantile(o[J],Q7) for o in O],0); print('  direction 5 10 25 50 75 90 95: MLB %s | ours %s | less %s (%s)'%(T(np.nanquantile(MA[J],Q7),'%+.1f'),T(o7(OA),'%+.1f'),T(f(J,qq=Q7),'%+.1f'),T(er(J,Q7),'%.1f'))); print('  place     5 10 25 50 75 90 95: MLB %s | ours %s'%(T(np.nanquantile(MF[J],Q7),'%.1f'),T(o7(OF),'%.1f')))
        v=d.v.values; z=d.z.values; s=d.ins.values; st=d.strikes.values; b=d.balls.values; g=d.gap.values; C=[]
        for lab,x in (('speed, mph',v),('height, ft',z),('side, ft inside',s),('mph under his fastball',g),('break toward the hitter, in',tw),('rise, in',d.pfx_z.values*12),('arm angle, deg',d.arm_angle.values)): e=np.nanquantile(x[J],[1/3,2/3]); C+=[('%s under %.1f'%(lab,e[0]),x<e[0]),('%s %.1f to %.1f'%(lab,*e),(x>=e[0])&(x<=e[1])),('%s over %.1f'%(lab,e[1]),x>e[1])]
        C+=[('no strikes',st==0),('one strike',st==1),('two strikes',st==2),('hitter ahead',b>st),('fair balls only',None)]+[('type '+t,(d.pitch_type==t).values) for t in ('SL','ST','SV','CU','KC')]
        for lab,m in C:
            if m is None: jj=J; ff=lambda j:np.mean([np.nanquantile(np.where(e.c.values[j]==2,e.ad.values[j],np.nan),Q) for e in ES],0)-np.nanquantile(np.where(d.c.values[j]==2,d.ad.values[j],np.nan),Q); print('    %-42s n %5d | direction less MLB 10 50 90 %s'%(lab,(d.c.values[J]==2).sum(),T(ff(J),'%+.1f'))); continue
            j=J[m[J]]; n=T_[j].sum()
            if n<300: continue
            print('    %-42s n %5d | direction MLB %s ours %s less %s (%s) | place less MLB %s'%(lab,n,T(np.nanquantile(MA[j],Q),'%+.0f'),T(np.mean([np.nanquantile(o[j],Q) for o in OA],0),'%+.0f'),T(f(j),'%+.1f'),T(er(j,n=50),'%.1f'),T(f(j,MF,OF),'%+.1f')))
        print('    at the same place, the middle of the direction, MLB | ours | n: ',' ; '.join('%d-%d in %+.1f | %+.1f | %d'%(a,c,np.nanmedian(MA[J][(MF[J]>=a)&(MF[J]<c)]),np.nanmean([np.nanmedian(o[J][(u[J]>=a)&(u[J]<c)]) for o,u in zip(OA,OF)]),((MF[J]>=a)&(MF[J]<c)).sum()) for a,c in ((0,20),(20,25),(25,30),(30,36),(36,42),(42,60))))
        B=np.arange(0,82,2.); h=np.histogram(MF[J][~np.isnan(MF[J])],B)[0]; r=[]
        for o,u in zip(OA,OF): ok=~np.isnan(o[J])&~np.isnan(u[J]); a,x=o[J][ok],u[J][ok]; i=np.clip(np.digitize(x,B)-1,0,len(h)-1); w=(h/np.maximum(np.histogram(x,B)[0],1))[i]; t=np.argsort(a); c=np.cumsum(w[t])/w.sum(); r.append([a[t][np.searchsorted(c,y)] for y in Q])
        print('    with MLB\'s own places given to ours, direction less MLB 10 50 90: %s'%T(np.mean(r,0)-np.nanquantile(MA[J],Q),'%+.1f'))
