# 7b2u13: this folder's arms found first by every reader (674's shim); the handed start's kinds and speed bands, one code for both sides.
import sys,os,json; H5=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H5+'/../r24-07b2u12',H5]
import lib674 as L4; from lib674 import *; import lib673,rows671,read671
def lev5(n): f='%s/arms/l%s.json'%(H5,n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else lev4(n)
for m in (rows671,rows671.E0,lib673,read671): m.lev=lev5
BANDS=['under 26','26 to 27','27 to 28','28 to 29','29 and up']; band=lambda v:np.digitize(np.asarray(v,float),[26,27,28,29])
KINDS=['ordinary','big jump','early break']; kind=lambda T2,m:np.digitize(np.asarray(T2,float)-m,[6,12])
CUR=['10','25','50','75','90','never']
def curve(t,n): x=100*np.asarray(t,float)/np.asarray(n,float); return np.r_[np.percentile(x,[10,25,50,75,90]),100*np.mean(np.asarray(t)==0)]
