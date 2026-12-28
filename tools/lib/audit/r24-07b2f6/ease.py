# 7b2f6g (588): MLB's three endings by OUR man's seconds to spare on the very same ball (the ease: BALL.after's legs, today's numbers), beside ours with the door shut.   python3 -W ignore ease.py b1-Ez [YEARS=2026] [HALF=0|1]
from near2 import *
O=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%V[0],'f4').reshape(-1,28),columns=C); i=O.i.astype(int).values; k=2*(m.pos.values[i]-3); Z=O[C[20:]].values; j=np.arange(len(O)); m['e']=pd.Series(Z[j,k]).groupby(i).mean().reindex(range(len(m))).values; m['te']=pd.Series(Z[j,k+1]).groupby(i).mean().reindex(range(len(m))).values
EB=(-3,-.8,-.6,-.45,-.35,-.25,-.15,-.05,.05,.15,.25,.4,.6,.9,3)
def table(d,n,ps=((5,),(6,),(4,),(4,5,6))):
    for p in ps:
        x=d[d.pos.isin(p)&(d.e>-8)]; r=[]
        for c in ('MT','MH','err_'): r.append(' '.join('%3.0f'%(100*np.average(y[c],weights=y.w)) if len(y)>=60 else '  .' for y in (x[(x.e>=a)&(x.e<b)] for a,b in zip(EB,EB[1:]))))
        print('%-5s %-9s got by %s | had, a hit %s | error %s'%(n,'all' if len(p)>1 else PN[p[0]],*r))
if __name__=='__main__':
    print(YR,'seconds to spare, edges',EB); M_=m[ok]; table(M_,'MLB'); d=T(V[0]); d['e']=m.e.values[O.i.astype(int).values[(ok[i]&(O.foul.values==0))]]; table(d,'ours')
    x=M_[(M_.e>-8)]; print('MLB by our seconds at the easiest point, balls with .15 to spare and more: got by, had but a hit, error'); 
    for a,b in ((.4,.7),(.7,.8),(.8,.9),(.9,1.),(1.,1.1),(1.1,1.2),(1.2,1.35),(1.35,1.6)): y=x[(x.e>=.15)&(x.te>=a)&(x.te<b)]; z=d[(d.e>=.15)&(d.s_>=a)&(d.s_<b)]; print('   %.2f n %5d  MLB %s | ours (at level) %s'%(a,len(y),cell(y),cell(z)))
