# 7b2g1h step 6: left-handed hitters against left-handers' sinkers after a point: what is left by height and side, why 2026 passes, and the tables for an outside question (every number the bench uses, the whole spread).   python3 -W ignore sinker.py POINT
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
nm=sys.argv[1]; Q=[.1,.5,.9]; Q5_=[.1,.25,.5,.75,.9]; q=setup(json.load(open('out/door-%s.json'%nm))); rng=np.random.default_rng(8); DD={}
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&(d.k==1)].reset_index(drop=True); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'sk'+os.path.basename(W))) for s in range(1,7)]; g=pd.read_pickle('/root/w/lead.pkl')[['game_pk','at_bat_number','pitch_number','hin','vaa']]; d=d.merge(g,on=['game_pk','at_bat_number','pitch_number'],how='left'); d['rs']=np.where(d.R,-1,1)*d.release_pos_x*-1; d['tow']=np.where(d.R,-1,1)*d.pfx_x*12; d['rise']=d.pfx_z*12
    for i,e in enumerate(ES): d['o%d'%i]=np.where(e.c>0,e.ad,np.nan); d['f%d'%i]=np.where(e.c>0,e.front,np.nan)
    d['mi']=np.mean([(e.c==0) for e in ES],0); d['fo']=np.mean([(e.c==1) for e in ES],0); DD[Y[0]]=d
def dif(D,qs=Q,a='ad',o='o'): t=D[D.c>0][a].dropna(); return np.mean([np.nanquantile(D['%s%d'%(o,i)],qs) for i in range(6)],0)-t.quantile(qs).values
def boot(D,key,f,n=150): G=list(D.groupby(key).indices.values()); return np.std([f(D.iloc[np.concatenate([G[j] for j in rng.integers(0,len(G),len(G))])]) for _ in range(n)],0)
L={y:D[(~D.R)&D.same].reset_index(drop=True) for y,D in DD.items()}
print('## %s, LvL sinkers: ours less MLB, direction 10 50 90 (pitchers redrawn; hitters redrawn) | place 10 50 90'%nm)
for y,D in L.items():
    for l,m in (('all',D.z>-9),('low, under 2',D.z<2),('2 to 3',D.z.between(2,3)),('high, over 3',D.z>3),('outside, under -.25',D.ins<-.25),('middle',D.ins.abs()<=.25),('inside, over .25',D.ins>.25),('high and inside',(D.z>2.75)&(D.ins>.25)),('high, not inside',(D.z>2.75)&(D.ins<=.25)),('not high, inside',(D.z<=2.75)&(D.ins>.25)),('not high, not inside',(D.z<=2.75)&(D.ins<=.25))):
        x=D[m]; print('  %d %-22s n %5d touched, %3d pitchers, %3d hitters | %s (%s; %s) | %s'%(y,l,(x.c>0).sum(),x.pitcher.nunique(),x.batter.nunique(),T(dif(x),'%+.1f'),T(boot(x,'pitcher',dif),'%.1f'),T(boot(x,'batter',dif),'%.1f'),T(dif(x,Q,'front','f'),'%+.1f')))
a,b=L[2024],L[2026]; pa,pb=set(a.pitcher),set(b.pitcher); ha,hb=set(a.batter),set(b.batter)
def two(f): # the change from 24-25 to 2026 with people redrawn, the same people drawn in both
    o={}
    for key in ('pitcher','batter'):
        U=np.array(sorted(set(a[key])|set(b[key]))); ga,gb=a.groupby(key).indices,b.groupby(key).indices; r=[]
        for _ in range(150): s=U[rng.integers(0,len(U),len(U))]; r.append(f(b.iloc[np.concatenate([gb[u] for u in s if u in gb])])-f(a.iloc[np.concatenate([ga[u] for u in s if u in ga])]))
        o[key]=np.std(r,0)
    return o
