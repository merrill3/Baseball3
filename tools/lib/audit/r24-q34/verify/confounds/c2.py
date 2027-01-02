# Confounding checks on test34's barrel-tilt row. Prints counts and fitted numbers only. python3 -I c1.py > out1.txt
import glob, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','attack_direction','home_team',
   'plate_x','plate_z','sz_top','sz_bot','release_speed','pitch_type','bat_speed','swing_length','batter','p_throws','pfx_x','pfx_z','game_date',
   'intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True); n0=len(d)
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()]
sg=np.where(d.stand=='R',-1,1)
d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*sg
d=d[d.p.abs()<=45].copy(); sg=np.where(d.stand=='R',-1,1)
d['px']=d.plate_x*sg                       # plus = inside to the batter
d['pz']=d.plate_z
d['pzn']=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot)
d['mvx']=d.pfx_x*sg
d['same']=(d.stand==d.p_throws)*1.
d['pr']=(d.p_throws=='R')*1.
d['bl']=(d.stand=='L')*1.
pt=d.pitch_type.fillna('OT')
grp=np.where(pt.isin(['FF']),'FF',np.where(pt.isin(['SI']),'SI',np.where(pt.isin(['FC']),'FC',np.where(pt.isin(['SL','ST','CU','KC','SV','CS']),'BR',np.where(pt.isin(['CH','FS','FO','SC']),'OF','OT')))))
d['grp']=grp
d['mon']=pd.to_datetime(d.game_date).dt.month
d['ix']=d['intercept_ball_minus_batter_pos_x_inches']; d['iy']=d['intercept_ball_minus_batter_pos_y_inches']
NEED=['attack_angle','swing_path_tilt','px','pz','release_speed','bat_speed','swing_length','batter','mvx','pfx_z','attack_direction','ix','iy']
d['ok']=d[NEED].notna().all(axis=1)
print('rows read',n0,'kept',len(d),'with tilt',int(d.swing_path_tilt.notna().sum()),'with every control',int(d.ok.sum()))
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]
hi=(d.launch_angle>=30)&(d.launch_angle<46)&(d.launch_speed>=88)
lo=(d.launch_angle>=20)&(d.launch_angle<30)&(d.launch_speed>=88)

def dm(x,c): return (x[c]-x[c].mean()).values
def controls(x,spec):
    X=[]
    if 'pz' in spec: z=dm(x,'pz'); X+=[z,z*z]
    if 'px' in spec: u=dm(x,'px'); X+=[u,u*u]
    if 'pz' in spec and 'px' in spec: X+=[dm(x,'pz')*dm(x,'px')]
    if 'vel' in spec: X+=[dm(x,'release_speed')]
    if 'type' in spec:
        for g in ('SI','FC','BR','OF','OT'): X+=[(x.grp==g).values*1.]
    if 'mov' in spec: X+=[dm(x,'mvx'),dm(x,'pfx_z')]
    if 'bat' in spec: b=dm(x,'bat_speed'); s=dm(x,'swing_length'); X+=[b,s]
    if 'hand' in spec: X+=[x.pr.values-x.pr.mean(),x.same.values-x.same.mean(),x.bl.values-x.bl.mean()]
    if 'park' in spec:
        for t in sorted(x.home_team.unique())[1:]: X+=[(x.home_team==t).values*1.]
        for m in sorted(x.mon.unique())[1:]: X+=[(x.mon==m).values*1.]
    if 'adir' in spec: X+=[dm(x,'attack_direction')]
    if 'pzbin' in spec:
        kb=(np.floor(x.pz.values/0.15).clip(8,24)*10+pd.qcut(x.px,3,labels=False).values).astype(int)
        for t in sorted(set(kb))[1:]: X+=[(kb==t)*1.]
    if 'icpt' in spec: X+=[dm(x,'ix'),dm(x,'iy')]
    return X
