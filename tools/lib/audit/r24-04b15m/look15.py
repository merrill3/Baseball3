# One rule for direction read against MLB, whole spreads side by side.   SCR=.. python3 look15.py SEASONS 'c=9.2,D=2.2,..' | SEASONS as-is
from fit15 import *; from latent15 import cens,pick
def table(d,p,brief=False):
    fair=np.abs(p)<=45; o=d[fair].copy(); o['pull']=p[fair]; M=mlb([2024,2025,2026]); M=M[M.pull.abs()<=48]; M['pull']=M.pull.clip(-45,45)
    L=[('launch',None,'la',LB)]+[(f'{k}, {n}',(a,b),c,B) for k,a,b in KB[:3 if brief else 4] for n,c,B in (('exit speed','ev',EB),('place','inn',IB),('pitch speed','v',VB))]
    q=lambda x:'%6.1f %5.1f |%5.0f%5.0f%5.0f |%5.0f%4.0f'%(x.mean(),x.std(),*np.percentile(x,[10,50,90]),100*(x>15).mean(),100*(x<-15).mean()) if len(x)>99 else 'few'
    for n,k,c,B in L:
        print(n,'  MLB: mean, spread | 10th 50th 90th | % pulled, pushed 15+   | ours')
        for a,b in B: m,w=M[(M[c]>=a)&(M[c]<b)&(True if k is None else (M.la>=k[0])&(M.la<k[1]))],o[(o[c]>=a)&(o[c]<b)&(True if k is None else (o.la>=k[0])&(o.la<k[1]))]; print('  %5s to %-5s'%(a,b),q(m.pull),' | ',q(w.pull),'  %+5.1f'%(w.pull.mean()-m.pull.mean()))
def hardtab(d,p):
    F=target()[2]; f=fouls(hard(d),(np.abs(p)>45).astype(float)); print('90+ mph, -10 to 35 degrees, % fouled:'); 
    for n,s in (('by place',slice(0,5)),('by launch',slice(5,9)),('by exit speed',slice(9,13))): print('  %-14s MLB '%n+' '.join('%5.1f'%(100*x) for x in F[s])+'   ours '+' '.join('%5.1f'%(100*x) for x in f[s]))
def inner(d,p): o=d.copy(); o['fo']=np.abs(p)>45; o['pull']=p; o=pick(o).iloc[::2]; o['d0']=o.depth-30; o['z0']=o.z-2.55; [print('  the whole direction, ours: ',' '.join('%s %+.2f'%z for z in b.items()),'spread %.1f'%np.exp(s[0])) for b,s,_ in (cens(o,['lm','e','v9','inn','z0']),cens(o,['d0','lm','e','v9','inn','z0']))]
if __name__=='__main__':
    d=ready(sys.argv[1].split(',')); 
    if sys.argv[2]=='as-is': p=d.pull.values
    else: q=dict(START,**{k:float(v) for k,v in (x.split('=') for x in sys.argv[2].split(','))}); p=model(d,q)
    b=float(os.environ.get('BRIEF','0'))>0; hardtab(d,p); inner(d,p); table(d,p,b); print('past the lines: %.1f %% of balls met fair (as it is %.1f)'%(100*(np.abs(p)>45).mean(),100*(d.pull.abs()>45).mean()))
