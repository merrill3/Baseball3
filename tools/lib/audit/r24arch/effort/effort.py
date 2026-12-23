# Poking at the "effort dial" (Dec 23). MLB 2021-26, four-seamers and sinkers unless said. Questions fixed before any result:
# A do pitchers throw harder when it matters (two strikes, runners in scoring position, late and close)? B what does an extra mph buy and
# cost within a pitcher (whiffs, zone, runs), read across outings? C does a hot start to a start fade faster? D is time missed (no pitch for
# 30+ days, or the rest of the season from before Aug 15) likelier for harder throwers, or after an outing above one's own speed?
# D's proxy mixes injuries with demotions, so only pitchers with 1,000+ pitches in the season before are read.
import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','game_date','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type','release_speed','description','inning','balls','strikes','on_2b','on_3b','zone','delta_run_exp','stand','age_pit']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}
IZ={'heart','shadowIn'}  # the caches name zones, not numbers
def f(a):
    y,c=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]).sort_values(['game_pk','at_bat_number','pitch_number'])
    s=d.groupby(['game_pk','inning_topbot']).pitcher.first().rename('s').reset_index(); d=d.merge(s); d['sp']=d.pitcher==d.s; d['pc']=d.groupby(['game_pk','pitcher']).cumcount()+1; d['y']=y
    q=d[d.pitch_type.isin(['FF','SI'])&d.release_speed.notna()].copy(); g=['pitcher','pitch_type','sp']; q['v']=q.release_speed-q.groupby(g).release_speed.transform('mean'); q['n']=q.groupby(g).v.transform('size'); q=q[q.n>=100]
    q['risp']=(q.on_2b.notna()|q.on_3b.notna())*1; q['two']=(q.strikes==2)*1; q['sw']=q.description.isin(S); q['wh']=q.description.isin(W)*1.; q['iz']=q.zone.isin(IZ)*1.; q['rv']=-q.delta_run_exp.fillna(0)*100
    A=q.groupby(['pitcher','sp','two','risp']).v.agg(['sum','size']).reset_index()
    # B: the outing's own speed over the season's, against the outing's fastball results; count and side taken out
    k=['pitch_type','balls','strikes','stand','sp']
    for c0 in ('iz','rv'): q[c0]-=q.groupby(k)[c0].transform('mean')
    q['whx']=(q.wh-q[q.sw].groupby(k).wh.transform('mean')).where(q.sw)
    o=q.groupby(['pitcher','game_pk','sp']).agg(v=('v','mean'),n=('v','size'),wn=('whx','count'),ws=('whx','sum'),iz=('iz','sum'),rv=('rv','sum')).reset_index()
    # odd pitches give the speed, even ones the results, so a pitch's own speed isn't behind both
    q['odd']=q.groupby(['pitcher','game_pk']).cumcount()%2; od=q[q.odd==1].groupby(['pitcher','game_pk','sp']).v.mean(); ev=q[q.odd==0].groupby(['pitcher','game_pk','sp']).agg(n=('v','size'),wn=('whx','count'),ws=('whx','sum'),iz=('iz','sum'),rv=('rv','sum')); B=ev.join(od).dropna().reset_index()
    B['v']-=B.groupby(['pitcher','sp']).v.transform('mean')
    # C: starts: speed over own norm in pitches 1-20 (over the norm there) against the drop by 61-90
    t=q[q.sp]; e=t[t.pc<=20].groupby(['pitcher','game_pk']).v.mean(); l=t[(t.pc>60)&(t.pc<=90)].groupby(['pitcher','game_pk']).v.mean(); m=t[(t.pc>20)&(t.pc<=40)].groupby(['pitcher','game_pk']).v.mean(); Cc=pd.concat([e.rename('e'),l.rename('l'),m.rename('m')],axis=1).dropna().reset_index()
    for x in 'elm': Cc[x]-=Cc.groupby('pitcher')[x].transform('mean')
    # D: outings
    d['date']=pd.to_datetime(d.game_date); O=d.groupby(['pitcher','date']).agg(n=('pc','size'),sp=('sp','max'),age=('age_pit','first')).reset_index().sort_values(['pitcher','date']); vv=q.groupby(['pitcher',q.game_date.pipe(pd.to_datetime)]).agg(raw=('release_speed','mean'),dv=('v','mean')).reset_index().rename(columns={'game_date':'date'}); O=O.merge(vv,how='left'); O['next']=O.groupby('pitcher').date.shift(-1); O['y']=y; end=d.date.max()
    O['gap']=(O.next-O.date).dt.days; O['miss']=((O.gap>=30)|(O.next.isna()&(O.date<pd.Timestamp(f'{y}-08-15'))))*1.; O=O[O.date<pd.Timestamp(f'{y}-08-15')]
    O['cum']=O.groupby('pitcher').n.cumsum(); tot=d.groupby('pitcher').size().rename('tot').reset_index().assign(y=y)
    return A.assign(y=y),B.assign(y=y),Cc,O,tot
