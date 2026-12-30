# 7b2u12, added after round 1 was read: why the foot between tries didn't move. (1) the foot with the runaway starts left out, both sides one code; (2) on paper, NOT an arm: the jump given MLB's shape (its feet at release, turned into a bend of the normal draw), the level and `after` set again on caught and the tenth.   python3 -W ignore why674.py > out/why674.txt
from lib674 import *; import copy,emu673; from emu673 import mult; from scipy.optimize import least_squares
from concurrent.futures import ProcessPoolExecutor as Pool
rg=lambda k:k.assign(g=pd.factorize(k.g)[0]); M=lists(); X={'MLB':M,'c4':oursT('c4'),'d1':oursT('d1')}
Z=np.sort(M.T2.values); Z=(Z-Z.mean())/Z.std()
def shape(t): return np.interp(norm.cdf(t),(np.arange(len(Z))+.5)/len(Z),Z)
L1=lev4('d1')
def one(a):
    nm,sd,bend=a; c=emu673.chances().copy(); l=copy.deepcopy(L1); l['sd']=sd; r1,r2=l['seen']**.5,(1-l['seen'])**.5
    if bend: t=r1*c.z1+r2*c.z2; c['z2']=(shape(t.values)-r1*c.z1)/r2
    mu=mult(l['when'],c,0); g=c.g.values
    def ev(x): l['level'][0],l['after'][0]=x; e=E0.emu(c,l,1); w=e['g0']*mu; k=pd.DataFrame(dict(g=g,pout=e['pout'],pop=e['pop'],d=e['d'],sp=c.v.values)); return e,w,k,100*(w*e['pout']).sum()/w.sum(),row(k,'pout',w=w)[2]
    q=least_squares(lambda x:[(v:=ev(x))[3]-22.3,v[4]-10.1],[L1['level'][0],L1['after'][0]],bounds=([-.6,.03],[.6,.6]),diff_step=.02,x_scale=[.1,.1],max_nfev=10); e,w,k,o,ten=ev(q.x); rng=np.random.default_rng(674); w=np.clip(w*28900/w.sum(),0,1); f=[]
    for _ in range(20): i=np.flatnonzero(rng.random(len(w))<w); z=rg(k.iloc[i].reset_index(drop=True)); z['T2']=e['T2'][i]; f.append([within(z,'pout')[0],row(z,'pout')[0],within(z.assign(d=z.T2),'pout')[0],z.d.std(),*(np.percentile(z.d,[10,90])-z.d.mean()),100*(z.d-z.d.mean()>=6).mean(),z.T2.std()]+[100*z.pout[(z.d-z.d.mean()>=b-1)&(z.d-z.d.mean()<b+1)].mean() for b in (-4,-2,0,2,4,6)])
    return nm,q.x,o,ten,np.mean(f,0)
if __name__=='__main__':
    for n in (99,10,8,6): print('  the catcher-season foot, N %2d: '%n+' | '.join('%s %.2f (%.2f), tenth %.1f'%(a,*row(rg(k[k.d-k.d.mean()>-n]))[:3]) for a,k in X.items()))
    for n in (99,10,8,6): print('  the foot at release between tries, N %2d: '%n+' | '.join('%s %.2f (%.2f)'%(a,*within(rg(k.assign(d=k.T2)[k.d-k.d.mean()>-n]))) for a,k in X.items()))
    print('MLB, tries more than 10 ft closer than the mean: caught %.1f of 100, right-handers %.0f of 100 (all tries %.0f)'%(100*M.out[(r:=M.d-M.d.mean()<=-10)].mean(),100*(~M.left[r].astype(bool)).mean(),100*(~M.left.astype(bool)).mean()))
    print('the foot between tries (error), tries more than N ft closer to second than the mean left out')
    for n in (99,10,8,6): print('  N %2d: '%n+' | '.join('%s %.2f (%.2f), %.1f of 100 left out'%(a,*within(rg(k[k.d-k.d.mean()>-n])),100*(k.d-k.d.mean()<=-n).mean()) for a,k in X.items()))
    print("on paper: d1's levers, level and after set again (caught 22.3 before the coin, tenth 10.1)")
    with Pool(4) as p:
        for nm,x,o,t,f in p.map(one,[('normal jump, as d1',L1['sd'],0),("MLB's shape, sd as d1",L1['sd'],1),("MLB's shape, sd -10%",L1['sd']*.9,1),("MLB's shape, sd -20%",L1['sd']*.8,1),("MLB's shape, sd -25%",L1['sd']*.75,1)]): print("  %-24s level %+.3f after %.3f | caught %.1f tenth %.1f | foot between tries %.2f, catcher-seasons %.2f, at release %.2f | feet to go sd %.2f, 10th %+.2f, 90th %+.2f, 6 ft behind %.1f; at release sd %.2f | caught -4 to +6 %s"%(nm,*x,o,t,*f[:8],' '.join('%.1f'%v for v in f[8:])))
