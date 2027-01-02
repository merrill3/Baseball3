# 7b2y3d4 (753): the reads read751.py doesn't have: errors by base state (states751.py's rows), the man on second home after each drop by out state, each season's own value, balls in play a game, runs a team-game by season. Counts only.   DD=/root/w/r753 python3 -I -W ignore more753.py   (after reads753.py: its packed rows)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; sys.path.insert(0,H+'/../r24-07b2y3d')
from shares744 import *
DD=os.environ['DD']; A=('y8','joined3','y8n','joined3n'); M0=mlb(); M=kinds(M0); O={a:pd.read_pickle('/root/w/o741-%s.pkl'%a) for a in A}; O={a:d[d.foul==0] for a,d in O.items()}; S=sorted(O['y8'].y.unique()); print('seasons',[int(s) for s in S])
print('balls in play a game: MLB %.2f'%(len(M0)/M0.game_pk.nunique())+''.join('; %s %.2f [%s]'%(a,len(d)/d.game_pk.nunique(),' '.join('%.2f'%(len(q)/q.game_pk.nunique()) for _,q in d.groupby('y'))) for a,d in O.items()))
K5=['fumble','wild','catch','dropOut','dropIn']; ON=['nobody','1st','2nd','1st+2nd','3rd','1st+3rd','2nd+3rd','full']
def rate(d,x):
    n=len(d); p=x.mean(); q=p if 0<p<1 else (p*n+1)/(n+2); v=x.groupby(d.y.values).mean(); return 100*p,100*max((q*(1-q)/n)**.5,v.std(ddof=1)/len(v)**.5),[100*t for t in v]
print('\nERRORS BY BASE STATE, of 100 (error) [seasons]')
for k in ['five kinds']+K5+['feed']:
    f=lambda d:d[d.K.isin(K5)] if k=='five kinds' else d[d.K==k]; D={'MLB':f(M),**{a:f(O[a]) for a in A}}; print(' %s: counted %s'%(k,', '.join('%s %d'%(a,len(d)) for a,d in D.items())))
    for i in range(8):
        R={a:rate(d,(d.occ.astype(int)==i).astype(float)) for a,d in D.items()}; m,y=R['MLB'],R['y8']; e=np.hypot(m[1],y[1]); print('   %-8s MLB %5.1f (%.1f) | y8 %5.1f (%.1f) %+.1f'%(ON[i],*m[:2],*y[:2],(y[0]-m[0])/e if e else 0)+(' [%s]'%' '.join('%.1f'%t for t in y[2]) if k=='five kinds' else '')+' | '+' | '.join('%s %.1f'%(a,R[a][0]) for a in A[1:]))
print('\nTHE MAN ON SECOND HOME AFTER A DROP, of 100 (error), runners [seasons, home of runners]')
for k in ('dropOut','dropIn'):
    for n,g in (('under two out',lambda d:d.o.astype(int)<2),('two out',lambda d:d.o.astype(int)==2),('whole',lambda d:d.o.astype(int)>=0)):
        r=[]
        for a,d in [('MLB',M)]+list(O.items()):
            q=d[(d.K==k)&((d.occ.astype(int)&2)>0)&g(d)]; x=(q.r2.astype(float)==4); m=len(q); p=x.mean() if m else float('nan'); z=p if 0<p<1 else (x.sum()+1)/(m+2); r.append('%s %.0f (%.0f) %d'%(a,100*p,100*(z*(1-z)/max(m,1))**.5,m)+(' [%s]'%' '.join('%d/%d'%(x[q.y==s].sum(),(q.y==s).sum()) for s in S) if a=='y8' else ''))
        print('  %-8s %-14s '%(k,n)+' | '.join(r))
print('\nRUNS a team-game by season'); G={a:[np.mean([x['runs']/2 for x in map(json.loads,open('%s/%s-%d.ev'%(DD,a,s))) if x.get('k')=='game']) for s in S] for a in A}
for a in A: print('  %-8s %.3f [%s]'%(a,np.mean(G[a]),' '.join('%.3f'%v for v in G[a])))
for a,b in (('y8','joined3'),('y8n','joined3n'),('joined3','joined3n'),('y8','y8n')): d=np.subtract(G[a],G[b]); print('  %s less %s %+.3f (%.3f) [%s]'%(a,b,d.mean(),d.std(ddof=1)/2,' '.join('%+.3f'%v for v in d)))
