# 7b2g6's shared parts.   from g6 import *
import os,sys; ME6=os.path.dirname(os.path.abspath(__file__)); ARG=list(sys.argv); sys.argv=['x','c','-']; sys.path.insert(0,ME6+'/../r24-07b2g5'); src=open(ME6+'/../r24-07b2g5/fit8.py').read().split("if __name__")[0].replace("MLB=","MLB="); exec(src)
QS=[.05,.1,.25,.5,.75,.9,.95]; AB=[-16,-8,-1,6,14,22]; DB=[17,23,30,38,46]; ZB6=[1.9,2.4,2.9]; KG={0:0,1:1,2:2,3:3,4:3,5:4,6:5,7:5}; KN6=['four-seam','sinker','cutter','slider','curve','change']
def ours6(a='g8',seeds=(611,612,613,614),err=1.,s0=70,d='s12'):
    o=[]
    for s in seeds:
        x=pd.DataFrame(np.fromfile('/root/w/%s/%s-%d.f32'%(d,a,s),'f4').reshape(-1,57).astype('f8'),columns=OC+['aim','usual','lands','climb','dv0','turned','ubat','vaa','wild','x','bA','bZ','by']); pk=json.load(open('/root/w/%s/%s-%d.parks'%(d,a,s))); x['parkname']=np.array([str(p) for p in pk])[x.park.astype(int)]; x=x[~x.parkname.str.contains('Vieux-Port')].copy(); x['yr']=s; f=x[np.array(TK)[x.t.astype(int)]<2].groupby('pitcher').v.mean(); x['gap']=x.pitcher.map(f)-x.v; o.append(x)
    x=pd.concat(o,ignore_index=True); r=np.random.default_rng(s0); n=len(x); x['t']=x.t.astype(int); x['c']=np.array([0,1,1,2])[x.r.astype(int)]; x['R']=x.R==1; x['same']=x.R==(x.tR==1); x['pr']=pairs(x); x['ad0'],x['front0'],x['bat0'],x['la0']=x.aim,x.front,x.bat,x.la; x['ad']=x.aim+r.normal(0,3.8*err,n); x['aa']=x.climb+r.normal(0,3.6*err,n); x['front']=x.front+r.normal(0,3.1*err,n); x['bat']=x.bat+r.normal(0,.6*err,n); x['land']=x.lands; x['la']=rnd(x.la.fillna(0)).where(x.la.notna())
    x=x[(x.c>0)&(x.bat>=50)&x.gap.notna()].reset_index(drop=True); x['s']=5.4/(x.bZ-x.bA); x['m']=2.7-x.bZ*x.s; x['w']=1.; return x
def mlb6(y=(2024,2025,2026),how='shared',odd=None):   # touched balls with a turn; the fouls with nothing written shared among like fouls (depth, climb, height, year), or put at the ball's edge
    m=MA[MA.yr.isin(y)]; m=m[m.game_pk%2==odd] if odd is not None else m; m=m.copy(); no=m.la.isna().values; f=(m.c==1).values; g=((m.yr-2024)*200+np.digitize(m.front,DB)*30+np.digitize(m.aa,[-4,2,10,17,24])*4+np.digitize(m.z,ZB6)).values; m['w']=1.; u=(m.la-m.aa).values
    A=np.bincount(g[f],minlength=700); B=np.bincount(g[f&~no],minlength=700)
    if how=='shared': w=m.w.values.copy(); w[f]=(A/np.maximum(B,1))[g[f]]; m['w']=w; m['u']=u; return m[~no].reset_index(drop=True)
    up=np.bincount(g[f&~no],u[f&~no]>0,700)/np.maximum(B,1); r=np.random.default_rng(4); m['u']=np.where(no,np.where(r.random(len(m))<up[g],80,-80),u); return m.reset_index(drop=True)
MA=M[M.c>0].copy()
def wq(v,w,q=QS): i=np.argsort(v); c=(np.cumsum(w[i])-.5*w[i])/w.sum(); return np.interp(q,c,v[i])
def cuts(d,by):
    if by=='all': return np.zeros(len(d),int)
    if by=='bat points': return np.digitize(d.ad,AB)
    if by=='depth': return np.digitize(d.front,DB)
    if by=='height': return np.digitize(d.z,ZB6)
    if by=='kind': return d.t.map(KG).values
    if by=='climb': return np.digitize(d.aa,[2,10,17])
    if by=='own':   # the hitter's own usual climb, thirds
        h=d.groupby(['yr','batter']).aa.transform('mean'); return np.digitize(h,np.quantile(h,[1/3,2/3]))
    if by=='speed': return np.digitize(d.bat,[66,71,76])
