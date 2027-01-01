# 7b2f50 (722): CHOSEN AFTER THE VERDICT WAS SEEN, changes nothing in it. Group A's margin under other draws of the squares' scatter (seed 5 is lib52's, the verdict's).   SEEDS=.. python3 -W ignore draw50.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib50 import *; from itertools import combinations; from multiprocessing import Pool
M=T50('MLB'); N=['J0','J0n','J1','J1n']; gA=M['g']=='A'
def one(a):
    o=O48(a); X=[]
    w=o.wb.values; ys=o.y.values; f=o.man.between(3,6).values
    for sd in range(1,13):
        r=np.random.default_rng(sd); g=np.where(f,dg(np.round(o.x/15)*15+r.uniform(-7.5,7.5,len(o)),np.round((o.z-.5)/15)*15+.5+r.uniform(-7.5,7.5,len(o))),o.g); t={k:T50(a)[k].copy() for k in ('lv','er','sm','yv')}
        for s,t_ in ST:
            i=M['n'].index('hits, %d to %d degrees'%(s,t_)); x=(o.hit&(g>=s)&(g<t_)).values; W_=w.sum(); p=(w*x).sum()/W_; ne=W_**2/(w**2).sum(); v=[(w*x*(ys==y)).sum()/(w*(ys==y)).sum() for y in sorted(set(ys))]; t['lv'][i]=1000*p; t['sm'][i]=1000*np.sqrt(p*(1-p)/ne); t['er'][i]=1000*se(p,ne,v); t['yv'][i]=1000*np.array(v)
        X.append(t)
    return X
num=lambda yv,sm:(((yv.mean(1)-M['lv'])/np.hypot(np.maximum(sm,yv.std(1,ddof=1)/2),M['er']))[gA]**2).mean()
def spread(p,q): y=np.c_[p['yv'],q['yv']]; sm=(p['sm']+q['sm'])/2; return np.sqrt(np.mean([(num(y[:,list(c)],sm)-num(y[:,[i for i in range(8) if i not in c]],sm))**2 for c in combinations(range(8),4) if 0 in c]))
if __name__=='__main__':
    with Pool(4) as P: R=dict(zip(N,P.map(one,N)))
    V=lambda t:(off(t,M)[gA]**2).mean()
    for i in range(12): a,b,c,d=[R[k][i] for k in N]; s=max(spread(a,b),spread(c,d),9.1); print('draw %2d: today %.1f, arm %.1f, spread %.1f, nearer by %.2f spreads; arm past two %d, past four %d'%(i+1,V(a),V(c),s,(V(a)-V(c))/s,(abs(off(c,M)[gA])>2).sum(),(abs(off(c,M)[gA])>4).sum()))
