# 7b2p (552): runs an older reader with Montreal's home games left out of our seasons (files under /root/w/r8).   python3 -W ignore nomtl.py ../r24arch/whole.py ARGS
import sys,os,runpy,pandas as pd; R=pd.read_csv
def rd(p,*a,**k):
    if '/r8/' not in str(p) or 'pitches-' not in str(p): return R(p,*a,**k)
    u=k.pop('usecols',None); d=R(p,*a,**k); d=d[d.home_team!='MTL'].reset_index(drop=True); return d if u is None else d[[c for c in d if (u(c) if callable(u) else c in u)]]
pd.read_csv=rd; sys.argv=sys.argv[1:]; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); runpy.run_path(sys.argv[0],run_name='__main__')
