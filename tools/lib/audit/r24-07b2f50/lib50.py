# 7b2f50 (722): 7b2f48's readers on other seasons and other arms. The seasons are set before any older reader loads (each copies lib24's SE); nothing in the rows, the errors or MLB's side is changed.
# SQ=1 (720, lib52.py): our places on MLB's own 15 ft squares (centres x = 15n, z = 15n + .5) for the five strips of group A, the only rows that read one. SQ=0 gives 717 back.
import os,sys; H5=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H5+'/../r24-07b2f24'); import lib24
SEEDS=[int(s) for s in os.environ.get('SEEDS','631 632 633 634').split()]; lib24.SE=tuple(SEEDS); SQ=int(os.environ.get('SQ','1'))
sys.path.insert(0,H5+'/../r24-07b2f48'); from lib48 import *; import lib48,lib26,lib33
assert lib48.SE==lib26.SE==lib33.SE==tuple(SEEDS)
JU={'first: feed, one out','double plays, the four, under 75','throw, second','throw, third'}   # read, not judged (720b)
def judged(t): return np.array([n not in JU for n in t['n']])
def squares(o):   # lib52.O's two lines, its seed
    r=np.random.default_rng(5); Gx=lambda v:np.round(v/15)*15; Gz=lambda v:np.round((v-.5)/15)*15+.5; f=o.man.between(3,6)
    return np.where(f,dg(Gx(o.x)+r.uniform(-7.5,7.5,len(o)),Gz(o.z)+r.uniform(-7.5,7.5,len(o))),o.g)
def T50(a):
    if a=='MLB' or not SQ: return T48(a)
    p=W+'t50-%s.pkl'%a
    if os.path.exists(p): return pd.read_pickle(p)
    o=O48(a).copy(); o['g']=squares(o); t=table(o); pd.to_pickle(t,p); return t
off=lambda a,b:(a['lv']-b['lv'])/np.hypot(a['er'],b['er'])
