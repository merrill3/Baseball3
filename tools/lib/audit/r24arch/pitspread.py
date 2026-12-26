# Pitchers' true spreads in results (luck out: even against odd games) and how they lean on each other; MLB and ours (state.md 531a).   python3 -I pitspread.py HE.pkl NAME=DIR,DIR ..
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
V=['kk','bb','hr','bip','hrc','nohr','w']
def go(n,D):
    R=D[D.pa].copy(); R['bb']=R.ev.eq('walk')*1.; R['hr']=R.ev.eq('home_run')*1.; R['kk']=R.k*1.; off=R.ev.str.startswith(('strikeout','walk','hit_by')); R['bip']=np.where(off,np.nan,R.w); R['hrc']=np.where(off,np.nan,R.hr); R['nohr']=np.where(off|R.hr.eq(1),np.nan,R.w)
    R['u']=R.pitcher.astype(str)+'|'+R.y.astype(str); R['g']=pd.factorize(R.game_pk)[0]%2; c=R.groupby('u').size(); o=[]
    for a,b in ((150,350),(350,9999)):
        q=R[R.u.isin(c.index[(c>=a)&(c<b)])].groupby(['u','g'])[V].mean().unstack().dropna(); C=lambda x,y,q=q:(np.cov(q[x][0],q[y][1])[0,1]+np.cov(q[x][1],q[y][0])[0,1])/2; rng=np.random.default_rng(3)
        s=lambda x,q=q:np.sign(C(x,x,q))*abs(C(x,x,q))**.5; e=lambda x:np.std([s(x,q.iloc[rng.integers(0,len(q),len(q))]) for _ in range(60)])
        o.append('%5s %d-%d (%d): K %.2f+-%.2f, BB %.2f+-%.2f, homers a contact %.2f+-%.2f, wOBA on contact %.4f+-%.4f, without homers %.4f+-%.4f, wOBA %.4f+-%.4f'%(n,a,b,len(q),*(z*k for x,k in (('kk',100),('bb',100),('hrc',100),('bip',1),('nohr',1),('w',1)) for z in (s(x),e(x))))+' | covariance x1e4: K-contact %.2f, K-BB %.2f, BB-contact %.2f'%tuple(1e4*C(x,y) for x,y in (('kk','bip'),('kk','bb'),('bb','bip'))))
    print('\n'.join(o),flush=True)
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]))
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(3) as P: go(n,pd.concat(P.map(H.one,[p for d in x.split(',') for p in sorted(glob.glob(d+'/pitches-*'))])))
