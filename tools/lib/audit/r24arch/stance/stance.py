# Does a hitter's result move when the stance moves? (Dec 23; the owner's option C.) Rules set before any result: the same hitter and side in
# back-to-back seasons, 150+ swings in each; four stance numbers (width, openness, depth in the box, distance off the plate); outcomes against
# the league by pitch type and count; each change regressed on all four stance changes at once, last season's outcome and age held; pitchers'
# side not split. 4 x 6 = 24 reads: about one crosses its line by chance, so one counts only past 3 standard errors.
import pandas as pd,numpy as np,glob,sys
from concurrent.futures import ProcessPoolExecutor as P
C=['batter','stand','pitch_type','balls','strikes','description','launch_speed','bat_speed','estimated_woba_using_speedangle','woba_value','woba_denom','age_bat','attack_angle']
W={'swinging_strike','swinging_strike_blocked','foul_tip'}; S=W|{'foul','hit_into_play'}
def f(a):
    y,c=a; d=pd.concat([pd.read_csv(p,sep='\t',usecols=C) for p in glob.glob(f'/root/b3-audit/{c}/pitches-{y}*.tsv.gz')]); g=['pitch_type','balls','strikes']
    s=d[d.description.isin(S)].copy(); s['w']=s.description.isin(W)*100.; s['w']-=s.groupby(g).w.transform('mean'); b=d[(d.description=='hit_into_play')&d.launch_speed.notna()].copy(); b['e']=b.launch_speed-b.groupby('pitch_type').launch_speed.transform('mean')
    pa=d[d.woba_denom>0].copy(); pa['x']=pa.estimated_woba_using_speedangle.fillna(pa.woba_value); k=['batter','stand']; s.loc[s.bat_speed<50,'bat_speed']=np.nan
    o=pd.concat([s.groupby(k).w.mean().rename('whiff'),s.groupby(k).size().rename('n'),s.groupby(k).bat_speed.mean().rename('batspeed'),s.groupby(k).attack_angle.mean().rename('attack'),b.groupby(k).e.mean().rename('ev'),pa.groupby(k).x.mean().rename('xwoba'),d.groupby(k).age_bat.first().rename('age')],axis=1).reset_index()
    o['xwoba']*=1000; o['y']=y; return o
if __name__=='__main__':
    D=sys.argv[1]; Y=[2023,2024,2025,2026]
    with P(4) as e: R=pd.concat(e.map(f,[(y,'cache-v3' if y<2024 else 'cache') for y in Y]))
    T=pd.concat([pd.read_csv(f'{D}/st{y}.csv',encoding='utf-8-sig').assign(y=y) for y in Y]).rename(columns={'id':'batter','bat_side':'bs','side':'stand','avg_foot_sep':'width','avg_stance_angle':'open','avg_batter_y_position':'depth','avg_batter_x_position':'off'})
    T=T[['batter','stand','y','width','open','depth','off']].drop_duplicates(['batter','stand','y']); X=['width','open','depth','off']; O=['batspeed','attack','whiff','ev','xwoba']
    M=T.merge(R[R.n>=150],on=['batter','stand','y']); B=M.copy(); B['y']-=1; J=M.merge(B,on=['batter','stand','y'],suffixes=('','1')); print('hitter-seasons',len(M),'pairs',len(J),'hitters',J.batter.nunique())
    print('season to season r of the stance:',{x:round(np.corrcoef(J[x],J[x+'1'])[0,1],2) for x in X}); dX=np.column_stack([J[x+'1']-J[x] for x in X]); sd=dX.std(0); print('typical change (SD):',dict(zip(X,sd.round(1))),'| moved the feet 4+ in or 8+ degrees:',int(((abs(dX[:,0])>=4)|(abs(dX[:,1])>=8)).sum()))
    r=np.random.default_rng(1); ids=pd.factorize(J.batter)[0]; G=[np.where(ids==i)[0] for i in range(ids.max()+1)]
    for o in O:
        ok=(J[o].notna()&J[o+'1'].notna()).values; yy=(J[o+'1']-J[o]).values.astype(float); A=np.column_stack([dX/sd,np.ones(len(J)),J[o],J.age-28,pd.get_dummies(J.y).values[:,1:]]).astype(float)
        fit=lambda ix:np.linalg.lstsq(A[ix],yy[ix],rcond=None)[0][:4]; b=fit(np.where(ok)[0]); bs=np.array([fit((lambda q:q[ok[q]])(np.concatenate([G[i] for i in r.integers(0,len(G),len(G))]))) for _ in range(300)]); se=bs.std(0)
        print(f'{o:9}',' | '.join(f'{x} {b[i]:+.2f} +-{1.96*se[i]:.2f}'+(' ***' if abs(b[i])>3*se[i] else '') for i,x in enumerate(X)),'  (per typical change; spread between hitters %.1f)'%M[o].std())
