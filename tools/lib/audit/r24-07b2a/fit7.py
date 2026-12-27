# 7b2a on paper: which way the ball goes on MLB's own swings, fair and foul balls together (a ball's direction is one bell or two; past the lines it is a foul). Fitted on 2024-25, read on 2026.
#   python3 fit7.py [NAMES..]    each line: a rule with some parts set free. The share of balls that stay in front, by turn, is free in every line (7b2b's, not ours).
import jax,jax.numpy as J,json; from jax.scipy.stats import norm; from lib7 import *; from scipy.optimize import minimize
jax.config.update('jax_enable_x64',True)
m=mlb(); m=m[m.la.notna()&m.ad.between(-50,50)&m.aa.between(-30,50)&m.bat_speed.between(50,95)&m.ins.notna()&m.z.notna()&m.hin.notna()&m.ev.notna()&(~m.fair|m.p.notna())]
KN=np.array([-90,-60,-45,-30,-20,-10,0,10,20,30,45,60,90.])
def data(q):
    top=1.23*q.bat_speed+.23*.92*q.release_speed; return {k:J.array(np.asarray(v,'f8')) for k,v in dict(ad=q.ad,u=q.u.clip(-90,90),la=q.la,ins=q.ins,z=q.z-2.4,L=1.-q.R,hin=q.hin,kept=(1-q.ev/top).clip(0,.7),p=np.nan_to_num(q.p).clip(-45,45),fair=q.fair).items()}
soft=lambda x,w:w*J.logaddexp(0,x/w)
# parameters: name: (start = today's rule, step)
P0=dict(A=15.5,bat=1.3,k=1.,c=7.7,s0=2.77,su=1.89,sk=17.15,tsd=5.5,  bend=0.,at=20.,  low=0.,lat=-15.,  side=0.,sideu=0.,  hin=0.,hinu=0.,  ku=0.,kup=0.,  z=0.,  sa=0.,sL=0.,  w=-9.,wu=0.,wa=0.,wm=0.,ws=3.4,  wl=-9.,wla=0.,wlu=0.)
PART=dict(sizes='A bat k c s0 su sk tsd',bend='bend at',far='low lat',side='side sideu',cross='hin hinu',turn='ku kup',height='z',spread='sa sL',tail='w wu wa wm ws',line='wl wla wlu')
def law(x,d):
    u=d['u']; tl=J.radians(J.clip(33.2-7*(d['z']+.15),15,45)); ad=d['ad']
    b=x['bat']*ad-x['bend']*soft(ad-x['at'],3.)+x['low']*soft(x['lat']-ad,3.)                      # past `at` it follows less by bend; short of `lat` less by low
    t=J.tan(tl)*x['k']*u; t=t+x['ku']*soft(-u-12,4.)+x['kup']*soft(u-20,4.)                           # a big turn counts for less
    mu=x['A']-t+b+x['c']*d['ins']+x['side']*d['L']+x['sideu']*d['L']*J.clip(-u,0,40)/20+x['hin']*d['hin']+x['hinu']*d['hin']*J.clip(-u,0,40)/20+x['z']*d['z']
    uu=J.clip(u,-70,70); s=J.sqrt(((x['s0']**2+.01)**.5+J.abs(x['su'])*uu*uu/1000)**2*(1+J.abs(x['sk'])*d['kept']**2)**2+(J.radians(x['tsd'])/J.cos(tl)**2*uu)**2)*J.exp(x['sa']*ad/20+x['sL']*(ad/20)**2)
    w=jax.nn.sigmoid(x['w']+x['wu']*J.abs(u)/20+x['wa']*ad/20); return mu,s,w,mu+x['wm'],J.exp(x['ws']),jax.nn.sigmoid(x['wl']+x['wla']*ad/20+x['wlu']*J.abs(u)/20)
def keep(k,u): return jax.nn.sigmoid(J.interp(u,J.array(KN),k))
def nll(x,k,d):
    mu,s,w,m2,s2,wl=law(x,d); K=keep(k,d['u'])*(1-wl); f=(1-w)*norm.pdf(d['p'],mu,s)+w*norm.pdf(d['p'],m2,s2); I=lambda m,s:norm.cdf((45-m)/s)-norm.cdf((-45-m)/s); In=(1-w)*I(mu,s)+w*I(m2,s2)
    return -J.mean(J.where(d['fair']>0,J.log(K*f+1e-9),J.log(1-K*In+1e-9)))
def cells(x,k,d):
    mu,s,w,m2,s2,wl=law(x,d); K=keep(k,d['u'])*(1-wl); e=J.array(np.r_[-45,E8[1:-1],45]); c=lambda m,s:norm.cdf((e[None]-m[:,None])/s[:,None]); q=(1-w)[:,None]*jnp_diff(c(mu,s))+w[:,None]*jnp_diff(c(m2,s2*J.ones_like(mu))); return q*K[:,None]
