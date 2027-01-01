# 7b2f55: chosen after part 1d's first fit: why MLB's outs don't follow the seconds left. Hits of 100 by the seconds left, and each input on hits and outs.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from part1cd import *
p=Out('why1d.txt'); S=pd.read_pickle(W+'s55.pkl'); E=[-9,0,.3,.5,.7,.9,1.1,1.3,1.5,1.7,2,9]
for k,d in S.items():
    b=np.digitize(d.m,E)-1; p(k,'hits of 100 (share of plays) by seconds left <0 .3 .5 .7 .9 1.1 1.3 1.5 1.7 2 up:',' '.join('%.0f(%.1f)'%(100*np.average(d.hit[b==i],weights=d.w[b==i]),100*d.w[b==i].sum()/d.w.sum()) if (b==i).sum()>9 else '-' for i in range(11)))
for q in (4,5,6):
    for e in (0,1,2):
        for k in ('MLB','k75'):
            d=S[k]; d=d[(d.man==q)&(np.digitize(d.ev,[75,95])==e)]; g=lambda c,f: ' / '.join(f%np.average(d[c][h],weights=d.w[h]) for h in (d.hit,~d.hit)); d=d.assign(tt=d.tb if k=='MLB' else d.tbp,mv=np.hypot(d.x-d.ax,d.z-d.az)); p(NM[q],EB[e][0],k,'n hits %d; hits / outs: depth %s, launch %s, mph off bat %s, roll s %s, throw ft %s, batter s %s, left %s, feet gone %s'%(d.hit.sum(),g('r','%.0f'),g('la','%.0f'),g('ev','%.0f'),g('t0','%.2f'),g('d','%.0f'),g('tt','%.2f'),g('m','%.2f'),g('mv','%.0f')))
