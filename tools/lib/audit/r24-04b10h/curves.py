# The judged curves: 95+ mph by kind, exit-speed histograms (whole.py's 4 mph bins: the share of balls in the wrong place) for all and for the slowest, middle and fastest thirds of usual bat speed, and squared up's spread between hitters.   curves.py HE.pkl NAME=DIR,DIR ..
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import numpy as np; from part1 import *; E=np.arange(40,121,4.); F=lambda a,f='%.1f':' '.join(f%v for v in a); h=lambda v:100*np.histogram(np.clip(v.astype(float),40.01,119.9),E)[0]/len(v); R=None
def allb(D): X=D[D.pa&~(D.k|D.ev.astype(str).str.startswith(('walk','hit_by')))&D.launch_speed.notna()&D.launch_angle.notna()]; t=X.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}).map({k:i for i,k in enumerate(T)}); return X[t.notna()].assign(g=np.array([0,0,0,1,1,1,2,2])[t[t.notna()].astype(int)])
def go(n,D,X):
    global R; B=allb(D); b=X.groupby('u').b.first(); th=np.digitize(X.b,b.quantile([1/3,2/3]).values); H4=[h(B.launch_speed.values)]+[h(X.EV.values[th==k]) for k in range(3)]; R=H4 if R is None else R; q=X.groupby('u').sq.agg(['mean','size']); v=B.launch_speed.values>=95
    print('%-6s 95+ all %.1f; kinds %s | curve in the wrong place, points: all %.1f, slow bats %.1f, middle %.1f, fast %.1f | squared up between hitters raw sd %.1f (true %.1f)'%(n,100*v.mean(),F([100*v[B.g.values==k].mean() for k in range(3)]),*[.5*abs(a-c).sum() for a,c in zip(H4,R)],q['mean'].std(),max(0,q['mean'].var()-(q['mean']*(100-q['mean'])/q['size']).mean())**.5)); [print('     %-6s less MLB, 40 44 .. 116:'%l,F(a-c,'%+.1f')) for l,a,c in zip(('all','slow','middle','fast'),H4,R)] if H4 is not R else None
if __name__=='__main__':
    go('MLB',pd.read_pickle(sys.argv[1]),pd.read_pickle('/root/w/p1.pkl'))
    for a in sys.argv[2:]:
        n,x=a.split('='); d=x.split(',')
        with Pool(4) as P: D=pd.concat(P.map(H.one,[f for k in d for f in sorted(glob.glob(k+'/pitches-*'))]),ignore_index=True)
        go(n,D,tab(D,d))
