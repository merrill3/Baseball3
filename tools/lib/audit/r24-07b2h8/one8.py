# 7b2h8, part 1: chops by who fielded them: share of 100, hits of 100 when he has it, feet; each year alone; the hits' miss split into who and how often; by the batter's speed.   python3 -I -W ignore one8.py ARM ..   (tosses made with SPEED: ARM-v)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
A=['MLB']+sys.argv[1:]; D={n:(real() if n=='MLB' else toss(n+'-v')) for n in A}; B4=((0,1),(2,),(3,),(4,5)); BN='30-50 50-60 60-70 70-95'.split()
def cell(x,p): h=x[x.pos.isin(p)]; return 100*len(h)/max(1,len(x)),(100*h.hit.mean() if len(h) else np.nan),len(h),100*h.err.mean() if len(h) else np.nan
print('SHARE of 100 / HITS of 100 when he has it (balls), exit speed bands 30-40 40-50 50-60 60-70 70-80 80-95')
for lo in (-30,-45):
    for y in ((2024,),(2025,),(2026,),YS):
        print('\n== under %d, %s'%(lo,'all three' if len(y)==3 else y[0]))
        for n in A:
            d=D[n]; d=d[(d.la<lo)&d.y.isin(y)]; z=[d[d.band==k] for k in range(6)]; print('%-5s hits %s | errors %s'%(n,f0([100*x.hit.mean() for x in z],'%5.1f'),f0([100*x.err.mean() for x in z],'%4.1f')))
            for g,p in GR: c=[cell(x,p) for x in z]; print('   %-6s share %s | hits %s | balls %s'%(g,f0([u[0] for u in c],'%4.0f'),f0([u[1] if u[2]>=15 else np.nan for u in c],'%4.0f'),' '.join('%4d'%(u[2]/(1 if n=='MLB' else len(d)/max(1,((Q.la<lo)&KEEP&Q.y.isin(y)).sum()))) for u in c)))
print('\nTHE MISS SPLIT, all three years: hits of 100, ours less MLB = by who has it + by how often it is a hit (each fielder: who, how often)')
for lo in (-30,-45):
    m=D['MLB']; m=m[m.la<lo]
    for n in A[1:]:
        o=D[n]; o=o[o.la<lo]
        for b,bn in zip(B4,BN):
            x,w=o[o.band.isin(b)],m[m.band.isin(b)]; r=[]; 
            for g,p in GR: a,c=cell(x,p),cell(w,p); ha,hc=[np.nan_to_num(v[1]) if v[2]>=15 else np.nan for v in (a,c)]; ha,hc=(hc if ha!=ha else ha),(ha if hc!=hc else hc); ha,hc=np.nan_to_num([ha,hc]); r.append(((a[0]-c[0])*(ha+hc)/200,(a[0]+c[0])/200*(ha-hc)))
            print('under %d %-4s %s: %+5.1f = %+5.1f %+5.1f | %s'%(lo,n,bn,100*(x.hit.mean()-w.hit.mean()),sum(v[0] for v in r),sum(v[1] for v in r),'  '.join('%s %+.1f %+.1f'%(g[0],*v) for g,v in zip(GR,r))))
print('\nFEET from home (10 25 50 75 90), all three years; MLB as marked by hand')
for lo in (-30,-45):
    for g,p in GR[:5]:
        for n in A:
            d=D[n]; d=d[(d.la<lo)&d.pos.isin(p)]; print('under %d %-6s %-4s %s'%(lo,g,n,' | '.join(pc(d.r_[d.band==k]) for k in range(6))))
