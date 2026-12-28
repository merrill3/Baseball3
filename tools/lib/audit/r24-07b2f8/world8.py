# 7b2f8 (631), 1: the made-up world. Truth: today's legs' own plays (one draw of t/v0-M for world A, tracked true; of t/v0-W for world B, written true), re-written MLB's ways, each way tossed again at the same legs.   run.py world8.py MAKE A|B DRAW | READ A|B DRAWS..
import sys,numpy as np,pandas as pd; from scipy.spatial import cKDTree
MK,Z=sys.argv[1],sys.argv[2]; DR=[int(a) for a in sys.argv[3:]]; B_=dict(A=('M','q.f32'),B=('W','qw.f32'))[Z]
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); X0=np.fromfile('/root/w/'+B_[1],'f4').reshape(-1,7); S0=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16); dg=lambda x,y:np.degrees(np.arctan2(x,y))
RT={'A':['X','T','W.5','W1','W1.5','Wshift','Wscat'],'B':['X','T']}[Z]; HT={'A':['h=','h+','hm','hT=','hT+'],'B':['h=','hT=']}[Z]
def truth(d):
    o=np.memmap('/root/w/t/v0-%s.f32'%B_[0],'f4','r').reshape(-1,28); L=[]
    n=len(o)//4   # four parts, each its own balls draw by draw
    o=np.asarray(o[o[:,19]==d][:,[0,1,2,4,5,15,18]]); o=pd.DataFrame(o,columns='i code who x y foul tb'.split()); o['i']=o.i.astype(int); return o[o.foul==0].sort_values('i').reset_index(drop=True)
def shift3():   # 540 part 3, by Savant's direction (alone pairs, 2024-25's odd games): written less tracked for a hit, by side
    h=pd.read_pickle('/root/w/ht.pkl'); k=(h.htr==1)&(q.y<2026)&(q.game_pk%2==1); g=dg(h.hx,h.hy); d=q.p-g; F={}
    for s in (True,False): b=pd.cut(g[k&(q.R==s)],np.arange(-50,51,10)); m=d[k&(q.R==s)].groupby(b.values,observed=False).mean(); F[s]=(np.arange(-45,46,10),m.fillna(0).values)
    return F
def marks(o,rng):   # the mark's borrowed error for each infielder's ball: local mean and scatter (the square's own part out)
    M=q[(q.how==1)&(q.y<2026)&(q.game_pk%2==1)&q.pos.between(3,6)]; s_,c_=np.zeros((2,len(o))); tr=dg(o.x,o.y).values
    for p in (3,4,5,6):
        for s in (True,False):
            for h in (0,1):
                E=M[(M.pos==p)&(M.R==s)&(M.hit==h)]; k=((o.pos==p)&(o.R==s)&(o.hit==h)).values
                if not k.any(): continue
                if Z=='A': d=(E.p-dg(E.cx,E.cy)).values; f=lambda x,y:np.c_[x,y]; A=f(E.cx+rng.uniform(-7,7,len(E)),E.cy+rng.uniform(-7,7,len(E))); T=f(o.cx[k]+rng.uniform(-7,7,k.sum()),o.cy[k]+rng.uniform(-7,7,k.sum()))
                else: d=(E.p-E.q).values; A=np.c_[E.p,E.pos*0]; T=np.c_[tr[k],np.zeros(k.sum())]
                j=cKDTree(A).query(T,k=min(40,len(E)))[1]; loc=d[j].mean(1); pick=d[j[np.arange(len(j)),rng.integers(0,j.shape[1],len(j))]]; e=pick-loc; own=np.degrees(15/12**.5/np.hypot(o.cx[k],o.cy[k])).values if Z=='A' else 0; f=np.sqrt(np.clip(1-(own/e.std())**2,0,1)); s_[k]=loc; c_[k]=e*f
    return s_,c_
