# 571, part 4b: "he keeps seconds in hand" in place of the flat pick-up: for each toss the one pick-up is fitted again on two-out runners from first on singles to the gaps and center only (24-25), then everything else is told by it. MLB > ours.   python3 -W ignore joint71.py NAME..
from cand71 import *
ROW=(('b2',None,'left <10',lambda x:(x.p<=-38)&(x.la<10)),('b2',None,'right <10',lambda x:(x.p>=38)&(x.la<10)),('b2',None,'left 10-20',lambda x:(x.p<=-38)&x.la.between(10,20)),('b2',None,'right 10-20',lambda x:(x.p>=38)&x.la.between(10,20)),('b2',None,'gaps <10',lambda x:x.p.abs().between(12,38)&(x.la<10)),('b2',None,'gaps 10-20',lambda x:x.p.abs().between(12,38)&x.la.between(10,20)),('b2',None,'center <20',lambda x:(x.p.abs()<12)&(x.la<20)),('s13',2,'1st to 3rd, gaps <10',lambda x:x.p.abs().between(12,38)&(x.la<10)),('s13',2,'gaps 10-20',lambda x:x.p.abs().between(12,38)&x.la.between(10,20)),('s13',2,'center',lambda x:(x.p.abs()<12)&(x.la<20)),('s13',2,'lines',lambda x:(x.p.abs()>=38)&(x.la<20)),('s2h',2,'2nd home',lambda x:x.la<20),('d1h',2,'1st home, lines <10',lambda x:(x.p.abs()>=38)&(x.la<10)),('d1h',2,'lines 10-20',lambda x:(x.p.abs()>=38)&x.la.between(10,20)),('d1h',2,'gaps',lambda x:(x.p.abs()<38)&(x.la<20)))
def rate_(x,k,o,m,pu):
    z=x[m(x)&(x.kind==k)]; z=z[z.outs==o] if o is not None else z; z=z.sort_values('id').copy(); z['m']=new(z,pu=pu); return 100*z.groupby('id').tried.first().mean(),rt(z,k,o),z.id.nunique()
def one(n):
    q=get71(n); q=q[q.full==0]; x=q[q.y.isin(A)]; f=lambda x:(x.p.abs()<38)&(x.la<20); lo,hi=-.6,1.2
    for _ in range(12): c=(lo+hi)/2; t,r,_n=rate_(x,'s13',2,f,c); lo,hi=(c,hi) if r<t else (lo,c)
    s='%-8s pick-up %+.2f'%(n,lo); chi=0
    for y,ys in Y:
        x=q[q.y.isin(ys)]; s+='\n   %-6s'%y; chi=0
        for k,o,t,m in ROW: a,b,N=rate_(x,k,o,m,lo); chi+=(a-b)**2/(a*(100-a)/N+4); s+=' | %s %.0f > %.0f'%(t,a,b)
        s+=' || sum of (miss/error)^2, an error of 2 points beside the count\'s: %.0f'%chi
    x=q[(q.kind=='b2')&(q.la<10)]; s+='\n   place, 10 25 50 75 90: gaps, center %s (MLB %s) | lines %s (MLB %s)'%tuple(v for m in (x.p.abs()<38,x.p.abs()>=38) for z in (x[m],) for v in (pc(np.hypot(z.x,z.yy),z.w,f='%.0f'),pc(z.far,z.w,f='%.0f'))); return s
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(one,sys.argv[1:]): print(r,flush=True)
