# 7b2r4c (570b): (1) home's seconds held, no play free at both bases and home's own no play apart, each from many starts (chained both ways). (2) outs of 100 tries by seconds to spare on the game's own clock (P0, turn in), MLB beside each fit.   python3 -W ignore ceil3.py   (after ceil70.py, ceil2.py)
import ceil2; from ceil2 import *
def chain(a):
    y,ys,dirn,start=a; V=[0.,.1,.2,.3,.4,.5]; V=V if dirn>0 else V[::-1]; v=start.copy(); o=[]
    for h in V: n,z,l,t=f3((y,ys,(10,11),{0:h},[v])); v=z; o.append((h,z,l,t))
    return y,o
if __name__=='__main__':
    R=pd.read_pickle('/root/w9/ceil2.pkl'); V={n:z for n,z,_,_ in R}; b={n.split()[0]:l for n,_,l,_ in R if n.endswith('as 570')}; bt=[t for n,_,_,t in R if n=='24-25 as 570'][0]
    J=[(y,ys,s,V[y+' no play at both'+e]) for y,ys in Y for s,e in ((1,', home +.10'),(-1,''))]
    with Pool(4) as p: C=p.map(chain,J,1)
    best={}
    for y,o in C:
        for h,z,l,t in o:
            if (y,h) not in best or l>best[y,h][1]: best[y,h]=(z,l,t)
    for y,_ in Y: print('\n%s, home held, all else free, points over 570:'%y); [print('  home %+.1f: third %+.2f, home less third %+.2f, no play home %.0f third %.0f of 100, asks fly home %+.2f %+.2f, fly third %+.2f %+.2f, %+.1f'%(h,z[1],h-z[1],100*sg(z[10]),100*sg(z[11]),z[14],z[15],z[16],z[17],l-b[y])+('; on 2026 untouched %+.1f'%(t-bt) if y=='24-25' else '')) for h in (0.,.1,.2,.3,.4,.5) for z,l,t in [best[y,h]]]
    W=[V['24-25 as 570'],best['24-25',.4][0],best['24-25',.1][0]]
    ed=[-3,-1,-.8,-.6,-.4,-.2,0,.2,.4,.6,.8,1.,3.]; ally=(2024,2025,2026); T=[table(v,ally) for v in W]
    print("\nouts of 100 tries by seconds to spare on the game's clock: MLB (its luck) | 570, home +.43 | no play free, home +.40 | no play free, home +.10; the fits are 24-25's, read on all three years")
    for t,k in (('home, a fly','f3h'),('home, a hit, two out','s2h'),('third, a fly','f2t'),('third, a hit, two out','s13')):
        print(t); x=QF[(QF.kind==k)&QF.y.isin(ally)&((QF.la<=50) if k[0]=='f' else (QF.two==1)&(QF.full==0))].sort_values('id'); mm=np.asarray(spare(x,P0)); q=[(o,mm[(x.outs==o).values]) for o in ((0,1) if k[0]=='f' else (2,))]
        for a,c in zip(ed[:-1],ed[1:]):
            tr=ou=pl=0; pr=np.zeros((3,2))
            for o,m in q:
                d=T[0][k,o][0]; g=(m>a)&(m<=c); w=np.bincount(d.inv,d.w*g,d.n); tr+=(w*d.t).sum(); ou+=(w*d.o).sum(); pl+=w.sum()
                for j in range(3): _,h,s,u=T[j][k,o]; pr[j]+=[(w*(s+u)).sum(),(w*u).sum()]
            if tr>=8: print('  %+.1f to %+.1f: %4.0f plays, %4.0f tries, %3.0f outs: MLB %4.1f (%.1f) | %4.1f | %4.1f | %4.1f  (went %3.0f | %3.0f | %3.0f | %3.0f)'%(a,c,pl,tr,ou,100*ou/tr,100*np.sqrt(max(ou,1))/tr,*(100*pr[:,1]/pr[:,0]),100*tr/pl,*(100*pr[:,0]/pl)))
