# 7b2r6: airlib.py with the runner's error in judging the drop in it (each toss both ways).   from air2lib import *
import airlib; from airlib import *
def both_ways(x):
    x=x.reset_index(drop=True); k=(x.la>=10)&(x.outs<2)&(x.air.fillna(0)==1); r0=x[~k]; a=x[k]; am=np.minimum(a.airm.fillna(-9).values,0.); p=F((am+.4)/.14)   # p: he waits halfway
    o=[r0]
    for z,w in ((-9.,1-p),(0.,p)): c=a.copy(); c['airm']=z; c['pc']=1-(1-a.pc)*w; o.append(prep_(c)[w>1e-4])
    y=pd.concat(o,ignore_index=True); return y
def redo(x): y=both_ways(x.drop(columns=['m'],errors='ignore').assign(m=margin(x)));  return jumped(y)
def ourss2(arm,S,D):
    O,ab,n=tossed(arm,S,D); O=O[O.kind=='s13']; return redo(build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,n),r).pipe(prep_))
def mlbs2(): q=pd.read_pickle('/root/w9/q-g4x.pkl'); return redo(prep_(q[(q.kind=='s13')&(q.full==0)]))
