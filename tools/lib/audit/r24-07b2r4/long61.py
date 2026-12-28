# 7b2r4 (561): the doubles off the wall by the length of the throw: does what is missing at third and home grow with the throw (a relay, the flight), or is it one size (a turn at a base)?   python3 -W ignore long61.py
from fit61 import *; from bat61 import C,ER
def one(a):
    y,k=a; c=C[y]; b=TO[k]; P=dict(P0,one=True,ramp=(30.,120.,c['tn']),tau=.74,eff=1.,turn=.25,rel=c['G']+{2:0.,3:c['T'],4:c['H']}[b]); q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind==k)&q.y.isin(c['ys'])&(q.full==0)&~((q.kind=='d1h')&(q.outs<2)&(q.la>=10))].sort_values('id').copy()
    x=x[(x.wall*x.w).groupby(x.id).transform('sum')>.8]; x['m']=spare(x,P); D=(x.D*x.w).groupby(x.id).transform('sum'); c3=np.quantile(D,[1/3,2/3]); s=''
    for n,z in (('short',x[D<c3[0]]),('mid',x[(D>=c3[0])&(D<c3[1])]),('long',x[D>=c3[1]])):
        d=Data(z); R=[]
        for g in np.arange(-1.6,1.61,.1): (_,_,_,A),l=d.fit(d=g,sig=1.1,tau=ER[b],x0=(0,-.7,-1,.2)); R.append((l,g,A))
        R.sort(reverse=True); l,g,A=R[0]; v=[r[1] for r in R if r[0]>l-2]; s+=' %s (%.0f ft) %d tried %.0f out %.1f: d %+.1f (%+.1f to %+.1f) asks %+.2f told %.0f %.1f;'%(n,np.average(z.D,weights=z.w),d.n,100*d.t.mean(),100*d.o.sum()/d.t.sum(),g,min(v),max(v),A,*d.rate(curves(g,1.1,ER[b],A)))
    return y+', '+NAME[k]+', luck held 1.1 |'+s
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(one,[(y,k) for y in C for k in ('d1h','b3','b2')],1): print(r,flush=True)
