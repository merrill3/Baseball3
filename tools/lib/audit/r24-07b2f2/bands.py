# 7b2f2: the brief's rows on paper: doubles and triples of 100 hits an outfielder has, by where picked up, launch under 14, bases empty, MLB less each arm; what is lost of 1,000 low balls to "what they become"; then balls above 14: hits and doubles up of 1,000, and by direction.   python3 -W ignore bands.py YEARS LOW:HIGH ..
from lib import *; Y=[int(y) for y in sys.argv[1].split(',')]; E=[-46,-42,-38,-32,-24,-12,12,24,32,38,42,46]; s=lambda v,k='%5.0f':' '.join(k%x if x==x else '    .' for x in v)
A,B=mlb(),mlb('high'); f=lambda d:d[d.y.isin(Y)&(d.b==0)]
def tab(d,R): h=d[(d.h>0)&(d.pos>=7)&(d.h<4)]; k=pd.cut(h.w,E,labels=False); q=lambda x:x.reindex(range(11)); return q(h.groupby(k).size()).fillna(0)/len(d)*1000,q((100.*(h.h>1)).groupby(k).mean())
A['w']=A.p; B['w']=B.p; M=f(A)[f(A).la<14]; MB=f(B); print('low, from         ',s(E[:-1])); T={R:tab(M[M.R==R],R) for R in (True,False)}
for R in (True,False): print('%s MLB             '%('R' if R else 'L')+s(T[R][1]))
for a in sys.argv[2:]:
    n,g=a.split(':'); O=ours(n,A); O['y']=A.y.values[O.i.astype(int)]; O['w']=O.sp; O=f(O); O=O[O.la<14]; r=''
    for R in (True,False):
        m,o=T[R],tab(O[O.R==R],R); x=lambda c,p:(c*p/100).fillna(0); lost=((x(m[0],o[1])-x(*m)).sum()+(x(*o)-x(o[0],m[1])).sum())/2; print('%s %-15s '%('R' if R else 'L',n)+s(o[1]-m[1],'%+5.0f')+'   become %+.1f, balls through %.1f (MLB %.1f)'%(lost,o[0].sum(),m[0].sum()))
if not any(a.split(':')[1] for a in sys.argv[2:]): sys.exit()
print('\nabove 14, from               ',s(E[:-1])); q=lambda d:tab(d,0)
print('MLB: hits of 1,000 %.0f, doubles up %.1f'%(1000*MB.h.between(1,3).mean(),1000*MB.h.between(2,3).mean()),s(q(MB)[1]))
for a in sys.argv[2:]:
    n,g=a.split(':')
    if not g: continue
    O=ours(g,B); O['y']=B.y.values[O.i.astype(int)]; O['w']=O.sp; O=f(O); print('%-8s hits %.0f, doubles up %.1f    '%(g,1000*O.h.between(1,3).mean(),1000*O.h.between(2,3).mean()),s(q(O)[1]-q(MB)[1],'%+5.0f'),'| doubles up of 1,000 by launch 14 20 26 32',s([1000*O[(O.la>=l)&(O.la<u)].h.between(2,3).mean()-1000*MB[(MB.la>=l)&(MB.la<u)].h.between(2,3).mean() for l,u in ((14,20),(20,26),(26,32),(32,46))],'%+5.1f'))
