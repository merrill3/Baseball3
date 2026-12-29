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
    at=lambda R:np.take_along_axis(d,np.clip(np.round((R-40)/5),0,38).astype(int)[:,None],1)[:,0]; th=at(np.full(n,120.)); th=np.where(th<-90,dg(o.x,o.y),th); c=np.where(o.inf,o.who-2,dealt(S,th,o.L.values,o.bases.values,seed) if how=='dealt' else fitted(S,th,seed) if how=='fit' else rule(S,th,o.ev.values,o.la.values,o.L.values,how)).astype(int); s=S[np.arange(n),np.clip(c,0,3)]; R=np.hypot(s[:,0],s[:,1]); th=np.where(o.thru,at(R),dg(o.x,o.y)); th=np.where(th<-90,dg(o.x,o.y),th)
    foot=R*np.cos(np.radians(th-dg(s[:,0],s[:,1]))); q=np.where(o.thru,foot,np.hypot(o.x,o.y)); x,y=q*np.sin(np.radians(th)),q*np.cos(np.radians(th))
    if deep: s=s*(1+deep/R)[:,None]
    if err: e=np.radians(th+r.normal(0,err,n)); x,y=q*np.sin(e),q*np.cos(e)
    o=o.assign(pos=c+3,ex=side(s[:,0],s[:,1],x,y),x=x,y=y,sx_=s[:,0],sy_=s[:,1],to=np.hypot(x-s[:,0],y-s[:,1]))[k]
    if exact: o['f']=o.ex; o['g']=dg(o.x,o.y); return cut(o)
    o['cx'],o['cy'],o['csx'],o['csy']=GX(o.x),GY(o.y),GX(o.sx_),GY(o.sy_); u=lambda:r.uniform(-7.5,7.5,len(o)); o['f']=side(o.csx+u(),o.csy+u(),o.cx+u(),o.cy+u()); o['g']=dg(o.cx+u(),o.cy+u()); return cut(o)
_M=None
def their(seed=1,y=(2024,2025,2026)):
    global _M
    if _M is None: _M=mlb(); _M=_M[((_M.hit==0)&(_M.pos_==_M.pos))|((_M.hit==1)&(_M.pos_<7)&(_M.pos_==_M.pos))|_M.thru]
    j=_M[_M.y.isin(y)].copy(); r=np.random.default_rng(seed); u=lambda:r.uniform(-7.5,7.5,len(j)); j['f']=side(j.stx+u(),j.sty+u(),j.tx+u(),j.ty+u()); j['ev'],j['la']=j.mph,j.launch_angle; j['g']=dg(j.tx+u(),j.ty+u()); j['L']=(j.stand=='L')*1; return cut(j)
