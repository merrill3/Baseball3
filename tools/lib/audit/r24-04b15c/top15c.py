# SWING.sprayTop set on MLB 2025's direction of fair balls by launch, launch under 0 (the architect's table in the brief): average and 10 25 50 75 90th, degrees to the pull side.   SCR=.. PIT=.. python3 top15c.py ARM:901-902 ITS_SPRAYTOP [CHECK_ARM:901-902 ITS_SPRAYTOP]
#   The arm's own balls that the fair chance kept, turned again with another value; past the lines by the arm's own share in play at each direction and launch.
import sys,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b18b',H+'/../r24-04b19']
import holes; from lib19 import ours,PIT; B=[-91,-40,-20,-10,0]; P=[10,25,50,75,90]
def wq(x,w): i=np.argsort(x); c=np.cumsum(w[i]); return np.interp(np.array(P)/100*c[-1],c,x[i])
def tab(la,p,w): return np.array([[np.average(p[k],weights=w[k]),*wq(p[k],w[k])] for a,b in zip(B,B[1:]) for k in [(la>=a)&(la<b)]]),np.array([w[(la>=a)&(la<b)].sum() for a,b in zip(B,B[1:])])
def bip(a): _,f,_=holes.load('+'+a); f=f[f.la<0]; return tab(f.la.values,f.pull.values,np.ones(len(f)))
def balls(a):
    n,r=a.split(':'); u,v=map(int,r.split('-')); L=[]
    for s in range(u,v+1): w=np.fromfile(f'{PIT}/{n}-{s}.s15','<f4').reshape(-1,20); d=ours(n,[s]).iloc[w[:,0].astype(int)]; L.append(pd.DataFrame(dict(la=w[:,11],lift=w[:,10],pull=-w[:,19],ip=d.inplay.values)))
    return pd.concat(L)
m,_=holes.mlb(); m=m[(m.la<0)&(m.pull.abs()<60)]; M,N=tab(m.la.values,m.pull.values,np.ones(len(m)))
def main(a,st):
    d=balls(a); d=d[d.la<0]; E=np.arange(0,71,2.5); ab=lambda p:np.clip(np.digitize(abs(p),E)-1,0,len(E)-1); lb=np.digitize(d.la,[-40,-20,-10]); G=np.array([np.bincount(ab(d.pull.values)[lb==i],d.ip.values[lb==i],minlength=len(E))/np.maximum(1,np.bincount(ab(d.pull.values)[lb==i],minlength=len(E))) for i in range(4)])
    def at(x): p=d.pull.values-(x-st)*np.clip(d.lift.values+1,-20.4,0); return tab(d.la.values,p,G[lb,ab(p)]+1e-9)
    return at
cost=lambda t:np.average(abs(t-M).mean(1),weights=N); show=lambda n,t:print('%-22s'%n+' | '.join('%5.1f (%s)'%(r[0],' '.join('%.0f'%v for v in r[1:])) for r in t)+' | gap %.2f'%cost(t))
at=main(sys.argv[1],float(sys.argv[2])); print('launch under -40 | -40 to -20 | -20 to -10 | -10 to 0'); show('MLB 2025',M); show(sys.argv[1]+' played',bip(sys.argv[1])[0]); show('  by this method',at(float(sys.argv[2]))[0])
if len(sys.argv)>3: show(sys.argv[3]+' played',bip(sys.argv[3])[0]); show('  told from the first',at(float(sys.argv[4]))[0])
for x in np.arange(0,1.61,.1): print('%.1f  gap %.2f'%(x,cost(at(x)[0])),' share of topped balls in play %.3f'%0 if 0 else '')
g=np.arange(0,1.61,.02); c=[cost(at(x)[0]) for x in g]; b=g[int(np.argmin(c))]; show('best, %.2f'%b,at(b)[0]); show('1.28',at(1.28)[0]); print('within .1 degrees of the best:',[round(float(x),2) for x,y in zip(g,c) if y<min(c)+.1][::max(1,1)])