def fit(q,spec=(),fe=None,flex=False,yr=True,extra=None):
    x=d[q&d.ok]
    if fe=='batter': key=x.batter.values
    elif fe=='bseason': key=(x.batter.values.astype(np.int64)*10+(x.y.values-2020))
    else: key=None
    if key is not None:
        c=pd.Series(key).map(pd.Series(key).value_counts()).values; x=x[c>=2]; key=key[c>=2]
    if len(x)<300: return None
    v=(x.launch_speed.values-97)/10; l=(x.launch_angle.values-35)/10; pp=(x.p.values-x.p.mean())/10
    B=[v,v*v,l,l*l,v*l,pp]
    if flex: B+=[v**3,l**3,pp*pp,pp*v,pp*l,v*v*l,v*l*l]
    if yr: B+=[(x.y==2025).values*1.,(x.y==2026).values*1.]
    T=[dm(x,'swing_path_tilt')/10,dm(x,'attack_angle')/10]
    E=[] if extra is None else extra(x)
    X=np.column_stack(T+E+B+controls(x,spec)); y=x.hit_distance_sc.values.astype(float)
    cl=x.batter.values
    if key is None:
        X=np.column_stack([X,np.ones(len(x))]); G=0
    else:
        g=pd.Series(key); X=X-pd.DataFrame(X).groupby(g.values).transform('mean').values; y=y-pd.Series(y).groupby(g.values).transform('mean').values; G=g.nunique()
    b,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; XtXi=np.linalg.pinv(X.T@X)
    s2=e@e/(len(x)-rk-G); se=np.sqrt(np.diag(s2*XtXi))
    S=pd.DataFrame(X*e[:,None]).groupby(cl).sum().values; M=S.T@S; nc=S.shape[0]
    sec=np.sqrt(np.diag(XtXi@M@XtXi)*nc/(nc-1))
    return dict(n=len(x),b=b,se=se,sec=sec,nb=nc,k=len(T)+len(E))
def line(nm,base,**kw):
    o=[];
    for a,b_ in SIDE:
        r=fit(base&(d.p>=a)&(d.p<b_),**kw)
        o.append('   n/a   ' if r is None else '%+5.1f (%.1f;%.1f)'%(r['b'][0],r['se'][0],r['sec'][0]))
    print('  %-46s'%nm,' | '.join(o))
def years(nm,base,**kw):
    o=[]
    for a,b_ in SIDE:
        v=[]
        for y in (2024,2025,2026):
            r=fit(base&(d.p>=a)&(d.p<b_)&(d.y==y),yr=False,**kw); v.append(np.nan if r is None else r['b'][0])
        o.append('%+4.1f %+4.1f %+4.1f sd %.1f'%(v[0],v[1],v[2],np.nanstd(v,ddof=1)))
    print('  %-30s'%nm,' | '.join(o))
HD='  %-46s'%'tilt, ft per 10 deg (plain error; error clustered by batter)'+' | '.join('%5d/%-10d'%(a,b_) for a,b_ in SIDE)

bmean=d[d.swing_path_tilt.notna()].groupby('batter').swing_path_tilt.mean(); d['tb']=d.batter.map(bmean)

