# 7b2u17: is the shift on right-handers a leak? (1) every arm's ordinary-and-handed tries off right-handers; (2) in e4h's own seasons, the lead recorded on tries off right-handers against the runner's own (must be the arm's 12.0 + own part, no .23 short).   python3 -W ignore right684.py > out/right.txt
import lib684; from lib684 import *; import lib674 as Q
S=list(range(675,683))
for a in ('e2','e3','e3h','e4','e4h'):
    t=Q.oursT(a,S); R=t[t.left!=1]; m=lambda f:(lambda v:'%.3f (%.3f)'%(v.mean(),v.std(ddof=1)/8**.5))(np.array([f(g) for _,g in R.groupby('y')])); o=lambda z:z[z.T2-OM['mean']<6]
    print('  %-4s right: feet to go %s | without handed starts %s | gain without %s | lead %s | speed %s | handed of 100 %s'%(a,m(lambda z:z.d.mean()),m(lambda z:o(z).d.mean()),m(lambda z:o(z).gain.mean()),m(lambda z:(z.T2-z.gain).mean()),m(lambda z:z.v.mean()),m(lambda z:100*(z.T2-OM['mean']>=6).mean())),flush=True)
