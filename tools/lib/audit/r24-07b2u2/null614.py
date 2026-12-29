# 7b2u2: how often a lever that does nothing passes the check on 614's 37 rows, by the error it is judged with, on build seasons only; and the steadier error, a row a line -> sd614.json.   python3 -I -W ignore null614.py SAVED.json ..  > out/null614.txt
#   650b's error of a row is four pairs' own scatter and nothing else, though its header says "or the counting of the two together, the larger"; three degrees of freedom throw rows past three errors by luck. The steadier: one season's scatter over all the build seasons, each less its arm's mean.
import sys,re,json,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); g={}
gs=open(H+'/../r24-07b2q2/gates.py').read(); exec('import numpy as np,pandas as pd\n'+re.search(r'(?ms)^u=lambda.*?(?=^def t\()',gs).group(0),g); exec(re.search(r'(?m)^rows=.*$',open(H+'/../r24-07b2y2/g11.py').read()).group(0),g)
d=pd.concat([pd.read_json(f).add_suffix('/%d'%i) for i,f in enumerate(sys.argv[1:])],axis=1)
for i in (1,2): d.loc['K%d share'%i]=100*d.loc['K%d out'%i].astype(float)/d.loc['K%d tried'%i].astype(float)
rows=[n for n,_ in g['rows'] if n not in ('all: runner only','errors')]; own=['first out at third, on 12','first out at third, on 123','first out at home, on 123','on 12: double plays','on 123: double plays','on 1: double plays','infield']
X=d.loc[rows].astype(float); arm=[re.sub(r'-\d+/','/',c) for c in X.columns]; Y=X.copy(); k=len(set(arm))
for a in set(arm): c=[x for x,b in zip(X.columns,arm) if b==a]; Y[c]=X[c].sub(X[c].mean(axis=1),axis=0)
n=Y.shape[1]; sd=np.sqrt((Y**2).sum(axis=1)/(n-k)); json.dump({r:round(float(v),4) for r,v in sd.items()},open(H+'/sd614.json','w'),indent=0)
Z=Y.values*np.sqrt(4/3); rng=np.random.default_rng(659); own_i=[rows.index(r) for r in own]; c={'as 650b':[0]*5,'steadier':[0]*5}; N=20000
for _ in range(N):
    i=rng.permutation(n)[:8]; a,b=Z[:,i[:4]],Z[:,i[4:]]; q=a-b; e=np.maximum(q.std(1,ddof=1)/2,np.sqrt((a.var(1,ddof=1)+b.var(1,ddof=1))/4)); m=np.abs(q.mean(1))
    for l,f in (('as 650b',e),('steadier',np.maximum(e,sd.values/2**.5))): z=m/f; t=(z>2).sum(),(z>3).sum(),(z[own_i]>2).sum(); u=c[l]; u[0]+=t[0]>4; u[1]+=t[1]>0; u[2]+=t[2]>0; u[3]+=t[0]<=4 and not t[1] and not t[2]; u[4]+=t[0]
print('%d build seasons, %d arms, %d rows; %d drawn fours against fours, the lever doing nothing'%(n,k,len(rows),N))
for l,u in c.items(): print('  error %-9s: more than four past two %.1f%%, any past three %.1f%%, any of the choice\'s own past two %.1f%%; ALL PASS %.1f%%; rows past two on average %.2f'%(l,*[100*x/N for x in u[:4]],u[4]/N))
