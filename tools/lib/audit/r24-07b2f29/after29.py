# 7b2f29 (698), chosen AFTER rows were seen: the two launch halves whole; what the level balls' outs are made of; speed bands to two places; balls that got by him.   python3 -I -W ignore after29.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib29 import *
for arm in ('t6','t7'):
    m,o=both29(arm); w=o.w.values; print(arm)
    for i,(n,c) in enumerate(((445,23.8),(466,53.9))):
        q=(o.P&(o.lb==3)&(o.ev>=70)&((o.la>=5)==bool(i))).values; a=rO(o,q,o.air.values,w); print('  %s caught: MLB %.1f, ours %.1f %+.1f (%.1f)'%(('0-5','5-10')[i],c,a[0],a[0]-c,np.hypot(a[1],100*np.sqrt(c/100*(1-c/100)/n))))
    q=(o.P&(o.lb==3)&(o.ev>=70)&(o.air==0)).values; L=(o.lost_p>0).values
    for n,k in (('clean',q&~L),('time lost, before a bounce',q&L&(o.fly9==1).values),('time lost, after one',q&L&(o.fly9==0).values)): print('  uncaught, %s: %.2f of 1,000; outs %.0f of 100'%(n,1000*w[k].sum()/w.sum(),100*w[k&~(o.hit|o.err).values].sum()/max(w[k].sum(),1e-9)))
    print('  hits by speed less MLB:',' '.join('%+.2f'%(1000*(w*(o.P&o.hit&(o.es==i)).values).sum()/w.sum()-10*rM(m,slice(None),lambda d:(d.P&d.hit&(d.es==i))*1.)[0]) for i in range(7)))
    g=((o.lb==3)&(o.ev>=70)&(o.drop_p>0)&~o.P).values; print('  level, got by him first: %.2f of 1,000, hits %.0f of 100; ended with him %.2f'%(1000*w[g].sum()/w.sum(),100*w[g&o.hit.values].sum()/w[g].sum(),1000*w[(o.P&(o.lb==3)&(o.ev>=70)).values].sum()/w.sum()))
