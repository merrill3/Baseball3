# 7b2y3d3 (751): the proof's pair: the mix with 10 against 747's form, overfit.py's own code.   python3 -I pair751.py PLAYS.pkl
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-q747/inputs')
from overfit import *
P=load(sys.argv[1]); S,m=score(P); d=S['(c) own counts + 10 chain']-S['(b) own>=30, outs pooled, chain']; f=lambda s:'%+.4f (%.4f)'%(d[s].mean(),d[s].std(ddof=1)/s.sum()**.5)
A=lambda g:np.array([g(x) for x in m]); print('mix 10 less 747\'s form',f(A(lambda x:True)),'years',[round(float(d[A(lambda x:x[1]==y)].mean()),3) for y in (2024,2025,2026)],'somebody on',f(A(lambda x:x[2]>0)),{k:f(A(lambda x:x[0]==k)) for k in K5})
# PLAYS.pkl: rows747.py's plays() less those whose order is broken, pickled
