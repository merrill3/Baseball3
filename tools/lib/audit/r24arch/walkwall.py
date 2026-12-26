# Round two of the outside answer on walks: does a wall on one side narrow them (tails by use, a cliff in who is kept)? (state.md 526e)   python3 -I walkwall.py HE.pkl
import pandas as pd,numpy as np,sys
M=pd.read_pickle(sys.argv[1]); R=M[M.pa]; U=R.assign(ww=R.ev.eq('walk')*1.,kk=R.k*1.).groupby(['pitcher','y']).agg(n=('ww','size'),w=('ww','mean'),k=('kk','mean')).reset_index()
def dec(e,c): l=(e[c]*(1-e[c])/e.n); t=max(1e-9,e[c].var()-l.mean()); m=e[c].mean(); return 100*(m+(e[c]-m)*np.sqrt(t/(t+l)))
B=((30,100),(100,200),(200,350),(350,500),(500,9999)); print('luck taken out; median, then the gap down to the 10th and up to the 90th percentile, and the skew')
rng=np.random.default_rng(1)
for c,n in (('w','walks'),('k','strikeouts')):
    for a,b in B:
        e=U[(U.n>=a)&(U.n<b)]; x=dec(e,c).values; f=lambda x:np.array([np.median(x),np.median(x)-np.quantile(x,.1),np.quantile(x,.9)-np.median(x),pd.Series(x).skew()]); s=np.std([f(x[rng.integers(0,len(x),len(x))]) for _ in range(300)],axis=0); v=f(x); print('  %s %d-%s: %.1f | down %.1f +- %.1f, up %.1f +- %.1f | skew %.2f +- %.2f'%(n,a,b if b<9999 else 'up',v[0],v[1],s[1],v[2],s[2],v[3],s[3]))
j=U[(U.n>=100)&(U.y<2026)].merge(U.assign(y=U.y-1)[['pitcher','y','n']],on=['pitcher','y'],how='left',suffixes=('','2')).fillna({'n2':0}); j['keep']=(j.n2/j.n).clip(upper=3)
for c,bins in (('w',[0,.05,.065,.08,.095,.11,.13,.5]),('k',[0,.14,.17,.2,.23,.26,.3,.6])):
    g=j.groupby(pd.cut(j[c],bins)); print('  next season\'s batters per batter now, and gone (under a tenth), by %s: '%({'w':'walk %','k':'strikeout %'}[c])+' | '.join('%.0f-%.0f: %.2f +- %.2f, %.0f%% (%d)'%(100*i.left,100*i.right,q.keep.mean(),q.keep.std()/len(q)**.5,100*(q.keep<.1).mean(),len(q)) for i,q in g))
