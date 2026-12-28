# 7b2r6 part 1's control: our own seasons through the joint fit: hbf (zero), cF (six numbers moved).   python3 -W ignore ctl1.py > out/ctl1.txt
from joint import *
import time; S=[591,592,593,594,595,596,597,598]; D='/root/w/r632'; TR=dict(hbf=dict(home=.53,turn=.45,pick=.33,S=np.hypot(.33,.068),U=.34,plate=.23,third=.15),cF=dict(home=.70,turn=.30,pick=.33,S=np.hypot(.45,.068),U=.50,plate=.35,third=.30))
def one(a): j=J(ourfly(a,S,D),ourhit(a,S,D)); return a,j.np,solve(j),solve(j,FREE+('S3','U3','one3')),j.rates(solve(j)[0])
if __name__=='__main__':
    for a in TR: tossed(a,S,D)
    with Pool(2) as p: R=p.map(one,list(TR))
    for a,n,(p,l,e,C),(p2,l2,e2,_),rt in R:
        print('%s: %d plays'%(a,n)); print('   number: put in, read (error), errors off: '+' | '.join('%s %.3f %.3f (%.3f) %+.1f'%(k,TR[a][k],p[k],e[k],(p[k]-TR[a][k])/e[k]) for k in FREE)); print('   third\'s own too, %+.1f points: '%(l2-l)+fmt(p2,e2,FREE+('S3','U3','one3')))
        for k,v in rt.items(): print('     %-26s tries %.1f, fit %.1f | outs %.1f, fit %.1f [%d]'%(k,v[0],v[2],v[1],v[3],v[4]))
    a,b=R[0][2],R[1][2]; print('cF less hbf: '+' | '.join('%s put in %+.2f read %+.3f (%.3f) %+.1f'%(k,TR['cF'][k]-TR['hbf'][k],b[0][k]-a[0][k],np.hypot(a[2][k],b[2][k]),(b[0][k]-a[0][k]-TR['cF'][k]+TR['hbf'][k])/np.hypot(a[2][k],b[2][k])) for k in FREE))
