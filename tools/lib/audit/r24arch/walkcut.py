# Regulars' walks: both tails, what cutting wild pitchers alone would do to ours, and who MLB brings back (state.md 526d).   python3 -I walkcut.py HE.pkl DIR,DIR
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H, walkspread as W
from walktests import ts
def dec(e):
    # normal shrinkage to true rates with the right spread
    t=ts(e)/100; m=e.w.mean(); l=e.w*(1-e.w)/e.n; return m+(e.w-m)*np.sqrt(t*t/(t*t+l))
if __name__=='__main__':
    with Pool(4) as P: O=W.prep(pd.concat(P.map(H.one,[p for x in sys.argv[2].split(',') for p in sorted(glob.glob(x+'/pitches-*'))])))
    M=W.prep(pd.read_pickle(sys.argv[1])); Z={}
    for n,D in (('MLB',M),('ours',O)):
        D=D.reset_index(drop=True); R=D[D.pa].assign(ww=D.ev.eq('walk')*1.,kk=D.k*1.); U=R.groupby('u').agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean'),v=('w','mean')); Z[n]=U; H2=R.groupby(['u','g']).agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean')).unstack()
        for a,b in ((200,350),(350,9999)): e=U[(U.n>=a)&(U.n<b)]; print(n,a,'up' if b>999 else 'to 350','true walk % at 5/10/25/50/75/90/95 %:',' '.join('%.1f'%(100*x) for x in dec(e).quantile([.05,.1,.25,.5,.75,.9,.95])))
        if n=='ours':
            q=H2.dropna(); q=q[(q.n[0]>=100)&(q.n[1]>=100)]; 
            for nm,f in (('nobody cut',None),('cut the wildest 10 %',lambda d:d.w[0].rank(pct=True)<.9),('wildest 25 %',lambda d:d.w[0].rank(pct=True)<.75),('worst 25 % by K-2BB',lambda d:(d.k[0]-2*d.w[0]).rank(pct=True)>.25),('worst 40 % by K-2BB',lambda d:(d.k[0]-2*d.w[0]).rank(pct=True)>.4)):
                d=q[f(q)] if f else q; e=pd.DataFrame({'n':d.n[1],'w':d.w[1],'k':d.k[1]}); print('  %s (chosen on half the games, read on the rest): walks %.1f, true sd %.2f, K sd %.2f, tie %.2f, n %d'%(nm,100*e.w.mean(),ts(e),ts(e,'k'),e.w.corr(e.k),len(e)))
        else:
            V=U.reset_index(); V[['p','y']]=V.u.str.split('|',expand=True); V['y']=V.y.astype(int); j=V[(V.n>=100)&(V.y<2026)].merge(V.assign(y=V.y-1)[['p','y','n']],on=['p','y'],how='left',suffixes=('','2')).fillna({'n2':0}); z=lambda x:(x-x.mean())/x.std()
            for l,q in (('100 to 350 batters',j[j.n<350]),('350 up',j[j.n>=350])): X=np.column_stack([np.ones(len(q)),z(q.w),z(q.k),z(q.n)]); y=(q.n2/q.n).clip(upper=3); b,_,_,_=np.linalg.lstsq(X,y,rcond=None); r=y-X@b; se=np.sqrt(np.diag(np.linalg.inv(X.T@X))*r.var()); print('  MLB next season\'s batters per batter now, a sd of: walks %+.3f +- %.3f, strikeouts %+.3f +- %.3f (%s, n %d)'%(b[1],se[1],b[2],se[2],l,len(q)))
    for y in (2024,2025,2026):
        p='/root/b3-audit/opencommand/%d/command_scores.csv'%y
        if not os.path.exists(p): continue
        c=pd.read_csv(p); c.columns=[x.lower() for x in c.columns]; print(y,list(c.columns)[:14]); break
