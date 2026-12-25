# MLB 2025: exit speed left over by type, side and place (Gemini's jam idea; state.md 509b).   python3 -I jam.py DIR   (DIR as bytype.py)
import pandas as pd,numpy as np,sys,glob
d=pd.read_pickle(sys.argv[1]+'/ctx.pkl'); U=['p_throws','stand','plate_x','plate_z','launch_speed','launch_angle','pfx_x','release_speed','des','pitch_type','bat_speed','intercept_ball_minus_batter_pos_y_inches','intercept_ball_minus_batter_pos_x_inches','swing_path_tilt','attack_angle','strikes']
d=pd.concat([pd.read_csv(f,usecols=U) for f in glob.glob(sys.argv[1]+'/des/bip-*.csv')]); d=d[~d.des.fillna('').str.contains('bunt')].dropna(subset=U[2:6]+U[10:13]); d=d[d.bat_speed>50]; d['t']=d.pitch_type.replace({'KC':'CU'}); T='FF SI FC SL ST CU CH FS'.split(); d=d[d.t.isin(T)]
d['cy']=d[U[11]]; d['cx']=d[U[12]]; d['same']=d.stand==d.p_throws; d['ins']=np.where(d.stand=='R',-1,1)*d.plate_x; d['arm']=np.where(d.p_throws=='R',-1,1)*d.pfx_x*12  # + toward pitcher's arm side
d['in']=np.where(d.same,1,-1)*d.arm  # break toward the batter's body, inches
base=d.t.eq('FF')
# expected exit speed from launch, bat speed, depth, on four-seamers; pitch speed taken out at .21
def X(z):
    la=np.clip(z.launch_angle.values,-60,70)/30; b=(z.bat_speed.values-71)/5; y=np.clip((z.cy.values-28)/7,-3,3); return np.column_stack([np.ones(len(z))]+[la**k for k in range(1,7)]+[b,b*b,b*la,b*la*la,y,y*y,y**3,y*la,y*y*la,y*la*la])
w=np.linalg.lstsq(X(d[base]),d[base].launch_speed.values,rcond=None)[0]; d['r']=d.launch_speed-X(d)@w-.21*(d.release_speed-94.4)
B=[('in',d.ins>.28),('mid',d.ins.abs()<=.28),('away',d.ins<-.28)]
print('unexplained mph (launch, bat speed, depth, pitch speed taken out), by type: all | same side in/mid/away | other side in/mid/away  [n]; bottom: break toward body, in')
for t in T:
    o=[]; 
    for s in(True,False):
        for n,m in B: x=d[(d.t==t)&m&(d.same==s)]; o.append('%+5.1f(%4d)'%(x.r.mean(),len(x)))
    print(t,'%+.1f'%d[d.t==t].r.mean(),'|',' '.join(o[:3]),'|',' '.join(o[3:]),'| break in %+.0f / %+.0f'%(d[(d.t==t)&d.same]['in'].mean(),d[(d.t==t)&~d.same]['in'].mean()))
# one line: residual against where it crosses and how it moves
print('r less same-place four-seamers:'); d['pb']=pd.cut(d.ins,[-3,-.83,-.55,-.28,0,.28,.55,.83,3]); f=d[base].groupby(['pb','same'],observed=True).r.mean(); d['q']=d.r-[f.get((a,b),np.nan) for a,b in zip(d.pb,d.same)]
print({t:(round(d[(d.t==t)&d.same].q.mean(),1),round(d[(d.t==t)&~d.same].q.mean(),1)) for t in T},'(same, other side)')
print('by break toward the body, all types but FF:'); d['bb']=pd.cut(d['in'],[-30,-15,-10,-5,0,5,10,15,30]); print(d[~base].groupby('bb',observed=True).q.agg(['mean','size']).round(1).T.to_string()); print('FF alone:',d[base].groupby('bb',observed=True).q.agg(['mean','size']).round(1).T.to_string())
print('bat speed 5/10/25 on balls in play:',{t:'/'.join('%.1f'%v for v in np.percentile(d[d.t==t].bat_speed,[5,10,25])) for t in T})
