# What happens to a pitcher whose arm slot changes? (Dec 24; the owner's question on mechanics.) Rules set before any result: the same pitcher in back-to-back
# seasons 2022-26 (2021 left out: its angles sit 4 degrees higher across the league, a change of measuring), 300+ pitches in each, up means the arm nearer overhead. Per type, 60+ pitches in both seasons. Each change is regressed on the
# change of arm angle (per 5 degrees), last season's value and age held; standard errors by redrawing pitchers. Counts past 3 standard errors. Results: whiffs a swing
# against the league by type and count, zone share, run value and expected wOBA. Second question (does it help some and hurt others?): the leftover change squared
# on (change of angle / 5)^2, with 1/pitches before and after held, as stance/spread.py.
import pandas as pd,numpy as np,glob,sys
from concurrent.futures import ProcessPoolExecutor as P
C=['pitcher','p_throws','pitch_type','balls','strikes','description','release_speed','release_extension','release_pos_z','arm_angle','ivb','hb','pfx_x','pfx_z','estimated_woba_using_speedangle','woba_value','woba_denom','delta_run_exp','age_pit','stand','plate_x','plate_z','sz_top','sz_bot','release_spin_rate']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}; T=['FF','SI','FC','SL','ST','CU','CH','FS']
def f(y):
    c='cache-v3' if y<2024 else 'cache'; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]); d['pitch_type']=d.pitch_type.replace({'KC':'CU','SV':'ST','FO':'FS'}); d=d[d.pitch_type.isin(T)&d.arm_angle.notna()]
    d['arm']=np.where(d.p_throws=='R',-1,1)*d.pfx_x*12; d['ride']=d.pfx_z*12; g=['pitch_type','balls','strikes']; s=d[d.description.isin(S)].copy(); s['w']=s.description.isin(W)*100.; s['w']-=s.groupby(g).w.transform('mean')
    d['rv']=d.delta_run_exp*100; d['rv']-=d.rv.mean(); d['iz']=((d.plate_x.abs()<=.83)&(d.plate_z<=d.sz_top+.12)&(d.plate_z>=d.sz_bot-.12))*100.; pa=d[d.woba_denom>0].copy(); pa['x']=pa.estimated_woba_using_speedangle.fillna(pa.woba_value)*1000
    a=pd.concat([d.groupby('pitcher').agg(n=('rv','size'),ang=('arm_angle','mean'),ext=('release_extension','mean'),relz=('release_pos_z','mean'),rv=('rv','mean'),zone=('iz','mean'),age=('age_pit','first')),s.groupby('pitcher').w.mean().rename('whiff'),pa.groupby('pitcher').x.mean().rename('xwoba')],axis=1).reset_index()
    pa['gap']=np.where(pa.stand==pa.p_throws,-1,1); q=pa.pivot_table(index='pitcher',columns='gap',values='x',aggfunc=['mean','size']); a=a.merge(pd.DataFrame({'plat':np.where((q['size'][-1]>=80)&(q['size'][1]>=80),q['mean'][1]-q['mean'][-1],np.nan)},index=q.index).reset_index(),on='pitcher',how='left'); a['y']=y
    t=d.groupby(['pitcher','pitch_type']).agg(n=('rv','size'),ang=('arm_angle','mean'),velo=('release_speed','mean'),ride=('ride','mean'),arm=('arm','mean'),spin=('release_spin_rate','mean'),age=('age_pit','first')).reset_index(); t['y']=y; return a,t
def pairs(M,k):
    B=M.copy(); B['y']-=1; return M.merge(B,on=k+['y'],suffixes=('','1')).reset_index(drop=True)
def run(J,o,lab,spread=False):
    J=J[J[o].notna()&J[o+'1'].notna()].reset_index(drop=True); x=((J.ang1-J.ang)/5).values.astype(float); y=(J[o+'1']-J[o]).values.astype(float); A=np.column_stack([x,np.ones(len(J)),J[o],J.age-28]).astype(float); inv=(1/J.n+1/J.n1).values.astype(float)*1000
    ids=pd.factorize(J.pitcher)[0]; G=[np.where(ids==i)[0] for i in range(ids.max()+1)]; r=np.random.default_rng(3)
    def fit(ix):
        b=np.linalg.lstsq(A[ix],y[ix],rcond=None)[0]; e=y[ix]-A[ix]@b; return b[0],np.linalg.lstsq(np.column_stack([x[ix]**2,np.ones(len(ix)),inv[ix]]),e**2,rcond=None)[0][0]
    b=fit(np.arange(len(J))); se=np.array([fit(np.concatenate([G[i] for i in r.integers(0,len(G),len(G))])) for _ in range(300)]).std(0); root=lambda v:np.sign(v)*abs(v)**.5
    print(f'{lab:22} pairs {len(J):5}  5 degrees up: {b[0]:+.2f} se {se[0]:.2f} ({b[0]/se[0]:+.1f})'+(f' | either way by {root(b[1]):.2f} ({b[1]/se[1]:+.1f} se)' if spread else ''))
if __name__=='__main__':
    with P(4) as e: R=list(e.map(f,range(2022,2027)))
    A=pd.concat([r[0] for r in R]); B=pd.concat([r[1] for r in R]); J=pairs(A[A.n>=300],['pitcher']); dx=J.ang1-J.ang
    print('pairs',len(J),'pitchers',J.pitcher.nunique(),'| change of slot: SD %.1f degrees, 5+ either way %.0f %%, 10+ %.1f %%, down 5+ %d, up 5+ %d; mean %.2f | between pitchers SD %.1f'%(dx.std(),100*(dx.abs()>=5).mean(),100*(dx.abs()>=10).mean(),(dx<=-5).sum(),(dx>=5).sum(),dx.mean(),A[A.n>=300].ang.std()))
    print('mean slot by year',A[A.n>=300].groupby('y').ang.mean().round(1).to_dict())
    for o in ['ext','relz','zone','whiff','xwoba','rv','plat']: run(J,o,o,True)
    K=pairs(B[B.n>=60],['pitcher','pitch_type'])
    for t in T:
        q=K[K.pitch_type==t]
        for o in ['velo','ride','arm']: run(q,o,t+' '+o)
