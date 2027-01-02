# Verifier, part 3: pitch height against tilt; the origin of the direction; is the other-line loss a straight line in tilt.  python3 -I r3.py > out3.txt
import glob, numpy as np, pandas as pd, warnings; warnings.simplefilter('ignore')
C=['launch_speed','launch_angle','hc_x','hc_y','stand','hit_distance_sc','attack_angle','swing_path_tilt','home_team','batter','plate_x','plate_z']
d=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    x=pd.read_csv(f,usecols=C,low_memory=False); x['y']=int(f.split('bip-')[1][:4]); d.append(x)
d=pd.concat(d,ignore_index=True)
d=d[(d.home_team!='COL')&d.launch_speed.notna()&d.launch_angle.notna()&d.hc_x.notna()&d.hit_distance_sc.notna()&(d.launch_speed>=88)&(d.launch_angle>=30)&(d.launch_angle<46)&d.swing_path_tilt.notna()&d.attack_angle.notna()].copy()
sg=np.where(d.stand=='R',-1,1); d['p']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))*sg; d['p2']=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*sg; d['px']=d.plate_x*sg
SIDE=[(-45,-30),(-30,-15),(-15,0),(0,15),(15,30),(30,45.01)]; rng=np.random.default_rng(3)
def fit(x,names,pc='p'):
    v=(x.launch_speed-97)/10; l=(x.launch_angle-35)/10; X=[np.ones(len(x)),v,v*v,l,l*l,v*l,(x[pc]-x[pc].mean())/10,(x.y==2025)*1.,(x.y==2026)*1.,(x.attack_angle-x.attack_angle.mean())/10]; k0=len(X)
    sc={'swing_path_tilt':10.,'plate_z':1.,'px':1.}; X+=[(x[c]-x[c].mean())/sc[c] for c in names]; X=np.column_stack(X).astype(float); y=x.hit_distance_sc.values.astype(float)
    n,k=X.shape; b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; A=np.linalg.inv(X.T@X); S=X*e[:,None]; u,inv=np.unique(x.batter.values,return_inverse=True); Sg=np.zeros((len(u),k)); np.add.at(Sg,inv,S)
    V=A@(Sg.T@Sg)@A*len(u)/(len(u)-1)*(n-1)/(n-k); return b[k0:],np.sqrt(np.diag(V))[k0:]
print('1. Carry fit as A2 (by-batter errors). tilt per 10 degrees; pitch height per FOOT higher; pitch side per foot toward the batter')
for a,b_ in SIDE:
    x=d[(d.p>=a)&(d.p<b_)].dropna(subset=['plate_z','px']); o=[]
    for nm in (['swing_path_tilt'],['plate_z','px'],['swing_path_tilt','plate_z','px']):
        b,s=fit(x,nm); o.append(' '.join('%s %+5.2f (%.2f)'%(c[:7],bb,ss) for c,bb,ss in zip(nm,b,s)))
    sl=np.polyfit(x.swing_path_tilt,x.plate_z,1)[0]
    print('  %4d/%-4d %5d | tilt alone: %s | pitch alone: %s | both: %s | a foot lower pitch goes with %.1f degrees more tilt'%(a,b_,len(x),o[0],o[1],o[2],-1/np.polyfit(x.plate_z,x.swing_path_tilt,1)[0]**-1 if False else -np.polyfit(x.plate_z,x.swing_path_tilt,1)[0]))
print('\n2. A2 with the direction measured from the usual origin (125.42, 198.27) instead of (126, 205): tilt per 10 degrees (by-batter error), balls')
for a,b_ in SIDE:
    x=d[(d.p2>=a)&(d.p2<b_)]; b,s=fit(x,['swing_path_tilt'],'p2'); print('  %4d/%-4d %5d  %+5.2f (%.2f)'%(a,b_,len(x),b[0],s[0]))
print('\n3. Exit speed bands, fit as A2: tilt per 10 degrees (by-batter error): 88-95 | 95-101 | 101 up')
for a,b_ in SIDE:
    o=[]
    for lo,hi in ((88,95),(95,101),(101,130)):
        x=d[(d.p>=a)&(d.p<b_)&(d.launch_speed>=lo)&(d.launch_speed<hi)]; b,s=fit(x,['swing_path_tilt']); o.append('%+5.2f (%.2f) %5d'%(b[0],s[0],len(x)))
    print('  %4d/%-4d '%(a,b_),' | '.join(o))
print('\n4. Launch bands, fit as A2: 30-34 | 35-39 | 40-45')
for a,b_ in SIDE:
    o=[]
    for lo,hi in ((30,35),(35,40),(40,46)):
        x=d[(d.p>=a)&(d.p<b_)&(d.launch_angle>=lo)&(d.launch_angle<hi)]; b,s=fit(x,['swing_path_tilt']); o.append('%+5.2f (%.2f) %5d'%(b[0],s[0],len(x)))
    print('  %4d/%-4d '%(a,b_),' | '.join(o))
