# The law of flight on distance and time in the air together (04jb-hang item 2), and where Savant's clock starts (item 1).   SCR=.. python3 law15.py JOBS [OUT.json]
#   As r24-04jb/law.py (512), plus: `c0`, seconds Savant's time runs beyond the pitch's own flight and ours (0: the clock starts at release; -.42: at contact); `dec`, the share of spin lost a second; `sat`, how the lift levels off with undercut.
import os,sys,json,numpy as np,pandas as pd; from scipy.optimize import least_squares; from multiprocessing import Pool
S=os.environ['SCR']; TW,FW,BW=[float(os.environ.get(k,v)) for k,v in(('TW',1),('FW',2),('BW',150))]; O=lambda v:np.array([float(v)])   # weights: times, hard flies at 20 to 40 degrees, the bend (a ball hit 105 at 20 straight away: 6.75 degrees, published 6.5 to 8)
Q0=dict(drag=.001337,lift=.002169,W=29.18,u0=10.47,a=.636,sdrag=1.063,at=11.79,k=.78,dp=0.,lp=.5,dec=0.,sat=0.,su=0.,m=1.,ad=None,sl=0.,c0=0.); SC=dict(drag=.0002,lift=.0005,W=10,u0=5,a=.2,sdrag=.2,at=5,dp=.2,lp=.3,dec=.05,sat=.3,su=5,m=.5,ad=5,sl=.3,c0=.1)
def fly(ev,la0,p0,aa,q,dt=.05):   # to 5 ft and to the ground: feet, direction, seconds
    la=np.radians(la0); v=ev*5280/3600; vr=v*np.cos(la); vh=v*np.sin(la); psi=np.radians(p0); x=0*v; y=0*v; h=x+3.; o=np.zeros((2,3,len(v))); on=np.ones((2,len(v)),bool)
    u=la0-q['u0']-q['a']*(aa-9); c=q['k']*(p0-q['at']); g=np.sqrt(u*u+c*c+q['W']**2); f0=1/np.sqrt(1+(q['sat']*np.maximum(u-q['su'],0)/30)**2); L=q['lift']*u/g*f0; C=q['lift']*c/g*(f0 if q['sl'] else 1); D=q['drag']*(1+q['sdrag']*np.sqrt(u*u+(q['m']*(c if q['ad'] is None else q['k']*(p0-q['ad'])))**2)/g)
    def acc(vr,vh,t): s=np.hypot(vr,vh); f=140/np.maximum(s,20); d=D*f**q['dp']; m=f**q['lp']*np.exp(-q['dec']*t); return -d*s*vr-m*L*s*vh,-d*s*vh+m*L*s*vr-32.174,m*C*s
    for i in range(int(10/dt)):
        t=i*dt; a,b,w=acc(vr,vh,t); a,b,w=acc(vr+a*dt/2,vh+b*dt/2,t+dt/2); vm=vr+a*dt/2; hm=vh+b*dt/2; pm=psi+w*dt/2; x1=x+vm*np.sin(pm)*dt; y1=y+vm*np.cos(pm)*dt; h1=h+hm*dt
        for j,top in enumerate((5.,0.)):
            e=on[j]&(h1<=top)&(vh+b*dt<0)
            if e.any(): f=np.clip((h[e]-top)/(h[e]-h1[e]+1e-9),0,1); X=x[e]+f*(x1[e]-x[e]); Y=y[e]+f*(y1[e]-y[e]); o[j,0,e]=np.hypot(X,Y); o[j,1,e]=np.degrees(np.arctan2(X,Y)); o[j,2,e]=t+f*dt; on[j]&=~e
        if not on[1].any(): break
        x,y,h=x1,y1,h1; vr=vr+a*dt; vh=vh+b*dt; psi=psi+w*dt
    return o
def start(ev,la,p,aa,q):
    s=p.copy()
    for _ in range(3): s+=.75*(p-fly(ev,la,s,aa,q,dt=.15)[1,1])
    return s
