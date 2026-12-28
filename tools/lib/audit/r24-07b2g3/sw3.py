# 7b2g3's shared parts: every swing of MLB's (with its bat, or none) and of ours (g8, seeds 104 to 107, rec7.js), read alike. Ours carries the camera: 3.8 degrees of direction, 3.6 of climb, 3.1 in of depth (the working bat's own gates' errors), .6 mph of speed (guess).   from sw3 import *
import os,sys,json; ME7=os.path.dirname(os.path.abspath(__file__)); AR7=list(sys.argv); sys.path.insert(0,ME7+'/../r24-07b2g4'); from lawd import *
NAME='FF SI FC SL ST CU CH FS'.split(); PRN=['RvR','RvL','LvL','LvR']; Q5=[.1,.25,.5,.75,.9]
def mlbs(y=(2024,2025,2026),bat=True):   # bat: only swings with a bat read, 50 mph up (every read of 7b2g has been on these); else all
    d=pd.read_pickle('/root/w/sw.pkl'); d=d[d.yr.isin(y)&(d.home_team!='XXX')]; d=d[d[['ins','z','pfx_x','pfx_z','v']].notna().all(axis=1)]
    if bat: d=d[d.front.notna()&(d.bat_speed>=50)]
    d=d.reset_index(drop=True); d['t']=d.pitch_type.map(TM); d=d[d.t.notna()].reset_index(drop=True); d['t']=d.t.astype(int); d['R']=d.R.astype(bool); d['same']=d.same.astype(bool); d['pr']=pairs(d); d['vz']=d.pfx_z*12; d['tow']=np.where(d.R,-1,1)*d.pfx_x*12; d['bat']=d.bat_speed; d['ev']=d.launch_speed; d['la']=d.launch_angle; d['strikes']=d.strikes.clip(0,2); d['balls']=d.balls.clip(0,3); d['c']=np.array([0,0,1,2])[d.r]; d['land']=d.p
    d['dv']=d.bat-d.groupby(['yr','batter']).bat.transform('mean'); d['avgb']=d.bat-d.dv; return d
def our(seeds=(104,105,106,107),err=1.,s0=70):
    o=[]
    for s in seeds:
        x=pd.DataFrame(np.fromfile('/root/w/s7/g8-%d.f32'%s,'f4').reshape(-1,51).astype('f8'),columns=OC+['aim','usual','lands','climb','dv0','turned','ubat']); pk=json.load(open('/root/w/ours/g8a-%d.parks'%s)); x['parkname']=np.array([str(p) for p in pk])[x.park.astype(int)]; x=x[~x.parkname.str.contains('Vieux-Port')].copy(); x['yr']=s; f=x[np.array(TK)[x.t.astype(int)]<2].groupby('pitcher').v.mean(); x['gap']=x.pitcher.map(f)-x.v; o.append(x)
    x=pd.concat(o,ignore_index=True); r=np.random.default_rng(s0); n=len(x); x['t']=x.t.astype(int); x['c']=np.array([0,1,1,2])[x.r.astype(int)]; x['R']=x.R==1; x['same']=x.R==(x.tR==1); x['pr']=pairs(x)
    x['ad0'],x['aa0'],x['front0'],x['bat0']=x.aim,x.climb,x.front,x.bat; x['ad']=x.aim+r.normal(0,3.8*err,n); x['aa']=x.climb+r.normal(0,3.6*err,n); x['front']=x.front+r.normal(0,3.1*err,n); x['bat']=x.bat+r.normal(0,.6*err,n); x['tow']=np.where(x.R,-1,1)*x.hx; x['strikes']=x.strikes.clip(0,2); x['balls']=x.balls.clip(0,3); x['land']=x.lands; x['la']=rnd(x.la.fillna(0)).where(x.la.notna())
    x=x[(x.bat>=50)&x.gap.notna()].reset_index(drop=True); x['dv']=x.bat-x.groupby(['yr','batter']).bat.transform('mean'); x['avgb']=x.bat-x.dv; return x
