# 7b2f34 (703), part 0: MLB's rows for the pitcher and the catcher by plan.md's rules. Counts only.   python3 -I -W ignore part0.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib34 import *
proof([]); M=mlb34(); A=DP1(M); F=F1(M); FC=lambda d:d.went&~d.out2; BD=[('all',lambda d:d.ev>0)]+[(en[i],lambda d,i=i:(d.ev>=EV[i][0])&(d.ev<EV[i][1])) for i in range(3)]; rc=CUTS(F)
def r(n,d,q): print('  %-34s '%n+('n %d: few'%len(d) if len(d)<40 else 'n %d: %.1f (%s) %.1f'%((len(d),)+(lambda a:(a[0],f1(a[2]),a[1]))(pc(d,q)))))
TO=lambda d:d[d.out2]
for nme,k in (('PITCHER',P_),('CATCHER',C_)):
    for st,D in (('first only',F),('every state with first taken',A)):
        d=D[k(D)]; print(nme,st); cut=BD if st=='first only' else BD[:1]
        for b,f in cut: z=d[f(d)]; r('went, '+b,z,W1); r('out of gone, '+b,won(z),O2); r('turned of lead out, '+b,TO(z),lambda q:q.turn); r('double plays, '+b,z,lambda q:q.turn); r('first only out, '+b,z,lambda q:q.out1)
        if st=='first only':
            for j,t in enumerate(('slow','middle','fast')): z=d[th(d,rc)==j]; r('went, runner '+t,z,W1); r('out of gone, runner '+t,won(z),O2)
        e=d[d.err]; f=d[FC(d)]; print('  n %d; gone %d, outs there %d; no out: fielder\'s choice %d, of them fielders_choice_out %d, with an error in the words %d'%(len(d),d.went.sum(),d.out2.sum(),len(f),(f.e=='fielders_choice_out').sum(),f.anyE.sum()))
        print('  errors %d: his throw %d, his glove %d, missed at second %d, missed at first %d; by speed (throw, missed at second): %s'%(len(e),(e.tP if nme=='PITCHER' else e.tC).sum(),e.fP.sum(),e.c2.sum(),e.c1.sum(),' '.join('%d %d'%((e.tP|e.tC)[q(e)].sum(),e.c2[q(e)].sum()) for _,q in BD[1:])))
