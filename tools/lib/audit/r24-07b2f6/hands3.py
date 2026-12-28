# 7b2f6b (573), 3: the cost of a foot run by the way he ran (in, toward first, toward third), hundredths of a second a foot past 8, from who is out; our own field (truth 1.65 every way) is the control. Slope held at .35 s as in hands.py.   python3 -W ignore hands3.py ARM-3 [YEARS=2026] [BOOT=8]
import sys; NB=int(next((a[5:] for a in sys.argv if a[:5]=='BOOT='),0)); from lib66 import *; from margin import add; from scipy.optimize import minimize
def prep(d):
    d=add(d); d=d[(d.b==0)&(d.ev>=50)&(d.la>=-30)&(d.la<10)&(d.err==0)&(d.pos>=4)&(d.w>0)]
    if 'dive' in d: d=d[d.dive==0]
    x0,y0=d.deep*np.sin(np.radians(d.ds)),d.deep*np.cos(np.radians(d.ds)); x1,y1=d.pd*np.sin(np.radians(d.dp)),d.pd*np.cos(np.radians(d.dp)); u=(np.degrees(np.arctan2(x1-x0,y1-y0))-np.degrees(np.arctan2(-x0,-y0))+180)%360-180
    c=np.where(u.abs()<=45,0,np.where(u.abs()>=135,3,np.where(u<0,1,2))); R=np.maximum(d.ran-8,0).values
    return dict(m=d.left.values,p=d.pos.values.astype(int)-4,R=np.stack([R*(c==i) for i in range(4)]),o=(d.out*1.).values,w=d.w.values)
def nll(x,z):
    h=x[:3][z['p']]+(x[3:7,None]/100*z['R']).sum(0); q=1/(1+np.exp(-x[7])); p=np.clip((1-q)/(1+np.exp(np.clip(-(z['m']-h)/.35,-50,50))),1e-5,1-1e-5); return -(z['w']*(z['o']*np.log(p)+(1-z['o'])*np.log(1-p))).sum()/z['w'].sum()
fit=lambda z:minimize(nll,[.5,.5,.5,1.6,1.6,1.6,1.6,-3],args=(z,),method='L-BFGS-B',bounds=[(-3,3)]*3+[(-15,15)]*4+[(-6,0)]).x
print(YR,'h0 2B 3B SS, s | a foot run: in, toward first, toward third, back | never')
for n,d in (('MLB',mlbplays()),('ours',ourplays(ARM[0]))):
    z=prep(d); x=fit(z); r=np.random.default_rng(1); N=len(z['m']); B=[fit({k:v[...,i] for k,v in z.items()}) for i in (r.integers(0,N,N) for _ in range(NB))]; e=np.std(B,0) if NB else 0*x
    print('%-5s n %6d |'%(n,N),f5(x[:3],'%+.2f'),'|',' '.join('%+.2f (%.2f)'%(a,b) for a,b in zip(x[3:7],e[3:7])),'| %.1f'%(100/(1+np.exp(-x[7]))))
