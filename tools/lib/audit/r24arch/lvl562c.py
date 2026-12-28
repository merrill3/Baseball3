# Outside answer 7, a check on my own test 3 (state.md 558c): "LHP's pitches are met deeper at the same speed" could be the pitcher's own fastball again (left-handers throw 1.5 mph
# slower, and a hitter times a pitcher, not a speed). The same four cells with speed taken against the pitcher's own fastball.
import glob,pandas as pd,numpy as np
c=['batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','description','bat_speed','intercept_ball_minus_batter_pos_y_inches']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','plate_z','bat_speed','y'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby('pitcher').release_speed.mean(); m['rel']=m.release_speed-m.pitcher.map(fb)
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=60)&m.description.isin(['foul','hit_into_play','foul_tip'])].dropna(subset=['plate_x','plate_z','rel']).copy(); T['ins']=T.plate_x*np.where(T.stand=='R',-1.,1.)
for nm,sp in (('speed as thrown','release_speed'),('speed against his own fastball','rel'),('no speed at all',None)):
    print(nm)
    for k in ('FF','SI','FC','SL','CU','CH'):
        d=T[T.k==k].copy(); X=np.c_[np.ones(len(d)),d.ins,d.plate_z,d.ins**2,d.plate_z**2]; X=np.c_[X,d[sp]] if sp else X; d['r']=d.y-X@np.linalg.lstsq(X,d.y.values,rcond=None)[0]; g=d.groupby(['stand','p_throws']).r.mean()
        print('  %s  R v R %+.2f | R v L %+.2f | L v L %+.2f | L v R %+.2f || LHP less RHP %+.2f | R v L less L v R %+.2f | own hand less other: RIGHT %+.2f LEFT %+.2f, gap %+.2f'%(k,g[('R','R')],g[('R','L')],g[('L','L')],g[('L','R')],(g[('R','L')]+g[('L','L')]-g[('R','R')]-g[('L','R')])/2,g[('R','L')]-g[('L','R')],g[('R','R')]-g[('R','L')],g[('L','L')]-g[('L','R')],g[('R','R')]-g[('R','L')]-g[('L','L')]+g[('L','R')]))
