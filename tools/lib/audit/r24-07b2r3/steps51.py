# 7b2r3 (551): 549b's steps again (turn49.py's fit and split: how much our clock favors the arm on the throw home after a catch, by the angle between the outfielder's run and the throw), before and with 548's ramp, on MLB's flies; and the same fit on our own seasons, on the clock the play had, and on that clock with the turn taken out (what the fit would find were it MLB's).   python3 -W ignore steps51.py DIR "SEEDS" ARM [ARM ..]
#   MLB's outfielder starts at his average place in ours (field, batter's side). Outfielders' catches to 50 degrees; Montreal's park and thin air out. The clock of 2024 and 2025 decides, 2026 reads, all six years beside.
import sys,os,types,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2r'); s=types.ModuleType('start49'); s.np,s.pd=np,pd; sys.modules['start49']=s   # apart49's helpers without its data
A=sys.argv[1:]; sys.argv=sys.argv[:1]; import both; DD,SS,AR=(A[0],tuple(int(x) for x in A[1].split()),A[2:]) if A else (0,0,[]); W=both.ours; R0=both.runs
if AR: both.ours=lambda arm=AR[0],S=SS,D=DD:W(arm,S,D); both.runs=lambda arm=AR[0],S=SS,D=DD:R0(arm,S,D)
from turn49 import *
E=[0,30,60,90,120,181]; ramp=lambda a:.5*share(a); inn=lambda x,a,b:x[x.A.between(a,b,inclusive='left')]
def steps(x,col='A',n0=60):
    p=best(cells(x))[0]; o=[]
    for a,b in zip(E[:-1],E[1:]): q=x[x[col].between(a,b,inclusive='left')]; o.append((len(q),*clk(q,p)) if len(q)>=n0 else (len(q),np.nan,np.nan))
    return p,o
GR=np.arange(-1,2.01,.02)
def rng_(q,p):   # the clocks the plays allow: within half a point of the best likelihood (one error), and the likelihood along the way
    C=cells(q); l=np.array([nll([min(d,1.99),*p[1:]],C) for d in GR]); k=l-l.min()<.5; return GR[k].min(),GR[k].max(),l
def level(x,col='A'):   # one clock for all steps against a clock a step: twice the likelihood, on (steps - 1); the first four steps, and all five
    p=best(cells(x))[0]; R=[rng_(x[x[col].between(a,b,inclusive='left')],p) for a,b in zip(E[:-1],E[1:])]; f=lambda R:(2*(np.sum([l for *_,l in R],0).min()-sum(l.min() for *_,l in R)),GR[np.sum([l for *_,l in R],0).argmin()]); return R,f(R[:4]),f(R)
def line(n,x,col='A'):
    p,o=steps(x,col); R,f4,f5=level(x,col); f=[d for k,d,e in o[:4]]; print('  %-26s one clock %+.2f | %s | mean of the first four %+.2f, farthest from it %.2f | allowed %s | level? first four at %+.2f: %.1f on 3; all five at %+.2f: %.1f on 4'%(n,p[0],' '.join('%+.2f (%s)'%(d,'%.2f'%e if e<9 else 'none') for k,d,e in o),np.mean(f),max(abs(np.array(f)-np.mean(f))),' '.join('%.2f to %s'%(a,'%.2f'%b if b<1.95 else 'any') for a,b,_ in R),f4[1],f4[0],f5[1],f5[0]),flush=True)
if __name__=='__main__':
    for k in ('f3h','f2t'):
        m=MM[(MM.kind==k)&(MM.la<=50)]; Y=[('2024 and 2025',m[m.y.isin([2024,2025])]),('2026',m[m.y==2026]),('2021 to 2023',m[m.y<2024]),('all there is',m)]; print('\n== %s: seconds our clock favors the arm (error), the turn 0-30, -60, -90, -120, over; %s plays'%(KN[k],' '.join(str(len(inn(Y[0][1],a,b))) for a,b in zip(E[:-1],E[1:]))))
        for n,x in Y:
            if len(x)>300: line(n,x)
        if k=='f3h':
            for n,x in Y:
                if len(x)>300: line(n+', with the ramp',x.assign(m=x.m+ramp(x.A)))
        print('  MLB\'s angle, 10 25 50 75 90:',pc(m.A,'%4.0f'))
        for a in AR:
            o=W(a,SS,DD); o=o[o.kind.isin(['f3h','f2t'])].copy(); o['m']=o.true; o['L']=np.where(o.kind=='f3h',np.hypot(o.px,o.py),np.hypot(o.px+63.64,o.py-63.64))
            o=o[(o.kind==k)&(o.sk==6)&(o.la<=50)]; g=lambda x,y:turn(o,o.px.values,o.py.values,x,y,0)[0]; o['A0']=g(o.sx.values,o.sy.values); print('  %s: the angle, his true start: %s'%(a,pc(o.A0,'%4.0f')))
            line(a+', as played',o,'A0')
            if k=='f3h': line(a+', the turn moved to his run',o.assign(m=o.true-ramp(o.A0)*(1 if a=='l1' else -1)),'A0')
