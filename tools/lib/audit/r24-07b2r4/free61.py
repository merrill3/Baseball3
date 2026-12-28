# 7b2r4 (561), part 2: each kind of play and out by itself: how far the clock's error can be told from the choice. For each error d (+: he has more to spare than our clock says; -: less) the best the rest can do, as log likelihood lost against the best; and what he then asks, misjudges, and the outs.   python3 -W ignore free61.py [YEARS]
import sys; from fit61 import *
YS=[int(y) for y in (sys.argv[1] if len(sys.argv)>1 else '2024,2025').split(',')]; GD=(-1.2,-.9,-.6,-.4,-.2,0,.2,.4,.6)
def one(a):
    k,n,o=a; x=pd.read_pickle('/root/w9/q.pkl'); x=x[(x.kind==k)&x.outs.isin(o)&(x.full==0)&x.y.isin(YS)]; D=Data(x); b,l=min((D.fit(x0=z) for z in ((-.5,-1,-1,.3),(.2,-1.5,-1,0.),(-1,-.5,-.7,0))),key=lambda r:-r[1]); s='%-26s %-8s %5d plays, %3.0f tried, %4.1f out | best d %+.2f sig %.2f errs %.2f asks %+.2f (%.1f)'%(NAME[k],n,D.n,100*D.t.mean(),100*D.o.sum()/max(1,D.t.sum()),*b,l); t=''
    for d in GD:
        r=max((D.fit(d=d,x0=(0,z,-1,d+.7)) for z in (-1.,-2.)),key=lambda r:r[1]); t+=' %+.1f:%5.1f (%.2f %.2f %+.2f)'%(d,l-r[1],*r[0][1:])
    return s+'\n      d: ll lost (sig, errs, asks)'+t
if __name__=='__main__':
    J=[(k,'all' if k in('b2','b3','f12') else n,o) for k in KIND for n,o in ((('all',(0,1,2)),) if k in('b2','b3') else (('all',(0,1)),) if k=='f12' else (('none out',(0,)),('one out',(1,)))+((('two out',(2,)),) if k[0]!='f' else ()))]
    with Pool(4) as p:
        for r in p.imap(one,J,1): print(r,flush=True)
