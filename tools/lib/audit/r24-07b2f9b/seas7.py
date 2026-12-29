# 7b2f9 (651), part 7: our seasons put on Savant's squares and charged by one rule, cell by cell beside MLB's listed plays.   python3 -I -W ignore seas7.py CONTROL | LEVEL | CELLS     [RULE=feet|angle|clock] [ERR=degrees] [DEEP=feet]
import sys; sys.path.insert(0,'.'); from lib651 import *
OPT=dict(a.split('=') for a in sys.argv if '=' in a); RULE=OPT.get('RULE','feet'); SP=[0,70,80,90,98,140]; FT=[-200,-25,-20,-15,-10,-5,0,5,10,15,20,25,200]
def rule(S,th,ev,la,L,how): 
    if how=='clock': return clock(S,th,ev,la,L)[0].argmax(1)
    A=aside(S,th); return abs(A if how=='feet' else th[:,None]-dg(S[...,0],S[...,1])).argmin(1)
def side(sx,sy,x,y): R=np.hypot(sx,sy); return R*np.sin(np.radians(np.clip(dg(x,y)-dg(sx,sy),-85,85)))
def our(arm='hbfw',how=RULE,exact=False,err=0.,deep=0.,seeds=(631,632,633,634),seed=1,wide=0.):   # one row a ball an infielder had or was charged with
    o,t,d=ours(arm,seeds); r=np.random.default_rng(seed); n=len(o); S=np.stack([np.c_[o['x%d'%p],o['y%d'%p]] for p in (3,4,5,6)],1); k=o.inf.values|o.thru.values
    # a hit's line where it passed the infield: its own direction at the charged man's depth (path at the nearest 5 ft)
    at=lambda R:np.take_along_axis(d,np.clip(np.round((R-40)/5),0,38).astype(int)[:,None],1)[:,0]; th=at(np.full(n,120.)); th=np.where(th<-90,dg(o.x,o.y),th); c=np.where(o.inf,o.who-2,rule(S,th,o.ev.values,o.la.values,o.L.values,how)).astype(int); s=S[np.arange(n),np.clip(c,0,3)]; R=np.hypot(s[:,0],s[:,1]); th=np.where(o.thru,at(R),dg(o.x,o.y)); th=np.where(th<-90,dg(o.x,o.y),th)
    foot=R*np.cos(np.radians(th-dg(s[:,0],s[:,1]))); q=np.where(o.thru,foot,np.hypot(o.x,o.y)); x,y=q*np.sin(np.radians(th)),q*np.cos(np.radians(th))
    if deep: s=s*(1+deep/R)[:,None]
    if err: e=np.radians(th+r.normal(0,err,n)); x,y=q*np.sin(e),q*np.cos(e)
    o=o.assign(pos=c+3,ex=side(s[:,0],s[:,1],x,y),x=x,y=y,sx_=s[:,0],sy_=s[:,1],to=np.hypot(x-s[:,0],y-s[:,1]))[k]
    if exact: o['f']=o.ex; return o
    o['cx'],o['cy'],o['csx'],o['csy']=GX(o.x),GY(o.y),GX(o.sx_),GY(o.sy_); u=lambda:r.uniform(-7.5,7.5,len(o)); o['f']=side(o.csx+u(),o.csy+u(),o.cx+u(),o.cy+u()); return o
_M=None
def their(seed=1,y=(2024,2025,2026)):
    global _M
    if _M is None: _M=mlb(); _M=_M[((_M.hit==0)&(_M.pos_==_M.pos))|((_M.hit==1)&(_M.pos_<7)&(_M.pos_==_M.pos))|_M.thru]
    j=_M[_M.y.isin(y)].copy(); r=np.random.default_rng(seed); u=lambda:r.uniform(-7.5,7.5,len(j)); j['f']=side(j.stx+u(),j.sty+u(),j.tx+u(),j.ty+u()); j['ev'],j['la']=j.mph,j.launch_angle; j['L']=(j.stand=='L')*1; return j
def key(z,sp=SP,ft=FT): return (z.pos.astype(int)*1000+z.L.astype(int)*500+pd.cut(z.ev,sp,labels=False,right=False)*50+(z.la>-5).astype(int)*25+pd.cut(z.f,ft,labels=False)).values
def level(M,O,wt=None,by=None,B=0):   # MLB's shares x (ours through less MLB's), of 1,000 listed low balls; error by games (MLB's) and seasons-of-ours' halves
    km,ko=key(M),key(O); wm=M.w.values if 'w' in M else np.ones(len(M)); K=np.union1d(km,ko); a=np.searchsorted(K,km); b=np.searchsorted(K,ko); n=len(K); tm=M.thru.values*1.; to=O.thru.values*1.
    def one(vm,vo):
        nm,no=np.bincount(a,vm,n),np.bincount(b,vo,n); pm=np.bincount(a,vm*tm,n)/np.maximum(nm,1e-9); po=np.bincount(b,vo*to,n)/np.maximum(no,1e-9); g=(nm>0)&(no>=5); return nm*g/nm[g].sum(),(po-pm)*g,g
    w,d,g=one(wm,np.ones(len(O))); tot=1000*(w*d).sum()
    if not B: return tot,K,w,d
    r=np.random.default_rng(9); gm=pd.factorize(M.game_pk)[0]; E=[]
    for _ in range(B): z=r.poisson(1,gm.max()+1)[gm]; x=one(wm*z,r.poisson(1,len(O))*1.); E.append(1000*(x[0]*x[1]).sum())
    return tot,np.std(E),K,w,d
