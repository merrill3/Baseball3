# 7b2r5b: the two frames, MLB's hits (M) and our own of b8 (N), a row a toss with part B's seconds in m.   from frames import *
from hits import *
from multiprocessing import Pool
import pickle
RP='/root/w9/r84.pkl'
if os.path.exists(RP): r=pickle.load(open(RP,'rb'))
else: q=plays('g4x'); _,r=same_event(q); pickle.dump(r,open(RP,'wb')); del q
q=pd.read_pickle('/root/w9/q-g4x.pkl'); M=q[q.kind.isin(KD)&(q.full==0)].copy(); del q; M['m']=margin(M); M['un2']=M.outs<2
O=pd.read_pickle('/root/w9/own84.pkl'); O=O.rename(columns={'true':'tru'}); ab=O.drop_duplicates('ab').ab.values
N=build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,'own84'),r); N['m']=margin(N); N['un2']=N.outs<2
