# 7b2u19: why the coin went from .198 (c4) to .232 (e4): the fit's own tenth, and the cover.   python3 -W ignore why687.py > out/why.txt
from lib687 import *; from scipy.optimize import brentq; import inspect
sys.path.insert(0,HC+"/../r24-07b2u7"); import emu669 as F
for arm,S in (('c4',S8[4:]),('e4',S8[4:])):
    l=lev5(arm); t=E0.tries(DD,arm,S,l); k=t[t.base==1]; A,LV=l['after'][0],l['level'][0]; print('%s: feet to go sd %.2f; cover later than the throw on %.1f of 100 tries'%(arm,k.d.std(),100*(k['cov']>1.05-l['hold']*k.hz+k.fl+k['pop']).mean()))
    for a in (.17,.19,.1982,.2317):
        keep=.214; v=brentq(lambda v:ndtr(-(k.margin+v)/a).mean()-keep,-1,1); t.loc[k.index,'pout']=ndtr(-(k.margin+v)/a); q=F.played(t,1,'pout'); m=t.d[k.index].mean(); print("  coin %.4f, caught kept at 21.4: the fit's tenth %.2f (aim 10.9, scale .4), width %.2f"%(a,q['tenth'][0],width(k.d,t.pout[k.index],m)[1]))