def weigh(M):   # the join's own lean taken out: each pair stands for its listed like (infielder, side, result, speed, year)
    a=pd.read_pickle('/root/w/oab.pkl'); a=a[a.pos<7]; c=['pos','stand','hit','err','y']; f=lambda z,m:z[c].assign(s=pd.cut(m,[0,60,70,80,90,98,140],right=False,labels=False)); A=f(a,a.mph); g=A.assign(j=a.joined.values).groupby(c+['s']).j.mean().rename('k').reset_index(); M=M.copy(); M['w']=1/f(M,M.mph).merge(g,on=c+['s'],how='left').k.fillna(1).clip(.05,1).values; return M
if __name__=='__main__':
    W=sys.argv[1]; kw=dict(err=float(OPT.get('ERR',0)),deep=float(OPT.get('DEEP',0)))
    if W=='CONTROL':
        f=lambda A,B:np.mean([level(A(s),B(s))[0] for s in (1,2,3)])
        print('1. ours against ours (seeds 631-632 less 633-634): %+.1f of 1,000'%f(lambda s:our(seeds=(633,634),seed=s).assign(game_pk=0),lambda s:our(seeds=(631,632),seed=s+9)))
        o,l=ours()[0],ours('late')[0]; print('2. later start .06 s: through of all low balls %.1f, today\'s %.1f'%(1000*l.thru.mean(),1000*o.thru.mean())); 
        for n,k in (('exact places, true lines',dict(exact=True)),('on squares',{})): print('   %-26s late less today %+.1f'%(n,f(lambda s:our(seed=s,**k),lambda s:our('late',seed=s+9,**k))),'| by infielder 1B 2B 3B SS',' '.join('%+.1f'%np.mean([level((lambda z:z[z.pos==p])(our(seed=s,**k)),(lambda z:z[z.pos==p])(our('late',seed=s+9,**k)))[0] for s in (1,2)]) for p in (3,4,5,6)))
    if W=='LEVEL':
        print('rule %s, %s'%(RULE,kw)); MS=[weigh(their(s)) for s in (1,2,3)]; SD=(607,608,609,610,631,632,633,634); O4=[our(seed=s+9,**kw) for s in (1,2,3)]; print('  seeds 631 to 634 alone: %+.1f'%np.mean([level(a,b)[0] for a,b in zip(MS,O4)])); OS=[our(seed=s+9,seeds=SD,**kw) for s in (1,2,3)]; r=level(MS[0],OS[0],B=60); print('LEVEL, all infielders: ours through less MLB\'s, of 1,000 listed low balls: %+.1f (by draw %s; error over balls %.1f)'%(np.mean([level(a,b)[0] for a,b in zip(MS,OS)]),' '.join('%+.1f'%level(a,b)[0] for a,b in zip(MS,OS)),r[1]))
        L=lambda q:np.mean([level(a[q(a)],b)[0] for a,b in zip(MS,OS)]); v=[L(lambda a:a.y==y) for y in (2024,2025,2026)]; print('  by year %s; error over three seasons %.1f'%(' '.join('%+.1f'%x for x in v),np.std(v,ddof=1)/3**.5)); print('  unweighed for the join: %+.1f'%np.mean([level(a.drop(columns='w'),b)[0] for a,b in zip(MS,OS)]))
        for p in (5,6,4,3): print('  %s %+.1f of 1,000 of his own (share of the balls %.0f of 100) | by year %s'%(PO[p],np.mean([level(a[a.pos==p],b[b.pos==p])[0] for a,b in zip(MS,OS)]),100*MS[0].w[MS[0].pos==p].sum()/MS[0].w.sum(),' '.join('%+.1f'%np.mean([level(a[(a.pos==p)&(a.y==y)],b[b.pos==p])[0] for a,b in zip(MS,OS)]) for y in (2024,2025,2026))))
    if W=='CELLS':
        MS=[weigh(their(s)) for s in range(1,6)]; OS=[our(seed=s+9,seeds=(607,608,609,610,631,632,633,634),**kw) for s in range(1,6)]; print('through of 100 charged or had, MLB; ours (ours less MLB, error), by feet from his start to the ball\'s line, + toward first. rule',RULE,kw); F=[-60,-25,-20,-15,-10,-5,0,5,10,15,20,25,60]
        for p in (5,6,4,3):
            for a,b in ((0,80),(80,90),(90,98),(98,140)):
                f=lambda z:z[(z.pos==p)&(z.ev>=a)&(z.ev<b)]; g=lambda z,c:[np.nan if len(q)<40 else 100*np.average(q[c],weights=q.w if 'w' in q else None) for q in [z[(z.f>=l)&(z.f<h)] for l,h in zip(F,F[1:])]]
                m,o=np.mean([g(f(z),'thru') for z in MS],0),np.mean([g(f(z),'thru') for z in OS],0); nm=np.histogram(f(MS[0]).f,F)[0]; no=np.histogram(f(OS[0]).f,F)[0]; e=np.sqrt(m*(100-m)/np.maximum(nm,1)+o*(100-o)/np.maximum(no,1)); print('  %s %3d to %3d '%(PO[p],a,b)+' '.join('%3.0f;%3.0f(%+3.0f %2.0f)'%(x,y,y-x,z) if x==x and y==y else '      .      ' for x,y,z in zip(m,o,e)))
