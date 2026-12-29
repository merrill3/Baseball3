# 7b2q6 part 2: MLB's ask with the mend (told throws only: the way that passed), and what a throw nobody wrote down does to it.   python3 -I -W ignore read641.py > out/read641.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib641 import *; from multiprocessing import Pool
H=pd.read_pickle('/root/w/H641.pkl'); X=H[H.occ==2]; S2=(X.F-X.F8).mean()/4; m=pd.read_pickle('/root/w/m641.pkl'); m=m[m.occ==2]
def job(a): return a[0],full5(a[1],X,S2,False,{},a[2])
def sens(a): z,o=a; return fit5(z,o)['t'][0]
if __name__=='__main__':
    e=m.copy(); e['k']=e['all']; J=[('all years',m,True)]+[(str(y),m[m.y==y],False) for y in (2024,2025,2026)]+[('639\'s count, relays and rundowns in',e,False)]
    with Pool(4) as p:
        Q=dict(p.map(job,J,1)); print('MLB, second alone, under two out; 2 ft = %.3f s'%S2)
        for l,q in Q.items(): print('%-36s ask %.3f | plays %.3f seasons %.3f 2 ft %+.3f %+.3f\n     %s'%(l,q['t'][0],q['plays'],q['season'],q['up'],q['dn'],say5(q)))
        q=Q['all years']; print('THE ERROR, the largest of the three: %.3f'%max(q['plays'],q['season'],abs(q['up']),abs(q['dn'])))
        R=X[X.arm=='nearR']; key=lambda q:pd.MultiIndex.from_frame(q[['y','F','ev']]); O=X[~key(X).isin(key(R))]; t=q['t'].copy(); r=np.random.default_rng(8); print('\nIF THROWS THAT GOT NOBODY ARE HIDDEN IN HITS: our plays drawn with MLB\'s own sizes, the ask planted, a share of the safe throws struck out; the same reader, mean and spread of ten')
        for ak in (-.2,0.,.12,.32):
            o=[]
            for sh in (0,.5,.8,1.):
                Z=[]
                for k in range(10): z=R.sample(5450,random_state=k).copy(); z['k']=draw5(z,[ak,.1,.07,.95]+list(t[4:15]),r); w=(z.k==2)&(r.random(len(z))<sh); z.loc[w,'k']=1; Z.append(((z,O),(z.k==2).sum(),(z.k==3).sum()))
                v=np.array(p.map(sens,[a for a,_,_ in Z])); o.append('%3.0f of 100 hidden: %.3f %.3f (told: safe %.0f, out %.0f)'%(100*sh,v.mean(),v.std(ddof=1),np.mean([b for _,b,_ in Z]),np.mean([c for _,_,c in Z])))
            print('  true %.2f | '%ak+' | '.join(o))
    n=q['n']; T=n.sum(1,keepdims=True); z=((n-T*q['q'])**2/np.maximum(T*q['q'],.5)); print('\nmisfit by column (held, went, safe, out):',z.sum(0).round(0),'\nTHE WORST CELLS: who, band, plays, what is, what the fit says (held, went, thrown at safe, out)')
    for k in np.argsort(-z.sum(1))[:10]: print('  ',('pitcher','first','second','third','short')[q['U'][k]//100],q['U'][k]%100,int(T[k,0]),(100*n[k]/T[k]).round(1),(100*q['q'][k]).round(1))
    pd.to_pickle(Q,'/root/w/R641.pkl')