def boot(G,B=600):
    r=np.random.default_rng(1); b=[(lambda x:x[0]/x[1])(G[r.integers(0,len(G),len(G))].sum(0)) for _ in range(B)]; return "%+.2f [%+.2f, %+.2f]"%(G[:,0].sum()/G[:,1].sum(),*np.percentile(b,[2.5,97.5]))
if __name__=='__main__':
    import pickle,os,sys; K=sys.argv[1]
    if not os.path.exists(K):
        with P(4) as e: pickle.dump(list(e.map(f,[(y,'cache-v3' if y<2024 else 'cache') for y in range(2021,2027)])),open(K,'wb'))
    R=pickle.load(open(K,'rb'))
    A,B,Cc,O,T=[pd.concat([r[i] for r in R]) for i in range(5)]
    print('A. speed over own norm, mph'); 
    for sp in (True,False): print('  starters ' if sp else '  relievers',{(t,r):round(A[(A.sp==sp)&(A.two==t)&(A.risp==r)]['sum'].sum()/A[(A.sp==sp)&(A.two==t)&(A.risp==r)]['size'].sum(),2) for t in (0,1) for r in (0,1)},'(two strikes, scoring position)')
    print('B. an outing 1 mph above own norm (speed from half the fastballs, results from the other half):')
    for sp in (True,False):
        z=B[B.sp==sp]; o=[]
        for nm,num,den,k in (('whiffs, points','ws','wn',100),('in the zone, points','iz','n',100),('runs saved per 100','rv','n',1)):
            G=pd.DataFrame({'p':z.pitcher,'a':k*z[num]*z.v,'b':z[den]*z.v**2}).groupby('p').sum().values; o.append(nm+' '+boot(G))
        print('  starters ' if sp else '  relievers',' | '.join(o))
    G=pd.DataFrame({'p':Cc.pitcher,'a':(Cc.l-Cc.m)*Cc.e,'b':Cc.e**2}).groupby('p').sum().values; G2=pd.DataFrame({'p':Cc.pitcher,'a':Cc.l*Cc.e,'b':Cc.e**2}).groupby('p').sum().values
    print('C. 1 mph hotter in pitches 1-20: later speed (61-90) moves',boot(G2),'| change from 21-40 to 61-90',boot(G))
    T['y']+=1; O=O.merge(T.rename(columns={'tot':'prev'}),on=['pitcher','y']); O=O[(O.prev>=1000)&O.raw.notna()].copy(); print('D. outings',len(O),'pitchers',O.pitcher.nunique(),'long absences',int(O.miss.sum()))
    for sp in (True,False):
        z=O[O.sp==sp].copy(); z['q']=pd.qcut(z.raw,3,labels=['slow third','middle','hard third']); ex=z.groupby('q',observed=True); print('  starters ' if sp else '  relievers','absences per 100 outings:',(100*ex.miss.mean()).round(2).to_dict(),'mean mph',ex.raw.mean().round(1).to_dict())
        X=np.column_stack([np.ones(len(z)),z.raw-z.raw.mean(),z.dv,z.age-29,z.n/20,(z.cum/1000)]).astype(float); 
        def fit(z,X): 
            b=np.zeros(X.shape[1]); b[0]=-4
            for _ in range(15): p=1/(1+np.exp(-X@b)); H=(X*(p*(1-p))[:,None]).T@X; b=b+np.linalg.solve(H+1e-9*np.eye(len(b)),X.T@(z.miss.values.astype(float)-p))
            return b
        b=fit(z,X); ids=pd.factorize(z.pitcher)[0]; order=[np.where(ids==i)[0] for i in range(ids.max()+1)]; r=np.random.default_rng(2); bs=[]
        for _ in range(150): ix=np.concatenate([order[i] for i in r.integers(0,len(order),len(order))]); bs.append(fit(z.iloc[ix],X[ix]))
        lo,hi=np.percentile(bs,[2.5,97.5],axis=0); print('     odds x:',' | '.join(f'{n} {np.exp(b[i]):.2f} [{np.exp(lo[i]):.2f}, {np.exp(hi[i]):.2f}]' for i,n in ((1,'a harder thrower by 1 mph'),(2,'this outing 1 mph above own norm'),(3,'a year older'),(4,'20 more pitches'),(5,'1,000 more pitches this season'))))
