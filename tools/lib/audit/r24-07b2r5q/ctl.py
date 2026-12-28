# 7b2r5q part 2: the reader off the air: our own plays' zero and a known change (tight .09), on eight seasons twice.   python3 -W ignore ctl.py > out/ctl.txt
import sys; sys.path[:0]=['../r24-07b2r5p']; from reader import *
A='104,105,106,107,112,113,114,115'; Z='120,121,122,123,124,125,126,127'
if __name__=='__main__':
    P={('hb10','A'):('hb10','/root/w/r88',A),('hb12','A'):('hb12','/root/w/r88',A),('hb10','B'):('hb10','/root/w/r620',Z),('hb13','B'):('hb13','/root/w/r620',Z)}
    X={k:played(*v) for k,v in P.items()}; J=[];K=[]; B=6
    for k,N in X.items():
        N['m2']=m2_(N)
        for n,c in [G[7],G[8],('two out, ground',lambda d:(d.outs==2)&(d.la<10)),('two out, air',lambda d:(d.outs==2)&(d.la>=10))]:
            x=D3(N[c(N)])
            for h,hold in (('ask',dict(F_,d=0.)),('both',F_)): K+=[(*k,n,h,z) for z in [None]+list(range(B))]; J+=[(x,hold,.2,z,S0) for z in [None]+list(range(B))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,3)))
    ob={k[:3]:j[0] for k,j in zip(K,J)}; e=lambda k,h,q:np.std([R[(*k,h,z)][0][q] for z in range(B)],ddof=1)
    for n in dict.fromkeys(k[2] for k in K):
        print(n)
        for k in P: q=(*k,n); x=ob[q]; a=R[(*q,'ask',None)][0]['a']; b=R[(*q,'both',None)][0]; r_=x.rate(0.,.75,.34,.23,a); t=x.t.sum(); o=100*x.o.sum()/t; print('  %s %s [%d] asks %+.3f (%.3f) | tries %.1f, reader %.1f | outs %.1f (%.1f), reader %.1f | both: sooner %+.3f (%.3f) asks %+.3f (%.3f)'%(*k,x.n,a,e(q,'ask','a'),100*x.t.mean(),r_[0],o,(o*(100-o)/t)**.5,r_[1],b['d'],e(q,'both','d'),b['a'],e(q,'both','a')))
        for s,c in (('A','hb12'),('B','hb13')): f=lambda h,q:(R[(c,s,n,h,None)][0][q]-R[('hb10',s,n,h,None)][0][q],np.hypot(e((c,s,n),h,q),e(('hb10',s,n),h,q))); print('    %s less hb10: asks %+.3f (%.3f) [put in +.09]; both: sooner %+.3f (%.3f) [0], asks %+.3f (%.3f)'%(c,*f('ask','a'),*f('both','d'),*f('both','a')))
