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
    if 'adir' in spec: X+=[dm(x,'attack_direction')*np.where(x.stand=='R',1,-1)]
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

print('\n0. Balls per landing direction with every control present, launch 30-45 / 20-29, 88 up')
for nm,b in (('30-45',hi),('20-29',lo)): print('  ',nm,[int((b&d.ok&(d.p>=a)&(d.p<b_)).sum()) for a,b_ in SIDE],'batters',[int(d[b&d.ok&(d.p>=a)&(d.p<b_)].batter.nunique()) for a,b_ in SIDE])

print('\n1. What barrel tilt goes with (launch 30-45, 88 up, all directions): correlation with tilt, and share of tilt\'s variance explained')
x=d[hi&d.ok]
for c in ['pz','pzn','px','release_speed','bat_speed','swing_length','attack_angle','attack_direction','launch_angle','launch_speed','p','mvx','pfx_z','ix','iy','same','bl']:
    print('   %-16s %+.2f'%(c,np.corrcoef(x.swing_path_tilt,x[c].astype(float))[0,1]))
def r2(y,X): X=np.column_stack(X+[np.ones(len(y))]); b=np.linalg.lstsq(X,y,rcond=None)[0]; return 1-((y-X@b)**2).sum()/((y-y.mean())**2).sum()
t=x.swing_path_tilt.values
bm=x.groupby('batter').swing_path_tilt.transform('mean').values
print('   R2 of tilt on pitch height+side (quadratic) %.2f; on batter means %.2f; on both %.2f; + pitch speed, type, bat speed, swing length %.2f'%(
  r2(t,controls(x,('pz','px'))),1-((t-bm)**2).sum()/((t-t.mean())**2).sum(),r2(t,controls(x,('pz','px'))+[bm]),r2(t,controls(x,('pz','px','vel','type','bat'))+[bm])))
print('   by landing direction: mean pitch height (ft), mean inside-ness (ft), mean pitch speed, mean bat speed, share same-hand pitcher, tilt sd, tilt sd within batter')
for a,b_ in SIDE:
    z=d[hi&d.ok&(d.p>=a)&(d.p<b_)]; print('   %4d/%-4d pz %.2f px %+.2f velo %.1f bat %.1f same %.2f tilt sd %.1f within-batter sd %.1f, corr(tilt,pz) %+.2f corr(tilt,px) %+.2f'%(a,b_,z.pz.mean(),z.px.mean(),z.release_speed.mean(),z.bat_speed.mean(),z.same.mean(),z.swing_path_tilt.std(),(z.swing_path_tilt-z.groupby('batter').swing_path_tilt.transform('mean')).std(),np.corrcoef(z.swing_path_tilt,z.pz)[0,1],np.corrcoef(z.swing_path_tilt,z.px)[0,1]))

print('\n2. Launch 30-45, 88 up. The tilt row under each added control (same balls in every row).'); print(HD)
S=[('A. as test34 A2 (climb only)',dict()),
   ('B. + pitch height (quadratic)',dict(spec=('pz',))),
   ('C. + pitch side (quadratic)',dict(spec=('px',))),
   ('D. + height and side and their product',dict(spec=('pz','px'))),
   ('E. + pitch speed',dict(spec=('vel',))),
   ('F. + pitch type group (6)',dict(spec=('type',))),
   ('G. + pitch movement (side, rise)',dict(spec=('mov',))),
   ('H. + bat speed, swing length',dict(spec=('bat',))),
   ('I. + pitcher hand, same hand, batter side',dict(spec=('hand',))),
   ('J. + park and month',dict(spec=('park',))),
   ('K. flexible speed/launch/direction terms',dict(flex=True)),
   ('L. batter fixed effect (within batter)',dict(fe='batter')),
   ('M. batter-season fixed effect',dict(fe='bseason')),
   ('N. B-K together, no batter effect',dict(spec=('pz','px','vel','type','mov','bat','hand','park'),flex=True)),
   ('O. B-K together + batter effect',dict(spec=('pz','px','vel','type','mov','bat','hand','park'),flex=True,fe='batter')),
   ('P. B-K together + batter-season effect',dict(spec=('pz','px','vel','type','mov','bat','hand','park'),flex=True,fe='bseason')),
   ('Q. O + bat level direction (A3)',dict(spec=('pz','px','vel','type','mov','bat','hand','park','adir'),flex=True,fe='batter')),
   ('R. O + contact point (2 intercepts)',dict(spec=('pz','px','vel','type','mov','bat','hand','park','icpt'),flex=True,fe='batter')),
   ('S. A + bat level direction only (A3)',dict(spec=('adir',))),
   ('T. A + contact point only',dict(spec=('icpt',)))]
