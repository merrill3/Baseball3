# 7b2y3d3 (751): of 100 errors of a kind (an error that lost an out), how many come in each base state and with two out, ours beside MLB's. Errors: sampling, or the spread between years (seasons) where larger. Counts only.   python3 -I -W ignore states751.py > out/states751.txt   (after read751.py: its packed rows)
import sys,os; H2=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H2+'/../r24-07b2y3d')
from shares744 import *
K5=['fumble','wild','catch','dropOut','dropIn']; K6=K5+['feed']; ON=['-','1','2','12','3','13','23','123']; M0=mlb(); M=kinds(M0); A=('y8','y7','joined3','joined3n'); O={a:pd.read_pickle('/root/w/o741-%s.pkl'%a) for a in A}; O={a:d[d.foul==0] for a,d in O.items()}   # ours holds fouls too
gm=M0.game_pk.nunique(); print('balls in play a game: MLB %.2f'%(len(M0)/gm)+''.join(', %s %.2f'%(a,len(O[a])/len(O[a].groupby(['y','g'] if 'g' in O[a] else ['y',O[a].columns[1]]))) for a in A))
def rate(d,x): # of 100
    n=len(d); p=x.mean(); q=p if 0<p<1 else (p*n+1)/(n+2); v=x.groupby(d.y.values).mean(); return 100*p,100*max((q*(1-q)/n)**.5,v.std(ddof=1)/len(v)**.5)
for k in K6+['five kinds']:
    D={'MLB':M[M.K.isin(K5)] if k=='five kinds' else M[M.K==k],**{a:O[a][O[a].K.isin(K5)] if k=='five kinds' else O[a][O[a].K==k] for a in A}}; far=[]
    print('\n%s: errors counted '%k+', '.join('%s %d'%(a,len(d)) for a,d in D.items()))
    for n,f in [(ON[i],lambda d,i=i:d.occ.astype(int)==i) for i in range(8)]+[('two out',lambda d:d.o.astype(int)==2),('somebody on',lambda d:d.occ.astype(int)>0)]:
        R={a:rate(d,f(d).astype(float)) for a,d in D.items()}; m=R['MLB']; z=(R['y8'][0]-m[0])/np.hypot(R['y8'][1],m[1]) if m[1]+R['y8'][1]>0 else 0; print('  %-12s MLB %5.1f (%.1f) | y8 %5.1f (%.1f) %+.1f | '%(n,*m,*R['y8'],z)+' | '.join('%s %.1f'%(a,R[a][0]) for a in A[1:]))
B=lambda d:d[~d.bunt] if 'bunt' in d else d
print('\nAll balls in play, of 100: '); 
for n,i in [(ON[i],i) for i in range(8)]: print('  %-4s MLB %.1f | '%(n,100*(B(M0).occ.astype(int)==i).mean())+' | '.join('%s %.1f'%(a,100*(O[a].occ.astype(int)==i).mean()) for a in A))
