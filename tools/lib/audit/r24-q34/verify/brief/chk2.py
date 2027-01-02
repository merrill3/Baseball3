# reviewer's light checks on MLB's side; counts and fitted numbers only
import glob, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','attack_direction','home_team','events','plate_x','plate_z','batter','game_pk','game_date','intercept_ball_minus_batter_pos_y_inches','type','game_type']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True)
raw=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()].copy()
raw['p']=np.degrees(np.arctan2(raw.hc_x-126,205-raw.hc_y))*np.where(raw.stand=='R',-1,1); raw=raw[raw.p.abs()<=45]
d=raw[raw.hit_distance_sc.notna()].copy(); d['hr']=(d.events=='home_run')
d['px']=d.plate_x*np.where(d.stand=='R',1,-1); d['cy']=d.intercept_ball_minus_batter_pos_y_inches
sg=-1.0; d['ad']=d.attack_direction*sg
bm=d.groupby('batter').swing_path_tilt.transform('mean'); d['bt']=bm
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
hi=(d.launch_angle>=30)&(d.launch_angle<46)&(d.launch_speed>=88)
lo=(d.launch_angle>=20)&(d.launch_angle<30)&(d.launch_speed>=88)
def fit(x,cols,ycol='hit_distance_sc'):
    x=x.dropna(subset=cols+['attack_angle','swing_path_tilt'])
    v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10; X=[np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10,(x.y==2025)*1.,(x.y==2026)*1.]
    k0=len(X); X+=[(x[c]-x[c].mean())/10 for c in cols]; X=np.column_stack(X); y=x[ycol].values.astype(float)
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; s2=e@e/(len(x)-X.shape[1]); se=np.sqrt(np.diag(s2*np.linalg.pinv(X.T@X)))
    return len(x),b[k0:],se[k0:],e.std()
def row(nm,base,cols,show=None):
    print(nm); 
    for a,b_ in SIDE:
        n,b,se,sd=fit(d[base&(d.p>=a)&(d.p<b_)],cols); print('  %4d/%-4d n %5d '%(a,b_,n),' '.join('%s %+5.1f (%.1f)'%(c[:8],bb,ss) for c,bb,ss in zip(cols,b,se) if show is None or c in show),'| resid sd %.1f'%sd)

print('C2y by year: tilt row with plate_z and px in (error); then plate_z ft per foot')
for y in (2024,2025,2026):
    o=[];o2=[]
    for a,b_ in SIDE:
        n,b,se,sd=fit(d[hi&(d.y==y)&(d.p>=a)&(d.p<b_)],['attack_angle','swing_path_tilt','plate_z','px']); o.append('%+5.1f (%.1f)'%(b[1],se[1])); o2.append('%+4.1f'%(b[2]/10))
    print('  ',y,' | '.join(o),'|| height',' '.join(o2))
for h in 'RL':
    o=[]
    for a,b_ in SIDE:
        n,b,se,sd=fit(d[hi&(d.stand==h)&(d.p>=a)&(d.p<b_)],['attack_angle','swing_path_tilt','plate_z','px']); o.append('%+5.1f (%.1f)'%(b[1],se[1]))
    print('   bats',h,' | '.join(o))
print('C2z sd of plate_z (ft) and slope of tilt on plate_z (deg a foot), launch 30-45 88 up:',round(d[hi].plate_z.std(),2),round(np.polyfit(d[hi].dropna(subset=['plate_z','swing_path_tilt']).plate_z,d[hi].dropna(subset=['plate_z','swing_path_tilt']).swing_path_tilt,1)[0],1))
print('C2w tilt by pitch height thirds (low, mid, high; mean, sd, n), launch 30-45 88 up')
z=d[hi].dropna(subset=['plate_z','swing_path_tilt']); t=pd.qcut(z.plate_z,3,labels=False); print('  ',' | '.join('%.1f sd %.1f n %d'%(g.swing_path_tilt.mean(),g.swing_path_tilt.std(),len(g)) for _,g in z.groupby(t)))
print('C6 even and odd games, A2 tilt row (error); difference')
for a,b_ in SIDE:
    o=[fit(d[hi&(d.p>=a)&(d.p<b_)&(d.game_pk%2==k)],['attack_angle','swing_path_tilt']) for k in (0,1)]; print('  %4d/%-4d even %+5.1f (%.1f) odd %+5.1f (%.1f) | odd 24+26 only %s | climb even %+5.1f odd %+5.1f (%.1f)'%(a,b_,o[0][1][1],o[0][2][1],o[1][1][1],o[1][2][1],'%+5.1f (%.1f)'%(lambda r:(r[1][1],r[2][1]))(fit(d[hi&(d.p>=a)&(d.p<b_)&(d.game_pk%2==1)&(d.y!=2025)],['attack_angle','swing_path_tilt'])),o[0][1][0],o[1][1][0],o[1][2][0]))
print('C7b the foul line: tilt row in -45/-40 and -40/-30; 40/45 and 30/40')
for a,b_ in ((-45,-40),(-40,-30),(30,40),(40,45.01)):
    n,b,se,sd=fit(d[hi&(d.p>=a)&(d.p<b_)],['attack_angle','swing_path_tilt']); print('  %4d/%-4d n %5d tilt %+5.1f (%.1f)'%(a,b_,n,b[1],se[1]))
print('C8 homers and balls that stayed in, A2 tilt row, 95 up')
for nm,q in (('homers',d.hr),('stayed in',~d.hr)):
    o=[]
    for a,b_ in SIDE:
        z=d[hi&(d.launch_speed>=95)&q&(d.p>=a)&(d.p<b_)]
        if z.dropna(subset=['attack_angle','swing_path_tilt']).shape[0]<300: o.append('   few'); continue
        n,b,se,sd=fit(z,['attack_angle','swing_path_tilt']); o.append('%+5.1f (%.1f) %d'%(b[1],se[1],n))
    print('  %-9s'%nm,' | '.join(o))
print('C9 the spread: sd of carry left after speed, launch, direction, year, climb; and after tilt too; after tilt and bat direction; share of variance tilt takes')
for a,b_ in SIDE:
    z=d[hi&(d.p>=a)&(d.p<b_)].dropna(subset=['ad']); s0=fit(z,['attack_angle'])[3]; s1=fit(z,['attack_angle','swing_path_tilt'])[3]; s2=fit(z,['attack_angle','swing_path_tilt','ad'])[3]; print('  %4d/%-4d %.2f %.2f %.2f | %.1f of 100, with bat direction %.1f'%(a,b_,s0,s1,s2,100*(1-s1**2/s0**2),100*(1-s2**2/s0**2)))
