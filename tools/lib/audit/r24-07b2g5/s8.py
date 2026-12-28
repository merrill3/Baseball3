# 7b2g5's shared parts: our swings with the true off-center (x), the collision and the two ways to foul in numpy.   from s8 import *
import os,sys; ME8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ME8+'/../r24-07b2g3'); from sw3 import *; from lawd2 import lawL
RAD=np.pi/180; HR=2.7
def our8(a='g8',seeds=(104,105,106,107),err=1.,s0=70,touched=True):
    o=[]
    for s in seeds:
        x=pd.DataFrame(np.fromfile('/root/w/s8/%s-%d.f32'%(a,s),'f4').reshape(-1,54).astype('f8'),columns=OC+['aim','usual','lands','climb','dv0','turned','ubat','vaa','wild','x']); pk=json.load(open('/root/w/s8/%s-%d.parks'%(a,s))); x['parkname']=np.array([str(p) for p in pk])[x.park.astype(int)]; x=x[~x.parkname.str.contains('Vieux-Port')].copy(); x['yr']=s; f=x[np.array(TK)[x.t.astype(int)]<2].groupby('pitcher').v.mean(); x['gap']=x.pitcher.map(f)-x.v; o.append(x)
    x=pd.concat(o,ignore_index=True); r=np.random.default_rng(s0); n=len(x); x['t']=x.t.astype(int); x['c']=np.array([0,1,1,2])[x.r.astype(int)]; x['R']=x.R==1; x['same']=x.R==(x.tR==1); x['pr']=pairs(x); x['ad0'],x['front0'],x['bat0'],x['la0']=x.aim,x.front,x.bat,x.la; x['ad']=x.aim+r.normal(0,3.8*err,n); x['aa']=x.climb+r.normal(0,3.6*err,n); x['front']=x.front+r.normal(0,3.1*err,n); x['bat']=x.bat+r.normal(0,.6*err,n); x['tow']=np.where(x.R,-1,1)*x.hx; x['strikes']=x.strikes.clip(0,2); x['balls']=x.balls.clip(0,3); x['land']=x.lands; x['la']=rnd(x.la.fillna(0)).where(x.la.notna())
    if touched: x=x[x.c>0]
    x=x[(x.bat>=50)&x.gap.notna()].reset_index(drop=True); return x
def collide(tilt,vb,va,down,up,spin,H=dict(q=.2242,qs=.00091,grip=.2857,fric=.3)):
    c,n=np.cos(tilt),np.sin(tilt); bx,bz=-vb*np.cos(down*RAD),-vb*np.sin(down*RAD); ax,az=va*np.cos(up*RAD),va*np.sin(up*RAD); bn,bt,an,at=bx*c+bz*n,-bx*n+bz*c,ax*c+az*n,-ax*n+az*c; w=np.maximum(0,an-bn); out=(1+H['q']+H['qs']*(160-np.hypot(ax-bx,az-bz)))*w; g=H['grip']*(at-bt-spin); sl=np.clip(g,-H['fric']*out,H['fric']*out); vn,vt=bn+out,bt+sl; ox,oz=vn*c-vt*n,vn*n+vt*c; return np.arctan2(oz,ox)/RAD,np.hypot(ox,oz)
def met(x):   # the collision of each swing that touched: launch and speed before anything else
    vb,down=.915*x.v.values,-x.vaa.values; up,va=x.climb.values,x.bat0.values; line=np.arctan2(vb*np.sin(down*RAD)+va*np.sin(up*RAD),vb*np.cos(down*RAD)+va*np.cos(up*RAD)); return collide(np.arcsin(x.x.values)+line,vb,va,down,up,1.25*x.vz.values)
def glance(K,x,ad=0.): d=x*HR-K[0]; s=x*HR<K[0]; L=(list(K)+[0,0])[5:7]; d=d*np.where(s,np.exp(np.clip(L[1]*ad/10,-2,2)),np.exp(np.clip(-L[0]*ad/10,-2,2))); return 1-1/(1+np.where(s,abs(d/K[3])**K[4],abs(d/K[1])**K[2]))