def make(d):
    sys.path[:0]=['../r24-07b2a2']; from lib72 import GX,GY
    z=q[q.how.gt(0)&q.pos.between(3,6)]; assert np.allclose(GX(z.cx),z.cx) and np.allclose(GY(z.cy),z.cy),'squares differ'
    o=truth(d); o['pos']=(o.who+1).astype(int); o['hit']=((o.tb>0)&(o.code!=7))*1; o['R']=q.R.values[o.i].astype(bool); o['cx'],o['cy']=GX(o.x),GY(o.y); inf=o.pos.between(3,6).values; pc=o.pos.isin([1,2]).values; th=(o.pos>=7).values; rng=np.random.default_rng(100+d+50*(Z=='B')); g=dg(o.x,o.y).values; g0=X0[o.i.values][:,2]; far=np.hypot(o.x,o.y).values; sp=lambda:dg(o.cx+rng.uniform(-7.5,7.5,len(o)),o.cy+rng.uniform(-7.5,7.5,len(o))).values
    # a hit's own line at the men's depth, for Savant's estimate: where the ball is nearest the asked man (ix, iy) of the toss
    a=np.memmap('/root/w/t/v0-%s.f32'%B_[0],'f4','r').reshape(-1,28); a=np.asarray(a[a[:,19]==d][:,[0,12,13,15]]); a=a[a[:,3]==0]; a=a[np.argsort(a[:,0],kind='stable')]; assert (a[:,0].astype(int)==o.i.values).all(); hx,hy=GX(a[:,1]),GY(a[:,2]); hg=dg(a[:,1],a[:,2]); g0=np.where(th,g,g0)   # 7b2f8's one mend: a hit through is read where our outfielder picked it up, not on the line it was aimed along
    s_,c_=marks(o,rng); F=shift3(); sh=lambda t:np.where(o.R,np.interp(t,*F[True]),np.interp(t,*F[False])); fT=np.where(inf,np.hypot(o.cx,o.cy).clip(90,180),60.); cell=sp()
    def hmark():   # a hit's written place from a like alone pair (2024-25's odd games, side, nearest place): shift and scatter, the square's part out
        E=pd.read_pickle('/root/w/ht.pkl'); k=(E.htr==1)&(q.y<2026)&(q.game_pk%2==1); e_=np.zeros(len(o))
        for s in (True,False):
            z=E[k&(q.R==s)]; d=(q.p[z.index]-dg(z.hx,z.hy)).values; m=th&(o.R==s).values; jt=lambda n:rng.uniform(-7,7,n); j=cKDTree(np.c_[z.hx+jt(len(z)),z.hy+jt(len(z))]).query(np.c_[hx[m]+jt(m.sum()),hy[m]+jt(m.sum())],k=40)[1]; loc=d[j].mean(1); e=d[j[np.arange(len(j)),rng.integers(0,40,len(j))]]-loc; own=np.degrees(15/12**.5/np.hypot(hx[m],hy[m])); e_[m]=loc+e*np.sqrt(np.clip(1-(own/e.std())**2,0,1))
        return e_
    D={}
    if Z=='A':
        fx=np.where(pc,g,0); W=lambda a,b:np.where(inf,g+a*s_+b*c_,g)
        D={'X':(g,far.clip(20,180)),'T':(np.where(inf,cell,g),fT)}; D.update({n:(W(a,b),fT) for n,a,b in (('W.5',.5,.5),('W1',1,1),('W1.5',1.5,1.5),('Wshift',1,0),('Wscat',0,1))})
        H={'h=':(g0,np.full(len(o),200.)),'h+':(g0+sh(g0),np.full(len(o),200.)),'hm':(hg+hmark(),np.full(len(o),200.)),'hT=':(dg(hx+rng.uniform(-7.5,7.5,len(o)),hy+rng.uniform(-7.5,7.5,len(o))),np.hypot(hx,hy).clip(90,180))}; H['hT+']=(H['hT='][0]-sh(H['hT='][0]),H['hT='][1])
    else:
        D={'X':(g,far.clip(20,180)),'T':(np.where(inf,g-s_-c_,g),fT)}; t=dg(hx+rng.uniform(-7.5,7.5,len(o)),hy+rng.uniform(-7.5,7.5,len(o))); H={'h=':(g0,np.full(len(o),200.)),'hT=':(t-sh(t),np.hypot(hx,hy).clip(90,180))}
    P=[];Q=[];K_=[]
    for n,(dd,ff) in D.items(): k=~th; P.append((n,dd[k],ff[k],o.i.values[k]))
    for n,(dd,ff) in H.items(): P.append((n,np.asarray(dd)[th],np.asarray(ff)[th],o.i.values[th]))
    x=[];t=[]
    for m,(n,dd,ff,i) in enumerate(P): r=X0[i].copy(); r[:,2]=dd; r[:,6]=ff; x.append(r); t.append(np.c_[np.full(len(i),m),i])
    t=np.concatenate(t).astype(int); x=np.concatenate(x); z='%s%d'%(Z,d); x.astype('f4').tofile('/root/w/m%s.f32'%z); S0[t[:,1]].tofile('/root/w/stm%s.f32'%z); pd.to_pickle((t,[p[0] for p in P],o,q.y.values),'/root/w/m%s.pkl'%z)
    # does the made-up mark look like MLB's
    pw=D['W1'][0] if Z=='A' else g; qt=D['T'][0]; print('world %s draw %d: plays %d, true through of 1,000 %.1f'%(Z,d,len(o),1000*th.mean()),'| mark less square, infielders\' balls, sd and 10 25 50 75 90: ours %.1f; %s | MLB %.1f; %s'%((pw-qt)[inf].std(),' '.join('%.1f'%v for v in np.percentile((pw-qt)[inf],[10,25,50,75,90])),(z_:=(q.p-q.q)[q.pos.between(3,6)]).std(),' '.join('%.1f'%v for v in np.percentile(z_,[10,25,50,75,90]))))
    m=q.pos.between(3,6); print('   sd by spot and side R L: ours '+' '.join('%.1f/%.1f'%tuple((pw-qt)[(o.pos==p)&(o.R==s)].std() for s in (True,False)) for p in (3,4,5,6))+' | MLB '+' '.join('%.1f/%.1f'%tuple((q.p-q.q)[(q.pos==p)&(q.R==s)].std() for s in (True,False)) for p in (3,4,5,6)),'(1B 2B 3B SS)')
