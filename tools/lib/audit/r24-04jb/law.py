# The law of flight, fitted on MLB's flies and liners (10 degrees up, Denver out) of two years, read on the third (04jb item 2).   SCR=.. python3 law.py [OUT.json]
#   The ball's spin comes from the contact as in 507 (spin18.py): under = launch - u0 - a (attack angle - 9), cut = k (pull - at). New: drag ~ (140 / speed)^dp, lift ~ (140 / speed)^lp (lp .5: speed to the 1.5). The ball's own drag varies by ds, its spin by sd degrees.
import os,sys,json,numpy as np,pandas as pd; from scipy.optimize import least_squares; from multiprocessing import Pool
S=os.environ['SCR']; FW=float(os.environ.get('FW',1)); LW=float(os.environ.get('LW',1)); BW=float(os.environ.get('BW',0)); LOSS=os.environ.get('LOSS','soft_l1'); Q0=dict(drag=.0013,lift=.002217,W=30.2,u0=12.7,a=.32,sdrag=.54,at=10.,k=.78,dp=.542,lp=0.,hc=0.,m=1.); SC=dict(drag=.0002,lift=.0005,W=10,u0=5,a=.2,sdrag=.2,at=5,k=.3,dp=.2,lp=.3,hc=4,m=.5,b0=0)
def fly(ev,la0,p0,aa,q,top=0.,z=0.,zc=0.,zd=0.,dt=.05):   # feet and degrees where it comes down to `top` ft
    la=np.radians(la0); v=ev*5280/3600; vr=v*np.cos(la); vh=v*np.sin(la); psi=np.radians(p0); x=0*v; y=0*v; h=x+3.; R=0*v; A=0*v; on=np.ones(len(v),bool); u=la0-q['u0']-q['a']*(aa-9)+z; c=q['k']*(p0-q['at']+zc); g=np.sqrt(u*u+c*c+q['W']**2); L=q['lift']*u/g; C=q['lift']*c/g; D=q['drag']*(1+q['sdrag']*np.sqrt(u*u+(q.get('m',1)*c)**2)/g)*(1+zd); top=np.broadcast_to(top,v.shape)
    def acc(vr,vh): s=np.hypot(vr,vh); f=140/np.maximum(s,20); d=D*f**q['dp']; m=f**q['lp']; return -d*s*vr-m*L*s*vh,-d*s*vh+m*L*s*vr-32.174,m*C*s
    for _ in range(int(9/dt)):
        a,b,w=acc(vr,vh); a,b,w=acc(vr+a*dt/2,vh+b*dt/2); vm=vr+a*dt/2; hm=vh+b*dt/2; pm=psi+w*dt/2; x1=x+vm*np.sin(pm)*dt; y1=y+vm*np.cos(pm)*dt; h1=h+hm*dt; e=on&(h1<=top)&(vh<0)
        if e.any(): f=np.clip((h[e]-top[e])/(h[e]-h1[e]),0,1); X=x[e]+f*(x1[e]-x[e]); Y=y[e]+f*(y1[e]-y[e]); R[e]=np.hypot(X,Y); A[e]=np.degrees(np.arctan2(X,Y)); on&=~e
        if not on.any(): break
        x,y,h=x1,y1,h1; vr=vr+a*dt; vh=vh+b*dt; psi=psi+w*dt
    return R,A
def start(ev,la,p,aa,q):   # the direction off the bat of a ball that comes down at p
    s=p.copy()
    for _ in range(4): s+=.7*(p-fly(ev,la,s,aa,q,dt=.12)[1])
    return s
