# 7b2a: hitspread.py's true spreads with their errors (hitters drawn again 300 times), and arm less today's game.   python3 sperr7.py HE.pkl NAME=DIR,DIR ..   (the first is the base)
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24arch'); import numpy as np,pandas as pd; from multiprocessing import Pool; import homeedge as H
K='kk bb hr mi w bip'.split()
def q(D):
    R=D[D.pa].copy(); R['bb']=R.ev.eq('walk')*1.; R['hr']=R.ev.eq('home_run')*1.; R['kk']=R.k*1.; R['bip']=np.where(R.ev.str.startswith(('strikeout','walk','hit_by')),np.nan,R.w); S=D[D.swing.eq(1)].copy(); S['mi']=S.whiff*1.
    for X in (R,S): X['u']=X.batter.astype(str)+'|'+X.y.astype(str); X['g']=pd.factorize(X.game_pk)[0]%2
    c=R.groupby('u').size(); c=c.index[c>=300]; t=pd.concat([R[R.u.isin(c)].groupby(['u','g'])[['kk','bb','hr','bip','w']].mean(),S[S.u.isin(c)].groupby(['u','g']).mi.mean()],axis=1).unstack().dropna(); return np.stack([[t[k][0].values,t[k][1].values] for k in K])
def boot(a,n=300):
    r=np.random.default_rng(1); f=lambda x:np.array([100*max(0,np.cov(v[0],v[1])[0,1])**.5 for v in x]); return f(a),np.array([f(a[:,:,r.integers(0,a.shape[2],a.shape[2])]) for _ in range(n)])
if __name__=='__main__':
    M=pd.read_pickle(sys.argv[1]); A={'MLB':boot(q(M))}
    with Pool(4) as P:
        for x in sys.argv[2:]:
            n,v=x.split('='); L=[]
            for i,d in enumerate(v.split(',')): t=pd.concat(P.map(H.one,sorted(glob.glob(d+'/pitches-*')))); t['y']=i; t['game_pk']=t.game_pk.astype(str)+'|%d'%i; L.append(t)
            A[n]=boot(q(pd.concat(L).reset_index(drop=True)))
    print('true sd x100       '+' '.join('%12s'%k for k in ('strikeouts','walks','homers','misses','wOBA','on contact')))
    for n,(v,b) in A.items(): print('%-18s '%n+' '.join('%5.2f +- %.2f'%x for x in zip(v,b.std(0))))
