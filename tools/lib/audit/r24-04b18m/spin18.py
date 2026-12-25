# One cause for carry, slice, hook and bend: the spin the contact gives (the owner's choice, 506e). Fitted on MLB's balls of 2024-25 (Denver out), read on 2026.   SCR=.. python3 spin18.py
#   under = launch - u0 - a x (attack angle - its mean): + backspin, - topspin.   cut = direction - p0 - b x (bat's direction - its mean): + hook, - slice. k: sidespin a degree beside backspin a degree.
#   spin S = sqrt(under^2 + (k cut)^2); the ball turns by lift x S / sqrt(S^2 + W^2), up by under's share, sideways by cut's; sdrag: what spin adds to drag.
import sys,json; sys.path.insert(0,__file__.rsplit('/',1)[0]); import slice18 as Q; from slice18 import *
AA,BD=9.,0.
def fly1(ev,la0,p0,aa,bd,q,z=0,dt=.06,z2=0,top=0.):   # top: the height at which the distance is read (a caught ball's is read at the glove)
    la=np.radians(la0); v=ev*5280/3600; vr=v*np.cos(la); vh=v*np.sin(la); psi=np.radians(p0); x=np.zeros(len(ev)); y=x.copy(); h=x+3.; R=x.copy(); A=x.copy(); on=np.ones(len(ev),bool)
    u=la0-q['u0']-q['a']*(aa-AA)+z; c=q['k']*(p0-q['p0']-q['b']*(bd-BD)+z2); g=np.sqrt(u*u+c*c+q['W']**2); L=q['lift']*u/g; T=q['lift']*c/g; dr=q['drag']*(1+q['sdrag']*np.sqrt(u*u+c*c)/g)
    def acc(vr,vh): s=np.hypot(vr,vh); k=dr*(140/np.maximum(s,20))**.542; return -k*s*vr-L*s*vh,-k*s*vh+L*s*vr-32.174,T*s
    for _ in range(int(9/dt)):
        a,b,w=acc(vr,vh); a,b,w=acc(vr+a*dt/2,vh+b*dt/2); vm=vr+a*dt/2; hm=vh+b*dt/2; pm=psi+w*dt/2; x1=x+vm*np.sin(pm)*dt; y1=y+vm*np.cos(pm)*dt; h1=h+hm*dt; e=on&(h1<=top)&(vh<0)
        if e.any(): tp=top[e] if np.ndim(top) else top; f=np.clip((h[e]-tp)/(h[e]-h1[e]),0,1); X=x[e]+f*(x1[e]-x[e]); Y=y[e]+f*(y1[e]-y[e]); R[e]=np.hypot(X,Y); A[e]=np.degrees(np.arctan2(X,Y)); on&=~e
        if not on.any(): break
        x,y,h=x1,y1,h1; vr=vr+a*dt; vh=vh+b*dt; psi=psi+w*dt
    return R,A
def land1(ev,la,p,aa,bd,q,z=0,z2=0,top=0.):
    s=p.copy()
    for _ in range(4): s+=.7*(p-fly1(ev,la,s,aa,bd,q,z,.15,z2,top)[1])
    return fly1(ev,la,s,aa,bd,q,z,.06,z2,top)[0],s
def load(ys,n):
    m=mlb(ys); h=pd.read_pickle(f'{S}/home.pkl').drop_duplicates('game_pk').set_index('game_pk').home_team; hit=m.events.isin(['single','double','triple','home_run'])
    m=m[(m.game_pk.map(h)!='COL')&(m.la>=5)&(m.la<45)&(m.ev>=80)&(m.pull.abs()<=45)&(m.dist>60)&(hit|(m.la>=25))].dropna(subset=['aa','bd']); return m.sample(min(n,len(m)),random_state=4)
