# 7b2b on paper: which touched balls stay in front. MLB's own swings (bat speed, climb, direction, the pitch) go through the game's collision at every place off center; a rule says how likely each place is and
# whether the ball glances away there; 7b2a's direction rule says whether the rest stays inside the lines. Fitted on 2024-25 swing by swing (fair or foul, launch), read on 2026 by slices.   from paper import *
import jax,jax.numpy as J,numpy as np,pandas as pd,json,sys,os,time; from jax.scipy.stats import norm
jax.config.update('jax_enable_x64',False); R0=np.pi/180; HERE=os.path.dirname(os.path.abspath(__file__)); T='FF SI FC SL ST CU CH FS'.split(); VZ=np.array([16,8,8,1,0,-10,6,2.]); E=np.array([-91,-60,-50,-40,-30,-20,-10,0,10,20,30,40,50,60,70,80,91])-.5
X=np.arange(-2.68,2.681,.04); S=json.load(open(HERE+'/../r24-07b2a/arms/c.json'))['SWING.steer']
Q0,QS,GR,FR,SP=.2242,.00091,.2857,.3,1.25; TOP,OFF,LOSE,OV,POW,MOST=1.0275,.798,.7465,.1222,2.595,.3415
def collide(tilt,vb,va,dn,up,sp):
    c,n=np.cos(tilt),np.sin(tilt); bx,bz=-vb*np.cos(dn),-vb*np.sin(dn); ax,az=va*np.cos(up),va*np.sin(up); bn=bx*c+bz*n; bt=-bx*n+bz*c; an=ax*c+az*n; at=-ax*n+az*c; w=np.maximum(0,an-bn)
    o=(1+Q0+QS*(160-w))*w; sl=np.clip(GR*(at-bt-sp),-FR*o,FR*o); vn=bn+o; vt=bt+sl; ox=vn*c-vt*n; oz=vn*n+vt*c; return np.degrees(np.arctan2(oz,ox)),np.hypot(ox,oz)
