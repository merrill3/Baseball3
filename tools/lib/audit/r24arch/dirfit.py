# What sends the ball where, in MLB: pull direction on the bat's direction, launch, exit speed, place and pitch speed (state.md 505a): python3 dirfit.py
import sys; sys.path.insert(0,__import__('os').path.dirname(__file__))
import direction as D,numpy as np
d=D.load('/root/b3-audit/ruled/pitches-2025-0[5-8]*'); s=np.where(d.stand=='R',-1,1); d['raw']=d.ad; d=d.dropna(subset=['raw','depth'])
for st in 'RL':
    q=d[d.stand==st]; print(st,'raw bat direction with pull r %.2f, with depth r %.2f; mean %.1f'%(np.corrcoef(q.raw,q.pull)[0,1],np.corrcoef(q.raw,q.depth)[0,1],q.raw.mean()))
sg=-1 if np.corrcoef(d.raw,d.pull)[0,1]<0 else 1; d['b']=sg*d.raw; d['lm']=d.launch_angle.clip(-40,60)
def fit(q,c): X=np.c_[np.ones(len(q)),q[c].values]; b,*_=np.linalg.lstsq(X,q.pull,rcond=None); r=q.pull-X@b; return b.round(3),100*(1-r.var()/q.pull.var()),r.std()
d['bl']=d.b*d.lm/30; d['e']=(d.launch_speed-88)/10; d['el']=d.e*d.lm/30; d['v']=d.release_speed-90
for c in (['b'],['lm'],['b','lm'],['b','lm','bl'],['b','lm','bl','e','el'],['lm','e','el','v','inn'],['b','lm','bl','e','el','v','inn'],['depth','lm','e','el','v','inn']): print(c,*fit(d,c))
for lo,hi in ((-90,-20),(-20,0),(0,10),(10,25),(25,35),(35,50),(50,91)):
    q=d[(d.launch_angle>=lo)&(d.launch_angle<hi)]; print(lo,hi,'pull = %.1f + %.2f b'%tuple(np.polyfit(q.b,q.pull,1)[::-1]),'left %.1f of %.1f'%(q.pull.sub(np.polyval(np.polyfit(q.b,q.pull,1),q.b)).std(),q.pull.std()),'b by speed 80-86 and 94+: %.1f %.1f'%(q.b[q.release_speed.between(80,86)].mean(),q.b[q.release_speed>94].mean()))