c=two(dif); print('## why 2026 passes: the miss 2026 less 24-25: %s (pitchers %s; hitters %s)'%(T(dif(b)-dif(a),'%+.1f'),T(c['pitcher'],'%.1f'),T(c['batter'],'%.1f')))
m=lambda D:D[D.c>0].ad.quantile(Q).values; u=lambda D:np.mean([np.nanquantile(D['o%d'%i],Q) for i in range(6)],0); print('  MLB\'s own direction 24-25 %s, 2026 %s; ours %s, %s'%(T(m(a)),T(m(b)),T(u(a)),T(u(b))))
for l,k,s,t in (('pitchers','pitcher',pa,pb),('hitters','batter',ha,hb)):
    for n,x in (('24-25, in both',a[a[k].isin(t)]),('24-25 only',a[~a[k].isin(t)]),('2026, in both',b[b[k].isin(s)]),('2026 only',b[~b[k].isin(s)])): print('  %-9s %-15s n %5d, %3d of them | %s (%s)'%(l,n,(x.c>0).sum(),x[k].nunique(),T(dif(x),'%+.1f'),T(boot(x,k,dif),'%.1f')))
for y in (2024,2025): x=a[(a.yr if 'yr' in a else a.game_year)==y]; print('  %d alone n %5d | %s (%s)'%(y,(x.c>0).sum(),T(dif(x),'%+.1f'),T(boot(x,'pitcher',dif),'%.1f')))
print('  the same swings weighed: 24-25 with 2026\'s share of high/inside cells, and the other way:',end=' ')
def rew(X,Z): h=lambda D:(D.z>3)*3+(D.z>2)*3+(D.ins>.25)*1+(D.ins>-.25)*1; r=(h(Z).value_counts(normalize=True)/h(X).value_counts(normalize=True)).reindex(range(9)).fillna(0); w=h(X).map(r).values; j=rng.choice(len(X),60000,p=w/w.sum()); return dif(X.iloc[j])
print(T(rew(a,b),'%+.1f'),'|',T(rew(b,a),'%+.1f'))
print('## the tables for an outside question: LvL sinkers and, beside them, the other three pairs; 10 25 50 75 90')
for y,D in DD.items():
    pr=((~D.R)*2+(~D.same)*1).values
    for p,n in enumerate(['RvR','RvL','LvL','LvR']):
        x=D[pr==p]; t=x[x.c>0]; print('  %d %s swings %d touched %d | missed %.1f (ours %.1f) | fouls of touched %.1f (ours %.1f)'%(y,n,len(x),len(t),100*(x.c==0).mean(),100*x.mi.mean(),100*(t.c==1).mean(),100*x.fo.sum()/(1-x.mi).sum()))
        for l,k in (('mph','v'),('mph under the fastball','gap'),('side, ft in','ins'),('height, ft','z'),('break toward, in','tow'),('rise, in','rise'),('release side, ft','rs'),('extension, ft','release_extension'),('angle toward, deg','hin'),('angle down, deg','vaa'),('bat speed','bat_speed')): print('      %-24s %s'%(l,T(x[k].dropna().quantile(Q5_).values,'%7.2f')))
        for l,k,o in (('place, in','front','f'),('direction, deg','ad','o')): print('      %-24s %s | ours %s'%(l,T(t[k].dropna().quantile(Q5_).values,'%7.1f'),T(np.mean([np.nanquantile(x['%s%d'%(o,i)],Q5_) for i in range(6)],0),'%7.1f')))
        for z0,z1 in ((0,2),(2,3),(3,6)):
            for s0,s1 in ((-3,-.25),(-.25,.25),(.25,3)):
                c=x[x.z.between(z0,z1)&x.ins.between(s0,s1)]; w=c[c.c>0]
                if len(w)>=150: print('      height %g-%g side %+.2f-%+.2f n %5d | place MLB %s ours %s | direction MLB %s ours %s'%(z0,z1,s0,s1,len(w),T(w.front.quantile(Q5_).values,'%3.0f'),T(np.mean([np.nanquantile(c['f%d'%i],Q5_) for i in range(6)],0),'%3.0f'),T(w.ad.quantile(Q5_).values,'%+4.0f'),T(np.mean([np.nanquantile(c['o%d'%i],Q5_) for i in range(6)],0),'%+4.0f')))