def pieces(d):
    t,N,o,y=pd.read_pickle('/root/w/m%s%d.pkl'%(Z,d)); a=np.fromfile('/root/w/t/v0-m%s%d.f32'%(Z,d),'f4').reshape(-1,28); j=a[:,0].astype(int); w=a[:,2]; R={}
    for m,n in enumerate(N):
        k=t[j,0]==m; i=t[j[k],1]; f=a[k,15]==0; th=f&(w[k]>=6)&(w[k]<=8); R[n]=[(f[(c:=np.isin(y[i],yy))].sum(),th[c].sum(),(~f)[c].sum()) for yy in ((2024,),(2025,),(2026,),(2024,2025,2026))]
    tr=[((c:=np.isin(y[o.i],yy)).sum(),(o.who[c]>=6).sum()) for yy in ((2024,),(2025,),(2026,),(2024,2025,2026))]; return R,tr
if __name__=='__main__':
    if MK=='MAKE': [make(d) for d in DR]; sys.exit()
    P=[pieces(d) for d in DR]; print('world %s, draws %s. Through of 1,000 fair balls: 2024 2025 2026 all | less the truth | of 1,000 put foul'%(Z,DR)); tr=np.array([p[1] for p in P]).sum(0); T0=1000*tr[:,1]/tr[:,0]; print('  THE TRUTH%30s %s'%('',' '.join('%6.1f'%v for v in T0)))
    HN={'A':(('h=','true, as written'),('h+','written off, 540.3'),('hm','written off, shift+scatter'),('hT=','Savant\'s estimate, true'),('hT+','Savant\'s estimate, off')),'B':(('h=','true, as written'),('hT=','Savant\'s estimate, off'))}[Z]
    for n in RT:
        for h,hn in HN:
            v=np.array([np.array(p[0][n])+np.array(p[0][h]) for p in P]); s=v.sum(0); r=1000*s[:,1]/s[:,0]; each=[1000*(u[3,1]/u[3,0])-1000*p[1][3][1]/p[1][3][0] for u,p in zip(v,P)]; print('  %-7s hits %-28s %s | %s | by draw %s | foul %.1f'%(n,hn,' '.join('%6.1f'%x for x in r),' '.join('%+5.1f'%x for x in r-T0),' '.join('%+.1f'%x for x in each),1000*s[3,2]/(s[3,0]+s[3,2])))
