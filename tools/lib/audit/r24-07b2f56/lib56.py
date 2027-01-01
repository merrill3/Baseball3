# 7b2f56 (725): shared. The composites P, Q, R (and their null copies) put together ball by ball from the four settings. Runs from a copy of the audit folder (AUD, default /root/w/aud), so older readers write there. Counts only.
import os,sys; H6=os.path.dirname(os.path.abspath(__file__)); AUD=os.environ.get('AUD','/root/w/aud'); OUT6='/home/user/Baseball3/tools/lib/audit/r24-07b2f56/out/'
MIX={'P':('t16f','k75','k150'),'Q':('t16f','k150','k150'),'R':('k50','k75','k150')}; BD=((-1,75),(75,95),(95,999))
def parts(a): return [(x+('n' if a.endswith('n') else ''),b) for x,b in zip(MIX[a[0]],BD)]
iscomp=lambda a:a[0] in MIX and a.rstrip('n') in MIX
def glue(f,a):   # f(arm) -> a frame with ev; the composite's frame
    import pandas as pd
    L=[]; 
    for x,(lo,hi) in parts(a): d=f(x); k=(d.ev>=lo)&(d.ev<hi); L.append(d[k])
    assert sum(len(x) for x in L)>0; return pd.concat(L,ignore_index=True)
def wrap(f): return lambda a:glue(f,a) if iscomp(a) else f(a)
class Out:
    def __init__(s,n): s.f=open(OUT6+n,'w')
    def __call__(s,*a): print(*a); print(*a,file=s.f); s.f.flush()