DIR=[False]
def key(z,sp=SP,ft=FT):
    if DIR[0]: return (z.L.astype(int)*2+state(z.bases))*100000+pd.cut(z.ev,[0,70,80,90,98,140],labels=False,right=False).values*10000+pd.cut(z.la,[-91,-5,1.5,6.5,99],labels=False).values*1000+np.clip((np.asarray(z.g)+51)//3,0,34).astype(int)
    return (z.pos.astype(int)*10000+z.L.astype(int)*5000+pd.cut(z.ev,sp,labels=False,right=False)*60+pd.cut(z.la,[-91,-5,1.5,6.5,99],labels=False)*12+pd.cut(z.f,ft,labels=False)).values
def level(M,O,wt=None,by=None,B=0):   # MLB's shares x (ours through less MLB's), of 1,000 listed low balls; error by games (MLB's) and seasons-of-ours' halves
    km,ko=key(M),key(O); wm=M.w.values if 'w' in M else np.ones(len(M)); K=np.union1d(km,ko); a=np.searchsorted(K,km); b=np.searchsorted(K,ko); n=len(K); tm=M.thru.values*1.; to=O.thru.values*1.
    def one(vm,vo):
        nm,no=np.bincount(a,vm,n),np.bincount(b,vo,n); pm=np.bincount(a,vm*tm,n)/np.maximum(nm,1e-9); po=np.bincount(b,vo*to,n)/np.maximum(no,1e-9); g=(nm>0)&(no>=5); return nm*g/nm[g].sum(),(po-pm)*g,g
    w,d,g=one(wm,np.ones(len(O))); tot=1000*(w*d).sum()
    if not B: return tot,K,w,d
    r=np.random.default_rng(9); gm=pd.factorize(M.game_pk)[0]; E=[]
    for _ in range(B): z=r.poisson(1,gm.max()+1)[gm]; x=one(wm*z,r.poisson(1,len(O))*1.); E.append(1000*(x[0]*x[1]).sum())
    return tot,np.std(E),K,w,d
LMAX=float(OPT.get('LA',7)); SW=[0,70,80,90,98,140]
def cut(z): return z[z.la<LMAX-.5]     # Savant writes whole degrees: under 7 is 6.5 and less in ours, 6 and less in the files
_B=None
def pitchfile():   # every low ball an infielder had or that got through, no bunts, Denver out
    global _B
    if _B is None: b=pd.read_pickle('/root/w/bb.pkl'); b=b[(b.launch_angle<10)&b.launch_angle.notna()&b.mph.notna()&~b.bunt&(b.home_team!='COL')&(b.pos_>=3)&~((b.pos_>=7)&(b.hit==0))]; _B=b
    return _B
def cellw(z): t=(z.pos_>=7).values; return pd.DataFrame(dict(p=np.where(t,7,z.pos_),s=z.stand.values,h=z.hit.values,e=z.err.values,y=z.y.values,v=pd.cut(z.mph,SW,labels=False,right=False).values,l=pd.cut(z.launch_angle,[-91,-5,1,6,7,8,9],labels=False).values,d=np.where(t,np.floor(z.wp.fillna(0).clip(-45,44.9)/15),0)))
def weigh(M):   # each joined pair stands for all its like in the pitch file: what the list leaves out and what the join loses come back
    A=cellw(pitchfile()); m=cellw(M); c=list(A.columns); n=A.groupby(c).size().rename('n').reset_index(); k=m.groupby(c).size().rename('k').reset_index(); w=n.merge(k,on=c); w['w']=w.n/w.k; M=M.copy(); M['w']=m.merge(w[c+['w']],on=c,how='left').w.fillna(1).values; return M
if 'BYDIR' in sys.argv: DIR[0]=True
if __name__=='__main__':
    W=sys.argv[1]; kw=dict(err=float(OPT.get('ERR',0)),deep=float(OPT.get('DEEP',0)))
    if W=='CONTROL':
        f=lambda A,B:np.mean([level(A(s),B(s))[0] for s in (1,2,3)])
        print('1. ours against ours (seeds 631-632 less 633-634): %+.1f of 1,000'%f(lambda s:our(seeds=(633,634),seed=s).assign(game_pk=0),lambda s:our(seeds=(631,632),seed=s+9)))
        o,l=ours()[0],ours('late')[0]; print('2. later start .06 s: through of all low balls %.1f, today\'s %.1f'%(1000*l.thru.mean(),1000*o.thru.mean())); 
        for n,k in (('exact places, true lines',dict(exact=True)),('on squares',{})): print('   %-26s late less today %+.1f'%(n,f(lambda s:our(seed=s,**k),lambda s:our('late',seed=s+9,**k))),'| by infielder 1B 2B 3B SS',' '.join('%+.1f'%np.mean([level((lambda z:z[z.pos==p])(our(seed=s,**k)),(lambda z:z[z.pos==p])(our('late',seed=s+9,**k)))[0] for s in (1,2)]) for p in (3,4,5,6)))
    if W=='CAUSE':   # our own list with Savant's hole in it: hits through left out by launch and speed as MLB's are, then weighed back
        b=pitchfile(); t=b[(b.pos_>=7)]; u=((t.lpos==0)&~t.cand)*1.; g=lambda l,v:pd.cut(l,[-91,-5,1,6,7,8,9],labels=False)*10+pd.cut(v,SW,labels=False,right=False); P=u.groupby(g(t.launch_angle,t.mph)).mean(); SD=(607,608,609,610,631,632,633,634); r=np.random.default_rng(4); out=[]
        for s in (1,2,3):
            a,z=our(seed=s,seeds=SD[:4]).assign(game_pk=0),our(seed=s+9,seeds=SD[4:]); k=g(z.la.round(),z.ev); p=k.map(P).fillna(0).values*z.thru.values; keep=r.random(len(z))>=p; n=k[z.thru].value_counts(); m=k[z.thru&keep].value_counts(); w=np.where(z.thru,k.map(n/m).fillna(1),1.); z=z.assign(w=w); base=level(z.drop(columns='w').assign(game_pk=0),a)[0]; out.append((base,level(z[keep].drop(columns='w').assign(game_pk=0),a)[0],level(z[keep].assign(game_pk=0),a)[0]))
        print('launch under %g: ours less ours, whole %+.1f; with the hole %+.1f; the hole weighed back %+.1f; left out %.1f of 1,000'%(LMAX,*np.mean(out,0),1000*(~keep).mean()))
    if W=='CHARGE':   # ours against ours, the two sides charged by two rules: the truth is 0
        A,B=[x for x in sys.argv[2:] if '=' not in x and x!='BYDIR']; print('  ours charged by %s, less ours charged by %s: %+.1f'%(B,A,np.mean([level(our(how=A,seed=s,seeds=(631,632,633,634)).assign(game_pk=0),our(how=B,seed=s+9,seeds=(631,632,633,634)))[0] for s in (1,2,3)])))
    if W=='ARMS':   # one arm against another: exact places, then squares
        SD=(631,632,633,634); a,b=[x for x in sys.argv[2:] if '=' not in x and x!='BYDIR']
        for n,k in (('exact',dict(exact=True)),('squares',{})): v=[level(our(a,seed=s,seeds=SD,**k).assign(game_pk=lambda z:np.arange(len(z))),our(b,seed=s+9,seeds=SD,**k),B=20 if s==1 else 0)[:2] for s in (1,2,3)]; print('  %s less %s, %s: %+.1f (%.1f) of 1,000'%(b,a,n,np.mean([x[0] for x in v]),v[0][1]))
    if W=='LEVEL':
        print('rule %s, %s'%(RULE,kw)); MS=[weigh(their(s)) for s in (1,2,3)]; ARM=OPT.get('ARM','hbfw'); SD=(607,608,609,610,631,632,633,634) if ARM=='hbfw' else (631,632,633,634); kw['arm']=ARM; O4=[our(seed=s+9,**kw) for s in (1,2,3)]; print('  seeds 631 to 634 alone: %+.1f'%np.mean([level(a,b)[0] for a,b in zip(MS,O4)])); OS=[our(seed=s+9,seeds=SD,**kw) for s in (1,2,3)]; r=level(MS[0],OS[0],B=60); print('LEVEL, all infielders: ours through less MLB\'s, of 1,000 listed low balls: %+.1f (by draw %s; error over balls %.1f)'%(np.mean([level(a,b)[0] for a,b in zip(MS,OS)]),' '.join('%+.1f'%level(a,b)[0] for a,b in zip(MS,OS)),r[1]))
        L=lambda q:np.mean([level(a[q(a)],b)[0] for a,b in zip(MS,OS)]); v=[L(lambda a:a.y==y) for y in (2024,2025,2026)]; print('  by year %s; error over three seasons %.1f'%(' '.join('%+.1f'%x for x in v),np.std(v,ddof=1)/3**.5)); print('launch under %g'%LMAX); print('  unweighed: %+.1f'%np.mean([level(a.drop(columns='w'),b)[0] for a,b in zip(MS,OS)]))
        for p in (5,6,4,3): print('  %s %+.1f of 1,000 of his own (share of the balls %.0f of 100) | by year %s'%(PO[p],np.mean([level(a[a.pos==p],b[b.pos==p])[0] for a,b in zip(MS,OS)]),100*MS[0].w[MS[0].pos==p].sum()/MS[0].w.sum(),' '.join('%+.1f'%np.mean([level(a[(a.pos==p)&(a.y==y)],b[b.pos==p])[0] for a,b in zip(MS,OS)]) for y in (2024,2025,2026))))
    if W=='CELLS':
        MS=[weigh(their(s)) for s in range(1,6)]; OS=[our(seed=s+9,seeds=(607,608,609,610,631,632,633,634),**kw) for s in range(1,6)]; print('through of 100 charged or had, MLB; ours (ours less MLB, error), by feet from his start to the ball\'s line, + toward first. rule',RULE,kw); F=[-60,-25,-20,-15,-10,-5,0,5,10,15,20,25,60]
        for p in (5,6,4,3):
            for a,b in ((0,80),(80,90),(90,98),(98,140)):
                f=lambda z:z[(z.pos==p)&(z.ev>=a)&(z.ev<b)]; g=lambda z,c:[np.nan if len(q)<40 else 100*np.average(q[c],weights=q.w if 'w' in q else None) for q in [z[(z.f>=l)&(z.f<h)] for l,h in zip(F,F[1:])]]
                m,o=np.mean([g(f(z),'thru') for z in MS],0),np.mean([g(f(z),'thru') for z in OS],0); nm=np.histogram(f(MS[0]).f,F)[0]; no=np.histogram(f(OS[0]).f,F)[0]; e=np.sqrt(m*(100-m)/np.maximum(nm,1)+o*(100-o)/np.maximum(no,1)); print('  %s %3d to %3d '%(PO[p],a,b)+' '.join('%3.0f;%3.0f(%+3.0f %2.0f)'%(x,y,y-x,z) if x==x and y==y else '      .      ' for x,y,z in zip(m,o,e)))
