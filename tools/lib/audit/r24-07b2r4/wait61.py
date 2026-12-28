# 7b2r4 (561), part 3: under two out, with the clocks of joint61.py held: what he asks on a ground ball (nothing to wait for) by outs, then the seconds he loses waiting on a ball in the air, by launch and by outs. Two out beside it: there nothing should be left. ours: what our own rule makes him wait there.   python3 -W ignore wait61.py
from fit61 import *
C={'24-25':dict(ys=(2024,2025),H=.44,T=.13,tn=.36,G=.10,L=.68),'2026':dict(ys=(2026,),H=.38,T=-.08,tn=.59,G=.17,L=.71)}; ER={3:.33,4:.17}
B=((-90,10),(10,14),(14,18),(18,22),(22,26),(26,32),(32,40),(40,90))
def one(a):
    y,k=a; c=C[y]; b=TO[k]; P=dict(P0,one=True,ramp=(30.,120.,c['tn']),tau=.74,eff=1.,rel=c['G']+(c['H'] if b==4 else c['T'])); q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind==k)&q.y.isin(c['ys'])&(q.full==0)].sort_values('id').copy(); x['m']=spare(x.assign(two=1),P); x['w0']=x.m-spare(x,P); x['front']=((k=='s2h')&((x.occ&1)==0)&(x.dirr<5))*1
    G=np.arange(-1.,3.01,.05); s='%s, %s (luck %.2f, errs %.2f, not swayed 1 of 100)'%(NAME[k],y,c['L'],ER[b])
    def prof(d,ask):
        L=np.array([d.ll(curves(-g,c['L'],ER[b],ask,0,.01)) for g in G]); i=L.argmax(); z=G[L>L[i]-.5]; return G[i],max(.025,(z[-1]-z[0])/2),d.rate(curves(-G[i],c['L'],ER[b],ask,0,.01))
    for o in (0,1,2):
        z=x[x.outs==o]; g=z[(z.la<10)&(z.front==0)] if k=='s2h' else z[z.la<10]; d=Data(g); A=np.arange(-1.5,2.5,.05); L=np.array([d.ll(curves(0,c['L'],ER[b],a_,0,.01)) for a_ in A]); i=L.argmax(); w=A[L>L[i]-.5]; ask=A[i]; r=d.rate(curves(0,c['L'],ER[b],ask,0,.01))
        s+='\n  %s: on a grounder%s he asks %+.2f (%.2f) s; tried %.0f, out %.1f (that ask gives %.0f, %.1f; %d plays)\n     waits, by launch:'%(('none out','one out','two out')[o],' (not in front of him)' if k=='s2h' else '',ask,max(.025,(w[-1]-w[0])/2),100*d.t.mean(),100*d.o.sum()/d.t.sum(),*r,d.n)
        if k=='s2h':
            f=z[(z.la<10)&(z.front==1)]; d=Data(f); p=prof(d,ask); s+=' in front of him, on the ground: %+.2f (%.2f), ours %.2f, went %.0f, out %.1f (%.1f told), %d |'%(p[0],p[1],np.average(f.w0,weights=f.w),100*d.t.mean(),100*d.o.sum()/d.t.sum(),p[2][1],d.n)
        for lo,hi in B[1:]:
            f=z[z.la.between(lo,hi,inclusive='left')]
            if f.id.nunique()<30: continue
            d=Data(f); p=prof(d,ask); s+=' %d-%d: %+.2f (%.2f), ours %.2f, went %.0f, out %.1f (%.1f), %d |'%(lo,hi,p[0],p[1],np.average(f.w0,weights=f.w),100*d.t.mean(),100*d.o.sum()/max(1,d.t.sum()),p[2][1],d.n)
    return s
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(one,[(y,k) for y in C for k in ('s13','s2h')],1): print(r+'\n',flush=True)
