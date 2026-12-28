# (one at a time: get() copies its tosses to one shared file)
# 7b2f3 (559): the judged rows for each arm, on MLB's balls that reached MLB's outfield (nobody on; r1, g2 from 557's tosses): to second of 100 hits by direction and exit speed (under 14 degrees, and 14 to 20), triples, seconds, and 548's eight bands.   python3 -W ignore rows.py ARM ..     Y=2026 for that season alone
import sys,os,shutil; N=sys.argv[1:]; sys.argv=['x']; HD=os.path.dirname(os.path.abspath(__file__)); H=HD+'/../r24-07b2h-ground'
src=open(H+'/out.py').read().split("D={n:get(n)")[0].split("N=sys.argv[1:]")[1]; src=src[src.index("sys.path.insert"):]; sys.path.insert(0,HD+'/../r24-07b2f2-turn'); src=src.replace("os.path.dirname(os.path.abspath(__file__))","H"); exec(src)
SP=(30.,120.,float(os.environ.get('LV','0')),.5+float(os.environ.get('LV','0'))); YS=[int(y) for y in os.environ.get('Y','2024 2025').split()]; D={}
for n in N: l,u=get(n); l=l[l.y.isin(YS)]; u=u[u.y.isin(YS)]; D[n]=(l,u)
E5=((60,75),(75,85),(85,95),(95,105),(105,125)); G=(('lines',38,99),('32-38',32,38),('24-32',24,32),('gaps',12,24),('center',0,12)); one=lambda d:d.drop_duplicates('i')
def tr(d): return 100*np.average(Z.pr(d.m2.values,0,0)*Z.pr(d.m3.values,0,0,.35),weights=1-d.pc.values) if len(d)>=40 else np.nan
tm=lambda d:100*d.h[d.h>0].eq(3).mean() if len(d)>=40 else np.nan
def rows(k,t,sel):
    print('\n'+t); L={n:sel(D[n][k]) for n in N}; L={n:d[d.b==0] for n,d in L.items()}; m=one(L[N[0]])
    print('  to second of 100 hits: '+' | '.join('%s, at 60 75 85 95 105 up'%g[0] for g in G)+' | triples: lines left, right; gaps; center; all')
    T3=(lambda d:d[d.p<-38],lambda d:d[d.p>=38],lambda d:d[d.p.abs().between(12,24)],lambda d:d[d.p.abs()<12],lambda d:d); c=lambda d,g,e:d[(d.p.abs()>=g[1])&(d.p.abs()<g[2])&(d.ev>=e[0])&(d.ev<e[1])]
    a=np.array([[up(c(m,g,e)) for e in E5] for g in G]); f=lambda v,k='%4.0f':' | '.join(r(x,k) for x in v); print('  MLB     '+f(a)+' | '+r([tm(q(m)) for q in T3],'%5.1f'))
    for n in N: v=np.array([[two(c(L[n],g,e)) for e in E5] for g in G]); print('  %-7s '%n+f(v)+' | '+r([tr(q(L[n])) for q in T3],'%5.1f')+' | gaps and center over 5: %d, lines over 8: %d'%((abs(v-a)[[3,4]]>5).sum(),(abs(v-a)[0]>8).sum()))
    print('  seconds till he has it (ours not caught), 10 50 90, at 75 85 95 105 up: '+' || '.join('%s %s'%(n,' | '.join(r(np.percentile(q.t,[10,50,90]),'%4.2f') if len(q)>30 else '.' for q in (L[n][(L[n].ev>=e[0])&(L[n].ev<e[1])&(L[n].pc<.5)] for e in E5[1:]))) for n in N))
rows(0,'A. launched under 14',lambda d:d); rows(1,'B. launched 14 to 20',lambda d:d[d.la<20]); rows(1,'C. launched 20 to 28 (not judged, read)',lambda d:d[d.la>=20])
print('\n548\'s eight bands (right-handers -46 -42 38 42; left-handers), of 100; mean miss')
q=lambda d:[d[(d.p>=a)&(d.p<b)&(d.b==0)&(d.R==bool(R))] for R,a,b in LINE]; m=np.array([up(one(x)) for x in q(D[N[0]][0])]); print('  MLB    ',r(m))
for n in N: v=np.array([two(x) for x in q(D[n][0])]); print('  %-7s'%n,r(v),'| %.1f'%np.nanmean(abs(v-m)))
print('caught by ours of MLB\'s hits and catches, 14 to 28 (of 100): MLB %.1f; '%(100*one(D[N[0]][1]).h.eq(0).mean())+', '.join('%s %.1f'%(n,100*D[n][1].pc.mean()) for n in N))
