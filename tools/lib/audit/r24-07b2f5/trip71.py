# 571, part 6: doubles and triples on MLB's own balls under 20 degrees, a candidate beside g4: of 100 hits he goes on to second; of 100 extra-base hits he goes on to third.   python3 -W ignore trip71.py NAME..
from cand71 import *
def f(a):
    n,ys=a; q=get71(n); q=q[q.y.isin(ys)&(q.full==0)&(q.la<20)]; s='%-9s %s'%(n,ys)
    for k,(ask,er) in (('b2',(.121,.17)),('b3',(.73,.33))):
        for t,m in (('lines <10',(q.p.abs()>=38)&(q.la<10)),('lines 10-20',(q.p.abs()>=38)&(q.la>=10)),('gaps <10',q.p.abs().between(12,38)&(q.la<10)),('gaps 10-20',q.p.abs().between(12,38)&(q.la>=10))):
            z=q[m&(q.kind==k)].sort_values('id').copy(); z['m']=new(z); d=Data(z); s+=' | %s %s %d: %.1f > %.1f'%(k,t,d.n,100*d.t.mean(),d.rate(curves(0,.001,er,ask,0,.01))[0])
    return s
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(f,[(n,ys) for n in sys.argv[1:] for ys in (A,B)]): print(r,flush=True)
