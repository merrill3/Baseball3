# Verifier: the tilt row by matching, with no linear fit of tilt.  python3 -I r2.py > out2.txt
# Prints counts and fitted numbers only. Ids are grouping keys, never printed.
import glob, sys, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','home_team','batter','game_pk','plate_x','plate_z']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True)
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()]
d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*np.where(d.stand=='R',-1,1)
d=d[(d.p.abs()<=45)&(d.launch_speed>=88)&d.swing_path_tilt.notna()&d.attack_angle.notna()].copy()
d['px']=d.plate_x*np.where(d.stand=='R',-1,1)
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
rng=np.random.default_rng(34)
FLAT,STEEP=28,35

def cells(x,la0,with_year=True,pz=False):
    ev=np.digitize(x.launch_speed.values,[91,94,97,100,103,106]); la=np.floor((x.launch_angle.values-la0)/3).astype(int)
    pb=np.floor((x.p.values+45)/5).astype(int); cl=np.digitize(x.attack_angle.values,np.quantile(x.attack_angle.values,[1/3,2/3]))
    c=((ev*10+la)*20+pb)*3+cl
    if with_year: c=c*3+(x.y.values-2024)
    if pz: c=c*5+np.digitize(x.plate_z.values,np.nanquantile(x.plate_z.values,[.2,.4,.6,.8]))
    return np.unique(c,return_inverse=True)[1]

def wdemean(v,c,w):
    sw=np.bincount(c,w); return v-(np.bincount(c,w*v)/np.where(sw>0,sw,1))[c]

def fe_diff(y,T,s,c,N=None,w=None):
    """steep (s=1) less flat (s=0) inside cells: carry gap, tilt gap. N = nuisance columns adjusted linearly inside cells (never tilt)."""
    if w is None: w=np.ones(len(y))
    cols=[s]+([] if N is None else [N[:,j] for j in range(N.shape[1])])
    X=np.column_stack([wdemean(v.astype(float),c,w) for v in cols]); sw=np.sqrt(w)
    o=[]
    for out in (y,T): o.append(np.linalg.lstsq(X*sw[:,None],wdemean(out,c,w)*sw,rcond=None)[0][0])
    return o

def est(x,la0,N_cols=None,with_year=True,pz=False,B=300,groups=('batter','game_pk')):
    x=x[(x.swing_path_tilt<FLAT)|(x.swing_path_tilt>=STEEP)]
    if pz: x=x.dropna(subset=['plate_z','px'])
    c=cells(x,la0,with_year,pz); y=x.hit_distance_sc.values.astype(float); T=x.swing_path_tilt.values.astype(float); s=(T>=STEEP)*1.
    N=None if N_cols is None else x[N_cols].values.astype(float)
    dy,dT=fe_diff(y,T,s,c,N)
    # balls in cells that hold both kinds
    ns=np.bincount(c,s); nf=np.bincount(c,1-s); both=((ns>0)&(nf>0))[c]
    # balance: steep less flat inside cells for each matched variable
    bal=[fe_diff(x[k].values.astype(float),T,s,c)[0] for k in ('launch_speed','launch_angle','p','attack_angle')]
    se={}
    for gname in groups:
        u,inv=np.unique(x[gname].values,return_inverse=True); G=len(u); o=[]
        for _ in range(B):
            w=np.bincount(rng.integers(0,G,G),minlength=G)[inv].astype(float); a,b=fe_diff(y,T,s,c,N,w); o.append(10*a/b)
        se[gname]=float(np.std(o,ddof=1))
    return dict(n=int(both.sum()),dy=dy,dT=dT,per10=10*dy/dT,se=se,bal=bal)

def table(title,q,la0,N_cols=None,with_year=True,pz=False,B=300,groups=('batter','game_pk')):
    print(title); out=[]
    for a,b_ in SIDE:
        r=est(d[q&(d.p>=a)&(d.p<b_)],la0,N_cols,with_year,pz,B,groups); out.append(r['per10'])
        print('  %4d/%-4d matched balls %5d | steep less flat: carry %+5.2f ft over %4.1f degrees of tilt -> per 10 degrees %+5.2f (%s) | left unmatched inside cells: speed %+.2f mph, launch %+.2f, direction %+.2f, climb %+.2f'%(
            a,b_,r['n'],r['dy'],r['dT'],r['per10'],', '.join('%s %.2f'%(k[:6],v) for k,v in r['se'].items()),*r['bal']))
    return out

