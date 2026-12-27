# 4c, paper: what holding fair and foul apart from `meet` would do (shadow.js's arms: 1 the levers at none, 2 H2, 3 H2 with apart). Fouls a ball touched, ball in play worth (MLB's value of its exit speed and launch), 8 to 32 degrees, exit speed: opposite less same.   python3 -I mend.py MLBDIR@years PREFIX SEEDS
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from fit import *
M=mlb(sys.argv[1]); S=shadow(sys.argv[2],[int(x) for x in sys.argv[3].split(',')]); x=M[M.X&M.ev.notna()&M.la.notna()]; f=lambda d:(d.ev//4).clip(8,29)*100+(d.la//5).clip(-8,14); V=x.w.groupby(f(x)).mean()
for n,D in [('MLB',M)]+[('arm %d'%k,S[k]) for k in S]:
    D=D.assign(X=D.X&~((D.pull.abs()>45) if n!='MLB' else False)); D=D.assign(foul=D.sw&~D.miss&~D.X,val=1e3*f(D).map(V)); D.loc[~D.X,'val']=np.nan
    for L in (True,False):
        q=D[(D.L==L)&D.sw] if n!='MLB' else D[D.L==L]; w=np.ones(len(q)) if n!='MLB' else hold(q)[0]; k=(q.t.values*49+cell(q))*3+q.s.values; to=q.sw.values&~q.miss.values
        r=[adj(q[i],w[i],v[i].astype(float),k[i]) for i,v in ((to,q.foul.values*100.),(q.X.values,q.val.values),(q.X.values,q.la.between(8,32).values*100.),(q.X.values,q.ev.values))]; print('%-6s %-5s fouls a ball touched %.1f%%: %+.2f±%.2f | worth in play %.0f: %+.1f±%.1f | 8 to 32 %+.1f±%.1f | exit speed %+.2f±%.2f'%(n,'left' if L else 'right',100*q.foul.values[to].mean(),*r[0],np.nanmean(q.val),*r[1],*r[2],*r[3]))
