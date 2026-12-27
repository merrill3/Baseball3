# 7b2f, 1.1: the whole map. MLB's low balls and the same balls through our field, by MLB's written direction: outs, singles, doubles and triples of 100.   python3 -W ignore map.py NAME [YEARS] [empty|on]
from lib import *; n=sys.argv[1]; Y=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '2024,2025').split(',')]; on=len(sys.argv)>3 and sys.argv[3]=='on'
L=mlb(); O=ours(n,L); f=lambda d:d[d.y.isin(Y)&((d.b>0) if on else (d.b==0))]; M,O=f(L),f(O); s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v)
def row(t,m,o,c,w=1): g=lambda d:(100*c(d).groupby(pd.cut(d.p,D,labels=False)).mean()).reindex(range(16)); a,b=g(m),g(o); print('%-22s MLB  %s\n%-22s ours %s\n%-22s gap  %s'%(t,s(a),'',s(b),'',s(b-a,'%+4.0f')))
print('%s, %s, %s | balls %d'%(n,Y,'runners on' if on else 'bases empty',len(M)))
for R in (True,False):
    m,o=M[M.R==R],O[O.R==R]; print('\n%s-handed batters; direction from '%('Right' if R else 'Left')+s(D[:-1])+'\n%-27s'%'balls'+s(m.groupby(pd.cut(m.p,D,labels=False)).size().reindex(range(16)),'%4d'))
    H=lambda d:d.la.between(-15,13)&(d.ev>=80); row('outs, -15 to 13, 80+',m[H(m)],o[H(o)],lambda d:d.out); row('  doubles, triples',m[H(m)],o[H(o)],lambda d:d.h.isin([2,3])); row('  singles',m[H(m)],o[H(o)],lambda d:d.h==1); row('  hit, infielder has it',m[H(m)],o[H(o)],lambda d:(d.h>0)&(d.pos<7)); row('  errors',m[H(m)],o[H(o)],lambda d:d.err)
    for a,b in zip(LA,LA[1:]): row('outs, launch %d to %d'%(a,b),*[d[d.la.between(a,b,inclusive='left')] for d in (m,o)],lambda d:d.out)
    for a,b in zip(EV,EV[1:]): row('outs, %d to %d mph'%(a,b),*[d[d.ev.between(a,b,inclusive='left')] for d in (m,o)],lambda d:d.out)
print('\nhits of 100 by launch, MLB, ours; doubles and triples of 100'); 
for a in (-25,-10,-3,0,2,4,6,8): z=[d[d.la.between(a-.5,a+.5)] for d in (M,O)] if a>-25 else [d[d.la.between(-25,-20)] for d in (M,O)]; print('%4d  %5.1f %5.1f | %4.1f %4.1f'%(a,*[100*(d.h>0).mean() for d in z],*[100*d.h.isin([2,3]).mean() for d in z]))
