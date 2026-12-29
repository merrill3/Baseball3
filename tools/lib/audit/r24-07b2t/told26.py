# 7b2t part 3: what the fits say of 2026, before its outcomes are opened. Two sets: one for all; flies and singles each their own. 636's rule beside, on the same bench.   python3 -I -W ignore told26.py > out/told26.txt
#   The rows need to know which leads made it, so what is kept is each play's chance; judge.py takes the rows out. Printed here: over all 2026 plays, with nothing of what happened.
import sys,os,hashlib; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from fitlib import *
A=Data((2026,),draws=12,hold=True); B=pd.read_pickle(D_+'fit1.pkl'); o={}
for t,a,b in (('one set',B['all'][0],B['all'][0]),('each its own',B['flies'][0],B['singles'][0])): r,h=fly(a,A.f),hit(b,A.h); o[t]=(r,h)
o['636']=rule636(A.f); pd.to_pickle((A.f,A.S1,A.c,o),D_+'told26.pkl'); print('sha256 of told26.pkl',hashlib.sha256(open(D_+'told26.pkl','rb').read()).hexdigest()[:16])
for t in ('one set','each its own'):
    print(t+': he goes of 100, outs of 100 plays, were every lead to make it')
    for n,j,k in A.c: g,u=(o[t][0]['go'],o[t][1]['cgo'])[j][k],(o[t][0]['o'],o[t][1]['co'])[j][k]; print('  %-32s %5.1f %5.2f [%d]'%(n,100*g.mean(),100*u.mean(),k.sum())+(' | 636 %5.1f'%(100*o['636'][0][k].mean()) if j==0 else ''))
