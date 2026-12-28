# 7b2r4 (561), part 2 (a, b): caught flies only (nothing of the pick-up or the start in them): third to home and second to third fitted together, with one turn for both bases, under two laws of a throw's flight: ours, and a ball slowed by drag (k a foot). What each base then costs beside the other.   python3 -W ignore flight61.py
from fit61 import *
def air(D,arm,k): return (np.exp(k*D)-1)/(k*arm*1.46667)*(1+.00012*D)
def one(a):
    ys,n,law,share=a; q=pd.read_pickle('/root/w9/q.pkl'); D=[]
    for k in ('f3h','f2t'):
        x=q[(q.kind==k)&q.y.isin(ys)&(q.la<=50)].sort_values('id'); fl=thrown(x.D.values,x.arm.values) if law=='ours' else air(x.D.values,x.arm.values,law)
        m0=x.who.map(XF).values+fl+.12-.1-runT(np.full(len(x),90.),x.v.values,np.zeros(len(x)),dict(P0,tau=.74)); r=np.clip((x.ang.values-30)/90,0,1)
        for o in (0,1): g=(x.outs==o).values; d=Data(x[g]); D.append((k,o,d,m0[g],r[g]))
    def cost(p):
        H,T,mh,mt=p[0],p[1],p[2],(p[2] if share else p[3]); S,E3,E4=np.exp(p[4]),np.exp(p[5]),np.exp(p[6])
        if not(.03<S<1.5 and .03<E3<1.5 and .03<E4<1.5): return 1e9
        s=0
        for i,(k,o,d,m0,r) in enumerate(D): d.k=np.clip(((np.clip(m0+(H+mh*r if k=='f3h' else T+mt*r),-5.9,5.9)+6)/.01).astype(int),0,1200); s-=d.ll(curves(0,S,E4 if k=='f3h' else E3,p[7+i],0,.01))
        return s
    z=np.array([.3,0,.4,.3,-1,-1.3,-1.3,.1,0,.3,.4])
    for _ in range(3): z,l=nm(cost,z,700,.12,.01)
    e=[]
    for i in (0,1,2,3): h=.05; a_,b_=z.copy(),z.copy(); a_[i]+=h; b_[i]-=h; c=(cost(a_)+cost(b_)-2*l)/h/h; e.append(1/np.sqrt(max(c,1e-3)))
    return '%-6s flight %-6s turn %s | home %+.2f (%.2f), third %+.2f (%.2f); turn home %.2f (%.2f)%s | luck %.2f, errs at third %.2f at home %.2f | asks home %+.2f %+.2f, third %+.2f %+.2f (none, one out) | ll %.1f'%(n,law,'one ' if share else 'each',z[0],e[0],z[1],e[1],z[2],e[2],'' if share else ', third %.2f (%.2f)'%(z[3],e[3]),*np.exp(z[4:7]),*z[7:],-l)
if __name__=='__main__':
    J=[(ys,n,law,sh) for ys,n in (((2024,2025),'24-25'),((2026,),'2026')) for law,sh in (('ours',True),('ours',False),(.0012,True),(.0015,True),(.0018,True),(.0015,False))]
    with Pool(4) as p:
        for r in p.imap(one,J,1): print(r,flush=True)
