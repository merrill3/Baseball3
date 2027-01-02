# (e) exit speed: mean and 25/50/75/90th by depth step, both systems; ours raw and reweighted to MLB's (bat speed, pitch speed) cells in the step
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); AT=(26.5,33.5,39.5); QS=[25,50,75,90]
def wq(x,w):
    i=np.argsort(x); x,w=x[i],w[i]; c=(np.cumsum(w)-.5*w)/w.sum(); return np.r_[(x*w).sum()/w.sum(),np.interp(np.array(QS)/100,c,x)]
def block(q,s,cen):
    z=q[(q.side==s)&(np.abs(q.dep-cen)<1.5)]; return z.ev.values,z.g.values,z.c.values
def contrast(q,s,a,b,G,ref=None,draws=0,seed=2):
    (xa,ga,ca),(xb,gb,cb)=block(q,s,a),block(q,s,b)
    def wts(c,rc): 
        if rc is None: return np.ones(len(c))
        n=np.bincount(c,minlength=NC).astype(float); return (rc/np.maximum(n,1))[c]
    ra,rb=(None,None) if ref is None else ref; wa,wb=wts(ca,ra),wts(cb,rb)
    f=lambda u:wq(xa,wa*u[ga])-wq(xb,wb*u[gb]); v=f(np.ones(G)); lv=wq(xa,wa)
    if draws: r=np.random.default_rng(seed); e=np.std([f(np.bincount(r.integers(0,G,G),minlength=G).astype(float)+1e-9) for _ in range(draws)],0)
    else: e=np.std([wq(xa[ga==i],wa[ga==i])-wq(xb[gb==i],wb[gb==i]) for i in range(G)],0,ddof=1)/np.sqrt(G)
    return v,e,lv
Gm=int(m.g.max())+1; f5=lambda v,e:' '.join('%5.1f (%.1f)'%x for x in zip(v,e))
print('exit speed lost going from the reference step to another: mean, 25th, 50th, 75th, 90th (mph; positive = slower away from the reference)')
for s,others in ((2,(-12,-6,6)),(1,(-12,-6,6,12)),(0,(-12,-6,6,12))):
    for dx in others:
        a,b=AT[s],AT[s]+dx; cm=lambda cen:np.bincount(block(m,s,cen)[2],minlength=NC).astype(float)
        vm,em,lm=contrast(m,s,a,b,Gm,draws=100); vo,eo,lo=contrast(o,s,a,b,4); vr,er,lr=contrast(o,s,a,b,4,ref=(cm(a),cm(b)))
        print('%-8s %4.1f -> %4.1f  MLB            %s | level at ref %s'%(SN[s],a,b,f5(vm,em),' '.join('%.1f'%x for x in lm)))
        print('                       ours raw       %s | level at ref %s'%(f5(vo,eo),' '.join('%.1f'%x for x in lo)))
        print('                       ours, MLB cells %s | level at ref %s'%(f5(vr,er),' '.join('%.1f'%x for x in lr)))
# other thresholds: share 90 up, 100 up, 105 up, and share under 70, at the inside contrast 39.5 -> 27.5 and middle 33.5 -> 39.5, ours reweighted to MLB's cells in the step
for s,dx in ((2,-12),(1,6),(1,12)):
    a,b=AT[s],AT[s]+dx; out=[]
    for n,q in (('MLB',m),('ours',o)):
        (xa,ga,ca),(xb,gb,cb)=block(q,s,a),block(q,s,b)
        if n=='ours':
            wa=(np.bincount(block(m,s,a)[2],minlength=NC)/np.maximum(np.bincount(ca,minlength=NC),1))[ca]; wb=(np.bincount(block(m,s,b)[2],minlength=NC)/np.maximum(np.bincount(cb,minlength=NC),1))[cb]
        else: wa,wb=np.ones(len(xa)),np.ones(len(xb))
        out.append(n+' '+' '.join('%s %.1f->%.1f'%(t,100*np.average(fn(xa),weights=wa),100*np.average(fn(xb),weights=wb)) for t,fn in (('under 70',lambda x:x<70),('90 up',lambda x:x>=90),('95 up',lambda x:x>=95),('100 up',lambda x:x>=100),('105 up',lambda x:x>=105))))
    print('%-8s %.1f -> %.1f shares of 100 (ours on MLB cells): %s'%(SN[s],a,b,' | '.join(out)))
