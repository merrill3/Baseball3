# Hitters' true spreads (luck out) and how they lean on each other: strikeouts, walks, homers, contact, wOBA. MLB and ours (state.md 527a).   python3 -I hitspread.py HE.pkl NAME=DIR,DIR ..
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def go(n,D):
    R=D[D.pa].copy(); R['bb']=R.ev.eq('walk')*1.; R['hr']=R.ev.eq('home_run')*1.; R['kk']=R.k*1.; R['bip']=np.where(R.ev.str.startswith(('strikeout','walk','hit_by')),np.nan,R.w); S=D[D.swing.eq(1)].copy(); S['mi']=S.whiff*1.
    for X in (R,S): X['u']=X.batter.astype(str)+'|'+X.y.astype(str); X['g']=pd.factorize(X.game_pk)[0]%2
    c=R.groupby('u').size(); c=c.index[c>=300]; q=pd.concat([R[R.u.isin(c)].groupby(['u','g'])[['kk','bb','hr','bip','w']].mean(),S[S.u.isin(c)].groupby(['u','g']).mi.mean()],axis=1).unstack().dropna(); C=lambda a,b:(np.cov(q[a][0],q[b][1])[0,1]+np.cov(q[a][1],q[b][0])[0,1])/2; s=lambda a:max(0,C(a,a))**.5; t=lambda a,b:C(a,b)/(s(a)*s(b))
    k=((q.kk[0]+q.kk[1])*50).quantile([.05,.1,.25,.5,.75,.9,.95]); print('%s (%d): true sd: strikeouts %.2f, walks %.2f, misses a swing %.2f, homers %.2f, wOBA %.3f, wOBA on contact %.3f | ties: K-HR %.2f, K-contact %.2f, K-wOBA %.2f, K-BB %.2f, BB-wOBA %.2f | K %% at 5/10/25/50/75/90/95: %s'%(n,len(q),100*s('kk'),100*s('bb'),100*s('mi'),100*s('hr'),s('w'),s('bip'),t('kk','hr'),t('kk','bip'),t('kk','w'),t('kk','bb'),t('bb','w'),' '.join('%.0f'%x for x in k)))
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]))
    for a in sys.argv[2:]:
        n,x=a.split('='); 
        with Pool(4) as P: go(n,pd.concat(P.map(H.one,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])))
