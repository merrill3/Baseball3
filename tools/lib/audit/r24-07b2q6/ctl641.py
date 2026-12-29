# 7b2q6 part 1: the control (plan.md's gate), our own plays only.   python3 -I -W ignore ctl641.py > out/ctl641.txt      Writes /root/w/H641.pkl, which later parts read.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib641 import *; from multiprocessing import Pool
ARMS=('hbfw','nearR','near','nearD'); SIZE=5500
def key(q): return pd.MultiIndex.from_frame(q[['y','F','ev']])
def job(a): l,m,o,sh,sea=a; return l,full(m,o,0.,sh,sea)
if __name__=='__main__':
    raw=pd.concat([load(a) for a in ARMS],ignore_index=True)
    print('arms differ: outs on him at third, four seasons, '+', '.join('%s %d'%(a,((raw.arm==a)&(raw.choice==3)&(raw.end==0)).sum()) for a in ARMS))
    H=cross(noisy(raw)); H.to_pickle('/root/w/H641.pkl'); X=H[H.occ==2]; V=cross(noisy(raw,nov=True),False); V=V[V.occ==2]; S2=(X.F-X.F8).mean()/4
    print('his lead at contact, ours, 10 50 90: %s | 2 ft is %.3f s'%(np.quantile(X.s0,[.1,.5,.9]).round(1),S2)); print('SECONDS READ LESS TRUE, spread a play (of the true spread) | 640\'s fault put back: no depth, no lead')
    for p,n in enumerate(('pitcher','catcher','first','second','third','short'),1): x,v=X[X.pos==p],V[V.pos==p]; print('  %-8s %6d  %.3f of %.3f | %.3f'%(n,len(x),(x.f-x.F).std(),x.F.std(),(v.f-v.F).std()))
    print('  all            %.3f of %.3f | %.3f'%((X.f-X.F).std(),X.F.std(),(V.f-V.F).std()))
    J=[]; TR={}; R=X[X.arm=='nearR']; r=np.random.default_rng(5)
    for a in ('hbfw','nearR'): m=X[X.arm==a]; TR[a+' as played']=(.12,1); J.append((a+' as played',m,X[~key(X).isin(key(m))],S2,True))
    for nv,tag in ((.1,''),(.7,', never .7')):
        for go,d,j in (('at a rate',-.2,2.5),('by the race',0.,.3)):
            for ak in (.32,.12):
                l='%s, ask %.2f%s'%(go,ak,tag); TR[l]=(ak,nv<.5)
                for k in range(10): m=R.sample(min(SIZE,len(R)),random_state=k).copy(); m['k']=draw(m,(ak,.1,nv,.07,.95,d,d,d,d,d,j),r); J.append((l+' #%d'%k,m,X[~key(X).isin(key(R))],S2 if k==0 else None,k==0))
    with Pool(4) as p: Q=dict(p.map(job,J,1))
    ok=True; print('\nTHE ASK, true and read; its error over the plays, over the seasons; 2 ft nearer, farther; ten draws: mean, spread')
    for l,(a,gate) in TR.items():
        one=l in Q; q=Q[l if one else l+' #0']; t=q['t'][0]; ten=None if one else np.array([Q[l+' #%d'%k]['t'][0] for k in range(10)]); off=(t-a)/q['err']; g=q['err']<=.5 and abs(off)<=2 and (one or abs(ten.mean()-a)<=.05); ok&=bool(g) or not gate
        print('%-34s %.2f %.3f (%.3f %.3f) %+.1f errors | %+.3f %+.3f | %-28s %s%s'%(l,a,t,q['plays'],q['season'],off,q['up'],q['dn'],'' if one else '%.3f %.3f'%(ten.mean(),ten.std(ddof=1)),'pass' if g else 'FAIL','' if gate else ' (beside the gate)')); print('      '+say(q)+' | seasons '+' '.join('%.2f'%v['t'][0] for v in q['by'].values()),flush=True)
    print('THE GATE PASSES' if ok else 'THE GATE FAILS')
