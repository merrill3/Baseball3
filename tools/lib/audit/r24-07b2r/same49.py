# 7b2r (549): MLB's runners beside ours on MLB's own balls (field49.js): one row a play and draw, his last decision, with what MLB's runner did.   from same49 import *
from both import *
OC='i draw frm nb est dare true atnb atprev t0 s0 v0 sk airm ball tp ready px py sx sy pos arm end'.split()
def same(name='o',ys=range(2021,2027)):
    h=pd.read_pickle('/root/w9/h.pkl'); o=pd.DataFrame(np.fromfile('/root/w9/%s.f32'%name,'f4').reshape(-1,24).astype('f8'),columns=OC); o['ab']=h.ab.values[o.i.astype(int).values]
    M=mlb(ys); M=M[M.kind.isin(['s13','s2h','d1h'])]; o['goal']=np.where((o.frm==1)&(h.h.values[o.i.astype(int).values]==1),3,4); q=o[o.nb<=o.goal].sort_values('nb').groupby(['i','draw','frm'],as_index=False).tail(1); d=M.merge(q.add_prefix('u_').rename(columns={'u_ab':'ab','u_frm':'frm'}),on=['ab','frm']); d['ugo']=(d.u_nb>=d.to)&(d.u_est>d.u_dare); d['uout']=(d.u_end==0)*1.; pc=np.where(d.u_airm>=.35,1,1/(1+np.exp(-(np.clip(d.u_airm,-5,5)-.045)/.09)))*np.where(d.u_airm>-.4,.97,0); d['w']=1-pc; d['w']=d.w/d.groupby(['ab','frm']).w.transform('sum')
    d['reach']=d.u_nb>=d.to; return d
def wav(x,w): return np.average(x,weights=w)
