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
    b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; s2=e@e/(len(x)-X.shape[1]); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    return len(x),b[k0:],se[k0:],e.std()
def row(nm,base,cols,show=None):
    print(nm); 
    for a,b_ in SIDE:
        n,b,se,sd=fit(d[base&(d.p>=a)&(d.p<b_)],cols); print('  %4d/%-4d n %5d '%(a,b_,n),' '.join('%s %+5.1f (%.1f)'%(c[:8],bb,ss) for c,bb,ss in zip(cols,b,se) if show is None or c in show),'| resid sd %.1f'%sd)
row('C1 A2 again',hi,['attack_angle','swing_path_tilt'])
row('C2a + pitch height (plate_z, per 10 FEET shown as per ft x10)',hi,['attack_angle','swing_path_tilt','plate_z'])
row('C2b + plate_z + plate_x',hi,['attack_angle','swing_path_tilt','plate_z','px'],show=['swing_path_tilt','attack_angle'])
row('C3 + batter mean tilt (tilt row becomes within batter)',hi,['attack_angle','swing_path_tilt','bt'])
row('C3b + batter mean tilt + plate_z + px',hi,['attack_angle','swing_path_tilt','bt','plate_z','px'],show=['swing_path_tilt','bt','attack_angle'])
row('C7 + contact depth (inches) on A3',hi,['attack_angle','swing_path_tilt','ad','cy'])
row('C2c launch 20-29 + plate_z + px',lo,['attack_angle','swing_path_tilt','plate_z','px'],show=['swing_path_tilt','attack_angle','plate_z'])
print('C4 correlations within side (launch 30-45, 88 up): tilt~bat dir, climb~bat dir, tilt~plate_z, tilt~plate_x, bat dir~contact depth; R2 of tilt on plate_z,px,batter mean; sd of tilt left')
for a,b_ in SIDE:
    x=d[hi&(d.p>=a)&(d.p<b_)].dropna(subset=['attack_angle','swing_path_tilt','ad','plate_z','px','bt','cy']); c=lambda u,v:np.corrcoef(x[u],x[v])[0,1]
    X=np.column_stack([np.ones(len(x)),x.plate_z,x.px,x.bt]); r=x.swing_path_tilt-X@np.linalg.lstsq(X,x.swing_path_tilt,rcond=None)[0]
    print('  %4d/%-4d %+.2f %+.2f %+.2f %+.2f %+.2f | R2 %.2f, sd all %.1f left %.1f, sd of batter means %.1f'%(a,b_,c('swing_path_tilt','ad'),c('attack_angle','ad'),c('swing_path_tilt','plate_z'),c('swing_path_tilt','px'),c('ad','cy'),1-r.var()/x.swing_path_tilt.var(),x.swing_path_tilt.std(),r.std(),x.bt.std()))
print('C5 balls with no tilt (launch 30-45, 88 up, distance known): share of 100 by side; by year; mean carry residual of those without less those with (error); homer share without, with')
x=d[hi].copy(); v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10; X=np.column_stack([np.ones(len(x)),v,v*v,l,l*l,v*l,x.p/10,(x.p/10)**2,(x.y==2025)*1.,(x.y==2026)*1.]); x['e']=x.hit_distance_sc-X@np.linalg.lstsq(X,x.hit_distance_sc.values.astype(float),rcond=None)[0]; x['no']=x.swing_path_tilt.isna()|x.attack_angle.isna()
for a,b_ in SIDE:
    q=x[(x.p>=a)&(x.p<b_)]; m0,m1=q.e[q.no],q.e[~q.no]; print('  %4d/%-4d no tilt %.1f of 100 (n %d) | by year %s | resid gap %+.1f (%.1f) | homers of 100: %.0f v %.0f'%(a,b_,100*q.no.mean(),q.no.sum(),' '.join('%.1f'%(100*q.no[q.y==y].mean()) for y in (2024,2025,2026)),m0.mean()-m1.mean(),np.sqrt(m0.var()/len(m0)+m1.var()/len(m1)),100*q.hr[q.no].mean(),100*q.hr[~q.no].mean()))
print('   no tilt by month, 2024:',' '.join('%s:%.0f'%(m,100*g.no.mean()) for m,g in x[x.y==2024].groupby(x.game_date.str[5:7])),'| no attack_direction among those with tilt: %.2f of 100'%(100*x.attack_direction[~x.no].isna().mean()))
print('   no distance at all (launch 30-45, 88 up, fair), of 100 by side:',' '.join('%.1f'%(100*raw[(raw.launch_angle>=30)&(raw.launch_angle<46)&(raw.launch_speed>=88)&(raw.p>=a)&(raw.p<b_)].hit_distance_sc.isna().mean()) for a,b_ in SIDE))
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
