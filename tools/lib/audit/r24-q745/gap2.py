import numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; q=pd.read_pickle(S+'chops.pkl'); t=q[q.ok]
f=lambda g:'%+.1f (%.1f) n %d'%(g.gap.mean(),g.gap.std()/len(g)**.5,len(g))
print('gap tracked less mark on chops, hits | not hits: '+' ; '.join('%d: %s | %s'%(p,f(g[g.hit]),f(g[~g.hit])) for p,g in t.groupby('man')))
print('by the list\'s direction group: '+' ; '.join('%s: %s'%(w,f(g)) for w,g in t.groupby('way')))
print('tracked depth less start depth (how far in he came), mean by man: '+' '.join('%d %+.0f'%(p,(g.t0-np.hypot(g.sx+7,g.sy-6.5)).mean()) for p,g in t.groupby('man')))
m=pd.read_pickle(S+'low.pkl'); a=m[m.man.between(3,6)&(m.pos==m.man)&m.tx.notna()&m.x.notna()&~((m.ev<70)&(m.la<=-36))]; a=a.assign(gap=np.hypot(a.tx,a.ty)-np.hypot(a.x,a.z))
print('for contrast, all other tracked low balls of the four: '+' '.join('%d %+.1f (%.1f; years %s) sd %.1f'%(p,g.gap.mean(),g.gap.std()/len(g)**.5,' '.join('%+.1f'%g.gap[g.y==y].mean() for y in (2024,2025,2026)),g.gap.std()) for p,g in a.groupby('man')))
