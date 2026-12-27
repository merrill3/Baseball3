# Where the marks miss: shares past the line (points) and short distances (ft), ours less MLB, averaged over cells, by each of direction, launch and speed; and how far MLB's years are from each other by the same marks.   python3 marks.py [NAME=FILE ..]
from fit2 import *
T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a); M=Mk(load((2024,2025))); V=Mk(load((2026,)))
c=dict(zip(V.u,range(len(V.u)))); j=[(i,c[u]) for i,u in enumerate(M.u) if u in c and M.use[i]]; e=[(V.sh[b]-M.sh[a])/np.hypot(max(.012,np.sqrt(M.sh[a]*(1-M.sh[a])/M.n[a])),max(.012,np.sqrt(V.sh[b]*(1-V.sh[b])/V.n[b]))) for a,b in j]; e2=[(V.my[b]-M.my[a])/np.sqrt(1.2**2*2+M.sdl[a]**2/M.n[a]+V.sdl[b]**2/V.n[b]) for a,b in [(i,c[u]) for i,u in enumerate(M.u) if u in c and M.ul[i] and V.ul[c[u]]]]; print('2026 beside 2024-25 by the same marks: shares %.2f a mark, short %.2f'%(np.mean(np.square(e)),np.mean(np.square(e2))))
for a in ['today=']+sys.argv[1:]:
    n,f=a.split('='); q=dict(Q0,**(json.load(open(f))[n] if f else {}))
    for y,X in (('24-25',M),('26',V)):
        X.s=X.d.s0.values.copy(); X.sim(q); X.s=X.nx; A,B_,t=X.sim(q); g=pd.DataFrame(dict(D=X.u//100,l=X.u//10%10,v=X.u%10,n=X.n,s=100*(A-X.sh),b=B_-X.my,use=X.use,ul=X.ul)); r=X.res(q); k=X.use.sum(); k2=X.ul.sum(); print('%-7s %s shares %.2f a mark, short %.2f a mark, time and bend %.1f'%(n,y,np.mean(r[:k]**2),np.mean(r[k:k+k2]**2),(r[k+k2:]**2).sum()))
        for nm in 'Dlv': w=lambda z,c:(z[c]*z.n).groupby(z[nm]).sum()/z.n.groupby(z[nm]).sum(); print('     by',dict(D='direction',l='launch 14 18 22 26 31 36 42',v='speed 88 95 100 104 108')[nm],'| share, points',T(w(g[g.use],'s')),'| short, ft',T(w(g[g.ul],'b')))