soft=lambda x:3*np.logaddexp(0,x/3); from scipy.stats import norm as N0
def inside(ad,ins,u,la,L,lost):   # 7b2a's rule: the share inside the lines, where fielded
    q=u*u/1600; mid=S['A']+S['bat']*ad+S['inside']*ins-S['topped']*u-(S['under']-S['topped'])*soft(u); sd=np.exp(S['sd']+S['lost']*lost+S['turned']*q/(1+q)); st=S['stray']; w=1/(1+np.exp(-(st['at']+st['turned']*np.clip(-u,0,40)/20+st['lost']*lost)))
    air=1/(1+np.exp((10-la)/2)); sh=np.where(L,.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); F=S['field']
    def back(p):   # field to bat, for p near a line
        g,a=np.array(S['ground']),np.array(S['air']); p=p-sh; k=lambda i:(1-air)*g[i]+air*a[i]; n=len(F)-1; i=np.clip(((p+45)//9).astype(int),0,n-1); y=k(i)+(p-(-45+9*i))/9*(k(i+1)-k(i)); return np.where(p<-45,k(0)+p+45,np.where(p>45,k(n)+p-45,y))
    I=N0.cdf((back(45.)-mid)/sd)-N0.cdf((back(-45.)-mid)/sd); return (1-w)*I+w*(N0.cdf((45-st['mid'])/st['sd'])-N0.cdf((-45-st['mid'])/st['sd']))
CA=lambda la:np.interp(la,[10,30,45,55,70],[.0,.04,.16,.22,.52])   # of the balls past a line and not glanced, the share our fielders catch (7b2a's caught.txt)
def load(years,n,seed=1,f='/root/w/m.pkl'):
    d=pd.read_pickle(f); d=d[d.y.isin(years)]; d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST','FO':'FS'}); d['vaa']=np.nan if 'vaa' not in d else d.vaa
    ok=d.aa.between(-30,45)&d.ad.between(-50,50)&d.bat_speed.between(45,95)&d.release_speed.notna()&d.z.notna()&d.ins.notna()&d.t.isin(T)&d.intercept_ball_minus_batter_pos_y_inches.notna()&(~d.fair|d.la.notna()); q=d[ok]; return q,(q if n is None or n>=len(q) else q.sample(n,random_state=seed))
VAA=np.array([-5.0,-6.1,-6.4,-7.6,-7.7,-9.6,-7.4,-7.7])
ROLL,RSD,RAW=1.,15.,1
def prep(q,kern=3.):
    ty=q.t.map({t:i for i,t in enumerate(T)}).values; vb=.915*q.release_speed.values; va=q.bat_speed.values; dn=-(q.vaa.values if q.vaa.notna().all() else VAA[ty]-1.6*0+ (q.z.values-2.4)*.9)*R0; up=q.aa.values*R0
    ln=np.arctan2(vb*np.sin(dn)+va*np.sin(up),vb*np.cos(dn)+va*np.cos(up)); c=lambda v:v[:,None]
    la,ev=collide(c(ln)+np.arcsin(X/2.7)[None],c(vb),c(va),c(dn),c(up),c(SP*VZ[ty])); _,e0=collide(ln,vb,va,dn,up,SP*VZ[ty])
    off=np.minimum(.95,OFF*np.maximum(0,1-ev/c(e0))**LOSE); lo=np.where(X<0,1-np.minimum(MOST,OV*np.abs(np.minimum(X,0))**POW),1.); top=TOP*(Q0*q.release_speed.values*.9+(1+Q0)*va); e=c(top)*(1-off)*lo*(1-.07)   # .07: what the place along the bat costs, on average
    back=np.abs(la)>=90; f=np.where(la>90,180-la,np.where(la<-90,-180-la,la)); lost=np.clip(1-e/c(1.23*va+.2116*q.release_speed.values),0,.7); L=~q.R.values.astype(bool)
    I=np.where(back,0.,inside(c(q.ad.values),c(q.ins.values),np.clip(la-c(q.aa.values),-70,70),np.clip(la,-89,89),c(L),lost)); C=np.where(back,0.,I+(1-I)*CA(la)); o=q.la.values; k=np.where(np.isnan(o)[:,None],0.,np.exp(-.5*((np.nan_to_num(o)[:,None]-f)/kern)**2)/kern)
    tau=np.radians(np.clip(np.nan_to_num(q.tl.values,nan=33.2-7*np.mean(q.z.values-2.25)),10,60)); g=np.degrees(np.arcsin(np.clip(np.sin(np.radians(la))*np.cos(ROLL*c(tau)+RSD*R0*np.random.default_rng(4).normal(size=la.shape)),-1,1))); g=g if ROLL else f; eg=ev if RAW else e; oe=np.nan_to_num(q.ev.values,nan=80.); K=lambda l,s,w:np.where(np.isnan(o)[:,None],0.,np.exp(-.5*((np.nan_to_num(o)[:,None]-l)/kern)**2)/kern*np.exp(-.5*((oe[:,None]-s)/w)**2)*8/w); k=K(f,e,9.); kg=K(g,eg,7.)
    fair=q.fair.values; none=np.isnan(o); dep=(q.intercept_ball_minus_batter_pos_y_inches.values-29)/10
    return dict(I=J.array(C,'f4'),front=J.array(~back,'f4'),k=J.array(k,'f4'),b=J.array(np.digitize(f,E)-1,'i4'),e=J.array(e,'f4'),fair=J.array(fair,'f4'),none=J.array(none,'f4'),ty=J.array(ty),z=J.array(q.z.values-2.4,'f4'),dep=J.array(np.clip(dep,-3,3),'f4'),line=J.array((ln-dn*0)/R0/10,'f4'),v=J.array((q.release_speed.values-89)/10,'f4'),va=J.array((va-70)/10,'f4'),aa=J.array(q.aa.values/10,'f4'),tl=J.array(np.nan_to_num(q.tl.values,nan=32.)/10-3.2,'f4'),fl=J.array(f,'f4'),kg=J.array(kg,'f4'),bg=J.array(np.digitize(g,E)-1,'i4'),gl=J.array(g,'f4'),eg=J.array(eg,'f4'))
ONE=0; XJ=J.array(X,'f4'); sg=jax.nn.sigmoid
P0={'m':.0,'mz':.0,'md':0.,'s':1.2768,'cu':1.4315,'cd':1.4315,'pu':3.908,'pd':3.908,'top':1.,'bot':1.,**{'mt%d'%i:0. for i in range(8)},**{'st%d'%i:0. for i in range(8)},'ma':0.,'mv':0.,'mb':0.,'ml':0.,'ms':0.,'mzz':0.,'sa':0.,'se':0.,'sl':0.,'sz':0.,'w':-9.,'wk':.7,'wm':0.,'wd':0.,'wt':0.,'cv':0.,'ca':0.,'cb':0.,'cl':0.,'dv':0.,'dl':0.,'da':0.,'cz':0.,'dz':0.,'cdp':0.,'ddp':0.,**{'d%d'%i:0. for i in range(13)},**{'k%d'%i:0. for i in range(13)},'n0':-2.,'n1':0.,'n2':0.}
KX=J.array([-2.7,-2.2,-1.8,-1.4,-1.,-.5,0,.5,1.,1.4,1.8,2.2,2.7])
PART={'climb':'ma sa','more':'mv mb ml mzz','shape':' '.join('d%d'%i for i in range(13) if i!=6),'freecut':' '.join('k%d'%i for i in range(13)),'mid':'m mz md '+' '.join('mt%d'%i for i in range(1,8)),'spread':'s','one':'cu pu','cuts':'cu cd pu pd','types':' '.join('st%d'%i for i in range(1,8)),'early':'se sl','height':'sz','tails':'w wk wm','tailby':'wd wt','most':'top bot','pitch':'cv dv','bat':'cb da','line':'cl dl','high':'cz dz','deep':'cdp ddp','none':'n0 n1 n2'}
def dens(p,d):
    ty=d['ty']; mt=J.array([p['mt%d'%i] for i in range(8)]); st=J.array([p['st%d'%i] for i in range(8)]); m=p['m']+mt[ty]+p['mz']*d['z']+p['md']*d['dep']+p['ma']*(d['aa']-.8)+p['mv']*d['v']+p['mb']*d['va']+p['ml']*d['tl']+p['mzz']*d['z']**2; s=p['s']*J.exp(st[ty]+p['se']*J.clip(d['dep'],0,3)+p['sl']*J.clip(-d['dep'],0,3)+p['sz']*d['z']+p['sa']*J.abs(d['aa']-.8)); g=lambda m,s:(lambda a:a/a.sum(1,keepdims=True))(J.exp(-.5*((XJ[None]-m[:,None])/s[:,None])**2)+1e-12)
    w=sg(p['w']+p['wd']*d['dep']+p['wt']*(ty>2))[:,None]; q=(1-w)*g(m,s)+w*g(m+p['wm'],s*(1+J.exp(p['wk']))); z=(XJ[None]-m[:,None])/s[:,None]; h=J.interp(z,KX,J.array([p['d%d'%i] for i in range(13)])); q=q*J.exp(h); return q/q.sum(1,keepdims=True)
def keep(p,d):
    if ONE: p={**p,'cd':p['cu'],'pd':p['pu']}
    x=XJ[None]+.0317; cu=p['cu']*J.exp(p['cv']*d['v']+p['cb']*d['va']+p['cl']*d['line']+p['cz']*d['z']+p['cdp']*d['dep']); cd=p['cd']*J.exp(p['dv']*d['v']+p['da']*d['va']+p['dl']*d['line']+p['dz']*d['z']+p['ddp']*d['dep']); f=lambda x,c,q:1/(1+(J.maximum(x,1e-4)/c[:,None])**q)
    fr=J.interp(XJ,KX,J.array([p['k%d'%i] for i in range(13)]))[None]; lg=lambda q:J.log(q+1e-6)-J.log(1-q+1e-6)
    return sg(fr+lg(J.where(x>0,J.clip(p['top'],0,1)*f(x,cu,p['pu']),J.clip(p['bot'],0,1)*f(-x,cd,p['pd']))))
miss=lambda p,l:sg(p['n0']+p['n1']*J.abs(l)/45+p['n2']*l/45)   # the chance that a foul's angle wasn't read, by its launch
def parts(p,d): w=dens(p,d); K=keep(p,d)*d['front']; return w*K*d['I'],w*K*(1-d['I']),w*(1-K)   # fair; past a line; glanced
def nll(p,d):
    F,L,G=parts(p,d); n,ng=miss(p,d['fl']),miss(p,d['gl']); a=(F*d['k']).sum(1); b=(L*(1-n)*d['k']+G*(1-ng)*d['kg']).sum(1); c=(L*n+G*ng).sum(1); return -J.mean(J.where(d['fair']>0,J.log(a+1e-7),J.where(d['none']>0,J.log(c+1e-7),J.log(b+1e-7))))
def three(p,d):   # slices: fair, fouls read, fouls with no angle
    F,L,G=parts(p,d); n,ng=miss(p,d['fl']),miss(p,d['gl']); N=len(d['z'])/100; h=lambda v,b:J.zeros(16).at[d[b].ravel()].add(v.ravel())/N; return h(F,'b'),h(L*(1-n),'b')+h(G*(1-ng),'bg'),((L*n).sum()+(G*ng).sum())/N,h(L,'b')+h(G,'bg')
def slices(p,d): a,_,_,b=three(p,d); return a,b
def ref(q): n=len(q)/100; H=lambda v:np.histogram(v,E)[0]/n; f=q.fair.values; l=q.la.values; g=~f&~np.isnan(l); return H(l[f]),H(l[g]),(~f&np.isnan(l)).sum()/n
def cost(a,b,M):   # as foulcut.py's: what we have too much of at the ends may be MLB's fouls with no angle; then twice more: those left out (our fouls scaled to MLB's read ones), and put where they hurt most
    A,B,no=M; en=np.array([0,1,2,14,15]); ex=np.maximum(b-B,0)[en].sum(); kind=np.abs(a-A).sum()+np.abs(b-B)[3:14].sum()+np.maximum(B-b,0)[en].sum()+max(0,ex-no)+.9*abs(a.sum()-A.sum()); out=np.abs(a-A).sum()+np.abs(b*B.sum()/b.sum()-B).sum()+.9*abs(a.sum()-A.sum()); any_=np.abs(a-A).sum()+max(0,np.maximum(b-B,0).sum()-no)+np.maximum(B-b,0).sum()
    hurt=0
    for i in range(16): c=B.copy(); c[i]+=no; hurt=max(hurt,np.abs(a-A).sum()+np.abs(b-c).sum())
    return kind,out,any_,hurt
f_=lambda v:' '.join('%5.2f'%i for i in v)
def show(a,b,M,t): c=cost(a,b,M); print('%-26s wrong: as foulcut %5.1f | left out %5.1f | kindest %5.1f | hurting most %5.1f | fair %.1f (MLB %.1f)'%(t,*c,a.sum(),M[0].sum()),flush=True); return c
def fit(d,on,p,it=700,bs=2048,lr=.05,loss=None,seed=0):
    on=[k for q in on for k in PART[q].split()]; loss=loss or nll; v={k:J.array(float(p[k])) for k in on}; n=len(d['z']); r=np.random.default_rng(seed); full=lambda v:{**p,**v}; a={k:0. for k in on}; b={k:0. for k in on}
    @jax.jit
    def step(v,a,b,i,dd):
        g=jax.grad(lambda v:loss(full(v),dd))(v); q=.5*(1+J.cos(J.pi*i/it)); a={k:.9*a[k]+.1*g[k] for k in on}; b={k:.99*b[k]+.01*g[k]**2 for k in on}; return {k:v[k]-lr*q*(a[k]/(1-.9**(i+1)))/(J.sqrt(b[k]/(1-.99**(i+1)))+1e-9) for k in on},a,b
    for i in range(it): ix=J.array(r.integers(0,n,bs)); v,a,b=step(v,a,b,i,{k:w[ix] for k,w in d.items()})
    return {**p,**{k:float(z) for k,z in v.items()}}
def polish(d,on,p,M,it=90,n=5000,lam=1.,lr=.04):   # the same rule fitted to the slices as well (fair; fouls read; fouls with no angle), so that it can't trade a slice for a swing
    A,B,no=(J.array(M[0]),J.array(M[1]),M[2]); q={k:v[:n] for k,v in d.items()}
    def loss(p,dd):
        a,b,c,_=three(p,dd); r=lambda x:J.sqrt(x*x+.01).sum(); return nll(p,dd)+lam*(r(a-A)+r(b-B)+J.abs(c-no))/10
    on=[k for z in on for k in PART[z].split()]; v={k:J.array(float(p[k])) for k in on}; a={k:0. for k in on}; b={k:0. for k in on}
    @jax.jit
    def step(v,a,b,i,q):
        g=jax.grad(lambda v:loss({**p,**v},q))(v); s=.5*(1+J.cos(J.pi*i/it)); a={k:.85*a[k]+.15*g[k] for k in on}; b={k:.97*b[k]+.03*g[k]**2 for k in on}; return {k:v[k]-lr*s*(a[k]/(1-.85**(i+1)))/(J.sqrt(b[k]/(1-.97**(i+1)))+1e-9) for k in on},a,b
    for i in range(it): v,a,b=step(v,a,b,i,q)
    return {**p,**{k:float(z) for k,z in v.items()}}
