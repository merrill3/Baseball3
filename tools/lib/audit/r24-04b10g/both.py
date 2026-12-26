# MLB's tracked swings and ours (rec.js) in one form, for 4b10g. Ours have no attack direction in the season files, so everything by direction is read from the recorded swings.   from both import *
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b10d',H+'/../r24-04b10f']
from paper import *; import json
H2=json.load(open(H+'/../r24-04b10f/arms/h2.json')); DVB=[-99,-12,-8,-5,-3,-1,1,3,5,8,99]; DV=np.array(DVB[1:-1])
def own(d,who):
    "a swing's own speed: against the usual at its type, strikes and place, then the hitter's own mean of that (powerhalf.py's way); xm: its miss against the same places, the same way"
    k=((d.t.values*3+d.s.values)*6+np.digitize(d.z.values,[1,1.6,2.2,2.9,3.5]))*4+np.digitize(abs(d.in_.values),[.4,.83,1.2]); m=lambda v,q:(pd.Series(v).groupby(q).transform('mean')).values
    b=d.bs.values-m(d.bs.values,k); x=100.*d.miss.values; x=x-m(x,k); d['dv']=b-m(b,who); d['xm']=x-m(x,who); return d
def mlb(p='/root/w/mlbsw.pkl',y=None):
    M=pd.read_pickle(p); M=M[M.y.isin(y)].reset_index(drop=True) if y else M; M['id']=M.bat.astype(int)*10+M.y-2020; M['miss']=M.miss.astype(float); return own(M,M.id.values)
def ours(*f): d=read(*f); d['bs']=d.bat; return own(d,d.id.values)
def dirb(d): return np.clip(np.digitize(d.ad.values,E_)-1,0,8)
def grp(d): return (d.g.values>0)*1
def slope(d,q): e=d[q&d.dv.between(-8,5).values]; x=e.dv-e.dv.mean(); return (x*e.xm).sum()/(x*x).sum()
def rates(d,q,k,n,ref,w=None):
    "missed %, by group k (0..n-1), each group with the reference's mix of places (type x place x strikes)"
    c=(d.c.values+400*d.s.values)[q]; k=k[q]; m=d.miss.values[q]; N=np.zeros((n,1200)); K=N.copy(); np.add.at(N,(k,c),1); np.add.at(K,(k,c),m); W=np.where(N>=3,ref/np.maximum(N,1),0); return 100*(W*K).sum(1)/np.maximum((W*N).sum(1),1e-9),N.sum(1)
def wslope(d,v):
    "a second place cell for the by-direction reads: v within direction x type x strikes x place"
    k=cells(d).values; return d[v].values-pd.Series(d[v].values).groupby(k).transform('mean').values
