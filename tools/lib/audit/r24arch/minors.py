# Does the tie of power with misses exist BEFORE MLB? Single-A, Triple-A and MLB 2025, same measures (state.md 527d). Bat speed isn't public there, so power = a hitter's hardest half of balls in play.   python3 -I minors.py HE.pkl
import pandas as pd,numpy as np,sys,glob
from multiprocessing import Pool
C=['game_pk','batter','strikes','pitch_type','plate_x','plate_z','description','events','launch_speed','age_bat','woba_value']
def rd(f): return pd.read_csv(f,sep='\t',usecols=C,low_memory=False)
def prep(M):
    M=M[~M.description.astype(str).str.contains('bunt|pitchout',na=False)&M.plate_z.notna()].copy(); d=M.description.astype(str); M['mi']=np.where(d.isin(['swinging_strike','swinging_strike_blocked','foul_tip']),100.,np.where(d.isin(['foul','hit_into_play']),0.,np.nan)); M['g']=pd.factorize(M.game_pk)[0]%2
    k=[M.pitch_type.fillna('x'),M.strikes.clip(upper=2),pd.cut(M.plate_z,[-9,1,1.6,2.2,2.9,3.5,9],labels=False),pd.cut(M.plate_x.abs(),[-1,.4,.83,1.2,9],labels=False)]; M['m']=M.mi-M.groupby(k).mi.transform('mean'); M['ev']=M.launch_speed.where(d.eq('hit_into_play')); return M
top=lambda x:np.nan if x.notna().sum()<12 else x[x>=x.median()].mean()
def go(n,M,lo,hi=9999,keep=None):
    s=M[M.mi.notna()]; c=s.groupby('batter').size(); ids=c.index[(c>=lo)&(c<hi)]; 
    if keep is not None: ids=[i for i in ids if i in keep]
    e=M[M.batter.isin(ids)]; h=pd.DataFrame({(v,g):f(e[e.g.eq(g)]) for v,f in (('m',lambda q:q.groupby('batter').m.mean()),('p',lambda q:q.groupby('batter').ev.apply(top))) for g in (0,1)}).dropna(); 
    if len(h)<40: print('%-34s few (%d)'%(n,len(h))); return
    def est(h): K=lambda a,b:(np.cov(h[a][0],h[b][1])[0,1]+np.cov(h[a][1],h[b][0])[0,1])/2; return K('p','m')/(K('p','p')*K('m','m'))**.5,K('p','m')/K('p','p'),K('p','p')**.5,K('m','m')**.5
    r=np.random.default_rng(2); b=np.nanstd([est(h.iloc[r.integers(0,len(h),len(h))])[:2] for _ in range(200)],axis=0); x=est(h); p=(h.p[0]+h.p[1])/2; m=(h.m[0]+h.m[1])/2; q=pd.qcut(p,5,labels=False); mq=pd.qcut(m,5,labels=False); t=pd.crosstab(q,mq,normalize='index').reindex(columns=range(5),fill_value=0)*100; f=[m[q==i].quantile([.1,.5,.9]).to_numpy() for i in (0,4)]
    print('%-34s n %3d, age %.1f, hardest half %.1f mph, true sd %.1f mph and %.1f points | tie %+.2f +- %.2f, %+.2f +- %.2f points a mph | weakest fifth, few to many misses %s; strongest %s | shift at 10/50/90 %% %s'%(n,len(h),e.groupby('batter').age_bat.median().mean() if 'age_bat' in e else np.nan,p.mean(),x[2],x[3],x[0],b[0],x[1],b[1],' '.join('%.0f'%v for v in t.iloc[0]),' '.join('%.0f'%v for v in t.iloc[4]),' '.join('%+.1f'%v for v in f[1]-f[0])))
if __name__=='__main__':
    H=pd.read_pickle(sys.argv[1]); H['age_bat']=np.nan if 'age_bat' not in H else H.age_bat; B=prep(H[H.y.eq(2025)]); L={}
    with Pool(4) as P:
        for l in ('A','AAA'): f=sorted(glob.glob('/root/b3-audit/minors/%s-2025*'%l)); L[l]=prep(pd.concat(P.map(rd,f))); print(l,len(f),'days',len(L[l]),'pitches')
    pa=H[H.pa].groupby(['batter','y']).size(); up=set(pa[pa.index.get_level_values(1).isin([2025,2026])&(pa>=200)].index.get_level_values(0)); old=set(pa[pa.index.get_level_values(1).eq(2024)].index.get_level_values(0))|set(pa[pa.index.get_level_values(1).eq(2025)].index.get_level_values(0))
    go('Single-A',L['A'],150); go('Single-A, 60 to 150 swings',L['A'],60,150); A=L['AAA']; go('Triple-A',A,150); go('Triple-A, 60 to 150 swings',A,60,150); al=set(A.batter.dropna()); go('  ... no MLB in 2024 or 2025',A,150,9999,al-old); go('  ... 200+ PA in MLB 2025 or 2026',A,100,9999,up); go('  ... never 200 PA there',A,150,9999,al-up); go('MLB 2025',B,300); go('MLB 2025, 100 to 300 swings',B,100,300)
