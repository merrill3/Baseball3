# 7b2r6 part 2's control again, the runner's error in judging the drop in the reader.   python3 -W ignore ctl2b.py > out/ctl2b.txt
from air2lib import *
E8=[591,592,593,594,595,596,597,598]; SET={'hbf 591-598':('hbf',E8,'/root/w/r632'),'cS':('cS',E8,'/root/w/r632'),'cL':('cL',E8,'/root/w/r632'),'hbf 603-606':('hbf',[603,604,605,606],'/root/w/r632')}
def one(n): d=ourss2(*SET[n]); h=d[(d.la>=10)&(d.outs<2)]; x=make(h,(.14,.35)); w=1-h.pc; return n,x.n,100*x.t.mean(),100*x.o.sum()/x.t.sum(),(w*h.half).sum()/w.sum(),{f:solve2(x,f) for f in (('E',),('U',),('E','U'),('S','E'))},x.ll(B0).sum(),x.rate(*[B0[k] for k in 'dSUEa']),bands(x,B0)
if __name__=='__main__':
    with Pool(3) as p: R={q[0]:q for q in p.imap(one,list(SET),1)}
    for n,(_,k,t,o,hf,Q,l0,rt,bd) in R.items():
        print('%s [%d] tries %.1f outs %.2f; told %.1f %.2f; waits halfway %.3f'%(n,k,t,o,*rt,hf))
        for f,(p,l,e) in Q.items(): print('      %-4s %+6.1f points | '%(''.join(f),l-l0)+' '.join('%s %.3f (%.3f)'%(q,p[q],e[q]) for q in f))
        print('      bands: tries '+' '.join('%.0f/%.0f'%(b[1],b[5]) for b in bd)+' | outs of tries '+' '.join('%.1f/%.1f'%(b[4],b[6]) for b in bd))
    for a in ('cS','cL'):
        for f in (('E',),('U',),('E','U')): p,q=R[a][5][f],R['hbf 591-598'][5][f]; print('%s less hbf, %s: '%(a,''.join(f))+' '.join('%s %+.3f (%.3f)'%(k,p[0][k]-q[0][k],np.hypot(p[2][k],q[2][k])) for k in f))
