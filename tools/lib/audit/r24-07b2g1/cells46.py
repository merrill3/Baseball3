# 7b2g1 part 3: the bat by the pitch's speed, height and side of the plate, medians less MLB, fair balls, both sides together weighed as MLB's.   python3 -W ignore cells46.py "SEEDS" ARM ..
from lib46 import *
C=json.load(open('arms/r2.json'))['SWING.steer']; F={'MLB':real()}
for a in sys.argv[2:]: d=ours(a,sys.argv[1]); d=d[d.fair].copy(); d['ad']=d.ad+d['lean']/C['bat']; F[a]=d
Z=[(0,1.6),(1.6,2),(2,2.4),(2.4,2.8),(2.8,3.2),(3.2,5)]; X=[(-2,-.6),(-.6,-.3),(-.3,0),(0,.3),(.3,.6),(.6,2)]
def cell(d,c,f,q=.5): v=d[f(d)]; return v[c].quantile(q) if len(v)>150 else np.nan
for c in ('ad','aa','front'):
    for g,ks in (('fast',(0,1)),('slow',(3,4,5))):
        G={n:d[d.k.isin(ks)] for n,d in F.items()}; V=[(0,90),(90,92),(92,94),(94,96),(96,98),(98,110)] if g=='fast' else [(0,76),(76,80),(80,84),(84,87),(87,90),(90,100)]
        for nm,col,B in (('height','z',Z),('across','ins',X),('speed','release_speed',V)):
            M=[cell(G['MLB'],c,lambda d:(d[col]>=a)&(d[col]<b)) for a,b in B]; print('%-5s %s %-6s MLB %s'%(c,g,nm,T(M)),*['| %s %s'%(n,T([cell(G[n],c,lambda d:(d[col]>=a)&(d[col]<b))-m for (a,b),m in zip(B,M)],'%+5.1f')) for n in list(F)[1:]])
print('direction less MLB, speed (down) by height (across), fast then slow')
for ks,V in (((0,1),[(0,92),(92,95),(95,110)]),((3,4,5),[(0,80),(80,85),(85,100)])):
    for a,b in V: print('  %3d to %3d'%(a,b),*['| %s %s'%(n,T([cell(F[n][F[n].k.isin(ks)],'ad',lambda d:(d.release_speed>=a)&(d.release_speed<b)&(d.z>=l)&(d.z<h))-cell(F['MLB'][F['MLB'].k.isin(ks)],'ad',lambda d:(d.release_speed>=a)&(d.release_speed<b)&(d.z>=l)&(d.z<h)) for l,h in Z],'%+5.1f')) for n in list(F)[1:]])
