# Does a pitcher throw his OWN best pitch more with two strikes than its type, side and count say? (before step 4; Dec 23.) Written before any result.
# "Best" by LAST season (so this season's luck isn't in it), two ways: A the most whiffs a swing above its type's mean by role and side (what our
# Mastery is); B the most raw whiffs. Expected: the type x side x count table (own use x ratio, re-summed over the arsenal). Read: the factor on the
# best pitch's weight that makes its expected use at two strikes the observed one, and the same before two strikes (should be about 1). 2024-26;
# 300+ pitches this season and last, best pitch with 60+ swings last season, 5 %+ use this season. Intervals over pitchers.
import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type','stand','p_throws','balls','strikes','description']; T=['FF','SI','FC','SL','ST','CU','CH','FS']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}
def f(y):
    c='cache-v3' if y<2024 else 'cache'; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]); d['pitch_type']=d.pitch_type.replace({'KC':'CU','SV':'ST'}); d=d[d.pitch_type.isin(T)&(d.balls<4)&(d.strikes<3)]
    d['same']=(d.stand==d.p_throws)*1; d['sw']=d.description.isin(S); d['wh']=d.description.isin(W)
    u=d.groupby(['pitcher','pitch_type','same','balls','strikes']).size().rename('n').reset_index(); w=d.groupby(['pitcher','pitch_type','same']).agg(s=('sw','sum'),w=('wh','sum')).reset_index(); return y,u,w
if __name__=='__main__':
    with P(4) as e: R={y:(u,w) for y,u,w in e.map(f,range(2023,2027))}
    rng=np.random.default_rng(1)
    for how in 'AB':
        rows=[]
        for y in (2024,2025,2026):
            u,w=R[y][0],R[y-1][1]; m=w.groupby(['pitch_type','same'])[['s','w']].sum(); m=(m.w/m.s).rename('m').reset_index(); w=w.merge(m); w['e']=w.s*w.m if how=='A' else 0
            q=w.groupby(['pitcher','pitch_type'])[['s','w','e']].sum().reset_index(); q=q[q.s>=60]; q['v']=(q.w-q.e)/q.s
            tot=u.groupby('pitcher').n.sum(); own=u.groupby(['pitcher','pitch_type']).n.sum().rename('o').reset_index(); own['o']/=own.pitcher.map(tot); own=own[own.pitcher.map(tot)>=300]
            q=q.merge(own); q=q[q.o>=.05]; q=q[q.groupby('pitcher').v.transform('size')>=2]; best=q.sort_values('v').groupby('pitcher').tail(1).set_index('pitcher').pitch_type
            # ratio table: use in the cell over own use, pooled
            c=u.groupby(['pitcher','same','balls','strikes']).n.sum().rename('N').reset_index(); x=c.merge(own); x=x.merge(u,how='left').fillna({'n':0}); g=x.assign(e=x.N*x.o).groupby(['pitch_type','same','balls','strikes'])[['n','e']].sum(); r=(g.n/g.e).rename('r').reset_index()
            x=x.merge(r); x['wt']=x.o*x.r; x['tw']=x.groupby(['pitcher','same','balls','strikes']).wt.transform('sum'); x['p']=x.wt/x.tw; b=x[x.pitch_type==x.pitcher.map(best)]; rows.append(b.assign(y=y))
        b=pd.concat(rows); 
        for nm,k in (('two strikes',b.strikes==2),('before two strikes',b.strikes<2)):
            z=b[k]; ids=z.pitcher.unique(); G={i:v for i,v in z.groupby('pitcher')}; A=[(v.N.values,v.p.values,v.n.sum()) for v in G.values()]
            def fac(sel):
                N=np.concatenate([A[i][0] for i in sel]); p=np.concatenate([A[i][1] for i in sel]); n=sum(A[i][2] for i in sel); lo,hi=.3,4.
                for _ in range(40):
                    k=(lo*hi)**.5; lo,hi=(k,hi) if (N*k*p/(k*p+1-p)).sum()<n else (lo,k)
                return k
            f0=fac(range(len(A))); bs=[fac(rng.integers(0,len(A),len(A))) for _ in range(150)]; print('best by',{'A':'whiffs above its type','B':'raw whiffs'}[how],'|',nm,'| used %.1f %% of pitches, the table says %.1f %% | factor %.2f [%.2f, %.2f] | %d pitchers'%(100*z.n.sum()/z.N.sum(),100*(z.N*z.p).sum()/z.N.sum(),f0,*np.percentile(bs,[2.5,97.5]),len(A)))
