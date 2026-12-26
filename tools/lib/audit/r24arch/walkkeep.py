# Do clubs stop using pitchers who walk people? First part of a season against the rest, and spreads by how much a pitcher is used (gemini/walk-spread.md).   python3 -I walkkeep.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H, walkspread as W
t=lambda e,c:100*max(0,e[c].var()-(e[c]*(1-e[c])/e.n).mean())**.5
if __name__=='__main__':
    with Pool(4) as P: O=W.prep(pd.concat(P.map(H.one,[p for x in sys.argv[2].split(',') for p in sorted(glob.glob(x+'/pitches-*'))])))
    M=W.prep(pd.read_pickle(sys.argv[1]))
    for n,D in (('MLB',M),('ours',O)):
        D=D.reset_index(drop=True); D['bl']=D.description.isin(['ball','blocked_ball','hit_by_pitch'])*1.; D['kk']=D.k*1.; D['ww']=D.ev.eq('walk')*1.; D['sp']=D.groupby(['game_pk','inning_topbot']).pitcher.transform('first')==D.pitcher
        R=D[D.pa]; U=R.groupby('u').agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean'),v=('w','mean'),st=('sp','mean')); B=D.groupby('u').bl.agg(['mean','size']); print('=====',n,'pitchers a season %.0f'%(len(U)/D.y.nunique()),'; batters by the most used 100/200/300/400 a season, %:',' '.join('%.0f'%(100*U.n.sort_values(ascending=False).head(c*D.y.nunique()).sum()/U.n.sum()) for c in (100,200,300,400)))
        for a,b in ((30,100),(100,200),(200,350),(350,500),(500,9999)):
            e=U[(U.n>=a)&(U.n<b)]; q=D[D.u.isin(e.index)]; h=q.groupby(['u','g']).bl.mean().unstack().dropna(); print('  %d-%d batters: %d pitchers | walks %.1f %%, true sd %.2f | strikeouts %.1f, sd %.2f | wOBA allowed %.3f, true sd %.3f | balls a 100 %.1f, true sd %.2f'%(a,b,len(e),100*e.w.mean(),t(e,'w'),100*e.k.mean(),t(e,'k'),e.v.mean(),max(0,e.v.var()-(.52**2/e.n).mean())**.5,100*h.stack().mean(),100*max(0,np.cov(h[0],h[1])[0,1])**.5))
        # first 40 % of each season's days: walk % then; batters faced after, per batter faced before
        R=R.assign(d=R.game_date.astype(str)); L=[]
        for y,q in R.groupby('y'):
            days=np.sort(q.d.unique()); cut=days[int(.4*len(days))]; a=q[q.d<cut].groupby('u').agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean'),v=('w','mean'),st=('sp','mean')); a['after']=q[q.d>=cut].groupby('u').size().reindex(a.index).fillna(0); L.append(a[a.n>=60])
        a=pd.concat(L); a['keep']=a.after/a.n; 
        for l,q in (('starters',a[a.st>=.5]),('relievers',a[a.st<.5])):
            for c,m in (('w','walk %'),('k','strikeout %'),('v','wOBA allowed')):
                x=pd.qcut(q[c].rank(method='first'),5,labels=False); f=1000 if c=='v' else 100; print('  %s, fifths by %s in the first 40 %% of the season (n %d): '%(l,m,len(q))+' | '.join('%.1f: %.2f'%(f*q[c][x==i].mean(),q.after[x==i].sum()/q.n[x==i].sum()) for i in range(5)),'(batters faced after per batter before) | gone, under a tenth: '+'/'.join('%.0f%%'%(100*(q.keep[x==i]<.1).mean()) for i in range(5)))
        if n=='MLB':
            N=U.reset_index(); N[['p','y']]=N.u.str.split('|',expand=True); N['y']=N.y.astype(int); j=N[N.n>=200].merge(N.assign(y=N.y-1)[['p','y','n','w']],on=['p','y'],how='left',suffixes=('','2')); j=j[j.y<2026]; j['n2']=j.n2.fillna(0); x=pd.qcut(j.w,5,labels=False); print('  next season, fifths by walk %: '+' | '.join('%.1f: %.0f to %.0f batters'%(100*j.w[x==i].mean(),j.n[x==i].mean(),j.n2[x==i].mean()) for i in range(5))); z=j[j.n2>=200]; print('  walk %% year to year, r %.2f (n %d)'%(z.w.corr(z.w2),len(z)))
