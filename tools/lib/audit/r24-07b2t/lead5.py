# 7b2t part 5 and the misses: the lead with and without the rule on MLB's own plays (2024, 2025); where the fitted outfielder throws, by cell, with the seconds each man has.   python3 -I -W ignore lead5.py > out/lead5.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from fitlib import *
A=Data((2024,2025),draws=12); B=pd.read_pickle(D_+'fit1.pkl'); f=A.all; o=A.o1; went=(o.lead!='stayed').values; r=fly(B['flies'][0],f); q=fly(B['all'][0],f)
print('THE LEAD on a caught fly, a man behind him. Goes of 100: MLB, the bench (the rule doesn\'t touch his choice) | outs of 100 tries: MLB, thrown at every time, the fit (flies), the fit (one set) | of 100 leads who go: given up at the catch, cut (flies\' fit)')
def row(n,k): L=r['lead'][k].sum(); print('  %-26s %5.1f %5.1f [%d] | %4.1f %4.1f %4.1f %4.1f | %3.0f %3.0f'%(n,100*went[k].mean(),100*L/k.sum(),k.sum(),100*o.lo.values[k].sum()/went[k].sum(),100*r['lo0'][k].sum()/L,100*r['lo'][k].sum()/L,100*q['lo'][k].sum()/q['lead'][k].sum(),100*(r['up']*r['lead'])[k].sum()/L,100*(r['cut']*r['lead'])[k].sum()/L))
t3=(f.st!='1st & 2nd').values
row('from third, all',t3); row('from second, all',~t3)
for i,n in FLD:
    for a,b,t in DEP: row('from third, %s %s'%(n,t),t3&(f.pos==i).values&(f.far>=a).values&(f.far<b).values)
s=A.S1; h=hit(B['singles'][0],A.h); e=A.o2; ld=((e.e2==4)|(e.e2==0)).values
for n,k in (('single, under two',(s.outs<2).values),('single, two out',(s.outs==2).values&(s.full==0).values)): L=h['lead'][k].sum(); print('  %-26s %5.1f %5.1f [%d] | %4.1f %4.1f %4.1f      | %3.0f %3.0f   (singles\' fit)'%(n,100*ld[k].mean(),100*L/k.sum(),k.sum(),100*(e.e2==0).values[k].sum()/ld[k].sum(),100*h['lo0'][k].sum()/L,100*h['lo'][k].sum()/L,100*h['up'][k].sum()/L,100*h['cut'][k].sum()/L))
print('SECONDS TO SPARE where the lead made it, 10 50 90 of 100: the lead at his base | the man behind on a throw straight at him | on the ball cut, .8 to turn it || he goes: MLB, flies\' fit; thrown at the lead\'s base of 100, flies\' fit')
g=A.f; p=fly(B['flies'][0],g)
for n,j,k in A.c:
    if j==0: print('  %-32s '%n+' | '.join(' '.join('%5.2f'%v for v in np.percentile(c[k],[10,50,90])) for c in (g.ml.values,g.md.values,g.k.values+.8))+' || %3.0f %3.0f ; %3.0f'%(100*A.go1[k].mean(),100*p['go'][k].mean(),100-100*p['up'][k].mean()))
