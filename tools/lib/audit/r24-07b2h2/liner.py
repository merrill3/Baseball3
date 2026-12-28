# 7b2h2 (557): balls hit 10 to 28 degrees up that MLB's outfielders had (hits; the ones ours would catch left out): their first hop on the grass keeps its own rule (BALL.grassOn, grassFric), what comes after it doesn't. When and where ours has them, and how often the batter takes second, base and build, beside MLB.   python3 -W ignore liner.py r1 g2      (field.sh first)
import sys,os,shutil; N=sys.argv[1:]; sys.argv=['x']; HD=os.path.dirname(os.path.abspath(__file__)); src=open(HD+'/../r24-07b2h-ground/out.py').read().split("D={n:get(n)")[0].split("N=sys.argv[1:]")[1]; H=HD+'/../r24-07b2h-ground'
src=src[src.index("sys.path.insert"):]; sys.path.insert(0,HD+'/../r24-07b2f2-turn'); src=src.replace("os.path.dirname(os.path.abspath(__file__))","H"); exec(src)
D={n:pd.concat(get(n)) for n in N}; P5=[10,25,50,75,90]
G=(('all',0,181),('lines, 38 up',38,181),('gaps, 12 to 24',12,24),('center',0,12))
for a,b in ((10,14),(14,20),(20,28.01)):
    for e in ((70,85),(85,95),(95,105),(105,125)):
        print(' launch %d to %d, %d to %d mph'%(a,b,*e))
        for n in N:
            d=D[n]; d=d[(d.la>=a)&(d.la<b)&(d.ev>=e[0])&(d.ev<e[1])]; h=d[(d.h>0)&(d.pc<.5)]; o='   %-3s feet %s | s %s | to second of 100, MLB > ours:'%(n,r(np.percentile(h.far0,P5)),r(np.percentile(h.t,P5),'%5.2f'))
            for g,x,y in G:
                q=d[(d.p.abs()>=x)&(d.p.abs()<y)&(d.b==0)]; o+=' %s %3.0f > %3.0f;'%(g,up(q.drop_duplicates('i')),two(q))
            q=d[d.b==0]; m=q.drop_duplicates('i'); o+=' | triples of 100: %.1f > %.1f'%(100*m.h[m.h>0].eq(3).mean(),100*np.average(Z.pr(q.m2.values,0,0)*Z.pr(q.m3.values,0,0,.35),weights=1-q.pc.values)); print(o+' (%d)'%len(h))
