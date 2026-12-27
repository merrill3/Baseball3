# 7b2a2: Part 3's own rows on played seasons, the low balls against MLB's corrected places.   python3 rows.py "SEEDS" ARM ..
from lib72 import *
SE=sys.argv[1].split(); A=sys.argv[2:]; m,m6=mlb(),mlb((2026,)); F={a:ours(*['/root/w/r2/%s-%s'%(a,s) for s in SE]) for a in A}; CELL=[lambda d:d.la<99]+[lambda d,e=e:(d.ev>=e[0])&(d.ev<e[1]) for e in EV]+[lambda d,l=l:(d.la>=l[0])&(d.la<l[1]) for l in LA]
GATE={True:[3.2,5.1,5.9,5.5,5.0,4.8,5.2,5.1],False:[3.5,5.6,6.0,5.8,5.7,5.0,5.6,5.4]}
print('columns: all | under 80, 80, 90, 98 up | launch under -10, -10, 0')
for R in (True,False):
    print('%s-handed: gate                  %s'%('right' if R else 'left',T(GATE[R],'%5.1f')))
    for a in A:
        w=[tv(H(S(F[a],R)[f(S(F[a],R))].Q),H(S(m,R)[f(S(m,R))].Q)) for f in CELL]; w6=[tv(H(S(F[a],R)[f(S(F[a],R))].Q),H(S(m6,R)[f(S(m6,R))].Q)) for f in CELL]; ww=[tv(H(S(F[a],R)[f(S(F[a],R))].P),H(S(m,R)[f(S(m,R))].P)) for f in CELL]; print('   %-6s against 2024-25 %s\n          against 2026    %s\n          as written      %s'%(a,T(w,'%5.1f'),T(w6,'%5.1f'),T(ww,'%5.1f')))
    M=1000*H(S(m,R).q)/len(S(m,R)); print('   steps, raw, from %s\n   MLB corrected    %s'%(T(D6[:-1]),T(M)))
    for a in A: v=1000*H(S(F[a],R).q)/len(S(F[a],R)); print('   %-6s           %s\n     less MLB       %s | past 12: %d'%(a,T(v),T(v-M,'%+4.0f'),(np.abs(v-M)>12).sum()))
    for a in A: e=[1000*H(S(d,R).q)/len(S(d,R)) for _,d in F[a].groupby('seed')]; print('   %-6s one season\'s spread at a step: %.1f'%(a,np.std(e,0).mean()))
lr=lambda d,c:d[c][~d.R].mean()-d[c][d.R].mean(); print('left less right: MLB %+.1f (2026 %+.1f) '%(lr(m,'Q'),lr(m6,'Q'))+' '.join('%s %+.1f'%(a,lr(F[a],'Q')) for a in A))
def true(d):
    d=d.assign(k=(d.Q>15)*1.); g=d.groupby(['y','batter']+(['seed'] if 'seed' in d else [])).k.agg(['mean','size']); g=g[g['size']>=100]; v=g['mean']; return T(100*np.quantile(v,[.05,.2,.5,.8,.95]),'%5.1f')+' | true spread %.1f'%(100*np.sqrt(max(0,v.var()-(v*(1-v)/g['size']).mean())))
print('hitters\' pulled share of low balls, 5 20 50 80 95:'); [print('   %-8s %s'%(n,true(d.assign(y=d.y if n[:3]=='MLB' else 0)))) for n,d in [('MLB',m),('MLB 2026',m6)]+list(F.items())]
print('who has them, of 1,000 (P C 1B 2B 3B SS outfield), hits of 100, outs of 1,000 by each infielder (1B 2B 3B SS)'); 
for n,d,h in [('MLB',m,'hit'),('MLB 2026',m6,'hit')]+[(a,F[a],'hit') for a in A]: k=d.pos.clip(0,7); x=d[d[h]==0]; print('   %-8s %s | %.1f | %s'%(n,T((1000*k.value_counts(normalize=True)).reindex(range(1,8))),100*(d[h]>0).mean(),T([1000*(x.pos==c).sum()/len(d) for c in (3,4,5,6)])))
