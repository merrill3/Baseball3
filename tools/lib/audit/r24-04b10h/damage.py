# Why a mph still brings too much on contact: the slope of wOBA on contact split into what exit speed and launch are worth by MLB's own table, and the rest (what our park, air and fielders make of the same ball); and by kind of ball.   damage.py HE.pkl NAME=DIR,DIR ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from part1 import *
def add(X,D): X=X.join(D[['w','ev']].rename(columns={'w':'w_','ev':'ev_'}),rsuffix='r') if 'w' not in X else X.assign(w_=X.w,ev_=X.ev); X=X.copy(); X['wc']=1000.*X.w_.astype(float); X['hr']=100.*X.ev_.eq('home_run'); X['e']=(np.clip(X.EV,60,114.9)//2.5).astype(int); X['l']=(np.clip(X.LA,-20,59)//4).astype(int); return X
def go(n,X):
    X['tw']=TB.wc.reindex(pd.MultiIndex.from_frame(X[['e','l']])).fillna(0).values; X['th']=TB.hr.reindex(pd.MultiIndex.from_frame(X[['e','l']])).fillna(0).values; X['te']=TE.reindex(X.e).values; X['rest']=X.wc-X.tw; X['rh']=X.hr-X.th; s,e=sl(X,['wc','tw','te','rest','hr','th','rh']); print('%-6s'%n,'a mph, wOBA on contact points %+.1f±%.1f = by the table %+.1f (exit speed alone %+.1f) + the rest %+.1f±%.1f | homers a ball, points %+.2f = by the table %+.2f + the rest %+.2f±%.2f'%(s[0],e[0],s[1],s[2],s[3],e[3],s[4],s[5],s[6],e[6]))
    b=X.groupby('u').b.first(); th=np.digitize(X.b,b.quantile([1/3,2/3]).values); print('        slow, middle, fast thirds: wOBA on contact',F([X.wc[th==k].mean() for k in range(3)],'%.0f'),'by the table',F([X.tw[th==k].mean() for k in range(3)],'%.0f'),'| homers a ball',F([X.hr[th==k].mean() for k in range(3)]),'by the table',F([X.th[th==k].mean() for k in range(3)]))
X=pd.read_pickle('/root/w/p1.pkl'); X=add(X,None) if 'w' in X else add(X,pd.read_pickle(sys.argv[1])); TB=X.groupby(['e','l'])[['wc','hr']].mean(); TE=X.groupby('e').wc.mean(); go('MLB',X)
for a in sys.argv[2:]:
    n,x=a.split('='); d=x.split(',')
    with Pool(4) as P: D=pd.concat(P.map(H.one,[f for k in d for f in sorted(glob.glob(k+'/pitches-*'))]),ignore_index=True)
    go(n,add(tab(D,d),None))
