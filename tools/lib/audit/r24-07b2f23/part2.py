# 7b2f23 (692), part 2: double plays by the man who had it, runner on first only, under two outs.   python3 -I -W ignore part2.py
import sys; sys.path.insert(0,'.'); from lib23 import *
m=mlb23(); m=m[(m.la<10)&(m.outs<2)&m.man.between(3,6)]; o=us(); T=len(o); k=100
print('chances of 1,000 low balls, any with first taken: ours %.1f'%(1000*((o.man.between(3,6))&(o.bases.astype(int)%2==1)&(o.outs<2)).sum()/T)); m=m[m.only1].copy(); o=o[(o.bases==1)&(o.outs<2)&o.man.between(3,6)].copy()
m['turn']=m.e.isin(['grounded_into_double_play','double_play']); m['out2']=m.turn|(m.e=='force_out'); m['tried']=m.out2|m.e.str.startswith('fielders_choice'); o['turn']=o.code==5; o['out2']=o.turn|(o.code==6); o['tried']=(o.k==2)&(o.base==2)
def ln(n,A,B):
    r=[]
    for q in ('tried','out2','turn'): a=yr(lambda d:k*d[q].mean(),A); b=yr(lambda d:k*d[q].mean(),B); r.append('%s %.1f (%s) %.1f %+.1f (%.1f)'%(q,a[0],' '.join('%.0f'%v for v in a[2]),b[0],b[0]-a[0],np.hypot(a[1],b[1])))
    print('%-22s n %d, %d | '%(n,len(A),len(B))+' | '.join(r)+' | turned of outs at second %.0f, %.0f | hits+err %.1f, %.1f'%(k*A.turn.sum()/A.out2.sum(),k*B.turn.sum()/B.out2.sum(),k*(A.hit|A.err).mean(),k*(B.hit|B.err).mean()))
for p,n in N4:
    A,B=m[m.man==p],o[o.man==p]; ln(n,A,B)
    if p in (5,6):
        for lo,hi in ((0,75),(75,90),(90,130)): ln('  %d up'%lo,A[(A.ev>=lo)&(A.ev<hi)],B[(B.ev>=lo)&(B.ev<hi)])
        E=np.nanpercentile(m.h2f,[33.3,66.7])
        for lo,hi,z in ((0,E[0],'fast'),(E[0],E[1],'middle'),(E[1],99,'slow')): ln('  '+z,A[(A.h2f>=lo)&(A.h2f<hi)],B[(B.h2f>=lo)&(B.h2f<hi)])
    t=B[B.k==2]; nt=t[t.base!=2]; print('   ours not tried: misplay %.0f of 100; margin of the tried'%(100*(nt.lost>0).mean()),pct(t[t.base==2].margin),'| tried and late %.1f, out at second and not first %.1f of 100'%(k*(B.tried&~B.out2).mean(),k*(B.out2&~B.turn).mean()))
