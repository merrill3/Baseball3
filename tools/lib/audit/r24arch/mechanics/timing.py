# Is a hitter's timing a thing of its own that changes? (Dec 24; the owner: Muncy's step gave better timing.) Rules set before any result: hitters and side, 2024-26, 250+
# competitive swings. Timing = how far each swing meets the ball in front of or behind the hitter's usual place, after pitch type, speed, height, side of the plate and count are taken out
# (regression inside the season); a hitter's timing spread = its SD, inches. (1) Steady: odd against even games. (2) Season to season r. (3) When the same hitter's spread changes, what
# happens to results (last result and age held; hitters redrawn; 3 SE). Contact swings only is the second look, since a miss bends the reading.
import pandas as pd,numpy as np,glob,sys
from concurrent.futures import ProcessPoolExecutor as P
C=['game_pk','batter','stand','pitch_type','release_speed','plate_x','plate_z','balls','strikes','description','launch_speed','bat_speed','intercept_ball_minus_batter_pos_y_inches','attack_direction','estimated_woba_using_speedangle','woba_value','woba_denom','age_bat']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}; I='intercept_ball_minus_batter_pos_y_inches'; K=['batter','stand']; ON=len(sys.argv)>1
def f(y):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/cache/pitches-{y}*.tsv.gz')]); s=d[d.description.isin(S)].copy(); s['w']=s.description.isin(W)*100.; s['w']-=s.groupby(['pitch_type','balls','strikes']).w.transform('mean')
    q=s[(s.bat_speed>=50)&s[I].notna()&s.plate_x.notna()&s.plate_z.notna()&s.release_speed.notna()].copy(); q=q[~q.description.isin(W)] if ON else q; q['px']=q.plate_x*np.where(q.stand=='R',-1,1); q['t']=q[I].astype(float); q.loc[:,'t']-=q.groupby(K).t.transform('mean')
    X=np.column_stack([q.px,q.px**2,q.plate_z,q.plate_z**2,q.px*q.plate_z,q.release_speed,q.strikes==2,pd.get_dummies(q.pitch_type)]).astype(float); q['t']-=X@np.linalg.lstsq(X,q.t.values,rcond=None)[0]; q=q[q.t.abs()<q.t.std()*4]; q['odd']=q.game_pk%2
    h=q.groupby(K+['odd']).t.std().unstack(); pa=d[d.woba_denom>0].copy(); pa['x']=pa.estimated_woba_using_speedangle.fillna(pa.woba_value)*1000
    o=pd.concat([q.groupby(K).agg(n=('t','size'),spread=('t','std')),h.rename(columns={0:'a',1:'b'}),s.groupby(K).w.mean().rename('whiff'),d[d.description=='hit_into_play'].groupby(K).launch_speed.mean().rename('ev'),pa.groupby(K).agg(xwoba=('x','mean'),age=('age_bat','first'))],axis=1).reset_index(); o['y']=y; return o
if __name__=='__main__':
    with P(3) as e: M=pd.concat(e.map(f,[2024,2025,2026])).reset_index(drop=True)
    M=M[M.n>=250].dropna(); B=M.copy(); B['y']-=1; J=M.merge(B,on=K+['y'],suffixes=('','1')).reset_index(drop=True); dx=(J.spread1-J.spread).values; sd=dx.std(); h=np.corrcoef(M.a,M.b)[0,1]
    print(f'hitter-seasons {len(M)}, pairs {len(J)}; spread {M.spread.mean():.2f} in, between hitters {M.spread.std():.2f}; half to half r {h:.2f} (whole {2*h/(1+h):.2f}); season to season r {np.corrcoef(J.spread,J.spread1)[0,1]:.2f}; usual change {sd:.2f}'); print('between hitters r with',M[['spread','whiff','ev','xwoba']].corr().spread.round(2).to_dict())
    r=np.random.default_rng(5); ids=pd.factorize(J.batter)[0]; G=[np.where(ids==i)[0] for i in range(ids.max()+1)]
    for o in ['whiff','ev','xwoba']:
        A=np.column_stack([dx/sd,np.ones(len(J)),J[o],J.age-28,J.y-2024]).astype(float); y=(J[o+'1']-J[o]).values.astype(float); fit=lambda ix:np.linalg.lstsq(A[ix],y[ix],rcond=None)[0][0]
        b=fit(np.arange(len(J))); se=np.std([fit(np.concatenate([G[i] for i in r.integers(0,len(G),len(G))])) for _ in range(400)]); print(f'spread wider by a usual change: {o} {b:+.2f} se {se:.2f} ({b/se:+.1f})')
