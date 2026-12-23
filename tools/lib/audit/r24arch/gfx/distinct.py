import sys; sys.path.insert(0,'player'); sys.argv=['x','none']
import numpy as np, importlib.util
s=open('player/motion.py').read().split("if __name__")[0]; g={'__file__':'player/motion.py'}; exec(s,g)
W={}; exec(open('player/players.py').read(),dict(g,WHO=W)) if 'WHO.update' in open('player/players.py').read() else None
names=list(W); print(names)
for mv,ts in (('swing',[-.6,-.3,-.1,0,.1,.3]),('pitch',[-1.4,-.8,-.4,-.145,0,.2])):
    fn=g['MOVES'][mv][0]
    for t in ts:
        P=[]
        for n in names:
            J=fn(t,**W[n].get(mv,{})); P.append(np.concatenate([J[k]-J['pc'] for k in ('head','elbF','elbB','handF','handB','kneeF','kneeB','ankF','ankB')]))
        P=np.array(P); d=[np.linalg.norm((P[i]-P[j]).reshape(-1,3),axis=1).mean() for i in range(len(P)) for j in range(i)]
        print(mv,t,'mean joint difference between players, in: %.1f (most %.1f)'%(np.mean(d),max(d)))
