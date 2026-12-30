# 7b2u9: 614's rows, how often a lever that does nothing passes at other limits (judge662.py's null614, limits opened).   python3 -W ignore null614b.py SAVED.json ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2u4'); from judge662 import *
sd=json.load(open(H+'/../r24-07b2u2/sd614.json')); ro=[n for n in names614() if n not in FREE]; Z=[]
for f in sys.argv[1:]:
    d=load614(f).loc[ro].astype(float)
    for a in {re.sub(r'-\d+$','',c) for c in d.columns}: x=d[[c for c in d.columns if re.sub(r'-\d+$','',c)==a]].values; Z.append((x-x.mean(1,keepdims=True))*(x.shape[1]/(x.shape[1]-1))**.5)
Z=np.hstack(Z); n=Z.shape[1]; s=np.array([sd[r] for r in ro]); rng=np.random.default_rng(662); c=[]
for _ in range(20000): i=rng.permutation(n)[:8]; a,b=Z[:,i[:4]],Z[:,i[4:]]; q=a-b; e=np.maximum.reduce([q.std(1,ddof=1)/2,np.sqrt((a.var(1,ddof=1)+b.var(1,ddof=1))/4),s/2**.5]); z=np.abs(q.mean(1))/e; c.append(((z>2).sum(),(z>3).sum()))
c=np.array(c)
for k3 in (0,1): print('  past three allowed %d; past two allowed 3 to 7: %s'%(k3,' '.join('%.1f'%(100*((c[:,0]<=k)&(c[:,1]<=k3)).mean()) for k in range(3,8))))
