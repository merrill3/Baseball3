# The architect's own test of outside answer 34 (pulled high flies). MLB's public Savant downloads (outside the repository); prints counts and fitted numbers only.
# python3 -I test34.py > out/test34.txt
import glob, sys, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','attack_direction','home_team','events','bb_type']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True); n0=len(d)
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()]
d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*np.where(d.stand=='R',-1,1)   # plus = the pull side (as 606's readers)
d=d[d.p.abs()<=45]; d['hr']=(d.events=='home_run')*1.
print('rows read',n0,'kept',len(d),'with tilt',int(d.swing_path_tilt.notna().sum()),'by year',d.groupby('y').swing_path_tilt.count().to_dict())
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
def fit(q,cols,yr=True):
    x=d[q].dropna(subset=cols+['attack_angle']); 
    if len(x)<300: return None
    v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10; X=[np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10]
    if yr: X+=[(x.y==2025)*1.,(x.y==2026)*1.]
    k0=len(X); X+=[(x[c]-x[c].mean())/10 for c in cols]; X=np.column_stack(X); y=x.hit_distance_sc.values.astype(float)
    b,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; s2=e@e/(len(x)-X.shape[1]); se=np.sqrt(np.diag(s2*np.linalg.inv(X.T@X)))
    return len(x),b[k0:],se[k0:],x
def row(nm,base,cols,yr=True):
    print(nm)
    for a,b_ in SIDE:
        r=fit(base&(d.p>=a)&(d.p<b_),cols,yr)
        if r is None: print('  %4d/%-4d too few'%(a,b_)); continue
        n,b,se,x=r; print('  %4d/%-4d balls %5d'%(a,b_,n),' '.join('%s %+5.1f (%.1f)'%(c[:12],bb,ss) for c,bb,ss in zip(cols,b,se)),'| mean tilt %.1f sd %.1f, climb %.1f, corr %.2f'%(x.swing_path_tilt.mean(),x.swing_path_tilt.std(),x.attack_angle.mean(),np.corrcoef(x.swing_path_tilt,x.attack_angle)[0,1]))
hi=(d.launch_angle>=30)&(d.launch_angle<46)
print('\nA. Feet of MLB carry for 10 degrees more of each, at like exit speed, launch, direction and year (error). Other line first.')
row('A1. launch 30-45, 95-101 mph (the answer\'s own cell): climb and barrel tilt together',hi&d.launch_speed.between(95,101),['attack_angle','swing_path_tilt'])
row('A2. launch 30-45, 88 mph up',hi&(d.launch_speed>=88),['attack_angle','swing_path_tilt'])
row('A3. the same with the bat\'s level direction as well',hi&(d.launch_speed>=88),['attack_angle','swing_path_tilt','attack_direction'])
for y in (2024,2025,2026): row('A4. launch 30-45, 88 up, %d'%y,hi&(d.launch_speed>=88)&(d.y==y),['attack_angle','swing_path_tilt'],False)
for s in 'RL': row('A5. launch 30-45, 88 up, bats '+s,hi&(d.launch_speed>=88)&(d.stand==s),['attack_angle','swing_path_tilt'])
row('A6. launch 20-29, 88 up (lower balls, for contrast)',(d.launch_angle>=20)&(d.launch_angle<30)&(d.launch_speed>=88),['attack_angle','swing_path_tilt'])
print('\nB. Plain split, launch 30-45, 88 up, climb within 3 of the cell\'s median: mean carry residual (feet, after speed, launch, direction, year) by barrel tilt under 28, 28 to 35, over 35; balls')
for a,b_ in SIDE:
    q=hi&(d.launch_speed>=88)&(d.p>=a)&(d.p<b_); x=d[q].dropna(subset=['attack_angle','swing_path_tilt']); v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10
    X=np.column_stack([np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10,(x.y==2025)*1.,(x.y==2026)*1.]); y=x.hit_distance_sc.values.astype(float); e=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
    k=(x.attack_angle-x.attack_angle.median()).abs()<=3; o=[]
    for u,w in ((0,28),(28,35),(35,90)):
        m=(k&(x.swing_path_tilt>=u)&(x.swing_path_tilt<w)).values; o.append('%+5.1f (%.1f) %4d'%(e[m].mean(),e[m].std()/max(1,m.sum())**.5,m.sum()))
    print('  %4d/%-4d'%(a,b_),' | '.join(o))
