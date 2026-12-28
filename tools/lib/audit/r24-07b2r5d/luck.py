# 7b2r5d part 2: the clock and the asking at sizes of luck, read on 2024 and 2025 (2026 beside); then MLB's flies of all three years through the built game's parts.   python3 -W ignore luck.py > out/luck.txt
from base import *
import come as K
M=K.M; A,B=K.A,K.B; E=(-9,-.2,.2,.4,.8,9); SZ=(.07,.20,.35,.50); XS=((),('come',),('come','fast'))
def job(a): w,S,X,s=a; d=dict(a=A,b=B)[w]; d=d if s is None else redraw(d,0,s); return fit(d,X=[d[k].values for k in X],S=S)
def line(n,x): print('  %-44s tries %s | outs of tries %.1f | outs by seconds: %s | tries by seconds: %s'%(n,' '.join('%s %.1f'%(k,100*x.went[f(x)].mean()) for k,f in Q0.items()),100*x.o.sum()/x.went.sum(),' '.join('%.0f'%(100*x.o[(x.s>=a)&(x.s<b)].sum()/x.o.sum()) for a,b in zip(E[:-1],E[1:])),' '.join('%.0f'%(100*x.went[(x.s>=a)&(x.s<b)].mean()) for a,b in zip(E[:-1],E[1:]))),flush=True)
if __name__=='__main__':
    J=[(w,S,X,s) for w in 'ab' for S in SZ+(None,) for X in XS for s in [None]+(list(range(12)) if not X or S is None else [])]
    with Pool(4) as p: R=dict(zip(J,p.map(job,J,4)))
    P=parts(); print("seconds to spare over the price, on part A's clock: under -.2, -.2 to .2, .2 to .4, .4 to .8, over .8"); line('MLB, 2024 to 2026',M); line('MLB, 2026',B); line('ours, part A in seasons',P['U']); line('part A as built, on these flies',play(M,P))
    for X in XS:
        print('\n%s'%('ONE NUMBER FOR home' if not X else 'AND '+', '.join(X)+' on the clock'))
        for S in SZ:
            for w,n in (('a','24-25'),('b','2026')):
                v,l=R[(w,S,X,None)]; e=np.std([R[(w,S,X,s)][0] for s in range(12)],0) if not X else v*0; print('  luck %.2f, %s: home %.2f (%.2f) asks %+.2f (%.2f) %s | points under free luck %.1f (free: luck %.2f)'%(S,n,.42+v[0],e[0],v[1],e[1],' '.join('%+.2f'%z for z in v[3:]),R[(w,None,X,None)][1]-l,R[(w,None,X,None)][0][2]))
            v=R[('a',S,X,None)][0]; mm=sum(k*M[x].values for k,x in zip(v[3:],X)) if X else None; line('... through the game, luck %.2f'%S,play(M,P,v[0],v[1],0. if S==.07 else S,more=mm))
