import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from lib19 import *; from scipy.optimize import least_squares
m=pd.read_pickle('/root/b3-audit/mlb50.pkl'); m['ob']=pd.cut(m.off,OB,labels=False); m=m[m.dy.notna()&m.ob.notna()].copy(); m["ob"]=m.ob.astype(int)
R=[0,.05,.1,.25,.5,.75,.9,.95,1]
def rk(d,y,g): return pd.cut(pd.Series(y).groupby(g).rank(pct=True),R,labels=False).values
gm=cells(m); om=np.minimum(m.ob.values,2); f2=(~m.fast).astype(int).values*24+om*8+rk(m,m.dy.values,gm); M1=curve(m.b.values,gm,20); M2=curve(m.b.values,f2,48); n1=np.bincount(gm,minlength=20); n2=np.bincount(f2,minlength=48)
d=ours('u1',[104]); d=d.sample(200000,random_state=1).reset_index(drop=True); go=cells(d); oo=np.minimum(d.ob.values,2); o2=(~d.fast).astype(int).values*24+oo*8+rk(d,-d.tm.values,go); W1=np.sqrt(np.minimum(n1,30000)/30000); W2=np.sqrt(np.minimum(n2,30000)/30000)*.6
edge=np.maximum(d.px.abs().values-.83,np.maximum(1.6-d.z.values,d.z.values-3.5)); u,tm,off,two,fast=d.u.values,d.tm.values,edge,d.two.values*1.,d.fast.values
idc=pd.factorize(d.id)[0]; 
def bat(p,u=u,tm=tm,off=off,two=two):
    sd,kl,ke,tk,ko,po,kt,w0,tail,pw,m0,k0,ts,kls=p; tk=tk+ts*slow; kl=kl*(1+kls*slow)
    I=kl*np.logaddexp(0,(tm-tk)/10)*10+ke*np.logaddexp(0,(-tm+tk-20)/10)*10+ko*np.maximum(off+k0,0)**po+kt*two
    w=sd*u-I; e=np.maximum(0,-w-w0); return m0+w-tail*e**pw
slow=(~fast)*1.
def res(p): b=bat(p); return np.concatenate([((logit(curve(b,go,20))-logit(M1))*W1[:,None]*CW).ravel(),((logit(curve(b,o2,48))-logit(M2))*W2[:,None]*CW).ravel()])
logit=lambda q:np.log((q+.0015)/(1-q+.0015)); CW=np.array([.7,.9,1.3,1.1,1,1])
p0=[3.3,.08,.02,-6,5,.8,1.2,3,.07,1.8,3,.15,-10,0]
s=least_squares(res,p0,diff_step=.01,bounds=([1.5,0,0,-60,0,.3,0,0,0,.8,-2,0,-40,-.8],[5,.4,.3,40,20,2,5,12,3,3,8,.6,20,1.5]),x_scale=[1,.05,.02,10,3,.5,1,2,.05,.5,1,.1,10,.3]); print('sd,kl,ke,tk,ko,po,kt,w0,tail,pw,m0',s.x.round(4),'cost',s.cost)
b=bat(s.x); b=b-np.median(b); print('own pct',np.percentile(b,[1,5,10,25,75,90,99]).round(1),'8+ %.2f 12+ %.2f 16+ %.2f'%tuple(100*(b<-x).mean() for x in(8,12,16)))
A=curve(b,go,20); print('cell (fast<2, fast 2s, slow<2, slow 2s; off bins): 8+ ours / MLB, 16+ ours / MLB'); 
for i in range(4): print((100*A[5*i:5*i+5,2]).round(1),(100*M1[5*i:5*i+5,2]).round(1),(100*A[5*i:5*i+5,0]).round(2),(100*M1[5*i:5*i+5,0]).round(2),(100*A[5*i:5*i+5,4]).round(0),(100*M1[5*i:5*i+5,4]).round(0))
B=curve(b,o2,48); print('by lateness rank (earliest... as MLB deepest first), 8+')
for i in range(6): print((100*B[8*i:8*i+8,2]).round(1),(100*M2[8*i:8*i+8,2]).round(1))
np.save('/root/b3-audit/fit1.npy',s.x)
