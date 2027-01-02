import sys; sys.path.insert(0,"/tmp/claude-0/s/436410762147/scratchpad/v34/selection/code")
from lib import *
import lib
d=load(); B=d.hi&d.ev88
COLS=['attack_angle','swing_path_tilt']
print('CHECK 7. what else moves with tilt (launch 30-45, 88 up)')
x=d[B].dropna(subset=COLS+['ad','plate_z','plate_x','bat_speed','swing_length','release_speed'])
print('  correlations of tilt with: pitch height %+.2f, pitch side (batter-mirrored) %+.2f, bat speed %+.2f, swing length %+.2f, pitch speed %+.2f, bat direction (pull plus) %+.2f, climb %+.2f, exit speed %+.2f, launch %+.2f, landing %+.2f'%tuple(np.corrcoef(x.swing_path_tilt,x[c])[0,1] for c in ['plate_z','px','bat_speed','swing_length','release_speed','ad','attack_angle','launch_speed','launch_angle','p']))
g=x.groupby('batter').swing_path_tilt; bm=g.transform('mean'); print('  tilt sd: all %.1f, between batters (their means) %.1f, within a batter %.1f; batters %d'%(x.swing_path_tilt.std(),bm.std(),(x.swing_path_tilt-bm).std(),g.ngroups))
print('  inside each landing bin: corr(tilt, bat direction) and the slope of bat direction on tilt (deg per 10 deg), at like speed, launch, landing, climb, year')
for a,b_ in SIDE:
    z=x[(x.p>=a)&(x.p<b_)]; X=design(z); X+=[(z.attack_angle-z.attack_angle.mean())/10,(z.swing_path_tilt-z.swing_path_tilt.mean())/10]; b,se,sec,e=ols(X,z.ad.values.astype(float),z.batter.values)
    print('   %4d/%-4d corr %+.2f slope %+.2f (%.2f)'%(a,b_,np.corrcoef(z.swing_path_tilt,z.ad)[0,1],b[-1],sec[-1]))
c=lambda col:(lambda z:[(z[col]-z[col].mean())/ (1 if col in('plate_z','px') else 10)])
def ex(*cs): return lambda z:sum([c(k)(z) for k in cs],[])
N=('plate_z','px','release_speed','bat_speed','swing_length','ad','intercept_ball_minus_batter_pos_x_inches','intercept_ball_minus_batter_pos_y_inches')
row(d,'7a. pitch height and side added',B,extra=ex('plate_z','px'),need=N)
row(d,'7b. pitch height, side, speed, bat speed, swing length added',B,extra=ex('plate_z','px','release_speed','bat_speed','swing_length'),need=N)
d['fast']=d.pitch_type.isin(['FF','SI','FC'])
row(d,'7c. fastballs only (FF SI FC)',B&d.fast); row(d,'7d. other pitches',B&~d.fast&d.pitch_type.notna())
row(d,'7e. everything: pitch, bat speed, swing length, bat direction, contact point',B,extra=ex(*N),need=N)
print('7f. within a batter (batter fixed effects: tilt, climb and all controls demeaned by batter within the bin); then between batters (batter means of tilt in place of the ball\'s own)')
def within(z,cols,extra=()):
    v=(z.launch_speed-97)/10; l=(z.launch_angle-35)/10; pc=(z.p-z.p.mean())/10
    M=[v,v*v,l,l*l,v*l,pc,(z.y==2025)*1.,(z.y==2026)*1.]+[z[k]/10 for k in extra]; k0=len(M); M+=[z[k]/10 for k in cols]
    M=pd.DataFrame(np.column_stack(M)); g=z.batter.values; M=M-M.groupby(g).transform('mean'); y=z.hit_distance_sc-z.hit_distance_sc.groupby(g).transform('mean')
    Z=M.values; Z=Z[:,Z.std(0)>1e-9]; b=np.linalg.lstsq(Z,y.values,rcond=None)[0]; e=y.values-Z@b; G=len(np.unique(g)); XtXi=np.linalg.pinv(Z.T@Z)
    codes,_=pd.factorize(g); S=np.zeros((G,Z.shape[1])); np.add.at(S,codes,Z*e[:,None]); V=XtXi@(S.T@S)@XtXi; return b[-len(cols):],np.sqrt(np.diag(V))[-len(cols):]
bt=d[(d.launch_speed>=88)&(d.launch_angle>=10)].groupby('batter').swing_path_tilt.agg(['mean','size'])
d['btilt']=d.batter.map(bt['mean']); d['bn']=d.batter.map(bt['size'])
for a,b_ in SIDE:
    z=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=COLS+['ad']); n=z.groupby('batter').batter.transform('size'); zz=z[n>=3]
    b,se=within(zz,COLS); b2,se2=within(zz,COLS+['ad'])
    ys=[within(zz[zz.y==yy],COLS)[0][1] for yy in (2024,2025,2026)]
    z3=z[z.bn>=50].copy(); z3['dev']=z3.swing_path_tilt-z3.btilt
    n3,b3,s3,c3,e3=fit(z3,['attack_angle','btilt','dev'])
    print('  %4d/%-4d within-batter n %5d tilt %+5.1f (cl %.1f) yrs %+.1f %+.1f %+.1f | with bat direction too %+5.1f (%.1f) || batter\'s usual tilt %+5.1f (cl %.1f), the ball\'s departure from it %+5.1f (cl %.1f), n %d'%(a,b_,len(zz),b[1],se[1],ys[0],ys[1],ys[2],b2[1],se2[1],b3[1],c3[1],b3[2],c3[2],n3))
print('7g. launch 20-29: with bat direction added; with everything')
L=(d.launch_angle>=20)&(d.launch_angle<30)&d.ev88
row(d,'  20-29 with ad',L,cols=('attack_angle','swing_path_tilt','ad'),show=['swing_path_tilt','ad'],byyear=False)
row(d,'  20-29 with everything',L,extra=ex(*N),need=N,byyear=False)
print('7h. opposite line less pull line, and opposite third less pull third, under each set of controls (difference of tilt coefs, cluster se in quadrature)')
def dif(nm,**kw):
    r=[]
    for a,b_ in SIDE:
        cols=list(kw.get('cols',COLS)); z=d[B&(d.p>=a)&(d.p<b_)].dropna(subset=cols+COLS+list(kw.get('need',())))
        n,b,se,sec,e=fit(z,cols,**{k:v for k,v in kw.items() if k not in('cols','need')}); i=cols.index('swing_path_tilt'); r.append((b[i],sec[i]))
    print('  %-52s line: %+.1f (%.1f) | -30/-15 less 15/30: %+.1f (%.1f) | middle two mean %+.1f'%(nm,r[0][0]-r[5][0],np.hypot(r[0][1],r[5][1]),r[1][0]-r[4][0],np.hypot(r[1][1],r[4][1]),(r[2][0]+r[3][0])/2))
dif('claim (speed, launch, landing, year, climb)'); dif('+ bat direction',cols=COLS+['ad']); dif('+ pitch height, side',extra=ex('plate_z','px'),need=N); dif('+ everything',extra=ex(*N),need=N)
