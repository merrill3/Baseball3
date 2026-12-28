# Two more tests of outside answer 7 (state.md 558c): switch hitters (the same body in the two other-hand cells), and what each hand of pitcher throws to its own hand.
import glob,pandas as pd,numpy as np
c=['game_date','batter','pitcher','stand','p_throws','pitch_type','release_speed','plate_x','plate_z','description','bat_speed','intercept_ball_minus_batter_pos_y_inches','attack_direction','swing_length']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True)
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for k in ('release_speed','plate_x','plate_z','bat_speed','y','attack_direction','swing_length'): m[k]=pd.to_numeric(m[k],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K); a=m[m.k.notna()].copy()
print('What a pitcher throws to his own hand, of 100 pitches (FF SI FC SL CU CH):')
for p in 'RL':
    for s in 'RL':
        d=a[(a.p_throws==p)&(a.stand==s)]; print('  %sHP to %sHH: %s | fastball mph %.1f | n %d'%(p,s,' '.join('%s %.1f'%(k,100*(d.k==k).mean()) for k in ('FF','SI','FC','SL','CU','CH')),d[d.k.isin(['FF','SI'])].release_speed.mean(),len(d)))
T=m[m.k.notna()&m.y.notna()&(m.bat_speed>=60)&m.description.isin(['foul','hit_into_play','foul_tip'])].copy(); T['ins']=T.plate_x*np.where(T.stand=='R',-1.,1.)
n=T.groupby(['batter','stand']).size().unstack().fillna(0); sw=n[(n.get('R',0)>=150)&(n.get('L',0)>=150)].index; S=T[T.batter.isin(sw)]
print('\nSwitch hitters (%d with 150 touched swings each side): the same body in the two other-hand cells. y with the place held (side toward him, height, speed; fitted on all hitters inside each kind)'%len(sw))
for k in ('FF','SI','FC','SL','CU','CH'):
    d=T[T.k==k].dropna(subset=['ins','plate_z','release_speed']).copy(); X=np.c_[np.ones(len(d)),d.ins,d.plate_z,d.release_speed,d.ins**2,d.plate_z**2]; d['r']=d.y-X@np.linalg.lstsq(X,d.y.values,rcond=None)[0]; d['bs']=d.bat_speed
    e=d[d.batter.isin(sw)&(d.stand!=d.p_throws)]; g=e.groupby(['batter','stand']).agg(r=('r','mean'),raw=('y','mean'),bs=('bs','mean'),n=('r','size')).unstack().dropna(); g=g[(g['n']['R']>=12)&(g['n']['L']>=12)]
    if len(g)<8: print('  %s too few'%k); continue
    w=1/(1/g['n']['R']+1/g['n']['L']); f=lambda c_:(np.average(g[c_]['R']-g[c_]['L'],weights=w),np.sqrt(np.average((g[c_]['R']-g[c_]['L']-np.average(g[c_]['R']-g[c_]['L'],weights=w))**2,weights=w)/len(g)))
    print('  %s  batting right v LHP less batting left v RHP: place held %+.2f (%.2f) | raw %+.2f (%.2f) | bat speed %+.2f (%.2f) | %d hitters, %d and %d swings'%(k,*f('r'),*f('raw'),*f('bs'),len(g),g['n']['R'].sum(),g['n']['L'].sum()))
print('\nAll hitters, the pitcher\'s hand alone at the same place (mean of the two sides of hitter, each side weighted the same), LHP less RHP, by kind and by year:')
for k in ('FF','SI','FC','SL','CU','CH'):
    d=T[T.k==k].dropna(subset=['ins','plate_z','release_speed']).copy(); X=np.c_[np.ones(len(d)),d.ins,d.plate_z,d.release_speed,d.ins**2,d.plate_z**2]; d['r']=d.y-X@np.linalg.lstsq(X,d.y.values,rcond=None)[0]; d['yr']=pd.to_datetime(d.game_date).dt.year
    out=[]
    for yrs in ((2024,2025),(2026,)):
        g=d[d.yr.isin(yrs)].groupby(['stand','p_throws']).r.mean(); out.append('%+.2f'%((g[('R','L')]+g[('L','L')])/2-(g[('R','R')]+g[('L','R')])/2))
    print('  %s  2024-25 %s | 2026 %s'%(k,out[0],out[1]))
