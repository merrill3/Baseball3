# 7b2a2, Part 1: the floor, the maps (written, corrected, ours on the grid), the mix, where the corrected map differs.   python3 paper.py ARM "SEEDS" > out/paper-ARM.txt
from lib72 import *
arm,SE=sys.argv[1],sys.argv[2].split(); m,m6=mlb(),mlb((2026,)); o=ours(*['/root/w/r2/%s-%s'%(arm,s) for s in SE]); r=np.random.default_rng(1)
CELL=[('all',lambda d:d.la<99)]+[('%d to %d mph'%e,lambda d,e=e:(d.ev>=e[0])&(d.ev<e[1])) for e in EV]+[('launch %d to %d'%l,lambda d,l=l:(d.la>=l[0])&(d.la<l[1])) for l in LA]
print('THE FLOOR AND THE WRONG PLACE, % of low balls (launch under 10), steps of 6 degrees\nhalves: 2024-25 cut in two by game, 20 times, the mean (each half is half the sample); years: 2024 against 2025; 26: 2024-25 against 2026, all corrected')
print('%-26s %7s | %6s %6s %6s | %9s %9s %9s'%('','balls','halves','years','26','ours-corr','ours-writ','corr-writ'))
for R in (True,False):
    for n,f in CELL:
        a=S(m,R); a=a[f(a)]; b=S(m6,R); b=b[f(b)]; c=S(o,R); c=c[f(c)]; g=a.game_pk.values; u=np.unique(g); h=[]
        for _ in range(20): k=np.isin(g,u[r.random(len(u))<.5]); h.append(tv(H(a.Q[k]),H(a.Q[~k])))
        print('%-26s %7d | %6.1f %6.1f %6.1f | %9.1f %9.1f %9.1f'%(('right ' if R else 'left ')+n,len(a),np.mean(h),tv(H(a.Q[a.y==2024]),H(a.Q[a.y==2025])),tv(H(a.Q),H(b.Q)),tv(H(c.Q),H(a.Q)),tv(H(c.P),H(a.P)),tv(H(a.Q),H(a.P))))
print('\nTHE MAP, of 1,000 low balls, raw degrees (minus: third-base side)')
for n,f in CELL:
    for R in (True,False):
        a,b,c=[(lambda x:x[f(x)])(S(x,R)) for x in (m,m6,o)]; z=lambda v:1000*H(v)/len(v)
        print('\n%s, %s-handed, from       %s'%(n,'right' if R else 'left',T(D6[:-1])));
        for t,v in (('written',a.p),('corrected',a.q),('corrected 2026',b.q),(arm+' as fielded',c.p),(arm+' on the grid',c.q)): print('%-26s     %s'%(t,T(z(v))))
        print('%-26s     %s'%('corrected less written',T(z(a.q)-z(a.p),'%+4.0f'))); print('%-26s     %s'%(arm+' less corrected',T(z(c.q)-z(a.q),'%+4.0f')))
print('\nWho has them, of 1,000 low balls (P C 1B 2B 3B SS outfield), and hits of 100'); 
for t,d,h in (('MLB',m,'hit'),('MLB 2026',m6,'hit'),(arm,o,'hit')): k=d.pos.clip(0,7); print('%-9s'%t,T((1000*k.value_counts(normalize=True)).reindex(range(1,8))),'| infield hits %.0f'%(1000*((d[h]>0)&d.pos.between(1,6)).mean()),'| hits of 100 %.1f'%(100*(d[h]>0).mean()))
lr=lambda d,c:d[c][~d.R].mean()-d[c][d.R].mean(); print('left less right, degrees to the pull side: MLB written %+.1f corrected %+.1f (2026 %+.1f); ours %+.1f, grid %+.1f'%(lr(m,'P'),lr(m,'Q'),lr(m6,'Q'),lr(o,'P'),lr(o,'Q')))
