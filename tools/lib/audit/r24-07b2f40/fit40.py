# 7b2f40 (709): the paper: t13 replayed at its own levers (the check), then the three forms of the bar with the tag and the relay's seconds, all fitted together to the five pinned rows.   python3 -I -W ignore fit40.py ARM
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib40 import *; from scipy.optimize import minimize
A=sys.argv[1]; proof([A]); M=hisM(); O=hisO(our40(A)); O=O[O.mA.notna()]; print('balls MLB %d, ours %d'%(len(M),len(O)))
if A=='t13':
    P=paper(O); print('THE CHECK at t13: of 100, played, paper, counting error'); Q=dict(go=O.chz==2,himself=O.k==0,feed=O.k==1,one=O.k==2,two=O.k==3)
    for k in Q: print('  %-8s %5.1f %5.1f (%.1f)'%(k,100*Q[k].mean(),100*P[k].mean(),sh(O,Q[k])[1]))
pm=pins(M); T=np.array([p[0] for p in pm]); eo=np.array([x for x in [5]]) 
n=np.array([((O.d1>=a)&(O.d1<b)).sum() for a,b in BD]+[.35*len(O),.5*len(O)]); E=np.hypot([p[1] for p in pm],np.sqrt(T*(100-T)/n)); print('pins',np.round(T,1),'errors',np.round(E,1))
F={'flat':(None,0),'throw feet':('D2',1),'own bag':('D1',1)}
def go(by,k,x): return paper(O,at=x[0],per=x[3] if k else 0,by=by,tag=x[1],late=x[2],choose=True)
R=[]
for nm_,(by,k) in F.items():
    f=lambda x:(((rows5(O,go(by,k,x))-T)/E)**2).sum()+(1e3*min(0,x[2])**2+1e3*min(0,x[1])**2)
    best=None
    for s in ([.7,.3,.1],[.5,.1,.2],[.9,.5,.05]):
        for b in (([0],) if not k else ([0.],[.1],[-.1])):
            s0=s+(b if k else []); s0=list(s0); 
            if k and by=='D2': s0[0]-=b[0]*8
            r=minimize(f,s0,method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-3,maxiter=500)); best=r if best is None or r.fun<best.fun else best
    x=best.x; P=go(by,k,x); R.append((best.fun+2*len(x),nm_,x)); print('%-10s misfit %.2f, with 2 a number %.2f | at %.4f tag %.4f late %.4f%s'%(nm_,best.fun,best.fun+2*len(x),x[0],x[1],x[2],' per10 %.4f'%x[3] if k else ''),'| rows',np.round(rows5(O,P),1))
    print('    unfitted: himself %.1f feed %.1f one %.1f two %.1f hts %.1f, double plays %.1f; second first by speed'%tuple(100*P[c].mean() for c in ('himself','feed','one','two','hts'))[:0] if 0 else '    unfitted: '+', '.join('%s %.1f'%(c,100*P[c].mean()) for c in ('himself','feed','one','two','hts'))+', double plays %.1f'%(100*(P['two']+P['hts']).mean())+'; second first by speed '+' '.join('%.0f/%.0f'%(100*(P['one']+P['two'])[((O.ev>=a)&(O.ev<b)).values].mean(),100*G2(M)[(M.ev>=a)&(M.ev<b)].mean()) for a,b in EV3)+'; second too, by speed '+' '.join('%.0f'%(100*P['hts'][q].sum()/(P['hts']+P['himself'])[q].sum()) for q in (((O.ev>=a)&(O.ev<b)).values for a,b in EV3)))
S=paper(O); print('today: double plays on paper %.1f'%(100*(S['two']).mean()))
