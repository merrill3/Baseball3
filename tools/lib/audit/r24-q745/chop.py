import numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; m=pd.read_pickle(S+'low.pkl')
q=m[(m.ev<70)&(m.la<=-36)&(m.man>0)&m.x.notna()&(m.e!='home_run')].copy(); q['r']=np.hypot(q.x,q.z); print('chops',len(q),'by man',q.man.value_counts().sort_index().to_dict())
ok=q.man.between(3,6)&(q.pos==q.man)&q.tx.notna(); q['ok']=ok; q['t0']=np.hypot(q.tx,q.ty); q['gap']=q.t0-q.r
print('tracked share of the four\'s: %.3f'%(ok.sum()/q.man.between(3,6).sum()))
se3=lambda v:np.std(v,ddof=1)/3**.5
print('\nGap tracked less mark on chops, by man: mean (count se; years\' spread se) [by year] | sd of gap | share |gap|>30 | median')
for p,g in q[ok].groupby('man'):
    yv=[g.gap[g.y==y].mean() for y in (2024,2025,2026)]
    print(' %d: %+.1f (%.1f; %.1f) [%s] sd %.1f big %.3f median %+.1f n %d'%(p,g.gap.mean(),g.gap.std()/len(g)**.5,se3(yv),' '.join('%+.1f'%v for v in yv),g.gap.std(),(g.gap.abs()>30).mean(),g.gap.median(),len(g)))
print('\nDoes the gap depend on depth? slope of gap on the TRACKED depth and on the MARK depth (ft per 10 ft), per man; and gap by mark-depth thirds')
for p,g in q[ok].groupby('man'):
    a=np.polyfit(g.r,g.gap,1)[0]*10; b=np.polyfit(g.t0,g.gap,1)[0]*10; c=pd.qcut(g.r,3,labels=False); print(' %d: on mark %+.2f, on track %+.2f; by mark thirds %s (mark medians %s)'%(p,a,b,' '.join('%+.1f'%g.gap[c==i].mean() for i in range(3)),' '.join('%.0f'%g.r[c==i].median() for i in range(3))))
print('\nAre the untracked balls of the four like the tracked? mark depth mean: tracked, untracked (se), hit share')
for p,g in q[q.man.between(3,6)].groupby('man'):
    a,b=g[g.ok],g[~g.ok]; print(' %d: tracked %.1f (%.1f) n %d hit %.2f | untracked %.1f (%.1f) n %d hit %.2f'%(p,a.r.mean(),a.r.std()/len(a)**.5,len(a),a.hit.mean(),b.r.mean(),b.r.std()/max(1,len(b))**.5,len(b),b.hit.mean()))
print('  untracked of the four: hits %d of %d; pos named but other man %d'%(q[q.man.between(3,6)&~q.ok].hit.sum(),(q.man.between(3,6)&~q.ok).sum(),(q.man.between(3,6)&q.tx.notna()&(q.pos!=q.man)).sum()))
# gap by launch band
band=lambda la:np.digitize(-la,[50.5,65.5]); sp=lambda ev:np.digitize(ev,[40,50,60]); q['b']=band(q.la); q['s']=sp(q.ev)
print('\nGap by launch band (all four): '+' | '.join('%s %+.1f (%.1f) n %d'%(n,g.gap.mean(),g.gap.std()/len(g)**.5,len(g)) for n,g in q[ok].groupby('b')))
print('share of band\'s balls by man group (P, C, four, outfield): '+' | '.join('%d: %.2f %.2f %.2f %.2f'%(b,(g.man==1).mean(),(g.man==2).mean(),g.man.between(3,6).mean(),(g.man>=7).mean()) for b,g in q.groupby('b')))
q.to_pickle(S+'chops.pkl')
