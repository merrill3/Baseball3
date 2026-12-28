# The architect's check of 562's "each pitcher has a place of their own" (562a): where the ball is met (inches out front), with the hitter
# held (his own mean by kind taken off), the spot, speed as thrown, speed against that pitcher's fastball, and movement held by a fit in each
# kind. What is left, averaged by pitcher in odd and even games: the covariance of the two halves is the true spread between pitchers.
import glob,pandas as pd,numpy as np
c=['game_pk','game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','pfx_x','pfx_z','description','bat_speed','intercept_ball_minus_batter_pos_y_inches']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','plate_z','pfx_x','pfx_z','bat_speed','y'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K); m['yr']=m.game_date.astype(str).str[:4].astype(int)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby('pitcher').release_speed.mean(); m['rel']=m.release_speed-m.pitcher.map(fb)
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=60)&m.description.isin(['foul','hit_into_play','foul_tip'])].dropna(subset=['plate_x','plate_z','rel','pfx_x','pfx_z']).copy()
T['ins']=T.plate_x*np.where(T.stand=='R',-1.,1.); T['arm']=T.pfx_x*np.where(T.p_throws=='R',-1.,1.); T['same']=(T.stand==T.p_throws).astype(float)
print(len(T),'touched swings')
out={}
for k in ('FF','SI','FC','SL','CU','CH'):
    d=T[T.k==k].copy(); d['y0']=d.y-d.groupby('batter').y.transform('mean')
    X=np.c_[np.ones(len(d)),d.ins,d.plate_z,d.ins**2,d.plate_z**2,d.ins*d.plate_z,d.release_speed,d.rel,d.arm,d.pfx_z,d.same,d.same*d.ins]
    d['r']=d.y0-X@np.linalg.lstsq(X,d.y0.values,rcond=None)[0]; d['h']=d.game_pk%2
    def sd(e,n=40):
        g=e.groupby(['pitcher','h']).r.agg(['mean','size']).unstack(); g=g[(g[('size',0)]>=n)&(g[('size',1)]>=n)]
        a,b=g[('mean',0)],g[('mean',1)]; cv=np.cov(a,b)[0,1]; return (max(cv,0))**.5,np.corrcoef(a,b)[0,1],len(g)
    s1,r1,n1=sd(d[d.yr<2026]); s2,r2,n2=sd(d[d.yr==2026],25)
    p1=d[d.yr<2026].groupby('pitcher').r.agg(['mean','size']); p2=d[d.yr==2026].groupby('pitcher').r.agg(['mean','size']); j=p1.join(p2,lsuffix='a',rsuffix='b',how='inner'); j=j[(j.sizea>=80)&(j.sizeb>=40)]
    cv=np.cov(j.meana,j.meanb)[0,1]
    print('%s: 24-25 halves: sd %.2f in (r %.2f, %d pitchers) | 2026 halves: %.2f (r %.2f, %d) | 24-25 with 2026: sd carried %.2f (r %.2f, %d) | all-swing scatter %.1f'%(k,s1,r1,n1,s2,r2,n2,max(cv,0)**.5,np.corrcoef(j.meana,j.meanb)[0,1],len(j),d.r.std()))
    out[k]=d[d.yr<2026].groupby('pitcher').r.agg(['mean','size'])
a=out['FF'].join(out['SI'],lsuffix='f',rsuffix='s',how='inner'); a=a[(a.sizef>=80)&(a.sizes>=80)]; print('four-seamer with sinker, the same pitcher: r %.2f (%d)'%(np.corrcoef(a.meanf,a.means)[0,1],len(a)))
a=out['FF'].join(out['SL'],lsuffix='f',rsuffix='s',how='inner'); a=a[(a.sizef>=80)&(a.sizes>=80)]; print('four-seamer with slider: r %.2f (%d)'%(np.corrcoef(a.meanf,a.means)[0,1],len(a)))
