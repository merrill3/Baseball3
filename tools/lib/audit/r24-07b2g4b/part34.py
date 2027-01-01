# 7b2g4b (731), parts 3 and 4: the swings behind each kind of grounder; ours by the rule's branches.   python3 -I -W ignore part34.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib731 import *
m,o=mlb(),ours(); D=m[~m.high&(m.la<10)&m[['ad','aa','bs','ins','lost','p','dep']].notna().all(axis=1)].reset_index(drop=True); O=o[~o.high&(o.la<10)].reset_index(drop=True); d9=D.copy(); d9['off']=-d9.u; O['off']=-O.u; D=d9; tr=tracked(D)[0]
X=np.column_stack([np.ones(len(D)),D.ad,D.off,D.ins,D.bs]); b=np.linalg.lstsq(X,tr.mean(0),rcond=None)[0]; sl=dict(ad=b[1],off=b[2],ins=b[3],bs=b[4]); print('3. MLB\'s own slopes on low balls, degrees to pull (tracked places):',' '.join('%s %.3f'%x for x in sl.items()))
V=(('ad','direction'),('aa','attack angle'),('off','attack less launch'),('dep','depth'),('bs','bat speed'),('lost','lost (squareness)'),('ins','feet inside'),('la','launch')); R3=np.random.default_rng(4)
for R,s in S2:
    for lo,hi,n in B3:
        i=((D.R==R)&(D.ev>=lo)&(D.ev<hi)).values; k=((O.R==R)&(O.ev>=lo)&(O.ev<hi)).values; print('  %s %s: share of low balls MLB %.1f, ours %.1f of 100'%(s,n,100*i.sum()/(D.R==R).sum(),100*k.sum()/(O.R==R).sum())); t=0
        for c,nm in V:
            f='%6.2f' if c in('lost','ins') else '%6.1f'; a,e=marks(D[c].values[i],D.y.values[i],[10,50,90]); w,h=marks(O[c].values[k],O.y.values[k],[10,50,90]); g=O[c].values[k].mean()-D[c].values[i].mean(); z=g*sl[c] if c in sl else 0; t+=z
            print('     %-19s MLB %s | ours %s | middle %+.2f (%.2f), mean %+.2f%s'%(nm,T(a,f),T(w,f),w[1]-a[1],np.hypot(e[1],h[1]),g,', worth %+.1f degrees'%z if c in sl else ''))
        print('     together worth %+.1f degrees on the mean'%t)
print('4. ours by branch: share of 100, middle ball')
for R,s in S2:
    for lo,hi,n in B3:
        q=O[(O.R==R)&(O.ev>=lo)&(O.ev<hi)]; st=q.stray==1; f=lambda i:'%4.1f at %+5.1f (sd %.0f)'%(100*i.mean(),q.p[i].median(),q.p[i].std())
        print('  %-5s %-9s n %6d stray %s | bell, turn past -25 %s | -25 to -10 %s | over -10 %s | all bell %+.1f | all %+.1f'%(s,n,len(q),f(st),f(~st&(q.u<-25)),f(~st&(q.u>=-25)&(q.u<-10)),f(~st&(q.u>=-10)),q.p[~st].median(),q.p.median()))
