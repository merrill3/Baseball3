# What happens to a hitter whose swing changes? (Dec 24.) Rules set before any result: the same hitter and side in back-to-back seasons 2024-26, 250+ competitive swings (50+ mph) in
# each; five swing numbers: attack angle, tilt, swing length, pull direction, where the ball is met (inches in front of the body). All five changes at once, per usual change (1 SD); last season's result and age held; hitters redrawn.
# Counts past 3 standard errors. Then the either-way question for tilt and attack angle, as stance/spread.py.
import pandas as pd,numpy as np,glob,sys
ON=len(sys.argv)>1 # 'contact': the five swing numbers from swings that touch the ball only, since a miss itself bends them
from concurrent.futures import ProcessPoolExecutor as P
C=['batter','stand','pitch_type','balls','strikes','description','launch_speed','launch_angle','bat_speed','swing_length','attack_angle','attack_direction','swing_path_tilt','intercept_ball_minus_batter_pos_y_inches','estimated_woba_using_speedangle','woba_value','woba_denom','age_bat']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}; X=['attack','tilt','length','pull','front']; O=['batspeed','whiff','ev','la','xwoba','k']
def f(y):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/cache/pitches-{y}*.tsv.gz')]); g=['pitch_type','balls','strikes']; k=['batter','stand']
    s=d[d.description.isin(S)].copy(); s['w']=s.description.isin(W)*100.; s['w']-=s.groupby(g).w.transform('mean'); q=s[s.bat_speed>=50].copy(); q=q[~q.description.isin(W)] if ON else q; q['pull']=q.attack_direction*np.where(q.stand=='R',-1,1)
    for c in ['bat_speed','swing_length','attack_angle','pull','swing_path_tilt','intercept_ball_minus_batter_pos_y_inches']: q[c]-=q.groupby(g)[c].transform('mean')
    b=d[(d.description=='hit_into_play')&d.launch_speed.notna()].copy(); pa=d[d.woba_denom>0].copy(); pa['x']=pa.estimated_woba_using_speedangle.fillna(pa.woba_value)*1000; pa['kk']=(pa.strikes==2)&pa.description.isin(W|{'called_strike'})
    o=pd.concat([q.groupby(k).agg(n=('w','size'),batspeed=('bat_speed','mean'),length=('swing_length','mean'),attack=('attack_angle','mean'),pull=('pull','mean'),tilt=('swing_path_tilt','mean'),front=('intercept_ball_minus_batter_pos_y_inches','mean')),s.groupby(k).w.mean().rename('whiff'),b.groupby(k).agg(ev=('launch_speed','mean'),la=('launch_angle','mean')),pa.groupby(k).agg(xwoba=('x','mean'),k=('kk',lambda v:100*v.mean()),age=('age_bat','first'))],axis=1).reset_index(); o['y']=y; return o
if __name__=='__main__':
    with P(3) as e: M=pd.concat(e.map(f,[2024,2025,2026]))
    M[X+O]=M[X+O].astype(float); M=M[M.n>=250].dropna(subset=X+O); B=M.copy(); B['y']-=1; J=M.merge(B,on=['batter','stand','y'],suffixes=('','1')).reset_index(drop=True); D=np.column_stack([J[x+'1']-J[x] for x in X]).astype(float); sd=D.std(0); Z=D/sd
    print('hitter-seasons',len(M),'pairs',len(J),'hitters',J.batter.nunique()); print('usual change',dict(zip(X,sd.round(2))),'| between hitters',M[X].std().round(2).to_dict(),'| season to season r',{x:round(np.corrcoef(J[x],J[x+'1'])[0,1],2) for x in X})
    r=np.random.default_rng(4); ids=pd.factorize(J.batter)[0]; G=[np.where(ids==i)[0] for i in range(ids.max()+1)]; inv=(1/J.n+1/J.n1).values*100
    print('between hitters, r:'); print(M[X+O].corr().loc[X,O].round(2).to_string())
    for o in O:
        y=(J[o+'1']-J[o]).values.astype(float); A=np.column_stack([Z,np.ones(len(J)),J[o],J.age-28,J.y-2024]).astype(float)
        def fit(ix):
            b=np.linalg.lstsq(A[ix],y[ix],rcond=None)[0]; e=y[ix]-A[ix]@b; return np.r_[b[:5],np.linalg.lstsq(np.column_stack([(Z[ix]**2).mean(1),np.ones(len(ix)),inv[ix]]),e**2,rcond=None)[0][0]]
        b=fit(np.arange(len(J))); se=np.array([fit(np.concatenate([G[i] for i in r.integers(0,len(G),len(G))])) for _ in range(400)]).std(0)
        print(f'{o:9}',' | '.join(f'{x} {b[i]:+.2f} ({b[i]/se[i]:+.1f})' for i,x in enumerate(X)),f'| either way {np.sign(b[5])*abs(b[5])**.5:.2f} ({b[5]/se[5]:+.1f})')
