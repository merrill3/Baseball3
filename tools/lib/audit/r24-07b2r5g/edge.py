# 7b2r5g: is the bump there without bands? The outs' places as a whole line (largest gap between MLB's and the reading's running shares, and the mean squared gap), and the five bands with their edges slid.   python3 -W ignore edge.py > out/edge.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5f']
from two import *
M=frame(); o=M.o.values.astype(bool); y=M.year.values<2026; s=M.s.values; R=dict(one=dict(home=.324,share=1.,S=.375,U=0.,K=0.,a=.035),two=dict(home=.53,share=1.,S=.338,U=.338,K=0.,a=.248),own=dict(home=.40,share=1.,S=.07,U=0.,K=0.,a=.16)); rg=np.random.default_rng(6)
def line(sel,O,n=20000):
    i=np.argsort(s[sel]); S_=s[sel][i]; e=O[sel][i]; F=np.cumsum(e)/e.sum(); N=int(o[sel].sum()); gaps=lambda ob:(lambda g:(np.abs(g).max(),(g*g*e/e.sum()).sum()))(np.searchsorted(ob,S_,side='right')/N-F); ob=np.sort(s[sel&o]); g=np.searchsorted(ob,S_,side='right')/N-F; a=gaps(ob)
    sim=np.array([gaps(np.sort(S_[np.minimum(np.searchsorted(F,rg.random(N)),len(S_)-1)])) for _ in range(n//10)]); return a[0],S_[np.abs(g).argmax()],(sim[:,0]>=a[0]).mean(),(sim[:,1]>=a[1]).mean()
for n,p in R.items():
    G,O=probs(M,p,(),())
    for t,k in (('all',s>-99),('24-25',y),('2026',~y)): a=line(k,O); print('%-4s %-6s %2d outs: largest gap %.2f at %+.2f s, as large by luck %.3f; the whole line %.3f'%(n,t,o[k].sum(),*a))
    r=[]
    for sh in np.arange(-.2,.21,.05):
        E=np.array([-9,-.2+sh,.2+sh,.4+sh,.8+sh,9]); e=np.histogram(s,E,weights=O)[0]; ob=np.histogram(s[o],E)[0]; q=e/e.sum(); f=lambda x:((x-85*q)**2/(85*q)).sum(-1); r.append('%+.2f: %.4f'%(sh,(f(rg.multinomial(85,q,100000))>=f(ob)).mean()))
    print('     five bands, edges slid by | '+' '.join(r))
