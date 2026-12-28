# 7b2r4c (570b): the fits again from better starts; 24-25's numbers scored on 2026 untouched; outs of 100 tries by seconds to spare on the game's own clock (P0, turn in), MLB beside each fit.   python3 -W ignore ceil2.py
import ceil70; from ceil70 import *
def f3(a):
    n,ys,free,hold,starts=a; D=load(ys); al=set(range(8))|set(range(14,20))|{8,9}|set(free); fr=[i for i in sorted(al) if i not in hold]; best=None
    for v in starts:
        v=v.copy()
        for i in (10,11,12):
            if i not in free: v[i]=-9
        for i in free:
            if i in(10,11,12) and v[i]<-6: v[i]=-1.5
        for i,q in hold.items(): v[i]=q
        def f(q):
            z=v.copy(); z[fr]=q; return cost(D,z)
        q=v[fr]
        for s in (.15,.1,.06,.1,.04): q,l=nm(f,q,500,s,.02)
        z=v.copy(); z[fr]=q
        if best is None or l<best[1]: best=(z,l)
    return n,best[0],-best[1],-cost(load(B),best[0]) if ys==A else np.nan
def table(v,ys):   # by the game's clock
    D=load(ys); C=cost(D,v,True); out={}
    for i,(k,o,d,m0,r) in enumerate(D):
        h,s,u=(np.bincount(d.inv,d.w*c[d.k],d.n) for c in C[i]); out[(k,o)]=(d,h,s,u)
    return out
if __name__=='__main__':
    R,Q=pd.read_pickle('/root/w9/ceil70.pkl'); by={r[0]:r[1] for r in R}; S=[by['24-25 no play free, both bases'],by['2026 no play free, both bases'],by['24-25 as 570 (no play 0)']]; J=[]
    for y,ys in Y: J+=[(y+' as 570',ys,(),{},S[1:]),(y+' no play at home only',ys,(10,),{},S),(y+' no play at third only',ys,(11,),{},S),(y+' no play at both',ys,(10,11),{},S),(y+' no play at both, home +.10',ys,(10,11),{0:.10},S),(y+' a share p costs X at home, home +.10',ys,(12,13),{0:.10},S),(y+' a share p costs X at home, home free',ys,(12,13),{},S)]
    with Pool(4) as p: R=p.map(f3,J,1)
    b={y:[r for r in R if r[0]==y+' as 570'][0] for y,_ in Y}
    for n,z,l,t in R: y=n.split()[0]; print(n,'|',txt(z,l,b[y][2]),'' if np.isnan(t) else '| its numbers on 2026, untouched: %+.1f'%(t-b['24-25'][3]))
    pd.to_pickle(R,'/root/w9/ceil2.pkl')