def land(ev,la,p,aa,q,top=0.,**k): return fly(ev,la,start(ev,la,p,aa,q),aa,q,top,**k)[0]
def data(): d=pd.read_pickle(S+'/m/air.pkl'); d=d[(d.la>=10)&(d.la<50)&(d.ev>=80)&(d.ev<114)&(d.pull.abs()<=45)&(d.dist>60)].dropna(subset=['aa']).copy(); d['out']=(d.k==0)*1.; return d
def cells(d):
    g=d.groupby([d.ev//4,np.floor((d.la-10)/3),np.floor((d.pull+45)/10.01)]); o=g.agg(n=('ev','size'),ev=('ev','mean'),la=('la','mean'),p=('pull','mean'),aa=('aa','mean'),out=('out','mean'),dist=('dist','mean'),sd=('dist','std')).reset_index(drop=True); return o[o.n>=25]
V=lambda c:[c[k].values.astype(float) for k in('ev','la','p','aa')]
def model(c,q): return land(*V(c),q,0.) if not q['hc'] else (1-c.out.values)*land(*V(c),q,0.)+c.out.values*land(*V(c),q,q['hc'])
def fit(a):
    n,free,st,yr=a; d=data(); c=cells(d[d.y.isin(yr)]); q0=dict(Q0,**st); w=np.sqrt(c.n)/np.sqrt(c.sd**2/9+c.n)   # a cell's own error, and 3 ft of the law's
    mk=lambda x:dict(q0,**{k:q0[k]+t*SC[k] for k,t in zip(free,x)}); one=lambda v:np.array([float(v)]); P0=np.concatenate([np.array([0.])]); f=lambda x:np.append((model(c,mk(x))-c.dist.values)*w/3*np.where((c.la>20)&(c.la<40),FW,1)*np.where(abs(c.p)>30,LW,1),BW*(fly(one(105),one(20),one(0),one(9),mk(x))[1]+6.5)/1.)
    if free: q=mk(least_squares(f,np.zeros(len(free)),diff_step=.02,max_nfev=25,loss=LOSS).x)
    else: q=q0
    return n,q
SIDE=(('other line',-46,-30),('other gap',-30,-15),('middle',-15,15),('pull gap',15,30),('pull line',30,46))
def at28(d,y):   # the architect's reading: feet at 100 mph and 28 degrees, a mile an hour, by side
    o=[]
    for _,a,b in SIDE: m=(d.pull>=a)&(d.pull<b)&(d.ev>=88)&(d.ev<112)&(d.la>=20)&(d.la<40); x=d[m]; v=x.ev-100; l=(x.la-28)/10; X=np.column_stack([np.ones(len(x)),v,l,l*l,v*l,v*v,(x.pull-(a+b)/2)/10]); z=np.linalg.lstsq(X,y[m.values],rcond=None)[0]; o.append((z[0],z[1]))
    return np.array(o)
def spread(d,q,sd,sc,ds,sa=6.):   # the ball's own part by exit speed (88 94 100 106) and side, 20 to 40 degrees
    x=d[(d.ev>=88)&(d.ev<112)&(d.la>=20)&(d.la<40)].sample(4000,random_state=2); v=[x[k].values.astype(float) for k in('ev','la','pull','aa')]; s=start(*v,q); F=lambda **k:fly(v[0],v[1],s,v[3],q,**k)[0]; P=[(F(z=sd)-F(z=-sd))/2,(F(zc=sc)-F(zc=-sc))/2,(F(zd=ds)-F(zd=-ds))/2,(F(z=q['a']*sa)-F(z=-q['a']*sa))/2]; t=sum(p*p for p in P); r=lambda t,m:np.sqrt(t[m].mean())
    M=[(v[0]>=a)&(v[0]<a+6) for a in(88,94,100,106)]+[(v[2]>=a)&(v[2]<b) for a,b in((-46,-25),(-25,-10),(-10,10),(10,25),(25,46))]; return np.array([r(t,m) for m in M]),[np.array([r(p*p,m) for m in M]) for p in P]
MS=np.array([11.3,12.2,13.6,15.5,11.6,11.1,11.7,13.5,15.4])
def say(n,q,d,yr):
    e=d[d.y.isin(yr)]; c=cells(e); r=model(c,q)-c.dist.values; k=c.n; rms=lambda m:np.sqrt(np.average(r[m]**2,weights=k[m])); s=e.sample(min(len(e),25000),random_state=3); y=land(s.ev.values,s.la.values,s.pull.values,s.aa.values,q,s.out.values*q['hc']); a=at28(s,y); b=at28(s,s.dist.values)
    print('%-34s miss on cells %.1f; launch 10-19 %.1f, 19-28 %.1f, 28-40 %.1f, 40+ %.1f ft'%((n,rms(k>0))+tuple(rms((c.la>=u)&(c.la<v)) for u,v in((10,19),(19,28),(28,40),(40,50)))),'| 100 mph at 28, ours less MLB: '+' '.join('%+.1f (%+.2f)'%tuple(x) for x in a-b),'|',' '.join('%s %.4g'%x for x in q.items()),flush=True)
A_=['drag','lift','W','u0','a','sdrag','dp','at','k']; B_=[x for x in A_ if x not in('dp','k')]; J=[(f'dp {a}, outs at {h}',B_,dict(lp=.5,dp=a,hc=float(h))) for a,h in((.1,5),(0.,5))]+[('dp 0, lp .5, a mph weighed',B_,dict(lp=.5,dp=0.,hc=5.,b0=1)),('dp 0, lp 0',B_,dict(lp=0.,dp=0.,hc=5.))]   # caught.py: a caught ball's distance is where it was caught. Held as published: k .78 (side to back spin), a bend near 6.5 degrees (BW); FW, LW: more weight at 20 to 40 degrees, at the lines
if 'START' in os.environ: J=[('as p3',[],{}),('today\'s powers',['drag','lift','W','u0','a','sdrag'],{})]+J
if __name__=='__main__':
    d=data(); print(len(d),'balls'); out={}
    with Pool(4) as P:
        for n,q in P.imap(fit,[j+((2024,2026),) for j in J]): say(n+' (2025)',q,d,(2025,)); say(n+' (all)',q,d,(2024,2025,2026)); out[n]=q
    json.dump(out,open(sys.argv[1],'w'),indent=1) if len(sys.argv)>1 else 0
