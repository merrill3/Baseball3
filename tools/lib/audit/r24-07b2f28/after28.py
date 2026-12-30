# 7b2f28 (697), chosen AFTER rows were seen: his level by launch, and how far the 'middle' leans on MLB's written place.   python3 -I -W ignore after28.py [t6]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib28 import *
m,o=both(*sys.argv[1:]); w0=o.w.values; P=(o.end==1).values; q=P&np.isin(o.kind,(2,3))&(o.drop_p==0).values&(o.hd_p>0).values; L=o.lost_p.values>0; ev=o.ev.values; hd=o.hd_p.values; t=o.pt.values; H=o.hit.values*1.; E=o.err.values*1.
can=P&L&(o.clean>0).values&(o.hit).values   # a misplay that cost the out, scored a hit today
OLD=np.where(ev<60,.126,.868*np.exp(.0327*(ev-90))); c=lambda x:np.minimum(.9,x*hd); p0=c(OLD)
def wt(new,time=2.1): b=c(new); l=o.lost_p.values; r=np.ones(len(o)); r[q&L]=(b/np.maximum(p0,1e-9)*(2.1/time)*np.exp(-l*(1/time-1/2.1)))[q&L]; r[q&~L]=((1-b)/(1-p0))[q&~L]; return r
KI=(('soft chop',lambda d:(d.la<-15)&(d.ev<75)),('hard chop',lambda d:(d.la<-15)&(d.ev>=75)),('soft',lambda d:(d.la>=-15)&(d.ev<85)),('hard',lambda d:(d.la>=-15)&(d.ev>=85)))
def row(n,r=None,h=None,e=None,err=0.):
    r=np.ones(len(o)) if r is None else r; h=H.copy() if h is None else h; e=E.copy() if e is None else e
    if err: h=np.where(can,1-err,h); e=np.where(can,err,e)
    W_=w0*r; f=lambda x,z:rO(o,slice(None),x*P*z,W_*len(o)/len(o)); one=np.ones(len(o)); out=[]
    for nm,x,g in (('hits',h,lambda d:d.hit),('errors',e,lambda d:d.err),('outs',1-h-e,lambda d:~d.hit&~d.err)): b=f(x,one); a=rM(m,slice(None),lambda d:((d.end==1)&g(d))*1.); out.append('%s %.1f %+.1f (%.1f)'%(nm,10*b[0],10*(b[0]-a[0]),10*np.hypot(a[1],b[1])))
    z=[]
    for i in range(7): b=f(h,(o.es==i).values); a=rM(m,slice(None),lambda d:((d.end==1)&d.hit&(d.es==i))*1.); z.append('%+.1f%s'%(10*(b[0]-a[0]),'*' if abs(b[0]-a[0])>2*np.hypot(a[1],b[1]) else ''))
    lost=100*(W_*(P&L)).sum()/(W_*P).sum(); had=1000*(W_*P).sum()/W_.sum(); print('%-34s had %.1f, time lost %.0f of 100 | '%(n,had,lost)+' | '.join(out)+' | hits by speed '+' '.join(z))

r=wt(.5*OLD); la=lambda d,i:d.lb==i; X=lambda q,x,rr=None:rO(o,q,x,w0 if rr is None else w0*rr)
print('hits of 1,000 low balls by launch, less MLB (error): as played | level x .5')
for i in range(4): a=rM(m,slice(None),lambda d:((d.end==1)&d.hit&la(d,i))*1.); print('  %-8s'%LS[i],' | '.join('%+.1f (%.1f)'%(10*(b[0]-a[0]),10*np.hypot(a[1],b[1])) for b in (X(slice(None),H*P*la(o,i).values),X(slice(None),H*P*la(o,i).values,r))))
print('hits and errors of 100 had by launch, under 70 | 70 up: MLB (years; error), ours, ours with no misplay, level that matches MLB (x today); ours caught in the air of 100')
r0=wt(0*OLD)
for i in range(4):
    z=[]
    for hi in (0,1):
        q=P&la(o,i).values&((o.ev>=70).values==hi); a=rM(m,(m.end==1)&la(m,i)&((m.ev>=70)==hi),HE); b=X(q,H+E); n=X(q,H+E,r0); f=lambda k:X(q,H+E,wt(k*OLD))[0]-a[0]; k='%.2f'%brentq(f,0,1) if f(0)*f(1)<0 else 'none under 1'
        z.append('%.0f (%s; %.1f) %.0f (%.1f), %.0f, %s; %.0f'%(a[0],' '.join('%.0f'%v for v in a[2]),a[1],b[0],b[1],n[0],k,X(q,(o.kind.values==5)*1.)[0]))
    print('  %-8s'%LS[i],' | '.join(z))
f7=lambda d:d.ev>=70; print('70 up, hits of 1,000 within this many degrees of the middle, MLB, ours:',' '.join('%d: %.1f %.1f;'%(c,1000*((m.end==1)&m.hit&f7(m)&(m.g.abs()<c)).mean(),1000*(w0*(P&o.hit&f7(o)&(o.g.abs()<c)).values).sum()/w0.sum()) for c in (4,7,12,20,90)))
q=(m.end==1)&m.hit&f7(m); print('MLB 70 up his hits, side 10 50 90 degrees: off him',pct(m.g[q&m.offP],f='%.0f'),'| not',pct(m.g[q&~m.offP],f='%.0f'),'| his outs',pct(m.g[(m.end==1)&~m.hit&~m.err&f7(m)],f='%.0f'),'| ours outs',pct(o.g[P&~o.hit&~o.err&f7(o)],f='%.0f'))