print('A3 check: bat level direction with the public column as it is (already mirrored by hand)'); print(HD)
line('S. A + bat level direction only (test34 A3)',hi,spec=('adir',))
line('Q. everything + batter effect + bat direction',hi,spec=('pz','px','vel','type','mov','bat','hand','park','adir'),flex=True,fe='batter')
line('D + bat direction',hi,spec=('pz','px','adir'))
print('\n9. Pitch height held by narrow bands (0.15 ft bands x thirds of pitch side, as dummies) instead of a curve'); print(HD)
line('bands only',hi,spec=('pzbin',))
line('bands + batter effect',hi,spec=('pzbin',),fe='batter')
line('bands + bat speed, swing length',hi,spec=('pzbin','bat'))
line('launch 20-29: bands only',lo,spec=('pzbin',))
print('\n10. Horse race, launch 30-45, 88 up: carry for one foot LOWER pitch (which goes with about %.1f deg more tilt), tilt left out; then both in (plain; clustered)')
def fit2(q,with_tilt,fe=None):
    x=d[q&d.ok]
    if fe:
        c=x.batter.map(x.batter.value_counts()).values; x=x[c>=2]
    v=(x.launch_speed.values-97)/10; l=(x.launch_angle.values-35)/10; pp=(x.p.values-x.p.mean())/10
    X=[-dm(x,'pz'),dm(x,'px'),dm(x,'attack_angle')/10]
    if with_tilt: X+=[dm(x,'swing_path_tilt')/10]
    X+=[v,v*v,l,l*l,v*l,pp,(x.y==2025).values*1.,(x.y==2026).values*1.]
    X=np.column_stack(X); y=x.hit_distance_sc.values.astype(float); G=0
    if fe:
        g=x.batter.values; X=X-pd.DataFrame(X).groupby(g).transform('mean').values; y=y-pd.Series(y).groupby(g).transform('mean').values; G=len(set(g))
    else: X=np.column_stack([X,np.ones(len(x))])
    b,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; XtXi=np.linalg.pinv(X.T@X)
    S=pd.DataFrame(X*e[:,None]).groupby(x.batter.values).sum().values; nc=S.shape[0]; sec=np.sqrt(np.diag(XtXi@(S.T@S)@XtXi)*nc/(nc-1)); se=np.sqrt(np.diag(e@e/(len(x)-rk-G)*XtXi))
    return b,se,sec
x=d[hi&d.ok]; sl=np.polyfit(-x.pz,x.swing_path_tilt,1)[0]; print('   (slope: %.1f deg of tilt per foot lower; pitch height sd %.2f ft)'%(sl,x.pz.std()))
for fe in (None,'batter'):
    for wt in (False,True):
        o=[]
        for a,b_ in SIDE:
            b,se,sec=fit2(hi&(d.p>=a)&(d.p<b_),wt,fe)
            o.append('low %+5.1f (%.1f;%.1f)'%(b[0],se[0],sec[0])+(' tilt %+5.1f (%.1f;%.1f)'%(b[3],se[3],sec[3]) if wt else ''))
        print('  %-22s %s'%(('within batter, ' if fe else 'all batters, ')+('both in' if wt else 'no tilt'),' | '.join(o)))
print('   inside-ness (1 ft more inside), all batters, both in:',' | '.join('%+5.1f (%.1f)'%(lambda r:(r[0][1],r[2][1]))(fit2(hi&(d.p>=a)&(d.p<b_),True)) for a,b_ in SIDE))
print('\n11. Plain split like test34 B but inside one band of pitch height (2.26 to 2.72 ft, the middle third) and climb within 3 of the median: mean carry residual by tilt under 29, 29-35, over 35; balls')
for a,b_ in SIDE:
    x=d[hi&d.ok&(d.p>=a)&(d.p<b_)&(d.pz>=2.26)&(d.pz<2.72)]; v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10
    X=np.column_stack([np.ones(len(x)),v,v*v,l,l*l,v*l,(x.p-x.p.mean())/10,(x.y==2025)*1.,(x.y==2026)*1.,x.pz-x.pz.mean(),x.px-x.px.mean()]); y=x.hit_distance_sc.values.astype(float); e=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
    k=(x.attack_angle-x.attack_angle.median()).abs()<=3; o=[]
    for u,w in ((0,29),(29,35),(35,90)):
        m=(k&(x.swing_path_tilt>=u)&(x.swing_path_tilt<w)).values; o.append('%+5.1f (%.1f) %4d'%(e[m].mean(),e[m].std()/max(1,m.sum())**.5,m.sum()))
    print('  %4d/%-4d'%(a,b_),' | '.join(o))
print('\n12. Between batters only, no pitch controls: batter mean tilt in place of the swing\'s tilt (clustered error), then + D')
def exb(x): return []
d['swing_path_tilt_keep']=d.swing_path_tilt
d['swing_path_tilt']=d.tb
line('batter mean tilt, climb only',hi); line('batter mean tilt + height, side',hi,spec=('pz','px')); line('batter mean tilt + height, side, bat speed',hi,spec=('pz','px','bat'))
d['swing_path_tilt']=d.swing_path_tilt_keep
