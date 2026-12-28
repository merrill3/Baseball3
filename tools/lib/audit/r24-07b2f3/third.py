# 7b2f3 (559): the batter's third: triples of 100 hits, MLB > ours with 0 and with L s more on the throw to third, by launch and direction; and the seconds that would match (error).   L=.24 python3 -W ignore third.py ARM ..   (Y=2026)
import sys,os; A=sys.argv[1:]; sys.argv=['x','r1']; HD=os.path.dirname(os.path.abspath(__file__)); s=open(HD+'/rows.py').read().split("rows(0,'A.")[0]; exec(s); L=float(os.environ.get('L','.24'))
G3=(('left line',lambda d:d.p<-38),('left 24-38',lambda d:d.p.between(-38,-24)),('left gap',lambda d:d.p.between(-24,-12)),('center',lambda d:d.p.abs()<12),('right gap',lambda d:d.p.between(12,24)),('right 24-38',lambda d:d.p.between(24,38)),('right line',lambda d:d.p>=38),('all',lambda d:d.p>-99))
for a in A:
    l,u=get(a)
    for t,d in (('under 14',l),('14 to 20',u[u.la<20]),('20 to 28',u[u.la>=20])):
        d=d[(d.b==0)&d.y.isin(YS)]; o='%-4s %-8s '%(a,t)
        for g,f in G3:
            q=d[f(d)]; w=1-q.pc.values; mm=tm(one(q)); T=lambda x:100*np.average(Z.pr(q.m2.values,0,0)*Z.pr(q.m3.values+x,0,0,.35),weights=w); lo,hi=-1.,3.
            for _ in range(24): c=(lo+hi)/2; lo,hi=(c,hi) if T(c)<mm else (lo,c)
            n=one(q).h.gt(0).sum(); e=(max(mm,.5)*100/n)**.5; sl=(T(lo+.1)-T(lo-.1))/.2; o+='| %s %.1f > %.1f %.1f, %+.2f(%.2f) '%(g,mm,T(0),T(L),lo,e/max(sl,1e-3))
        print(o)
