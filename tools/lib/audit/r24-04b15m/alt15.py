# Rules on the same stored balls, no games: the launch and grounder numbers that r11's rule leaves off.   SCR=.. python3 alt15.py ARM-SEED,.. 'NAME:c=..,D=..' ..
import fits15 as F; from fits15 import *
d=ready(sys.argv[1].split(',')).iloc[::2]; P={k:d[k].values.astype(float) for k in 'la0 path depth inn z ev u own lift v'.split()}; la,ev=d.la.values,d.ev.values; M=mlb([2024,2025,2026]); M=M[M.la.notna()&M.ev.notna()&(M.pull.abs()<=48)]; ml,me,mp=M.la.values,M.ev.values,M.pull.clip(-45,45).values
def show(n,l,e,p): g=l<10; b=np.digitize(p,[-30,-10,10,30]); print('%-10s'%n,'launch',' '.join('%5.1f/%-4.1f'%(p[(l>=a)&(l<z)].mean(),p[(l>=a)&(l<z)].std()) for a,z in LB),' | grounders by speed',' '.join('%5.1f'%p[g&(e>=a)&(e<z)].mean() for a,z in EB),'| flies',' '.join('%5.1f'%p[(l>=25)&(l<50)&(e>=a)&(e<z)].mean() for a,z in EB),'| grounders\' mean speed, pushed 30+ .. pulled 30+',' '.join('%3.0f'%e[g&(b==i)].mean() for i in range(5)))
show('MLB',ml,me,mp); f=d.pull.abs().values<=45; show('as played',la[f],ev[f],d.pull.values[f])
for a in sys.argv[2:]:
    n,s=a.split(':'); q=dict(START,L=0,**{}); q.update({k:float(v) for k,v in (x.split('=') for x in s.split(','))}); mu,sg=mean(P,q,(45,45)); p=mu-d.n15.values/d.noise.values*sg; f=abs(p)<=45; show(n,la[f],ev[f],p[f])