print('\nC. The bat\'s level direction (attack_direction) against the landing direction, launch 30-45, 88 up. Sign of the public column by hand first:')
q=hi&(d.launch_speed>=88)&d.attack_direction.notna()
for s in 'RL': x=d[q&(d.stand==s)]; print('  bats %s: correlation of the raw column with landing direction (pull plus) %+.2f, raw mean %+.1f, balls %d'%(s,np.corrcoef(x.attack_direction,x.p)[0,1],x.attack_direction.mean(),len(x)))
sg=np.sign(np.corrcoef(d[q].attack_direction,d[q].p)[0,1]); d['ad']=d.attack_direction*sg   # turned so that plus = toward the pull side, if the column is already mirrored by hand
print('  turned so plus is the pull side. By landing direction: mean bat direction, its sd, landing less bat direction, balls; then for launch 20-29')
for nm,b in (('30-45',hi),('20-29',(d.launch_angle>=20)&(d.launch_angle<30))):
    for a,b_ in SIDE:
        x=d[b&(d.launch_speed>=88)&d.ad.notna()&(d.p>=a)&(d.p<b_)]; print('  %s %4d/%-4d bat %+5.1f sd %4.1f | landing %+5.1f | landing less bat %+5.1f | %d'%(nm,a,b_,x.ad.mean(),x.ad.std(),x.p.mean(),(x.p-x.ad).mean(),len(x)))
print('\nD. Table 4\'s third row again, from 732\'s committed cells (tools/lib/audit/r24-07b2h7a/out/pulled.csv): the other line (-45/-30), 95 mph up')
c=pd.read_csv('../r24-07b2h7a/out/pulled.csv'); print('  columns values: year',sorted(c.year.astype(str).unique())[:6],'hand',sorted(c.hand.astype(str).unique()),'direction',sorted(c.direction_pull_plus.astype(str).unique()),'launch',sorted(c.launch.astype(str).unique()),'exit',sorted(c.exit_mph.astype(str).unique()))
k=(c.year.astype(str)=='all')&(c.hand=='both')&(c.direction_pull_plus=='-45 to -30')
for ex in ('95 to 101','101 to 114'):
    x=c[k&(c.exit_mph==ex)]; print('  %-11s by launch:'%ex,' | '.join('%s: %+.1f med %+.1f mean, %d'%(r.launch,r.gap_ft_median,r.gap_ft_mean,r.balls) for r in x.itertuples()))
x=c[k&c.exit_mph.isin(['95 to 101','101 to 114'])&c.launch.isin(['20 to 24','25 to 29','30 to 34','35 to 39'])]; print('  launch 20 to 39, 95 up, the cells weighed by balls: median gaps %+.1f, mean gaps %+.1f, balls %d  (Table 4 said +5.6 on 9,895 balls at launch 20 to 40)'%(np.average(x.gap_ft_median,weights=x.balls),np.average(x.gap_ft_mean,weights=x.balls),x.balls.sum()))
for h in 'RL':
    x=c[(c.year.astype(str)=='all')&(c.hand==h)&(c.direction_pull_plus=='-45 to -30')&c.exit_mph.isin(['95 to 101','101 to 114'])&c.launch.isin(['20 to 24','25 to 29','30 to 34','35 to 39'])]; print('  bats %s: %+.1f, balls %d'%(h,np.average(x.gap_ft_median,weights=x.balls),x.balls.sum()))
print('\nE. From 732\'s printed means (out/part2.txt, launch 30-49, 88 up): the drag multiplier our formula gives with sidespin costing the same as backspin (m = 1), and what MLB\'s balls asked over it')
back=np.array([29.1,27.1,25.3,24.0,22.7,21.2]); cut=np.array([-21,-14,-7,-1,5,11.]); ask=np.array([1.555,1.508,1.450,1.413,1.382,1.371]); now=np.array([1.535,1.470,1.407,1.370,1.371,1.408]); g=np.sqrt(back**2+cut**2+27.68**2); m1=1+.571*np.sqrt(back**2+cut**2)/g
f=lambda v:' '.join('%6.3f'%z for z in v); print('  today (m 1.472)  ',f(now)); print('  with m = 1       ',f(m1)); print('  MLB asked        ',f(ask)); print('  asked over today ',f(ask/now)); print('  asked over m = 1 ',f(ask/m1)); print('  our spin axis tilt, degrees (atan cut/back)',' '.join('%+5.0f'%z for z in np.degrees(np.arctan2(cut,back))))
