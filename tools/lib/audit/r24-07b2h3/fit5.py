# 7b2h3 (563): does the spin change which rule fits (557's line; the collision's own, spinfit.js; that capped at 5,000 rpm)? Each shape's best by the stopwatch read against itself (five cells), its steep cell (left out), and the best by the rule as first written.   python3 -W ignore fit5.py
from lib63 import *
TG=np.array([1.875,1.77,1.62,1.725,1.51]); STEEP=1.98; s2=lambda r:(((r[:5]-TG)/.03)**2).sum(); NEW=[-160.5,-146.6,122.8,6.2]
SP=(("557's line",{}),("collision's own",dict(spin=NEW)),("collision's, at most 5,000",dict(spin=NEW,spinEnds=[-6000,5000])))
SH=[('constant',[dict(rim=1,loss=c) for c in (.1,.15,.2,.25,.3,.35)])]+[('square',[dict(rim=1,loss=c,by=[95,9]) for c in (.1,.125,.15,.175,.2)])]+[('flat, then square',[dict(rim=1,loss=.15,by=[v,9,2,.15]) for v in (80,85,90,95,100,110,120)])]+[('square and circle',[dict(rim=1,loss=c,by=[95,9],circle=[13,z]) for c in (.075,.1,.125,.15) for z in (.05,.1,.15)])]
A=[(a,b,{**l,**w}) for a,l in SP for b,W in SH for w in W]; R=secs([x[2] for x in A],'e'); d=lambda w:' '.join(str(w[k][0] if k=='by' and w['loss']!=.15 else w[k]) for k in ('loss','by','circle') if k in w)
print('spin | shape | best by the stopwatch read against itself: rule, misfit, steep cell less its target, MLB\'s hands at 40 60 70 80 | best as first written: rule, misfit')
for a,_ in SP:
    for b,_ in SH:
        k=[(s2(r),w,r) for (x,y,w),r in zip(A,R) if x==a and y==b]; z=min(k,key=lambda q:q[0]); u=min(k,key=lambda q:sum(score(q[2])[:2])); print('%-27s| %-18s| %-28s %5.1f %+.2f | %s || %-28s %5.1f'%(a,b,d(z[1]),z[0],z[2][5]-STEEP,' '.join('%.2f'%v for v in RM-z[2][6:]),d(u[1]),sum(score(u[2])[:2])))
