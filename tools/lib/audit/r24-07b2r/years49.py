# 7b2r (549), Part 4: the total (settle.py's ask at no delay) season by season: fitted on 2024 and 2025, read on 2026.   python3 -W ignore years49.py
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import settle as T
from same49 import *
print('seconds our runner must lose to try as often as MLB (none, one, two out), and MLB outs of 100 tries')
for k in ('s13','s2h','d1h'):
    for n,ys in (('2021 to 2023',(2021,2022,2023)),('2024, 2025',(2024,2025)),('2026',(2026,))):
        r=[]
        for o in (0,1,2):
            x=T.d[(T.d.kind==k)&(T.d.outs==o)&T.d.y.isin(ys)]; y=x[x.tried==1]; r.append('%.2f (%.1f)'%(T.ask(x,0,0,100*np.average(x.tried,weights=x.w)),100*np.average(y.out,weights=y.w)))
        print('  %-26s %-12s '%(KN[k],n)+' | '.join(r))
