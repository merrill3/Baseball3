import pandas as pd,numpy as np,glob
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','inning_topbot','at_bat_number','pitch_number','pitcher','pitch_type','stand','balls','strikes','description','delta_run_exp']
W={'swinging_strike','swinging_strike_blocked','foul_tip','missed_bunt'}
S=W|{'foul','hit_into_play'}
def f(y):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/cache/pitches-{y}*.tsv.gz')])
    d['t']=d.pitch_type.replace({'KC':'CU','SV':'CU','FO':'FS'}); d=d[d.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]
    st=d.sort_values(['at_bat_number','pitch_number']).groupby(['game_pk','inning_topbot']).pitcher.first().rename('s').reset_index(); d=d.merge(st); d['sp']=d.pitcher==d.s
    n=d.groupby('pitcher').t.transform('size'); d=d[n>=300].copy(); d['u']=d.groupby(['pitcher','t']).t.transform('size')/n[d.index]; d['rp']=~(d.groupby('pitcher').sp.transform('mean')>.5)
    d['sw']=d.description.isin(S); d['wh']=d.description.isin(W)*1.; d['y']=y
    g=['t','stand','balls','strikes','rp']; d['rv']=-d.delta_run_exp.fillna(0)
    d['rvx']=(d.rv-d.groupby(g).rv.transform('mean'))*100
    s=d[d.sw]; d.loc[s.index,'whx']=(s.wh-s.groupby(g).wh.transform('mean'))*100
    # predictability: this pitcher's share of the type in this side x count
    c=['pitcher','stand','balls','strikes']; m=d.groupby(c).t.transform('size'); d['p']=(d.groupby(c+['t']).t.transform('size')-1)/(m-1).clip(lower=1)
    d['m']=m; q=d[m>=40].copy(); q['px']=q.p-q.groupby(g).p.transform('mean')
    q['i']=q.pitcher.astype(str)+q.t+q.stand
    o=[]
    for v in ('whx','rvx'):
        z=q[q[v].notna()]; a=z.px-z.groupby('i').px.transform('mean'); b=z[v]-z.groupby('i')[v].transform('mean'); o.append(pd.DataFrame({'pit':z.pitcher,'ty':z.t,'v':v,'ab':a*b,'aa':a*a}))
    r=d[d.u>=.03].drop_duplicates(['pitcher','t'])[['pitcher','t','u']]; r['k']=r.groupby('pitcher').u.rank(ascending=False,method='first').astype(int); d=d[d.u>=.03].merge(r[['pitcher','t','k']])
    A=d.groupby(['pitcher','rp','t','k']).agg(w=('whx','sum'),ns=('whx','count'),r=('rvx','sum'),n=('rvx','size')).reset_index(); A['y']=y
    return A,pd.concat(o).groupby(['pit','ty','v']).sum().reset_index().assign(y=y)
if __name__=='__main__':
    with P(3) as e: R=list(e.map(f,[2024,2025,2026]))
    A=pd.concat([r[0] for r in R]); Q=pd.concat([r[1] for r in R]); rng=np.random.default_rng(1)
    def ci(df,num,den,key='pitcher'):
        g=df.groupby(key)[[num,den]].sum().values; b=[(lambda x:x[0]/x[1])(g[rng.integers(0,len(g),len(g))].sum(0)) for _ in range(400)]; return g[:,0].sum()/g[:,1].sum(),*np.percentile(b,[2.5,97.5])
    for rp in (True,False):
        print('RELIEVERS' if rp else 'STARTERS')
        for k in range(1,6):
            x=A[(A.rp==rp)&(A.k==k)]; print(f" pitch #{k}: whiff vs the same type, side, count: %+.2f [%+.2f, %+.2f]"%ci(x,'w','ns'),"| runs saved per 100: %+.2f [%+.2f, %+.2f]"%ci(x,'r','n'),f"n {len(x)}")
    # seasons apart and within type
    x=A[A.rp]; print('relievers, #1-2 less #3+, by season:',[round((lambda a,b:a.w.sum()/a.ns.sum()-b.w.sum()/b.ns.sum())(x[(x.y==y)&(x.k<=2)],x[(x.y==y)&(x.k>2)]),2) for y in (2024,2025,2026)])
    print('by type:',{t:round((lambda a,b:a.w.sum()/a.ns.sum()-b.w.sum()/b.ns.sum())(x[(x.t==t)&(x.k<=2)],x[(x.t==t)&(x.k>2)]),1) for t in ['FF','SI','FC','SL','ST','CU','CH','FS']})
    for v in ('whx','rvx'):
        z=Q[Q.v==v]; print('per +10 points more expected (same pitcher and pitch)',v,"%+.2f [%+.2f, %+.2f]"%tuple(.1*c for c in ci(z,'ab','aa','pit')), {t:round(.1*z[z.ty==t].ab.sum()/z[z.ty==t].aa.sum(),2) for t in ['FF','SI','SL','ST','CH','CU']})
