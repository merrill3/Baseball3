# One reading for both sides: a hitter's own misses (log-odds, other half) split into his fastball and his slow-pitch part, on what happened. Halves by game, a season at a time.   puzzle.py REC,REC.. ..
from paper import *
def go(n,D):
    D=D.reset_index(drop=True); k=cells(D).values; N=np.bincount(k); y=D.miss.values.astype(float); e=(np.bincount(k,y)/np.maximum(N,1))[k]; ok=N[k]>=8; D=D.assign(r=np.where(ok,y-e,0),w=np.where(ok,e*(1-e),0),h=(D.game%2).astype(int)); Q={}
    for nm,m in (('all',D.g>=0),('fast',D.g==0),('break',D.g==1),('change',D.g==2)): G=D[m].groupby(['id','h']).agg(r=('r','sum'),w=('w','sum'),n=('r','size')); G=G[G.n>=(300 if nm=='all' else 100 if nm!='change' else 40)]; Q[nm]=(G.r/G.w).unstack().dropna()
    ix=Q['all'].index.intersection(Q['fast'].index).intersection(Q['break'].index).intersection(Q['change'].index); C=lambda a,b:(np.cov(Q[a].loc[ix][0],Q[b].loc[ix][1])[0,1]+np.cov(Q[a].loc[ix][1],Q[b].loc[ix][0])[0,1])/2; s=lambda a:C(a,a)**.5; print('%-6s hitters %d | true sd, log-odds: %s | ties fast-break %.2f fast-change %.2f break-change %.2f'%(n,len(ix),' '.join('%s %.3f'%(a,s(a)) for a in Q),C('fast','break')/s('fast')/s('break'),C('fast','change')/s('fast')/s('change'),C('break','change')/s('break')/s('change')))
if __name__=='__main__':
    M=pd.read_pickle('/root/w/mlbsw.pkl'); M['id']=M.bat.astype(int)*10+M.y-2023; go('MLB',M)
    for x in sys.argv[1:]: go(x[-10:-4],read(*x.split(',')))
