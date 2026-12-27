# 7b2a: outs per 100 low balls by how far they pass the nearest of the second baseman and shortstop's average spots (BALL.spots, nobody on), in feet at the fielder's depth; MLB's by year, and every arm at MLB's speeds. Balls nearer a corner infielder are left out.   python3 reach7.py NAME=GLOB ..
from outs7 import *
import outs7,json
S={'L':dict(b2=(148,19.59),ss=(152.9,-4.72),b1=(124.6,37.89),b3=(124,-24.12)),'R':dict(b2=(153,10),ss=(148.2,-18.51),b1=(113.6,29.62),b3=(122.1,-36.63))}
X=[0,5,10,15,20,25,30,35,50]; LB=[(-10,-3),(-3,0),(0,3),(3,6),(6,10)]
def far(d):
    k=[]
    for s in 'RL':
        q=d[d.stand==s].copy(); m={n:np.abs(r*np.sin(np.radians(q.p-a))) for n,(r,a) in S[s].items()}; q['mid']=np.minimum(m['b2'],m['ss']); q['two']=m['b2']<m['ss']; q['side']=np.where(q.two,np.sign(q.p-S[s]['b2'][1]),np.sign(q.p-S[s]['ss'][1])); q['near']=q.mid<=np.minimum(m['b1'],m['b3']); k.append(q)
    return pd.concat(k)
if __name__=='__main__':
    outs7.lo,outs7.hi=-10,10; R={}
    G=dict(MLB24='2024',MLB25='2025',MLB26='2026'); A=[(n,'/root/b3-audit/ruled/pitches-%s-*'%y) for n,y in G.items()]+[tuple(x.split('=')) for x in sys.argv[1:]]
    def two(p): pass
    with Pool(4) as P:
        for n,v in A: R[n]=far(pd.concat(P.map(one,[q for w in v.split(',') for q in sorted(glob.glob(w))])))
    M=pd.concat([R[n] for n in G]); R={'MLB':M,**R}
    for lo,hi in LB+[(-10,10)]:
        print('\nlaunch %g to %g: outs per 100 by feet from the nearer of the two, from '%(lo,hi)+' '.join('%5d'%x for x in X[:-1])+'    all | balls'); W=None
        for n,d in R.items():
            q=d[(d.launch_angle>=lo)&(d.launch_angle<hi)&d.near].copy(); q['c']=pd.cut(q.mid,X,labels=False,include_lowest=True); q['e']=pd.cut(q.launch_speed,[80,90,98,130],labels=False); W=q.groupby('e').size()/len(q) if W is None else W; C=q.groupby('c').size()/len(q) if n=='MLB' else C
            h=((q.groupby(['c','e']).out.mean()*W).groupby(level=0).sum()*100).reindex(range(len(X)-1)); print('%-62s'%n+' '.join('%5.1f'%x for x in h)+'  %5.1f | %d'%((h*C).sum(),len(q)))