for nm,kw in S: line(nm,hi,**kw)

print('\n3. The three years apart (2024 2025 2026, sd across them), launch 30-45, 88 up')
for nm,kw in (S[0],S[3],S[11],S[13],S[14]): years(nm[:30],hi,**kw)

print('\n4. Batting sides apart under O (everything + batter effect)'); print(HD)
for s in 'RL': line('bats '+s,hi&(d.stand==s),**S[14][1])
for s in 'RL': line('pitcher throws '+s+' (spec D + batter)',hi&(d.p_throws==s),spec=('pz','px'),fe='batter')

print('\n5. Low, middle, high pitches apart (thirds of pitch height among these balls), launch 30-45, 88 up');
x=d[hi&d.ok]; c1,c2=x.pz.quantile([1/3,2/3]).values; print('   cuts at %.2f and %.2f ft; mean tilt in each third %.1f %.1f %.1f; tilt sd %.1f %.1f %.1f'%(c1,c2,x[x.pz<c1].swing_path_tilt.mean(),x[(x.pz>=c1)&(x.pz<c2)].swing_path_tilt.mean(),x[x.pz>=c2].swing_path_tilt.mean(),x[x.pz<c1].swing_path_tilt.std(),x[(x.pz>=c1)&(x.pz<c2)].swing_path_tilt.std(),x[x.pz>=c2].swing_path_tilt.std()))
print(HD)
for nm,q in (('low',d.pz<c1),('middle',(d.pz>=c1)&(d.pz<c2)),('high',d.pz>=c2)):
    line(nm+' third, climb only',hi&q)
    line(nm+' third, + height, side in it',hi&q,spec=('pz','px'))
    line(nm+' third, + height, side, batter effect',hi&q,spec=('pz','px'),fe='batter')
print('  inside / middle / outside thirds of pitch side'); c1,c2=x.px.quantile([1/3,2/3]).values
for nm,q in (('outside',d.px<c1),('middle',(d.px>=c1)&(d.px<c2)),('inside',d.px>=c2)):
    line(nm+' third, + height, side in it',hi&q,spec=('pz','px'))

print('\n6. Between batters against within a batter (Mundlak): tilt split into the batter\'s mean tilt (all balls in play with tilt) and the swing\'s gap from it; controls D');
bmean=d[d.swing_path_tilt.notna()].groupby('batter').swing_path_tilt.mean(); d['tb']=d.batter.map(bmean); d['tw']=d.swing_path_tilt-d.tb
def ex(x): return [ (x.tb.values-x.tb.mean())/10 ]
o1=[];o2=[]
for a,b_ in SIDE:
    # first coef = swing tilt (given the batter mean => within effect); extra = batter mean adds (between - within)
    r=fit(hi&(d.p>=a)&(d.p<b_),spec=('pz','px'),extra=ex); w=r['b'][0]; bt=r['b'][0]+r['b'][2]
    o1.append('%+5.1f (%.1f;%.1f)'%(w,r['se'][0],r['sec'][0])); o2.append('%+5.1f (gap %+.1f, %.1f;%.1f)'%(bt,r['b'][2],r['se'][2],r['sec'][2]))
print('   within a batter, swing to swing :',' | '.join(o1)); print('   between batters (mean tilt)     :',' | '.join(o2))

print('\n7. Launch 20-29, 88 up (the contrast row) under the same controls'); print(HD)
for i in (0,3,11,13,14): line(S[i][0],lo,**S[i][1])

print('\n8. The opposite line less the pull line, and the opposite line less the middle two, under each (difference of tilt rows; clustered errors combined as independent)')
for i in (0,3,7,11,13,14,16):
    nm,kw=S[i]; r=[fit(hi&(d.p>=a)&(d.p<b_),**kw) for a,b_ in SIDE]
    f=lambda i,j:(r[i]['b'][0]-r[j]['b'][0],np.hypot(r[i]['sec'][0],r[j]['sec'][0]))
    mid=(r[2]['b'][0]+r[3]['b'][0])/2; ms=np.hypot(r[2]['sec'][0],r[3]['sec'][0])/2
    print('  %-46s opp - pull %+5.1f (%.1f) | opp - middle %+5.1f (%.1f) | pull - middle %+5.1f (%.1f)'%(nm,*f(0,5),r[0]['b'][0]-mid,np.hypot(r[0]['sec'][0],ms),r[5]['b'][0]-mid,np.hypot(r[5]['sec'][0],ms)))
