# 7b2g1 part 1.4 and 1.6: what the noise in Savant's bat readings can and can't explain. The ball is the witness: its landing place and launch are read by other means, so the climb's mean at each landing place carries none of the climb's error. python3 -W ignore witness.py "ARM" "SEEDS"
from rulepy import *
F={'MLB':real(),'MLB 2026':real((2026,))}
for a in sys.argv[1].split(): F[a]=ours(a,sys.argv[2]); F[a]=F[a][F[a].fair]
print('1. the climb\'s variance at each launch, 88 mph up, split by the ball: between landing places (free of the reading\'s error) and at one place'); LB=[-10,0,10,14,18,22,26,30,35,40]
for a,b in zip(LB,LB[1:]):
    for n,d in F.items():
        e=d[(d.la>=a)&(d.la<b)&(d.ev>=88)&(d.p.abs()<=45)]; g=e.groupby([(e.p//7.5),e.R]).aa; m=g.transform('mean'); print('   %3d to %3d %-9s all %.2f | between places %.2f | at one place %.2f'%(a,b,n,e.aa.std(),m.std(),(e.aa-m).std()))
print('2. the same for the bat\'s direction');
for a,b in zip(LB,LB[1:]):
    for n,d in F.items():
        e=d[(d.la>=a)&(d.la<b)&(d.ev>=88)&(d.p.abs()<=45)]; g=e.groupby([(e.p//7.5),e.R]).ad; m=g.transform('mean'); print('   %3d to %3d %-9s all %.2f | between places %.2f | at one place %.2f'%(a,b,n,e.ad.std(),m.std(),(e.ad-m).std()))
print('3. the rule on each side\'s own bats: the climb\'s middle from the opposite line to the pull line (told by the rule; as it landed)')
for a,b in zip(LB,LB[1:]):
    for n,d in F.items():
        e=d[(d.la>=a)&(d.la<b)&(d.ev>=88)]; k=dict(lean=e.lean.values,wild=e.wild.values) if 'lean' in e else {}; t=tell(e,**k); D=np.arange(-45,46,10); f=lambda v:np.array([np.median(e.aa.values[(v>=x)&(v<x+10)]) for x in D[:-1]]); x,y=f(t),f(e.p.values); print('   %3d to %3d %-9s told %s rise %.1f | landed %s rise %.1f'%(a,b,n,T(x,'%5.1f'),x[-1]-x[0],T(y,'%5.1f'),y[-1]-y[0]))
print('4. how much of what one hitter\'s swing differs from his own usual is seen by the ball: the ball\'s direction on square balls by the bat\'s two parts (his usual, nearly free of error; this swing less his usual). Equal slopes: no error'); 
for y in ((2024,2025),(2026,)):
    m=real(y); m=m[m.p.notna()&m.bat_speed.notna()].copy(); g=m.groupby(['batter','y']); n=g.ad.transform('size'); m=m[n>=150]; g=m.groupby(['batter','y'])
    for c in ('ad','aa','front'): N=g[c].transform('size'); m[c+'0']=(g[c].transform('sum')-m[c])/(N-1); m[c+'1']=m[c]-m[c+'0']
    m['u']=m.la-m.aa; m['lost']=1-m.ev/(1.23*m.bat_speed+.2116*m.release_speed); m['L']=~m.R*1.
    q=m[(m.lost<.06)&(m.u.abs()<10)&(m.p.abs()<46)&m.la.between(0,30)]
    A=np.c_[np.ones(len(q)),q.ad0,q.ad1,q.ins,q.la,q.aa,q.L]; b=np.linalg.lstsq(A,q.p,rcond=None)[0]; s=np.sqrt(np.diag(np.linalg.inv(A.T@A))*(q.p-A@b).var()); print('  ',y,'direction: his usual %.2f (%.2f), this swing %.2f (%.2f)'%(b[1],s[1],b[2],s[2]),len(q))