V=lambda c:[c[k].values.astype(float) for k in('ev','la','p','aa')]
def model(c,q): v=V(c); o=fly(v[0],v[1],start(*v,q),v[3],q); w=c.out.values; jr,jt=(c.jr.values,c.jt.values) if 'jr' in c else (0,0); return w*o[0,0]+(1-w)*o[1,0]+jr,w*o[0,2]+(1-w)*o[1,2]+jt
def data():
    b=pd.read_pickle(S+'/m/bip.pkl'); e=b.events; b=b[~b.bunt&(b.home_team!='COL')&b.launch_angle.between(10,64.9)&b.launch_speed.between(64,113.9)&(b.pull.abs()<=45)&(b.hit_distance_sc>60)&b.attack_angle.between(-30,50)]
    d=pd.DataFrame(dict(y=b.game_date.astype(str).str[:4].astype(int),ev=b.launch_speed,la=b.launch_angle,p=b.pull,aa=b.attack_angle,out=(~b.events.isin(['single','double','triple','home_run','field_error']))*1.,dist=b.hit_distance_sc))
    m=pd.read_pickle(S+'/m/match.pkl'); m=m[(m.home_team!='COL')&m.launch_angle.between(10,64.9)&m.launch_speed.between(64,113.9)&(m.pull.abs()<=45)&(m.wall==0)].dropna(subset=['release_speed','t'])
    t=pd.DataFrame(dict(y=m.y_y.astype(int) if m.y_y.max()>2000 else m.game_date.astype(str).str[:4].astype(int),ev=m.launch_speed,la=m.launch_angle,p=m.pull,aa=m.attack_angle.where(m.attack_angle.between(-30,50)),out=m.out*1.,dist=m.hit_distance_sc,t=m.t-53./(m.release_speed*1.4667*.955))).dropna(); return d,t
