# Exit speed by type, side and place: MLB beside d0 (state.md 509b).   python3 jamours.py DIR   (DIR/v9/d0-905.rec)
import os,sys,numpy as np,pandas as pd,glob; sys.path.insert(0,'tools/lib/audit/r24-04b19'); import lib19; P=sys.argv[1]; lib19.PIT=P+'/v9'
r=np.concatenate([np.fromfile(P+'/v9/d0-905.rec',lib19.RT)]); r=r[(r['f']&4)>0]; T='FF SI FC SL ST CU CH FS'.split(); L=r['sl']==1; tl=r['tl']==1
o=pd.DataFrame(dict(t=[T[i] for i in r['t']],ev=r['ev'].astype(float),ins=np.where(L,1,-1)*r['px'],same=L==tl))
U=['p_throws','stand','plate_x','launch_speed','launch_angle','des','pitch_type']; d=pd.concat([pd.read_csv(f,usecols=U) for f in glob.glob(P+'/des/bip-*.csv')]); d=d[~d.des.fillna('').str.contains('bunt')].dropna(subset=U[2:5]); m=pd.DataFrame(dict(t=d.pitch_type.replace({'KC':'CU'}),ev=d.launch_speed,ins=np.where(d.stand=='R',-1,1)*d.plate_x,same=d.stand==d.p_throws))
print('same-side share of balls in play: MLB %.2f ours %.2f'%(m.same.mean(),o.same.mean())); B=[('in',.28,9),('mid',-.28,.28),('away',-9,-.28)]
print('exit speed: in, middle, away; MLB / ours'); G=[]
for s in(True,False):
    for t in T:
        a=[x[(x.t==t)&(x.same==s)&(x.ins>=u)&(x.ins<v)].ev for x in(m,o) for _,u,v in B]; v=[x.mean() for x in a]; G+=[(len(a[k]),v[k+3]-v[k]) for k in range(3)]; print('same ' if s else 'other',t,' '.join('%.1f'%k for k in v[:3]),'/',' '.join('%.1f'%k for k in v[3:]),'| gap',' '.join('%+.1f'%(v[k+3]-v[k]) for k in range(3)),'n ours',[len(k) for k in a[3:]])
g=np.array(G); print('average size of gap %.2f'%np.average(abs(g[:,1]),weights=g[:,0]))
