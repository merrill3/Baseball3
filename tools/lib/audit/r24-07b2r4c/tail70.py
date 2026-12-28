# 7b2r4c (570g): where the skewed delay's points come from; the same without runners who trail another; home held.   python3 -W ignore tail70.py
from feet70 import *
CT={'every fly':None,'third: nobody ahead':lambda x,k:(k!='f2t')|((x.occ.astype(int)&4)==0),'one runner only, both':lambda x,k:(k[0]!='f')|((x.occ.astype(int)&(4 if k=='f2t' else 2))==0)}
def ld(ys,c):
    D=[]
    for k in KS:
        x=QF[(QF.kind==k)&QF.y.isin(ys)&((QF.la<=50) if k[0]=='f' else (QF.two==1)&(QF.full==0))].sort_values('id')
        if CT[c]: x=x[CT[c](x,k)]
        x=x.assign(m=spare(x,PJ)); r=np.clip((x.ang.values-30)/90,0,1)
        for o in ((0,1) if k[0]=='f' else (2,)): g=(x.outs==o).values; D.append((k,o,Data(x[g]),x.m.values[g],r[g]))
    return D
def j3(a):
    y,ys,c,free,hold=a; D=ld(ys,c); z0=Z2.copy()
    if 16 in free: z0[16],z0[17]=.05,1.6
    z,l=fit2(D,free,hold,z0); C=cost2(D,z,True); L=[]
    for (k,o,d,m0,r),cc in zip(D,C):
        h,s,u=(np.bincount(d.inv,d.w*q[d.k],d.n) for q in cc); L.append(np.log(np.clip(np.where(d.t==0,h,np.where(d.o==1,u,s)),1e-7,1)))
    return a,z,l,L,[(k,o,np.bincount(d.inv,d.w*m0,d.n),d.t.copy()) for k,o,d,m0,r in D]
if __name__=='__main__':
    J=[(y,ys,c,f,{}) for y,ys in Y for c in CT for f in ((),(16,17))]+[(y,ys,'every fly',(16,17),{0:h}) for y,ys in Y for h in (0.,.1,.2,.3,.4,.5)]
    R=pool(j3,J); n=2*len(CT)
    for i in range(0,2*n,2):
        a,b=R[i],R[i+1]; print('%s, %s'%(a[0][0],a[0][2])); print('   even ',sy(a[1],a[2])); print('   skew ',sy(b[1],b[2],a[2])); s='   points by cell: '
        for j,(k,o,m,t) in enumerate(b[4]):
            g=b[3][j]-a[3][j]; s+='%s %d out %+.1f; '%(NAME[k],o,g.sum())
            if k=='f2t': s+='(of it, went with the clock .8 s up against him: %+.1f from %d of %d such plays); '%(g[(m<-.8)&(t==1)].sum(),((m<-.8)&(t==1)).sum(),(m<-.8).sum())
        print(s)
    for y,_ in Y: b=[r for r in R[2*n:] if r[0][0]==y]; e=[r for r in R[:2*n] if r[0][0]==y and r[0][2]=='every fly'][0]; print(y,'skew free, home held: '+' | '.join('%+.1f: third %+.2f, gap %+.2f, %.0f of 100 cost %.1f, %+.1f'%(r[1][0],r[1][1],r[1][0]-r[1][1],100*r[1][16],r[1][17],r[2]-e[2]) for r in b))