def cells(d,pw,nmin):
    g=d.groupby([d.ev//4,np.floor((d.la-10)/3),np.floor((d.p+45.001)/pw)]); A=dict(n=('ev','size'),ev=('ev','mean'),la=('la','mean'),p=('p','mean'),aa=('aa','mean'),out=('out','mean'),dist=('dist','mean'),sd=('dist','std')); 
    if 't' in d: A.update(t=('t','mean'),st=('t','std'))
    o=g.agg(**A).reset_index(drop=True); return o[o.n>=nmin]
SL=lambda la:np.interp(la,[12,16,20,24,28,32.5,37.5,42.5],[.0106,.0128,.0145,.0154,.008,.0018,.0012,.0007])   # seconds a foot longer, at like speed and launch (r24-04jb3/hang.py)
def key(d,pw): return [d.ev//4,np.floor((d.la-10)/3),np.floor((d.p+45.001)/pw)]
def noisy(x,q,sd=2.5,ds=.055,seed=1):   # the game's own ball-to-ball draws on spin and drag
    r=np.random.default_rng(seed); e=r.normal(0,1,(3,len(x))); q1=dict(q,u0=q['u0']-sd*e[0],at=q['at']-sd*e[1],drag=q['drag']*(1+ds*e[2])); v=V(x); o=fly(v[0],v[1],start(*v,q),v[3],q1); w=x.out.values; return w*o[0,0]+(1-w)*o[1,0],w*o[0,2]+(1-w)*o[1,2]
def curve(c,d,pw,q):   # what a cell's balls, with the game's draws, come to beyond its average ball: feet and seconds
    x=d.sample(min(len(d),60000),random_state=4); R,T=noisy(x,q); g=x.assign(R=R,T=T).groupby(key(x,pw)); m=g[['ev','la','p','aa','out']].mean(); a,b=model(m,q); J=pd.DataFrame(dict(jr=g.R.mean()-a,jt=g['T'].mean()-b,n=g.size()),index=m.index); J=J[J.n>=8]; X=lambda e,l,p:np.column_stack([np.ones(len(e)),(e-95)/10,((e-95)/10)**2,(l-30)/10,((l-30)/10)**2,((l-30)/10)**3,(l-30)/10*(e-95)/10,(p/20)**2,p/20]); W=np.sqrt(J.n.values)[:,None]; Y=X(m.ev[J.index].values,m.la[J.index].values,m.p[J.index].values)
    k=np.linalg.lstsq(Y*W,J[['jr','jt']].values*W,rcond=None)[0]; z=X(c.ev.values,c.la.values,c.p.values)@k; c['jr'],c['jt']=z[:,0],z[:,1]
def tres(c,q): R,T=model(c,q); return T+q['c0']-(c.t.values-SL(c.la.values)*(c.dist.values-R))
def fit(a):
    n,free,st,sel=a; d,t=D; d,t=[x[x.y.isin(sel['yr'])&x.ev.between(*sel.get('ev',(0,200)))&x.la.between(*sel.get('la',(0,90)))] for x in(d,t)]; c=cells(d,18.01,25); e=cells(t,30.01,15); q0=dict(Q0,**st); w=np.sqrt(c.n)/np.sqrt(c.sd**2/9+c.n)*np.where((c.la>20)&(c.la<40)&(c.ev>88)&(c.ev<112),sel.get('fw',FW),1); u=np.sqrt(e.n)/np.sqrt(e.st**2/.03**2+e.n)
    if sel.get('q'): curve(c,d,18.01,sel['q']); curve(e,t,30.01,sel['q'])
    H=((c.ev>96)&(c.la>21)&(c.la<37)).values; HD=sel.get('hd',0)
    mk=lambda x:dict(q0,**{k:q0[k]+z*SC[k] for k,z in zip(free,x)}); f=lambda x:np.concatenate([(model(c,mk(x))[0]-c.dist.values)*w/3,TW*tres(e,mk(x))*u/.03,[BW*(fly(O(105),O(20),O(0),O(9),mk(x))[1,1][0]+6.75)],[HD*np.average((model(c,mk(x))[0]-c.dist.values)[H],weights=c.n[H])] if H.any() else [0.]])
    s=least_squares(f,np.zeros(len(free)),diff_step=.02,max_nfev=20,loss='soft_l1'); q=mk(s.x); J=np.linalg.pinv(s.jac.T@s.jac)*2*s.cost/max(1,len(s.fun)-len(free)); return (n,sel.get('read',(2025,) if sel['yr']==(2024,2026) else sel['yr'])),q,{k:float(np.sqrt(J[i,i])*SC[k]) for i,k in enumerate(free)},s.cost
def say(n,q,yr,se={},cost=0):
    d,t=[x[x.y.isin(yr)] for x in D]; c=cells(d,18.01,20); e=cells(t,30.01,10); curve(c,d,18.01,q); curve(e,t,30.01,q); r=model(c,q)[0]-c.dist.values; z=tres(e,q); B=[10,15,20,25,30,35,40,45,50,55,65]; av=lambda v,la,k,a,b:np.average(v[(la>=a)&(la<b)],weights=k[(la>=a)&(la<b)])
    print(n,'| cost %.0f |'%cost,' '.join('%s %.4g%s'%(k,v if v is not None else np.nan,'(%.2g)'%se[k] if k in se else '') for k,v in q.items())); print('   launch    ',' '.join('%6d'%b for b in B[:-1])); print('   feet, ours less MLB ',' '.join('%+6.1f'%av(r,c.la.values,c.n.values,a,b) for a,b in zip(B,B[1:])),'| cells %.1f'%np.sqrt(np.average(r**2,weights=c.n))); print('   seconds, the same   ',' '.join('%+6.3f'%av(z,e.la.values,e.n.values,a,b) for a,b in zip(B,B[1:])),'| cells %.3f'%np.sqrt(np.average(z**2,weights=e.n)),flush=True)
P=['drag','lift','W','u0','a','sdrag','at']; ALL=dict(yr=(2024,2026))
JOBS=dict(
 clock=[('as q3',[],{},ALL)]+[(f'{n}, clock free',f+['c0'],{},s) for n,f,s in(('law as it is',P,ALL),('+ powers',P+['dp','lp'],ALL),('+ powers, spin lost, levelling',P+['dp','lp','dec','sat'],ALL),('slow and high only',['drag','lift','sdrag','u0'],dict(yr=(2024,2025,2026),ev=(64,86),la=(35,65))),('hard only',P+['dp','lp','sat'],dict(yr=(2024,2025,2026),ev=(95,114))))]+[('law + powers, levelling, clock at contact',P+['dp','lp','dec','sat'],dict(c0=-.40),ALL),('the same, clock at release',P+['dp','lp','dec','sat'],{},ALL)])
ST=dict(sat=.64,W=21.,lift=.00205,drag=.00159,sdrag=.45,dp=.2,lp=.4)
JOBS['laws']=[(n,f,dict(ST,**st),ALL) for n,f,st in(('levelling, powers free',P+['dp','lp','sat'],{}),('levelling, drag power 0',P+['lp','sat'],dict(dp=0.)),('levelling, lift power .5',P+['dp','sat'],dict(lp=.5)),('levelling, both as q3',P+['sat'],dict(dp=0.,lp=.5)),('levelling from a point',P+['dp','lp','sat','su'],dict(su=10.,sat=1.)),('no levelling, powers free',P+['dp','lp'],dict(sat=0.)),('levelling, k free',P+['dp','lp','sat','k'],{}))]
SC['k']=.2
JOBS['bend']=[(n,f,dict(dict(ST,k=.6),**st),ALL) for n,f,st in(('k .78',P+['dp','lp','sat'],{'at':12.}),('k free',P+['dp','lp','sat','k'],{}),('k free, m',P+['dp','lp','sat','k','m'],{}),('k, m, spin levels both ways',P+['dp','lp','sat','k','m'],dict(sl=1.)),('k, m, lp .5',P+['dp','sat','k','m'],dict(lp=.5)),('k, m, dp 0 lp .5',P+['sat','k','m'],dict(lp=.5,dp=0.)),('k, m, no levelling',P+['dp','lp','k','m'],dict(sat=0.)),('q3 refit, no new term',P+['k'],dict(sat=0.,dp=0.,lp=.5)))]
JOBS['bend'][0][2]['k']=.78
JOBS['held']=[(n,f,dict(dict(ST,k=.6,at=12.),**st),ALL) for n,f,st in(('levelling',P+['dp','lp','sat','k'],{}),('levelling, m',P+['dp','lp','sat','k','m'],{}),('both ways, m',P+['dp','lp','sat','k','m'],dict(sl=1.)),('both ways',P+['dp','lp','sat','k'],dict(sl=1.)),('both ways, m, lp .5',P+['dp','sat','k','m'],dict(sl=1.,lp=.5)),('both ways, m, dp 0 lp .5',P+['sat','k','m'],dict(sl=1.,dp=0.,lp=.5)),('both ways, m, dp .2 = lp',P+['sat','k','m'],dict(sl=1.,dp=.25,lp=.25)),('m, no levelling',P+['dp','lp','k','m'],dict(sat=0.)))]
AY=dict(yr=(2024,2025,2026)); F9=P+['sat','k','m']; B9=dict(ST,k=.6,at=12.,sl=1.,dp=.25,lp=.25)
JOBS['final']=[('one power',F9,B9,AY)]+[('one power, fit without %d'%y,F9,B9,dict(yr=tuple(z for z in(2024,2025,2026) if z!=y),read=(y,))) for y in(2024,2025,2026)]
JOBS['side']=[(n,f,dict(B9,**st),dict(AY,fw=w)) for n,f,st,w in(('as final, sides weighed',F9,{},4),('own centre for drag',F9+['ad'],dict(ad=8.),2),('own centre, weighed',F9+['ad'],dict(ad=8.),4),('m 1, own centre',P+['sat','k','ad'],dict(ad=8.),4))]
JOBS['hold']=[(n,F9,dict(B9,**st),dict(AY,hd=60,fw=w)) for n,st,w in(('power .25',{},2),('power .25, sides weighed',{},4),('power .125',dict(dp=.125,lp=.125),2),('power .125, sides weighed',dict(dp=.125,lp=.125),4))]
if sys.argv[1:2]==['curved']: Q1=dict(Q0,**json.load(open('tools/lib/audit/r24-04jb4/out/hold.json'))['power .25']); JOBS['curved']=[(n,F9,dict(B9,**st),dict(AY,q=dict(Q1,**({} if 'dp' not in st else st)),fw=w)) for n,st,w in(('power .25',{},2),('power .25, sides weighed',{},4),('power .125',dict(dp=.125,lp=.125),2))]+[('power .25, fit without 2025',F9,B9,dict(yr=(2024,2026),q=Q1,fw=2))]
if sys.argv[1:2]==['pops']: Q1=dict(Q0,**json.load(open('tools/lib/audit/r24-04jb4/out/curved.json'))['power .125']); PW=dict(dp=.125,lp=.125); JOBS['pops']=[('side unlevelled',F9,dict(B9,sl=0.,**PW) if 0 else dict(dict(B9,sl=0.),**PW),dict(AY,q=dict(Q1,sl=0.),fw=2)),('side unlevelled, m 1',P+['sat','k'],dict(dict(B9,sl=0.,m=1.),**PW),dict(AY,q=dict(Q1,sl=0.),fw=2)),('both, fit without 2025',F9,dict(B9,**PW),dict(yr=(2024,2026),q=Q1,fw=2)),('both, fit without 2024',F9,dict(B9,**PW),dict(yr=(2025,2026),read=(2024,),q=Q1,fw=2))]
D=data()
if __name__=='__main__':
    print(len(D[0]),'balls with a distance,',len(D[1]),'with a time'); out={}
    with Pool(4) as p:
        for n,q,se,co in p.imap(fit,JOBS[sys.argv[1]]): say(n[0]+' (read on %s)'%'-'.join(map(str,n[1])),q,n[1],se,co); out[n[0]]=q
    if len(sys.argv)>2: json.dump(out,open(sys.argv[2],'w'),indent=1)
