import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); P=physics(d); r=d['route']; ok=r>=3
g=np.abs(P['ev']-d['ev'])[ok]; print('on-field raw ev: max gap %.5f mean %.6f'%(g.max(),g.mean()))
g=np.abs(np.clip(P['mla'],-89,89)-d['la'])[ok]; print('on-field raw la: max gap %.5f'%g.max())
# engine's own loss on every ball: 1 - (ev-ne)/top = 1-(1-lossOff)(1-lossBar)slip ; isolate lossBar from the recorded ev: 
eng=1-(d['ev']-d['ne'])/(P['top']*(1-P['lossOff'])*P['slip']); print('engine-implied lossBar vs mine (on field): max abs diff %.6f'%np.abs(eng-P['lossBar'])[ok].max())
print('on-field ev<20 n',int((d['ev'][ok]<20).sum()))
