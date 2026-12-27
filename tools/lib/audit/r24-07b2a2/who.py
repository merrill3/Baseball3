# 7b2a2, Part 1.4 and 1.5: 7b2a's findings on corrected places, and the chosen few.   python3 who.py ARM "SEEDS" > out/who-ARM.txt
from lib72 import *
arm,SE=sys.argv[1],sys.argv[2].split(); m,m6=mlb(),mlb((2026,)); o=ours(*['/root/w/r2/%s-%s'%(arm,s) for s in SE]); print('our balls with their hitter known %.3f'%o.batter.notna().mean()); o['batter']+=1e6*o.seed.astype('category').cat.codes; o['y']=0; o['z']=np.nan
for d in (m,m6,o): d['u']=d.la-d.aa
SET=(('MLB written',m,'P'),('MLB corrected',m,'Q'),('MLB corrected 2026',m6,'Q'),(arm+' on the grid',o,'Q'))
print('1. MEAN DIRECTION (pull +) OF FAIR LOW BALLS BY THE BAT\'S DIRECTION (pull +), from\n%-28s %s'%('',T(np.arange(-30,30,5.))))
for t,d,c in SET:
    for R in ('both',True,False): q=d if R=='both' else d[d.R==R]; g=q.groupby(pd.cut(q.ad,np.arange(-30,31,5.),labels=False))[c]; print('%-28s %s'%(t+{'both':'',True:' R',False:' L'}[R],T(g.mean().reindex(range(12)),'%4.1f')))
def held(q,c,cs):
    k=q.groupby(cs+['R'])[c].agg(['mean','size']).unstack().dropna(); w=1/(1/k['size'][True]+1/k['size'][False]); d=k['mean'][False]-k['mean'][True]; return (d*w).sum()/w.sum(),17/w.sum()**.5
print('\n2. LEFT LESS RIGHT, degrees more to the pull side (error)'); 
for t,d,c in SET:
    q=d[d.ad.notna()&d.aa.notna()].copy(); q['a']=(q.ad/3).round(); q['b']=(q.u/6).round(); q['i']=(q.ins/.3).round(); q['e']=(q.ev/8).round()
    f=lambda x,cs:'%+.1f (%.1f)'%held(x,c,cs); print('%-22s'%t,'nothing held',f(q,['y']),'| bat',f(q,['a']),'| bat, turn',f(q,['a','b']),'| + inside, speed',f(q,['a','b','i','e']),'|| bat and turn: outs, infield',f(q[q.pos.between(1,6)],['a','b']),'hits to the outfield',f(q[q.pos>6],['a','b']),'| 95 up',f(q[q.ev>=95],['a','b']),'under 80',f(q[q.ev<80],['a','b']))
print('\n3. CHOSEN FEW: hitters by thirds of how much they pull their low balls (share past 15 degrees), sorted on half their games and read on the other half; and by how many they hit. Of 1,000, pull side last; wrong place against the whole map moved by nothing')
def halves(d,c):
    r=np.random.default_rng(4)
    if 'game_pk' in d: g=d.game_pk.unique(); k=d.game_pk.isin(g[r.random(len(g))<.5]).values
    else: k=r.random(len(d))<.5
    A,B=d[k],d[~k]; s=A.groupby(['batter','R'])[c].agg([lambda v:(v>15).mean(),'size']); s.columns=['s','n']; s=s[s.n>=30].s; o_=[]
    for R in d.R.unique(): v=s.xs(R,level='R'); o_.append(pd.qcut(v.rank(method='first'),3,labels=False).rename('third').reset_index().assign(R=R))
    return B.merge(pd.concat(o_),on=['batter','R'],how='left')
print('%-34s %7s   %s'%('','balls',T(D6[:-1])))
for R in (True,False):
    for t,d,c in SET:
        q=halves(S(d,R),c)
        for k,n in enumerate(('least','middling','most')): v=q[q.third==k][c]; print('%-34s %7d   %s | past 15: %.1f mean %.1f'%(('R ' if R else 'L ')+t+', '+n,len(v),T(1000*H(v)/len(v)),100*(v>15).mean(),v.mean()))
    for t,d,c in SET:
        e=S(d,R); n=e.groupby(['y','batter']+(['seed'] if 'seed' in e else []))[c].transform('size'); 
        for w,k in (('under 100 balls',n<100),('100 up',n>=100)): v=e[k][c]; print('%-34s %7d   %s | past 15: %.1f mean %.1f | from the whole %.1f'%(('R ' if R else 'L ')+t+', '+w,len(v),T(1000*H(v)/len(v)),100*(v>15).mean(),v.mean(),tv(H(v),H(e[c]))))
print('\n   written to corrected within each third (1,000 x), sorted on the bat alone (each hitter\'s mean bat direction on low balls), all his games: the shift by step')
for R in (True,False):
    e=S(m,R); e=e[e.ad.notna()]; b=e.groupby('batter').ad.agg(['mean','size']); b=b[b['size']>=40]; k=pd.qcut(b['mean'],3,labels=False)
    for i in range(3): q=e[e.batter.map(k)==i]; print('   %s bat, third %d: %s'%('R' if R else 'L',i+1,T(1000*(H(q.Q)-H(q.P))/len(q),'%+4.0f')))
print('\n4. SPREAD BETWEEN HITTERS: share of low balls pulled past 15 degrees, hitter-seasons of 100 low balls up; percentiles 5 20 50 80 95; the true spread once each hitter\'s own chance is taken out')
def true(d,c):
    d=d.assign(k=(d[c]>15)*1.); g=d.groupby(['y','batter']+(['seed'] if 'seed' in d else [])).k.agg(['mean','size']); g=g[g['size']>=100]; v=g['mean']; return 100*np.quantile(v,[.05,.2,.5,.8,.95]),100*np.sqrt(max(0,v.var()-(v*(1-v)/g['size']).mean())),len(g)
for t,d,c in SET: 
    for R in ('both',True,False): p,s,n=true(d if R=='both' else S(d,R),c); print('%-26s %s | true spread %.1f | %d'%(t+{'both':'',True:' R',False:' L'}[R],T(p,'%5.1f'),s,n))
