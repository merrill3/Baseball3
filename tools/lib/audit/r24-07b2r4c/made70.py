# 7b2r4c (570g): 570's own cell reading (luck .5 held) on made-up runners with a seen delay, true home +.20 (+ the delay's average), third +.10: does the order by outs come back?   python3 -W ignore made70.py
import seen70; from seen70 import *
def cell(d,k,m0,race,S=.5,q=0,DD=0):
    e=.32 if TO[k]==3 else .17; V=np.arange(-.6,1.21,.05); L=[]; t0=100*d.t.mean(); mix=lambda c: [(1-q)*a+q*b for a,b in zip(curves(0,S,e,c,0,.01),curves(DD,S,e,c,0,.01))] if q else curves(0,S,e,c,0,.01); CC=None if race else [mix(c) for c in np.arange(-1.2,1.6,.1)]
    for v in V:
        d.k=np.clip(((np.clip(m0+v,-5.9,5.9)+6)/.01).astype(int),0,1200)
        if race:
            a,b=-3.,3.
            for _ in range(12): c=(a+b)/2; a,b=(c,b) if d.rate(mix(c))[0]>t0 else (a,c)
            h,s,o=(np.bincount(d.inv,d.w*z[d.k],d.n) for z in mix(a)); g=d.t==1; p=np.clip(o/(s+o),1e-6,1-1e-6); L.append(np.log(np.where(d.o==1,p,1-p))[g].sum())
        else: L.append(max(d.ll(c) for c in CC))
    L=np.array(L); i=int(L.argmax()); w=slice(max(0,i-3),i+4); return curve(V[w],L[w])[0] if 0<i<len(V)-1 else V[i]
def j(a):
    n,sd,q,DD,s=a; T=truth(.10,.20); D=load(A); made(D,T,sd,q,DD,s); return n,[(cell(d,k,m0+.35*r,True),cell(d,k,m0+.35*r,False)) for k,o,d,m0,r in D if k[0]=='f']
if __name__=='__main__':
    R=pool(j,[(n,sd,q,DD,s) for n,sd,q,DD in (('no more delay',0,0,0),('seen .25 even',.25,0,0),('20 of 100 cost .6',0,.2,.6),('10 of 100 cost 1.2',0,.1,1.2)) for s in range(8)])
    print('eight draws, the mean (its spread, one draw); KS order of flies: home none, one out; third none, one out | race alone ; goes and outs')
    for i in range(0,32,8):
        X=np.array([r[1] for r in R[i:i+8]]); print('%-22s'%R[i][0],' ; '.join(' '.join('%+.2f (%.2f)'%(X[:,c,w].mean(),X[:,c,w].std(ddof=1)) for c in range(4)) for w in (0,1)))
