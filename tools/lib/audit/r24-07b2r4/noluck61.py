# 7b2r4 (561a): build61.py's table without the luck the fits added (.5 to 1.1 s of what we can't see in MLB's plays: the game has none of it beyond its own tosses): tries of 100, MLB > the build with that luck > the build as the game would play it > ours as the game plays it. Then the batter's second by direction and launch, and the seconds more on the throw that would match MLB there.   python3 -W ignore noluck61.py
import all61, build61; from build61 import *
def job(k):
    x=frame((2024,2025,2026),k); s='%-26s'%NAME[k]
    for o in range(3):
        z=x[x.outs==o]
        if z.id.nunique()<40: continue
        L=all61.LUCK; a=told(z,k,o,.2,.5,.3)
        build61.LUCK=lambda k:.001; b=told(z,k,o,.2,.5,.3); c=told(z,k,o,.2,.5,.3,True); build61.LUCK=L; s+=' | %d out %.0f > %.0f > %.0f > %.0f'%(o,100*z.groupby('id').tried.first().mean(),a[0],b[0],c[0])
    return s
def cell(a):
    y,ys=a; x=frame(ys,'b2'); x['mn']=new(x); x['mo']=spare(x,P0); s='\n%s'%y
    for t,lo,hi in (('under 10',-90,10),('10 to 20',10,20),('20 up',20,90),('all',-90,90)):
        s+='\n  launch %-9s'%t
        for n,p,q in (('left line',-60,-38),('left',-38,-12),('center',-12,12),('right',12,38),('right line',38,60),('all',-60,60)):
            z=x[x.la.between(lo,hi,inclusive='left')&x.p.between(p,q,inclusive='left')]
            if z.id.nunique()<60: s+=' | %s .'%n; continue
            t0=100*z.groupby('id').tried.first().mean(); d=Data(z,'mn'); R=lambda D:d.rate(curves(D,.001,.17,.121,0,.01))[0]; lo1,hi1=-2.,2.
            for _ in range(18): c=(lo1+hi1)/2; lo1,hi1=(c,hi1) if R(c)<t0 else (lo1,c)
            s+=' | %s %d: %.0f > %.0f > %.0f, %+.2f'%(n,d.n,t0,R(0),Data(z,'mo').rate(curves(0,.001,.14,.08,0,0))[0],lo1)
    return s
if __name__=='__main__':
    with Pool(4) as p:
        print('\n'.join(p.map(job,[k for k in KIND if k!='f12']))); print('\nthe batter, second: MLB > the build > ours, no luck added; seconds more that match'); print(''.join(p.map(cell,[('24-25',(2024,2025)),('2026',(2026,))])))
