# 571, part 1: 566's rows again.   python3 -W ignore rows71.py [TOSS]
from lib71 import *
q=get((sys.argv[1:] or ['g4x'])[0])
for y,ys in Y:
    x=b2(q,ys)
    for n,a,b in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90)):
        z=x[x.la.between(a,b,inclusive='left')]; print(y,n,'| lines',show(z[z.ln]),'| gaps',show(z[z.p.abs().between(12,38,inclusive='left')]),'| center',show(z[z.p.abs()<12]))
