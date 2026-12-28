# 7b2r6 part 2's control: our own plays first to third under two out: hbf (zero), cS (his error .2 -> .5 in the air), cL (the throw's luck .34 -> .70 in the air).   python3 -W ignore ctl2.py > out/ctl2.txt
from airlib import *
S=[591,592,593,594,595,596,597,598]; D='/root/w/r632'
def one(a): 
    arm,i=a; n,c=KIND2[i]; d=ourss(arm,S,D); x=make(d[c(d)],(.14,.35)); return arm,i,x.n,100*x.t.mean(),x.o.sum(),100*x.o.sum()/x.t.sum(),{f:solve2(x,f) for f in FITS},x.ll(B0).sum(),x.rate(*[B0[k] for k in 'dSUEa']),bands(x,B0)
if __name__=='__main__':
    A=('hbf','cS','cL')
    for a in A: tossed(a,S,D)
    with Pool(4) as p: R={(q[0],q[1]):q for q in p.imap(one,[(a,i) for i in (0,1) for a in A],1)}
    for i in (0,1):
        print(KIND2[i][0])
        for a in A:
            _,_,n,t,o,oo,Q,l0,rt,bd=R[a,i]; print('  %-4s [%d] tries %.1f outs %.2f of 100 [%d]; as built the reader tells %.1f %.2f'%(a,n,t,oo,o,*rt))
            for f,(p,l,e) in Q.items(): print('      %-10s %+6.1f points | '%(''.join(f),l-l0)+' '.join('%s %.3f (%.3f)'%(k,p[k],e[k]) for k in f))
            print('      bands (under -.4, 0, .4, .8, up, all): tries '+' '.join('%.0f/%.0f'%(b[1],b[5]) for b in bd)+' | outs of 100 tries '+' '.join('%.1f/%.1f'%(b[4],b[6]) for b in bd))
        for a in A[1:]:
            for f in (('E',),('U',),('E','U'),('E','U','d','a')): p,q=R[a,i][6][f],R['hbf',i][6][f]; print('   %s less hbf, %-5s '%(a,''.join(f))+' '.join('%s %+.3f (%.3f)'%(k,p[0][k]-q[0][k],np.hypot(p[2][k],q[2][k])) for k in f))
