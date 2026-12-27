# 7b2a: how low can any rule on the bat go? The bell's middle, width, slant and second bell as free functions (a small net) of what is given; fitted on 2024-25, read on 2026.   python3 free7.py [fair]
from fit7 import *; import time
SETS={'bat, turn':['ad','u'],'+ height, place':['ad','u','z','ins'],'+ side':['ad','u','z','ins','L'],'+ crossing':['ad','u','z','ins','L','hin'],'+ speed kept':['ad','u','z','ins','L','hin','kept'],'+ bat angle':['ad','u','z','ins','L','hin','kept','la']}
SC=dict(ad=15.,u=25.,z=.6,ins=.5,L=1.,hin=2.,kept=.2,la=25.)
def net(P,X):
    h=X
    for W,b in P[:-1]: h=J.tanh(h@W+b)
    W,b=P[-1]; return h@W+b+X@P[0][0][:, :1]*0
def parts(P,d,N): X=J.stack([d[n]/SC[n] for n in N],1); o=net(P['n'],X); return o[:,0]*20+10,J.exp(o[:,1]+2.3),jax.nn.sigmoid(o[:,2]-1.5),o[:,3]*20,J.exp(o[:,4]+3.)
def nl(P,d,N):
    mu,s,w,dm,s2=parts(P,d,N); K=keep(P['k'],d['u']); f=(1-w)*norm.pdf(d['p'],mu,s)+w*norm.pdf(d['p'],mu+dm,s2); I=lambda m,s:norm.cdf((45-m)/s)-norm.cdf((-45-m)/s); In=(1-w)*I(mu,s)+w*I(mu+dm,s2)
    return -J.mean(J.where(d['fair']>0,J.log(K*f+1e-9),J.log(1-K*In+1e-9)))
def cel(P,d,N):
    mu,s,w,dm,s2=parts(P,d,N); e=J.array(np.r_[-45,E8[1:-1],45]); c=lambda m,s:norm.cdf((e[None]-m[:,None])/s[:,None]); return ((1-w)[:,None]*jnp_diff(c(mu,s))+w[:,None]*jnp_diff(c(mu+dm,s2)))*keep(P['k'],d['u'])[:,None]
def train(D,N,steps=1500,bs=8192,seed=0):
    r=np.random.default_rng(seed); z=[len(N),24,24,5]; P=dict(n=[(J.array(r.normal(size=(a,b))/a**.5),J.zeros(b)) for a,b in zip(z,z[1:])],k=J.ones(len(KN))); mo=jax.tree.map(J.zeros_like,(P,P)); n=len(D['p']); lr0=.01
    @jax.jit
    def step(P,mo,i,idx):
        g=jax.grad(nl)(P,{k:v[idx] for k,v in D.items()},tuple(N)); a=jax.tree.map(lambda m,g:.9*m+.1*g,mo[0],g); b=jax.tree.map(lambda v,g:.99*v+.01*g*g,mo[1],g); lr=lr0*.5*(1+J.cos(J.pi*i/steps)); return jax.tree.map(lambda p,a,b:p-lr*(a/(1-.9**(i+1)))/(J.sqrt(b/(1-.99**(i+1)))+1e-8),P,a,b),(a,b)
    for i in range(steps): P,mo=step(P,mo,i,J.array(r.integers(0,n,bs)))
    return P
if __name__=='__main__':
    tr,te=m[m.y<2026],m[m.y==2026]; D,E=data(tr),data(te); f=te.fair.values; S={}
    for t,N in SETS.items():
        P=train(D,N); C=np.asarray(cel(P,E,N)); i=(te.la<10).values; c=np.arange(-44,45,8.); R=te.R.values; mean=lambda j:(C[j].sum(0)@c)/C[j].sum(); mm=lambda j:H(te.p[j&f])@c/(j&f).sum()
        print('%-18s loss %.4f wrong: '%(t,nl(P,E,N))+' '.join('%s %.1f'%(n,tv(C[(te.la>=a).values&(te.la<b).values].sum(0),H(te.p[(te.la>=a).values&(te.la<b).values&f]))) for n,a,b in KIND)+' | left less right %+.1f (MLB %+.1f)'%(mean(i&~R)-mean(i&R),mm(i&~R)-mm(i&R)),flush=True); S[t]=P
    print('    MLB ',np.round(H(te.p[i&f])/(i&f).sum()*100,1)); print('    rule',np.round(C[i].sum(0)/C[i].sum()*100,1))
    import pickle; pickle.dump((SETS,jax.tree.map(np.asarray,S)),open('/root/w/free7.pkl','wb'))
