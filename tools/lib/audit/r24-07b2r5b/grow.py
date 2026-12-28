# 7b2r5b: does the seen part grow with how long the ball is out? By seconds till our outfielder has it (a play's mean over the tosses), error held at .23.   python3 -W ignore grow.py > out/grow.txt
from frames import *
for d in (M,N): d['T']=(d.t*d.w).groupby(d.id).transform('sum'); d['cl']=np.where(d.kind=='d1h','double',np.where(d.la<10,'ground','air'))
if __name__=='__main__':
    X={'24-25':M[M.y<2026],'2026':M[M.y==2026],'ours':N}; J=[];K=[]; S0=dict(d=0.,S=.6,U=.3,E=.23,a=0.); B=((0,2.8),(2.8,3.2),(3.2,3.7),(3.7,4.5),(4.5,5.2),(5.2,9))
    for tw in ('under two out','two out'):
        for cl in ('ground','air','double'):
            for lo,hi in B:
                for w,d in X.items():
                    z=d[(d.un2==(tw!='two out'))&(d.cl==cl)&(d['T']>=lo)&(d['T']<hi)]
                    if z.id.nunique()<250: continue
                    x=D2(z); K+=[(tw,cl,lo,hi,w,s) for s in [None]+list(range(6))]; J+=[(x,dict(E=.23,U=.25),.2,s,S0) for s in [None]+list(range(6))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,2)))
    n={k[:5]:j[0].n for k,j in zip(K,J)}; tr={k[:5]:100*j[0].t.mean() for k,j in zip(K,J)}
    for k in dict.fromkeys(k[:4] for k in K): print('%-13s %-6s %.1f to %.1f s: '%k+' | '.join('%s seen %.2f (%.2f), missing less asks %+.2f, tries %.0f [%d]'%(w,R[k+(w,None)][0]['S'],np.std([R[k+(w,s)][0]['S'] for s in range(6)]),R[k+(w,None)][0]['d']-R[k+(w,None)][0]['a'],tr[k+(w,)],n[k+(w,)]) for w in X if k+(w,) in n))
