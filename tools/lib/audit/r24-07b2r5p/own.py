# 7b2r5p step 1b: our own plays through the reader: its zero, its outs, and a known change (hb12).   python3 -W ignore own.py > out/own.txt
from reader import *
if __name__=='__main__':
    X={a:played(a,'/root/w/r88') for a in ('hb10','hb12')}; K=[];J=[]; B=6
    for a,N in X.items():
        N['m2']=m2_(N)
        for n,c in G[6:9]:
            x=D3(N[c(N)])
            for h,hold in (('ask',dict(F_,d=0.)),('both',F_)): K+=[(a,n,h,z) for z in [None]+list(range(B))]; J+=[(x,hold,.2,z,S0) for z in [None]+list(range(B))]
    with Pool(4) as p: R=p.map(boot,J,2)
    e=lambda i,k:np.std([R[i+1+j][0][k] for j in range(B)],ddof=1)
    for i,k in enumerate(K):
        if k[3] is None and k[2]=='ask': x=J[i][0]; f=x.rate(0.,.75,.34,.23,R[i][0]['a']); to=100*x.o.sum()/x.t.sum(); b=R[i+B+1][0]; print('  %-5s %-10s [%d] asks %+.3f (%.3f) | tries %.1f, reader %.1f | outs %.1f (%.1f), reader %.1f | both free: sooner %+.3f (%.3f) asks %+.3f (%.3f)'%(k[0],k[1],x.n,R[i][0]['a'],e(i,'a'),100*x.t.mean(),f[0],to,(to*(100-to)/x.t.sum())**.5,f[1],b['d'],e(i+B+1,'d'),b['a'],e(i+B+1,'a')))
