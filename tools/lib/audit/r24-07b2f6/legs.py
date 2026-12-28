# 7b2f6e (582): 3. depth, MLB's and ours through the same 15 ft cells, and the shift inside bands of depth; 4. what is left for his legs: ours' reach curve with another first step or another price on a foot to the side, or a sooner ball, fitted to MLB's stops at equal seconds (fielders drawn again); 2c. the batter's legs as a clock.   python3 -W ignore legs.py ARM-3 [YEARS=2026] [BOOT=25] [OF=ARM2: read this arm of ours as if it were MLB, the control]
from sec import *; OF=next((a[3:] for a in sys.argv if a[:3]=='OF='),None)
AF={5:(-.1,1.7),4:(0,1.2),6:(0,1.2)}
rd=lambda u,v=27.5,a=20.: np.where(u<=0,0,np.where(u<=v/a,.5*a*u*u,v*v/2/a+v*(u-v/a)))
def R(p,t,r,s,v=27.5): own=rd(t-RC[p]); return 8.4+np.minimum(rd(t-RC[p]-r,v)/s,own if r<=0 else 1e9)   # sideways feet covered in t: glove 4.4, dive 4, and never past his own plain legs (BALL.after)
def fitlegs(m,o,p,s,what,n=NB):
    q=curve(*F(o,s)); r0,s0=AF[p]; f,t,y,w=F(m,s); lo=lost(m).values; run0=R(p,t,r0,s0); st=B(f,t)
    def mk(f,t,y,w,lo):
        def go(x):
            r,k,ph,g=r0,s0,0.,0.
            for c,v in zip(what,x): 
                if c=='r': r=r0+v
                if c=='s': k=s0*np.exp(v)
                if c=='b': ph=v
                if c=='g': g=v
            return nl(B(f+R(p,t,r0,s0)-R(p,t+ph*lo,r,k)+g,t)@q,y,w)
        return go
    fit=lambda f,t,y,w,lo:(lambda z:np.r_[z.x,z.fun])(minimize(mk(f,t,y,w,lo),[.05]*len(what),method='Nelder-Mead',options=dict(xatol=1e-3,fatol=.01)))
    a=fit(f,t,y,w,lo); un,k=np.unique(m.id.values if 'id' in m else np.arange(len(m)) if n else np.zeros(len(m)),return_inverse=True); ix=[np.where(k==i)[0] for i in range(len(un))]; Q=np.random.default_rng(8); bs=[]
    for _ in range(n): i=np.concatenate([ix[j] for j in Q.integers(0,len(un),len(un))]); bs.append(fit(f[i],t[i],y[i],w[i],lo[i]))
    e=np.std(bs,0) if n else a*0; return a,e,mk(f,t,y,w,lo)([0.]*len(what))
lost=lambda d:d.s_-(np.exp(.001524*d.lev)-1)/(.001524*d.ev*1.46667*np.cos(np.radians(d.la)))
if __name__=='__main__':
    O={n:ourj(g) for n,g in G_.items()}; m=mlbj() if not OF else ourj(oursown(OF)); print(YR,'read:',OF or 'MLB')
    if not OF:
        a=pd.read_pickle('/root/w/oaa.pkl'); a=a[a.y.isin(YR)&(a.way!='Back')&a.sx.notna()]; r=np.random.default_rng(1); g=G_['by direction']; print('3. feet from home, 10 25 50 75 90, both on the cells and spread over them | ours exactly')
        for p in (5,6,4):
            for S_ in 'RL': x=a[(a.pos==p)&(a.side==S_)]; o=g[(g.pos==p)&(g.R==(S_=='R'))]; h=lambda X,Y:f5(np.percentile(np.hypot(X+r.uniform(-7.5,7.5,len(X)),Y+r.uniform(-7.5,7.5,len(X))),[10,25,50,75,90])); print('   %s v %s MLB %s | ours %s | %s'%(PN[p],S_,h(x.sx.values+7.,x.sy.values-6.5),h(GX(o.sx_),GY(o.sy_)),f5(np.percentile(o.deep,[10,25,50,75,90]))))
        print('   the shift at equal seconds inside bands of depth, 85 up (error), by direction; nearest')
        for p,s,n in SD:
            r_=[]
            for a_,b_ in ((95,112),(112,126),(126,140),(140,154),(154,175)):
                x,*y=[(lambda d:d[(d.deep>=a_)&(d.deep<b_)])(cut(d,p,s,(85,130))) for d in (m,*O.values())]
                if min(len(x),len(y[0]))<250: r_.append('.'); continue
                u,ue=eq(x,y[0],s); r_.append('%d to %d: %+.1f (%.1f) %+.1f n %d'%(a_,b_,u,ue(),eq(x,y[1],s)[0],len(x)))
            print('   %-9s %s'%(n,' | '.join(r_)))
    print('4. what MLB\'s plays ask of ours, 85 up: first step later by (s); a foot to the side dearer by (of 100); the ball sooner by this share of what it loses on the ground; glove and dive shorter by (ft); worth = misfit taken away')
    for p,s,n in SD:
        for nm,o in O.items():
            x,y=cut(m,p,s,(85,130)),cut(o,p,s,(85,130)); r_=[]
            for w in ('r','s','b','g','rs','rb','rg'):
                v,e,z=fitlegs(x,y,p,s,w,NB if nm=='by direction' else 0); u=dict(r='%+.2f s',s='%+.0f',b='%+.2f',g='%+.1f ft'); r_.append(' & '.join((u[c]%(v[i]*(100 if c=='s' else 1)*(-1 if c=='g' else 1)))+(' (%.2f)'%(e[i]*(100 if c=='s' else 1)) if nm=='by direction' else '') for i,c in enumerate(w))+' worth %.0f'%(z-v[-1]))
            print('   %-9s %-14s %s'%(n,nm,' | '.join(r_)))
    if not OF:
        q=mlbplays(); q=q[~q.thru&(q.on_1b.isna())&q.v.notna()&q.pos.isin([4,5,6])&(q.la>-30)&(q.w>0)&(q.ev<98)&(q.t<3.2)]; q['T']=-90/q.v; ix,iy=q.pd*np.sin(np.radians(q.dp)),q.pd*np.cos(np.radians(q.dp)); q['th']=np.hypot(ix-63.6,iy-63.6)
        def k(d):
            X=np.c_[np.ones(len(d)),-d['T'],d.t,d.th/100,(d.th/100)**2,d.ran/10,d['in']/10,d.R,d.pos==5,d.pos==6]; y=(d.hit==0).values*1.; z=minimize(lambda b:np.sum(np.logaddexp(0,X@b)-y*(X@b)),np.zeros(10),jac=lambda b:X.T@(1/(1+np.exp(-X@b))-y),method='BFGS').x; return -z[2]/z[1],z[1],z[2]
        print('2c. n %d: outs at first against the batter\'s 90 ft and our ball\'s seconds: one second of our ball is worth'%len(q)); 
        for l,d in (('all',q),('launch -30 to -8',q[q.la<-8]),('-8 to 10',q[q.la>=-8]),('met under 2 s',q[q.t<2])):
            un=d.id.unique(); R_=np.random.default_rng(3); by={i:g for i,g in d.groupby('id')}; b=[k(pd.concat([by[i] for i in R_.choice(un,len(un))]))[0] for _ in range(NB)]; print('   %-18s %.2f (%.2f) of the batter\'s own seconds, n %d'%(l,k(d)[0],np.std(b),len(d)))
