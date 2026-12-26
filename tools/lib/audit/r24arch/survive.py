# Survivors: do hitters' spreads, ties and the price of a fast bat change with how much a hitter plays? (state.md 527b)   python3 -I survive.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def go(n,D):
    R=D[D.pa].copy(); R['bb']=R.ev.eq('walk')*1.; R['hr']=R.ev.eq('home_run')*1.; R['kk']=R.k*1.; R['bip']=np.where(R.ev.str.startswith(('strikeout','walk','hit_by')),np.nan,R.w); S=D[D.swing.eq(1)].copy(); S['mi']=S.whiff*1.; S['bs']=S.bat_speed.where(S.bat_speed>50)
    # misses beyond what type, place and strikes explain
    S['m0']=S.mi-S.groupby([S.pitch_type,S.strikes.clip(upper=2),pd.cut(S.plate_z,[-9,1,1.6,2.2,2.9,3.5,9]),pd.cut(S.plate_x.abs(),[-1,.4,.83,1.2,9])],observed=True).mi.transform('mean')
    for X in (R,S): X['u']=X.batter.astype(str)+'|'+X.y.astype(str); X['g']=pd.factorize(X.game_pk)[0]%2
    c=R.groupby('u').size(); Q=pd.concat([R.groupby(['u','g'])[['kk','bb','hr','bip','w']].mean(),S.groupby(['u','g'])[['mi','m0','bs']].mean()],axis=1).unstack()
    for a,b in ((60,150),(150,300),(300,500),(500,999)):
        q=Q[Q.index.isin(c.index[(c>=a)&(c<b)])].dropna()
        if len(q)<50: print(n,a,'few'); continue
        C=lambda a,b:(np.cov(q[a][0],q[b][1])[0,1]+np.cov(q[a][1],q[b][0])[0,1])/2; s=lambda a:max(1e-12,C(a,a))**.5; t=lambda a,b:C(a,b)/(s(a)*s(b)); m=lambda v:q[v].mean().mean()
        bo=[]; rng=np.random.default_rng(1); q0=q
        for _ in range(100): q=q0.iloc[rng.integers(0,len(q0),len(q0))]; bo.append((t('kk','hr'),C('m0','bs')/C('bs','bs')))
        q=q0; e=np.std(bo,axis=0); print('%s %d-%d batters (%d): K %.1f, wOBA %.3f, bat speed %.1f | true sd K %.2f, HR %.2f, wOBA %.3f, misses %.2f, bat speed %.2f | tie K-HR %.2f +- %.2f, K-contact %.2f | misses a mph of bat speed, same places %+.2f +- %.2f points'%(n,a,b,len(q),100*m('kk'),m('w'),m('bs'),100*s('kk'),100*s('hr'),s('w'),100*s('mi'),s('bs'),t('kk','hr'),e[0],t('kk','bip'),100*C('m0','bs')/C('bs','bs'),100*e[1]))
if __name__=='__main__':
    M=pd.read_pickle(sys.argv[1]); go('MLB',M)
    # the same hitter's faster and slower swings: no survivors here. Between seasons of one hitter: did the bat and the misses move together?
    S=M[M.swing.eq(1)].copy(); S['mi']=S.whiff*1.; S['bs']=S.bat_speed.where(S.bat_speed>50); S['m0']=S.mi-S.groupby([S.pitch_type,S.strikes.clip(upper=2),pd.cut(S.plate_z,[-9,1,1.6,2.2,2.9,3.5,9]),pd.cut(S.plate_x.abs(),[-1,.4,.83,1.2,9])],observed=True).mi.transform('mean')
    a=S.groupby(['batter','y']).agg(m=('m0','mean'),b=('bs','mean'),n=('m0','size')).reset_index(); a=a[a.n>=300]; j=a.merge(a.assign(y=a.y-1),on=['batter','y'],suffixes=('','2')); x=j.b2-j.b; y=100*(j.m2-j.m); y=y-y.groupby(j.y).transform('mean'); x=x-x.groupby(j.y).transform('mean'); b=(x*y).sum()/(x*x).sum(); r=y-b*x; print('MLB, one hitter from year to year (%d): misses a mph gained %+.2f +- %.2f points'%(len(j),b,(r.var()/(x*x).sum())**.5))
    with Pool(4) as P: go('ours, W2',pd.concat(P.map(H.one,[p for d in sys.argv[2].split(',') for p in sorted(glob.glob(d+'/pitches-*'))])))