hi=(d.launch_angle>=30)&(d.launch_angle<46); lo=(d.launch_angle>=20)&(d.launch_angle<30)
NU=['launch_speed','launch_angle','p','attack_angle']
print('Cells: year x 3 mph of exit speed (88-91 ... 103-106, 106 up) x 3 degrees of launch x 5 degrees of landing direction x thirds of climb. Inside each cell, balls with tilt 35 up less balls with tilt under 28 (the middle left out). Errors: redraw batters, redraw games (300 draws).')
A=table('\nM1. launch 30-45, 88 up: plain cells (no fit at all)',hi,30)
Bv=table('\nM2. the same, with what the cells leave unmatched (speed, launch, direction, climb) taken out by a straight line inside cells (no tilt term)',hi,30,NU)
print('\nM3. M2 by year (error by batter); then the sd of the three')
ys=[]
for yy in (2024,2025,2026): ys.append(table('  year %d'%yy,hi&(d.y==yy),30,NU,groups=('batter',),B=200))
ys=np.array(ys); print('  sd across the three years, by direction:',' '.join('%.2f'%v for v in ys.std(0,ddof=1)),'| mean of the three:',' '.join('%+.2f'%v for v in ys.mean(0)))
for s in 'RL': table('\nM4. M2, bats %s (error by batter)'%s,hi&(d.stand==s),30,NU,groups=('batter',),B=200)
table('\nM5. launch 20-29, 88 up, as M2',lo,20,NU)
table('\nM6. launch 30-45, as M2, with the pitch\'s height in the cells as well (fifths of plate_z) and pitch height and side taken out by a line inside cells',hi,30,NU+['plate_z','px'],pz=True)

print('\nM7. Three tilt groups inside M2\'s cells (is it a straight line in tilt?): middle (28-35) less flat, steep less middle; feet, and the tilt gap')
for a,b_ in SIDE:
    x=d[hi&(d.p>=a)&(d.p<b_)]; c=cells(x,30); y=x.hit_distance_sc.values.astype(float); T=x.swing_path_tilt.values.astype(float)
    cols=[(T>=FLAT)&(T<STEEP),T>=STEEP]+[x[k].values for k in NU]; w=np.ones(len(x)); X=np.column_stack([wdemean(np.asarray(v,float),c,w) for v in cols])
    by=np.linalg.lstsq(X,wdemean(y,c,w),rcond=None)[0]; bT=np.linalg.lstsq(X,wdemean(T,c,w),rcond=None)[0]
    print('  %4d/%-4d middle less flat %+5.2f ft over %4.1f deg (per 10: %+5.2f) | steep less middle %+5.2f ft over %4.1f deg (per 10: %+5.2f)'%(a,b_,by[0],bT[0],10*by[0]/bT[0],by[1]-by[0],bT[1]-bT[0],10*(by[1]-by[0])/(bT[1]-bT[0])))

print('\nM8. Nearest-ball pairs: each steep ball (35 up) with the nearest flat ball (under 28) of the same year and direction band, no further than 1 mph, 1 degree of launch, 2.5 of direction, 3 of climb; pairs, carry gap, tilt gap, per 10 degrees (error from redrawing the steep balls\' batters), gaps left in speed/launch/direction/climb')
def pairs(x):
    o=[]
    for yy in (2024,2025,2026):
        z=x[x.y==yy]; S=z[z.swing_path_tilt>=STEEP]; F=z[z.swing_path_tilt<FLAT]
        if len(S)==0 or len(F)==0: continue
        sc=np.array([1,1,2.5,3.]); a=S[NU].values/sc; b=F[NU].values/sc
        D=np.abs(a[:,None,:]-b[None,:,:]); ok=(D<=1).all(2); dist=np.where(ok,(D**2).sum(2),np.inf); j=dist.argmin(1); m=np.isfinite(dist[np.arange(len(S)),j])
        Sm=S[m]; Fm=F.iloc[j[m]]
        o.append(np.column_stack([Sm.hit_distance_sc.values-Fm.hit_distance_sc.values,Sm.swing_path_tilt.values-Fm.swing_path_tilt.values,Sm[NU].values-Fm[NU].values,Sm.batter.values]))
    return np.vstack(o)
for nm,q in (('launch 30-45',hi),('launch 20-29',lo)):
    print('  '+nm)
    for a,b_ in SIDE:
        P=pairs(d[q&(d.p>=a)&(d.p<b_)]); u,inv=np.unique(P[:,-1],return_inverse=True); G=len(u); o=[]
        sy=np.bincount(inv,P[:,0]); sT=np.bincount(inv,P[:,1])
        for _ in range(1000):
            w=np.bincount(rng.integers(0,G,G),minlength=G); o.append(10*(w@sy)/(w@sT))
        print('   %4d/%-4d pairs %5d | carry %+5.2f over %4.1f deg -> per 10 degrees %+5.2f (%.2f) | left: speed %+.2f, launch %+.2f, direction %+.2f, climb %+.2f'%(a,b_,len(P),P[:,0].mean(),P[:,1].mean(),10*P[:,0].mean()/P[:,1].mean(),np.std(o,ddof=1),*P[:,2:6].mean(0)))