V=lambda d:[d[c].values.astype(float) for c in('ev','la','pull','aa','bd')]
HIT=['single','double','triple','home_run']; OUT=lambda d:(~d.events.isin(HIT)).values.astype(float)
Q0=dict(hc=5.,drag=.00165,lift=.0022,W=20.,u0=5.,p0=10.,k=.8,sdrag=.1,a=0.,b=0.); SCL=dict(hc=4.,drag=.0002,lift=.0005,W=10,u0=5,p0=5,k=.4,sdrag=.2,a=.5,b=.5)
def run(a):
    n,free,st=a; q0=dict(Q0,**st); d=load((2024,2025),9000); v=V(d); y=d.dist.values; ou=OUT(d)
    def mk(x): q=dict(q0,**{k:q0[k]+t*SCL[k] for k,t in zip(free,x)}); q['W']=max(3,q['W']); return q
    f=lambda x:(land1(*v,mk(x),top=ou*mk(x)['hc'])[0]-y)/25
    s=least_squares(f,np.zeros(len(free)),diff_step=.03,x_scale=1,max_nfev=9,loss='soft_l1'); return n,mk(s.x)
def read(e,R):
    r=R-e.dist.values; k=abs(r)<100; o=[]
    for a,b in((5,10),(10,15),(15,20),(20,25),(25,32),(32,45)): w=(k&(e.la>=a)&(e.la<b)&(e.ev>=95)).values; o.append((r[w].mean(),r[w].std()))
    j=np.digitize(e.la,[5,10,15,20,25,30,35,45])-1; i=np.digitize(e.pull,SB)-1; n=np.bincount((j*9+i)[k],minlength=63); t=np.bincount((j*9+i)[k],r[k],63)/np.maximum(1,n); z=n>=40
    return r[k].std(),((t[z]**2*n[z]).sum()/n[z].sum())**.5,o
FN=np.array(json.load(open(S+'/fence.json'))).T
def rate(e,q,z=3.,w=5.):   # homers our fences would give MLB's own balls, by side, against the ones hit: weather w ft, random spin z degrees
    rng=np.random.default_rng(1); v=V(e); L=len(e); _,s=land1(*v,q); wh=np.interp(v[2],FN[0],FN[2]); R,A=fly1(v[0],v[1],s,v[3],v[4],q,rng.normal(0,1,L)*z,.06,rng.normal(0,1,L)*z,wh); A=A*np.where(e.stand=='L',1,-1); return (abs(A)<45)&(R+rng.normal(0,1,L)*w>np.interp(A,FN[0],FN[1]))
ALL=['drag','lift','W','u0','sdrag','a','b']; PB=dict(a=.5,b=.5,k=.78,p0=10.)
J=[('published ratios, catch at 5 ft, no bat direction',[x for x in ALL if x!='b'],dict(PB,hc=5.,b=0.)),('published ratios, catch read at the ground',ALL,dict(PB,hc=0.)),('published ratios, catch at 5 ft',ALL,dict(PB,hc=5.)),('published ratios, catch height free',ALL+['hc'],PB),('ratios free, catch at 5 ft',ALL+['k','p0'],dict(PB,hc=5.))]
if __name__=='__main__':
    e=load((2026,),14000); v=V(e); ou=OUT(e); hr=(e.events=='home_run').values; one=[np.array([x]) for x in(105.,20.,0.)]; out={}
    print('2026: spread of single balls, gap by cell (rms); at 95+ mph, launch 5-10 10-15 15-20 20-25 25-32 32-45 mean gap/spread; bend; then homers our fences give MLB\'s balls of 95+ mph, 20 to 40 degrees, by side (hit: '+' '.join('%.0f%%'%(100*hr[((e.ev>=95)&(e.la>=20)&(e.la<40)&(e.pull>=a)&(e.pull<b)).values].mean()) for a,b in((-46,-25),(-25,-10),(-10,10),(10,25),(25,46)))+')')
    with Pool(4) as P:
        for n,q in P.imap(run,J):
            s,c,o=read(e,land1(*v,q,top=ou*q['hc'])[0]); h=rate(e,q); print('%-44s %5.1f %5.1f | '%(n,s,c)+' '.join('%+.0f/%.1f'%x for x in o)+' | %.1f | '%fly1(*one,np.array([AA]),np.array([BD]),q)[1][0]+' '.join('%.0f%%'%(100*h[((e.ev>=95)&(e.la>=20)&(e.la<40)&(e.pull>=a)&(e.pull<b)).values].mean()) for a,b in((-46,-25),(-25,-10),(-10,10),(10,25),(25,46)))+' all %.3f of the hit | '%(h.sum()/hr.sum())+' '.join('%s %.4g'%x for x in q.items()),flush=True); out[n]=q
    json.dump(out,open(__file__.rsplit('/',1)[0]+'/out/spin.json','w'),indent=1)
