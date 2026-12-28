# 7b2r5d part 1 (part 2: luck.py).   python3 -W ignore home.py > out/home.txt
from base import *
M=mlb(); A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); YR=(('24-25',A),('2026',B),('all three',M))
come=lambda d:-((d.x-0)*0)+np.cos(np.radians(np.minimum(d.ang.values,180)))*np.minimum(d.ran.values,90)/90   # + he comes toward the plate, by how far (1: 90 ft straight in)
T={'launch over 50':lambda d:(d.la>50)*1.,'ran in (under 45 degrees)':lambda d:(d.ang<45)*1.,'set under it (ran under 10 ft a second in the air)':lambda d:(d.ran/d.h<10)*1.,'comes in, by how far (90 ft = 1)':come,'seconds in the air, each over 4':lambda d:d.h-4,"the throw's length, each 100 ft over 300":lambda d:(d.far-300)/100,'the turn, more of it (.45 s = 1)':lambda d:np.clip((d.ang-30)/90,0,1),"the runner's speed, each ft/s over 27.5":lambda d:d.v-27.5,'his arm, each 5 mph over 88':lambda d:(d.arm-88)/5}
def bs(a): w,n,S,k=a; d=dict(YR)[w]; o=[]; 
def job(a):
    kind,w,S,n,seed=a; d=dict(YR)[w]; d=d if seed is None else redraw(d,0,seed); X=[T[n](d)] if n in T else []
    if n=='over 50 only': d=d[d.la>50]
    if n=='50 or less only': d=d[d.la<=50]
    return (kind,w,S,n,seed),fit(d.reset_index(drop=True),X=X,S=S)
if __name__=='__main__':
    N=30; J=[(1,w,None,n,s) for w,_ in YR for n in ('','over 50 only','50 or less only') for s in [None]+list(range(N))]+[(3,w,None,n,s) for w in ('24-25','2026') for n in T for s in [None]+list(range(12))]
    with Pool(4) as p: R=dict(p.map(job,J,4))
    g=lambda k,w,S,n,N: (R[(k,w,S,n,None)][0],np.std([R[(k,w,S,n,s)][0] for s in range(N)],0),R[(k,w,S,n,None)][1],[R[(k,w,S,n,s)][0] for s in range(N)])
    P=parts(); print('What the built game carries that our clock can\'t see (reads, spots), s: sd %.3f; his error with his view of the arm, sd %.3f'%(np.hypot(P['rs'].std(),P['sp'].std()),P['J'].std()))
    print('\nPART 1. `home` with the turn at .45 (.42 as built), the asking over the price, luck free; errors by drawing the plays again %d times'%N)
    for w,d in YR:
        for n in ('','50 or less only','over 50 only'): v,e,l,_=g(1,w,None,n,N); k=d if not n else d[d.la>50] if 'over' in n else d[d.la<=50]; print('  %-10s %-16s home %.2f (%.2f) asks %+.2f (%.2f) luck %.2f (%.2f) | %d flies %d outs'%(w,n or 'every fly',.42+v[0],e[0],v[1],e[1],v[2],e[2],len(k),k.o.sum()))
        a,b=[np.array([x[0] for x in g(1,w,None,n,N)[3]]) for n in ('over 50 only','50 or less only')]; dd=g(1,w,None,'over 50 only',N)[0][0]-g(1,w,None,'50 or less only',N)[0][0]; print('  %-10s over 50 less the rest: %+.2f (%.2f)'%(w,dd,np.hypot(a.std(),b.std())))
    print('\n  One more term on the clock (plus: the throw takes longer): its size (error), points of likelihood it adds; the same term at 2024-25\'s size, on 2026')
    for n in T:
        v,e,l,_=g(3,'24-25',None,n,12); l0=R[(1,'24-25',None,'',None)][1]; v6,e6,l6,_=g(3,'2026',None,n,12); b0=R[(1,'24-25',None,'',None)][0]
        t=lambda q,x:-nll(B.m.values+q[0]+(q[3]*np.asarray(T[n](B),float) if x else 0),B.ask.values+q[1],B.went.values.astype(bool),B.o.values.astype(bool),q[2]); print('  %-52s %+.3f (%.3f) %+.1f | 2026 its own %+.3f (%.3f); at 24-25\'s numbers %+.1f'%(n,v[3],e[3],l-l0,v6[3],e6[3],t(v,1)-t(b0,0)))
