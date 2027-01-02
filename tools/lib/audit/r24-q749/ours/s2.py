import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); P=physics(d); r=d['route']; ok=r>=3
g=(np.round(np.maximum(20,P['ev']),1)-d['ev']); bad=ok&(np.abs(g)>.06)
print('bad n',int(bad.sum()),'by route',[int((bad&(r==k)).sum()) for k in range(3,8)])
print('bad: x<0 share %.3f; gs nan share %.3f; recorded ev==20 share %.3f; my ev<20 %.3f'%((d['x'][bad]<0).mean(),np.isnan(d['gs'][bad]).mean(),(d['ev'][bad]==20).mean(),(P['ev'][bad]<20).mean()))
print('bad gap sign: mine higher share %.3f; pct of gap',np.percentile(g[bad],[1,10,50,90,99]).round(2))
print('bad: sev<mev share %.3f, mev/sev pct'%( (P['sev'][bad]<P['mev'][bad]).mean()),np.percentile((P['mev']/P['sev'])[bad],[1,50,99]).round(3))
print('all ok: mev/sev>1 share %.5f'%((P['mev']/P['sev'])[ok]>1).mean())
print('bad: lossBar>=.9 share %.3f; |x|>.999 share %.3f; dv pct'%((P['hand']+P['tip']>=.9)[bad].mean(),(np.abs(d['x'][bad])>.999).mean()),np.percentile(d['dv'][bad],[1,50,99]).round(1))
print('bad: abs mla pct',np.percentile(np.abs(P['mla'][bad]),[1,50,99]).round(1), 'bs pct',np.percentile(d['bs'][bad],[1,50,99]).round(1))
# among x<0 with gs nan & ok
m=ok&(d['x']<0)&np.isnan(d['gs']); print('on-field, x<0, gs missing: n',int(m.sum()),'of them bad',int((m&bad).sum()))
m=ok&(d['x']>=0); print('on-field x>=0: n',int(m.sum()),'bad',int((m&bad).sum()))
