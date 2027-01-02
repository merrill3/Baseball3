import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from lib import *
d=load(); n=len(d['route']); r=d['route']; t=r>0
print('swings',n,'routes',{int(k):int((r==k).sum()) for k in np.unique(r)})
# place port check on touched balls
more=past_of(d['end'],d['out1'])-d['over']; wider=(1+A['wide']*d['end'])*np.exp(-d['meet'])
x,q=place(d['woff'],d['mean'],d['wide'],d['reach'],more,wider,d['usual'],d['aim'],d['lk'],d['csd'])
e=np.abs(x-d['x'])[t]; print('place port: max |x err| %.5f, 99.9th %.6f, share under 1e-4: %.5f'%(np.nanmax(e),np.nanpercentile(e,99.9),(e<1e-4).mean()))
# q uniform among touched?
print('q deciles among touched (uniform would be .1 .2 ..):',np.round(np.percentile(q[t],[10,25,50,75,90]),3))
# does x spread depend on wide among touched? corr |x| with wide, by quartile of wide
w=d['wide'][t]; ax=np.abs(d['x'][t]); qs=np.percentile(w,[25,50,75]); b=np.digitize(w,qs)
print('mean |x| by quartile of wide (all touched):',[round(ax[b==i].mean(),4) for i in range(4)])
# glance chance check
pk=keep(d['x']); g=(r==1); nt=t&np.isfinite(d['x'])
print('glanced share of touched: recorded %.4f  port expectation %.4f'%(g[nt].mean(),(1-pk[nt]).mean()))
# physics check
ph=physics(d,d['x'],d['spot'],d['end'],d['gs'],d['ne'])
ip=r>=3; e=np.abs(ph['ev']-d['ev'])[ip]; print('exit speed port on balls in play/by lines: max err %.4f mph (rounded to .1 in record?) 99th %.4f'%(e.max(),np.percentile(e,99)))
gl=(r==1)|(r==2); e=np.abs(np.maximum(20,ph['mev'])-d['ev'])[gl]; print('glanced/backward foul speed = bare collision: max err %.4f, 99th %.4f'%(np.nanmax(e),np.nanpercentile(e,99)))
bk=np.abs(ph['mla'])>=90; print('backward by port among touched not glanced: %d, recorded route 2: %d'%(int((bk&t&~g).sum()),int((r==2).sum())))
