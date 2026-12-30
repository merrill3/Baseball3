# 7b2f15 (677), parts 1 and 3: of 100 balls first touched by an infielder, hits, errors and both, by the batter's seconds to first; ours beside MLB's.   python3 -I -W ignore curve15.py ARM ..
import sys; sys.path.insert(0,'.'); exec(open('read15.py').read()); M0=mlb(); M=prep(M0[(M0.man.between(1,6))&M0.h2f.notna()]); O={a:ours(a) for a in sys.argv[1:]}; T={(a,r):prep(touch(o,r)) for a,o in O.items() for r in 'cab'}; A=list(O)
print('MLB: %d balls, %d without the batter\'s seconds left out. Ours: %s low balls'%(len(M),(M0.man.between(1,6)&M0.h2f.isna()).sum(),' '.join('%s %d'%(a,len(o)) for a,o in O.items())))
print('the batter\'s seconds to first by ball, 10 50 90: MLB %s | ours %s; share of balls in the bins, MLB %s | ours %s'%(pct(M.h2f),pct(T[A[0],'a'].h2f),' '.join('%.0f'%(100*(M.b==i).mean()) for i in range(8)),' '.join('%.0f'%(100*(T[A[0],'a'].b==i).mean()) for i in range(8))))
def fall(d,what):   # the slope by the second, hits of 100, weighted line through the balls, and the mean
    w=d.w.values if 'w' in d else np.ones(len(d)); x=d.h2f.values; y=100*d[what].values.astype(float); mx=(w*x).sum()/w.sum(); my=(w*y).sum()/w.sum(); sx=(w*(x-mx)**2).sum(); b=(w*(x-mx)*(y-my)).sum()/sx; return b,np.sqrt((w*w*(x-mx)**2*(y-my)**2).sum())/sx,my
def show(name,q,whats=('hit','err','s'),reads='c'):
    for wh in whats:
        m=curve(q(M),wh); f=fall(q(M),wh); print('  %-26s %-5s %-6s %s | %5.1f %5.1f | %+5.1f (%.1f)'%(name,{'hit':'hits','err':'errs','s':'both'}[wh],'MLB',' '.join('%5.1f'%v for v in m[0]),f[2],m[0][0]-m[0][7],f[0],f[1])); 
        for a in A:
            for r in reads:
                z=curve(q(T[a,r]),wh); g=fall(q(T[a,r]),wh); print('  %-26s %-5s %-6s %s | %5.1f %5.1f | %+5.1f (%.1f) | less MLB %s'%('','',a+('' if r=='c' else ' '+r),' '.join('%5.1f'%v for v in z[0]),g[2],z[0][0]-z[0][7],g[0],g[1],' '.join('%+.1f(%.1f)'%(u-v,np.hypot(e,k)) for u,v,e,k in zip(z[0],m[0],z[1],m[1]))))
print('of 100, by seconds to first %s | all, fastest less slowest | per second slower, a line (error)'%' '.join(BN))
show('hard, not a chop',lambda d:d[d.hard&~d.chop],reads='cab' if len(A)>1 else 'c'); show('soft, not a chop',lambda d:d[~d.hard&~d.chop]); show('hard, not chop, no P or C',lambda d:d[d.hard&~d.chop&(d.man>2)]); show('soft, not chop, no P or C',lambda d:d[~d.hard&~d.chop&(d.man>2)])
for p,n in MEN: show('%s: hard, not a chop'%n,lambda d:d[(d.man==p)&d.hard&~d.chop],('hit','err'))
for p,n in MEN: show('%s: soft, not a chop'%n,lambda d:d[(d.man==p)&~d.hard&~d.chop],('hit',))
show('hard chop',lambda d:d[d.hard&d.chop],('hit',)); show('soft chop',lambda d:d[~d.hard&d.chop],('hit',)); show('third: soft chop',lambda d:d[(d.man==5)&~d.hard&d.chop],('hit',))
