# 7b2c's shared parts: MLB's touched balls (prep.py), ours with all the collision knew (rec.js), and the collision itself, today's and its mends.   from lib import *
import pandas as pd,numpy as np,sys,os,glob; R0=np.pi/180; HERE=os.path.dirname(os.path.abspath(__file__)); W=34
OC='R t ad ins z aa mla ev bat_speed release_speed glanced spot end x r p hit front fall spin sq paid along usual pm ps pq pk mev sev la top tR pull'.split(); T='FF SI FC SL ST CU CH FS'.split()
Z=[-91,-40,-25,-10,20,40,50,91]; ROW=['below -40','-40 to -25','-25 to -10','-10 to 20','20 to 40','40 to 50','above 50']; Q=[.05,.2,.4,.6,.8,.95]
def ours(*F): return pd.concat([pd.DataFrame(np.fromfile(f,'f4').reshape(-1,W).astype('f8'),columns=OC) for f in F],ignore_index=True)
def mlb(y=(2024,2025),f='/root/w/m.pkl'): d=pd.read_pickle(f); d=d[d.y.isin(y)].copy(); d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST','FO':'FS'}); d['la']=d.la+np.random.default_rng(9).uniform(-.5,.5,len(d)); return d   # Savant's launch is in whole degrees, ours isn't: spread over its degree
def wq(v,w,q=Q):   # quantiles with weights
    v,w=np.asarray(v,float),np.asarray(w,float); i=np.argsort(v); c=np.cumsum(w[i])-.5*w[i]; return np.interp(np.array(q)*w.sum(),c,v[i])
def rows(la,ev,w=None):   # share and speed's quantiles at each launch
    la,ev=np.asarray(la),np.asarray(ev); w=np.ones(len(la)) if w is None else np.asarray(w); o=[]
    for a,b in zip(Z,Z[1:]): k=(la>=a)&(la<b); o.append((100*w[k].sum()/w.sum(),wq(ev[k],w[k])))
    return o
def tell(n,r,M=None): print('%-26s'%n+' | '.join('%4.1f: '%s+' '.join('%3.0f'%x if M is None else '%+3.0f'%(x-y) for x,y in zip(q,(M[i][1] if M else q)))for i,(s,q) in enumerate(r)),flush=True)
EV4=np.arange(40,121,4.); H=lambda v,w=None:np.histogram(np.clip(v,40.001,119.999),EV4,weights=w)[0]
def wrong(ev,w,m): a=H(ev,w); b=H(m); return 50*np.abs(a/a.sum()-b/b.sum()).sum()
# The collision. tilt: radians off the closing line. C: q qs grip fric (today's), whole: qs reads the whole closing speed
G0=dict(q=.2242,qs=.00091,grip=.2857,fric=.3,whole=0)
def collide(tilt,vb,va,dn,up,sp,C=G0):
    dn,up=dn*R0,up*R0; c,n=np.cos(tilt),np.sin(tilt); bx,bz=-vb*np.cos(dn),-vb*np.sin(dn); ax,az=va*np.cos(up),va*np.sin(up); bn=bx*c+bz*n; bt=-bx*n+bz*c; an=ax*c+az*n; at=-ax*n+az*c; w=np.maximum(0,an-bn); W_=np.hypot(ax-bx,az-bz) if C['whole'] else w
    o=(1+C['q']+C['qs']*(160-W_))*w; s=np.clip(C['grip']*(at-bt-sp),-C['fric']*o,C['fric']*o); vn=bn+o; vt=bt+s; ox=vn*c-vt*n; oz=vn*n+vt*c; return np.degrees(np.arctan2(oz,ox)),np.hypot(ox,oz)
def closing(vb,va,dn,up): dn,up=dn*R0,up*R0; return np.arctan2(vb*np.sin(dn)+va*np.sin(up),vb*np.cos(dn)+va*np.cos(up))
