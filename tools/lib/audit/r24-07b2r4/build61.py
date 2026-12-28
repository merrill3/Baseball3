# 7b2r4 (561): the smallest build told on every kind of play, by outs, beside ours as it stands: all61.py's clocks; two errors in his read (SURE: two out, a caught fly, the batter's second; UNSURE: under two out on a hit, and two bases on a double); what he asks is the run table's price for that error, nothing fitted, and CARE seconds more at third with under two out. off second under two out on a grounder not in front of him: .5 s to see it through.   python3 -W ignore build61.py [SURE UNSURE CARE]
import sys; from all61 import *
A=[float(v) for v in sys.argv[1:]] or [.25,.6,.3]
def told(x,k,o,sure,uns,care,mine=False):
    to=TO[k]
    if mine:
        m=x.assign(m=spare(x,P0)); lo=lambda p:.07*np.log(p/(1-p)); return Data(m).rate(curves(0,LUCK(k),.14,.08 if k=='b2' else .35 if k=='b3' else lo(BE[to][o]),0,0))
    m=new(x)-.5*((k=='s2h')&(o<2)&(x.la<10)&~(((x.occ.astype(int)&1)==0)&(x.dirr<5))).values; e=uns if (k in('b3','d1h') or (k in('s13','s2h') and o<2)) else .17 if k=='b2' else sure
    ask=np.hypot(e,.12)*zz(BE[to][o])+(care if to==3 and (o<2 or k=='b3') else 0); return Data(x.assign(m=m)).rate(curves(0,LUCK(k),e,ask,0,.01))
def job(k):
    s='';c=0
    for y,ys in (('24-25',(2024,2025)),('2026',(2026,))):
        x=frame(ys,k); s+='\n%-26s %s'%(NAME[k] if not s else '',y)
        for o in range(3):
            z=x[x.outs==o]
            if z.id.nunique()<40: continue
            d=Data(z); p,n=d.t.mean(),d.n; q=d.o.sum()/d.t.sum(); a=told(z,k,o,*A); b=told(z,k,o,*A,True); s+=' | %d out %5d: MLB %3.0f (%.1f) %4.1f (%.1f)  build %3.0f %4.1f  ours %3.0f %4.1f'%(o,n,100*p,100*(p*(1-p)/n)**.5,100*q,100*(max(q,.5/d.t.sum())/d.t.sum())**.5,*a,*b)
    return s
if __name__=='__main__':
    print('sure %.2f unsure %.2f care at third %.2f; tries of 100 (its luck) and outs of 100 tries (its luck)'%tuple(A))
    with Pool(4) as p: print(''.join(p.map(job,[k for k in KIND if k!='f12'])))