jnp_diff=lambda a:a[:,1:]-a[:,:-1]
def read(x,k,q,d,txt,full=False):
    C=np.asarray(cells(x,k,d)); f=q.fair.values; r=[]; B=q.ad.values
    for n,a,b in KIND: i=(q.la>=a).values&(q.la<b).values; r.append((tv(C[i].sum(0),H(q.p[i&f])),C[i].sum()/f[i].sum()))
    i=(q.la<10).values; by=np.sum([(i&f&(B>=lo)&(B<lo+10)).sum()*tv(C[i&(B>=lo)&(B<lo+10)].sum(0),H(q.p[i&f&(B>=lo)&(B<lo+10)])) for lo in range(-40,40,10)])/(i&f&(np.abs(B)<40)).sum()
    c=np.arange(-44,45,8.)*1.; mean=lambda j:(C[j].sum(0)@c)/C[j].sum(); R=q.R.values; mm=lambda j:H(q.p[j&f])@c/(j&f).sum(); sd=(mean(i&~R)-mean(i&R),mm(i&~R)-mm(i&R))
    print('%-34s'%txt,'wrong: grounders %4.1f (by bat %4.1f) liners %4.1f flies %4.1f | fair, rule to MLB: %.3f %.3f %.3f | left less right %+.1f (MLB %+.1f)'%(r[0][0],by,r[1][0],r[2][0],r[0][1],r[1][1],r[2][1],*sd),flush=True)
    if full:
        for n,a,b in KIND: i=(q.la>=a).values&(q.la<b).values; print('   ',n,'MLB ',' '.join('%5.1f'%v for v in H(q.p[i&f])/(i&f).sum()*100)); print('   ',n,'rule',' '.join('%5.1f'%v for v in C[i].sum(0)/C[i].sum()*100))
def fit(d,free,x0=None,k0=None,it=1500):
    x=dict(P0) if x0 is None else dict(x0); on=set(free) # a tail starts small, not absent: its slope is nothing at 0
    if 'w' in on and x['w']<-8: x['w']=-2.5
    if 'wl' in on and x['wl']<-8: x['wl']=-2.5
    sc={n:max(abs(x[n])*.2,dict(at=3.,lat=3.,sk=3.,wm=5.,A=3.,side=1.,z=1.).get(n,.2)) for n in free}; k=np.full(len(KN),1.) if k0 is None else k0
    un=lambda v:({**x,**{n:x[n]+v[i]*sc[n] for i,n in enumerate(free)}},k+v[len(free):]); n=len(d['p']); r=np.random.default_rng(0); v=J.zeros(len(free)+len(KN)); a=b=v
    @jax.jit
    def step(v,a,b,i,idx):  # small batches and a falling step: the plain search stalled on the way
        g=jax.grad(lambda v:nll(*un(v),{q:w[idx] for q,w in d.items()}))(v); a=.9*a+.1*g; b=.99*b+.01*g*g; return v-.04*.5*(1+J.cos(J.pi*i/it))*(a/(1-.9**(i+1)))/(J.sqrt(b/(1-.99**(i+1)))+1e-9),a,b
    for i in range(it): v,a,b=step(v,a,b,i,J.array(r.integers(0,n,8192)))
    X,K=un(v); return {n:float(z) for n,z in X.items()},np.asarray(K),float(nll(X,K,d))
if __name__=='__main__':
    tr=m[m.y<2026].sample(120000,random_state=1); te=m[m.y==2026]; D,E=data(tr),data(te); a,b=m[(m.y==2025)&m.fair],te[te.fair]; print('fitted on',len(tr),'balls, read on',len(te)); print('MLB 2025 against 2026:',' '.join('%s %.1f'%(n,tv(H(a.p[(a.la>=lo)&(a.la<hi)]),H(b.p[(b.la>=lo)&(b.la<hi)]))) for n,lo,hi in KIND))
    X,K,l=fit(D,[]); read(X,K,te,E,'today\'s rule (loss %.4f)'%l,True); on=[]; out={}
    for p in sys.argv[1:] or 'sizes far bend side cross turn height spread tail line'.split():
        on+=PART[p].split(); X,K,l=fit(D,on,X if len(on)>8 else None,K); out[p]=(X,K.tolist()); read(X,K,te,E,'+ %s (loss %.4f)'%(p,l),p==(sys.argv[1:] or ['line'])[-1])
    print({n:round(v,3) for n,v in X.items()}); print(np.round(K,2).tolist()); json.dump(out,open('/root/w/fit7.json','w'))
