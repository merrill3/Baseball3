# 7b2r6 part 2: outs by field, each year, on every kind; MLB beside our sixteen hbf seasons, no reader.   python3 -W ignore left.py > out/left.txt
from shapes import *
M=both.mlb(); O=pd.concat([both.ours(*q) for q in Q],ignore_index=True); er=lambda p,n:100*np.sqrt(max(p*(1-p),1e-9)/max(1,n))
K=[('first to third, air u2','s13',lambda d:(d.la>=10)&(d.outs<2)),('first to third, ground u2','s13',lambda d:(d.la<10)&(d.outs<2)),('first to third, two out','s13',lambda d:d.outs==2),('first to third, all','s13',lambda d:d.outs>=0),('second to home, u2','s2h',lambda d:d.outs<2),('second to home, two out','s2h',lambda d:d.outs==2),('tag-up, third to home','f3h',lambda d:d.outs>=0)]
print('tries of 100, outs of 100 tries (error) [outs]: 2024 | 2025 | 2026 | all | ours')
for n,k,f in K:
    print(n)
    for p,l in ((7,'left'),(8,'center'),(9,'right')):
        s=[]
        for d in (M[M.y==2024],M[M.y==2025],M[M.y==2026],M,O): x=d[(d.kind==k)&(d.pos==p)]; x=x[f(x)]; q=x.out.sum()/max(1,x.tried.sum()); s.append('%5.1f, %4.1f (%.1f) [%d]'%(100*x.tried.mean(),100*q,er(q,x.tried.sum()),x.out.sum()))
        print('   %-7s '%l+' | '.join(s))
a=M[(M.kind=='s13')&(M.pos==7)]; b=O[(O.kind=='s13')&(O.pos==7)]; a=a[(a.la>=10)&(a.outs<2)]; b=b[(b.la>=10)&(b.outs<2)]
e=sum(a[(a.outs==o)].tried.sum()*b[b.outs==o].out.sum()/b[b.outs==o].tried.sum() for o in (0,1)); from math import exp,factorial
print('left field in the air: MLB %d outs of %d tries; at ours\' rate %.1f; chance of that many or more by luck %.6f, times the 12 splits looked at %.5f'%(a.out.sum(),a.tried.sum(),e,1-sum(exp(-e)*e**i/factorial(i) for i in range(int(a.out.sum()))),12*(1-sum(exp(-e)*e**i/factorial(i) for i in range(int(a.out.sum()))))))
for n,d in (('MLB',a),('ours',b)):
    t=d[d.tried>0]; print('  %-4s tries by feet from home where it was had: '%n+' | '.join('%s: %d plays, tries %.1f, outs of tries %.1f'%(l,((d.far>=u)&(d.far<v)).sum(),100*d[(d.far>=u)&(d.far<v)].tried.mean(),100*t[(t.far>=u)&(t.far<v)].out.mean()) for l,u,v in (('under 220',0,220),('220-260',220,260),('260-300',260,300),('300 up',300,999))))
