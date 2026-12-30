# 7b2f28 (697), part 3: the same played balls reweighted under another misplay for the pitcher (levers written as BALL.misplay.P); nothing fitted for the game.   python3 -I -W ignore part3.py [t6]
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
print('(* past two errors)'); row('as played')
hits=lambda r:1000*(w0*r*P*H).sum()/(w0*r).sum(); mh=1000*((m.end==1)&m.hit).mean(); f=lambda k:hits(wt(k*OLD))-mh
print('no misplay at all: hits %.1f'%hits(wt(0*OLD)))
if f(0)<0: k=brentq(f,0,1); row('i level x %.2f (hits pinned)'%k,wt(k*OLD))
row('i level x .5',wt(.5*OLD)); g=lambda u:hits(wt(OLD,u))-mh
if g(.05)<0: u=brentq(g,.05,2.1); row('i seconds %.2f (hits pinned)'%u,wt(OLD,u))
TG=[rM(m,(m.end==1)&x(m),HE) for _,x in KI]; G=[P&x(o).values for _,x in KI]
def res(v): r=wt(np.exp(v[0]-v[1]*t)); return [(100*(w0*r*(H+E))[a].sum()/(w0*r)[a].sum()-b[0])/np.hypot(b[1],100*np.sqrt(.16/a.sum())) for a,b in zip(G,TG)]
z=min((least_squares(res,q0) for q0 in ([0,1],[1,2],[-1,.3])),key=lambda z:z.cost); a,b=np.exp(z.x[0]),z.x[1]; rf=wt(a*np.exp(-b*t)); row('ii at %.3f fall %.3f, left %.1f'%(a,b,2*z.cost),rf)
for (n,_),k,x in zip(KI,G,TG): A=lambda r:100*(w0*r*(H+E))[k].sum()/(w0*r)[k].sum(); print('   %-9s hits and errors of 100 had: MLB %.1f (%s; %.1f), as played %.1f, form %.1f | seconds to him 10 50 90 %s'%(n,x[0],' '.join('%.0f'%v for v in x[2]),x[1],A(np.ones(len(o))),A(rf),pct(t[k])))
fe=((m.end==1)&m.err&m.fe).mean()*1000; al=((m.end==1)&m.err).mean()*1000-1000*(w0*P*E).sum()/w0.sum(); cc=1000*(w0*can).sum()/w0.sum(); row('iii err %.3f (MLB fielding errors)'%(fe/cc),err=fe/cc); row('iii err %.3f (all errors)'%(al/cc),err=al/cc)
s=np.ones(len(o)); K=lambda d:d.es*4+d.lb
for x in range(28):
    a=((m.end==1)&(K(m)==x)).mean(); k=P&(K(o)==x).values; b=(w0*k).sum()/w0.sum()
    if b: s[k]=a/b
hs=lambda z:1000*(w0*z*P*H).sum()/w0.sum(); print('iv his balls given back, cell by cell (28): hits %.1f to %.1f'%(hs(np.ones(len(o))),hs(s)))
lg=lambda x:1/(1+np.exp(np.clip(-x/.07,-50,50)));  C=P&(o.kind==2).values&~L
for d in (.1,.2,.3): h=H.copy(); k=C&(H>0); h[k]=(lg(-(o.marg+d))/np.maximum(lg(-o.marg),1e-12)).values[k]; row('v throw %.1f s sooner'%d,h=h,e=E)
