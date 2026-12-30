# 7b2u7: worked out, NOT an arm and no input: outs by thirds of speed on second were the battery's answer (STEAL.adapt, .8) smaller; level refitted each time.   python3 -W ignore adapt669.py DIR ARM SEED ..
import sys; from emu669 import *; from scipy.optimize import brentq
D,arm=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; l=lev(arm); c,t=load(D,arm,S); t=t[t.base==1]; c=c[c.base==1].reset_index(drop=True)
m=tab('run','2B'); m['n']=m.n_sb+m.n_cs; q=m[(m.n>0)&m.T1.notna()&m.TG.notna()]; print('lead on tries: MLB %.2f ft, ours %.2f; pitch\'s flight, ours %.3f s; speed MLB (runners of the catchers\' table) 28.36, ours %.2f'%(np.average(q.T1,weights=q.n),t.lead.mean(),t.fl.mean(),t.v.mean())); print(' adapt | level | caught by thirds of speed (MLB 24.3 21.2 18.9, errors .8 .8 .7) | tenth, slow less fast gain, runners\' spread not worked')
for a in (.8,.7,.6,.5):
    l['adapt']=a; o={}
    def f(x): l['level'][0]=x; e=emu(c,l,1); w=e['g0']*mult(l['when'],c,0); w=np.minimum(w,1); o['k']=e,w; return 100*wm(e['pout'],w)-22.1
    x=brentq(f,-.2,.5,xtol=2e-3); f(x); e,w=o['k']; r=erows(c,e,w,1); i=np.argsort(c.v.values); u=np.cumsum(w[i])/w.sum(); th=np.empty(len(c),int); th[i]=np.minimum((u*3).astype(int),2); print(' %.1f | %+.3f | %s | %.1f %+.2f | tries by thirds of the same men\'s speed as now'%(a,x,' '.join('%.1f'%(100*wm(e['pout'][th==k],w[th==k])) for k in range(3)),r['tenth'],r['slow']))
