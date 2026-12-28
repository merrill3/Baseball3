# 7b2r5f: the outs in steps of .1 s beside two readings, and what the arm's label (a share of his top tenth) could do by hand.   python3 -W ignore outs.py > out/outs.txt
from two import *
M=frame(); R=dict(one=(dict(home=.324,share=1.,S=.375,U=0.,K=0.,a=.035),()),two=(dict(home=.53,share=1.,S=.338,U=.338,K=0.,a=.248),()),runin=(dict(home=.91,share=1.,S=.57,U=.29,K=0.,a=.09,inft=-1.15),('inft',)))
P={k:probs(M,p,X,()) for k,(p,X) in R.items()}
for lo in (-9,-.4,-.2,-.1,0,.1,.2,.3,.4,.5,.6,.8):
    hi={-9:-.4,-.4:-.2,.6:.8,.8:9}.get(lo,round(lo+.1,1)); k=((M.s>=lo)&(M.s<hi)).values; y=k&(M.year<2026).values
    print('%5.1f to %4.1f: tries %4d (one luck %4.0f, two %4.0f, two + run-in %4.0f) | outs %2d [24-25 %2d] (%4.1f, %4.1f, %4.1f) | outs none out %d, one out %d'%(lo,hi,M.went[k].sum(),*[P[r][0][k].sum() for r in P],M.o[k].sum(),M.o[y].sum(),*[P[r][1][k].sum() for r in P],M.o[k&(M.outs==0).values].sum(),M.o[k&(M.outs==1).values].sum()))
obs=np.array([8,19,35,20,3.]); s=M.s.values; E=(-9,-.2,.2,.4,.8,9); obs=np.array([M.o[(s>=a)&(s<b)].sum() for a,b in zip(E[:-1],E[1:])]); rg=np.random.default_rng(3)
for r in P: q=np.array([P[r][1][(s>=a)&(s<b)].sum() for a,b in zip(E[:-1],E[1:])]); q/=q.sum(); f=lambda o:((o-85*q)**2/(85*q)).sum(-1); print('five bands, %s: misfit %.1f; as large by luck %.4f'%(r,f(obs),(f(rng_:=rg.multinomial(85,q,200000))>=f(obs)).mean()))
print('A throw at a share of the arm: seconds more at 200 230 260 290 320 ft (arm 88), and the tilt a 100 ft'); D=np.array([200.,230,260,290,320]); f=thrown(D,88.)-.05
for sh in (.97,.95,.93,.90,.85,.66): e=f/sh-f; print('  %.2f: '%sh+' '.join('%.2f'%v for v in e)+' | %.2f'%((e[-1]-e[0])/1.2))
