# 7b2f6e (582), 5: when his reach is MLB's at equal seconds, why do more get through? Balls through by exit speed; and for third short second, 85 up: how far aside the balls are (feet, 25 50 75 90) and the share stopped with MLB's balls in our curve and ours in MLB's.   python3 -W ignore pair.py ARMS.. [YEARS=2026]
import sys; A_=[a for a in sys.argv[1:] if '=' not in a]; sys.argv=[sys.argv[0],A_[0]]+[a for a in sys.argv[1:] if '=' in a]
from sec import *
m=mlbj(); M=real(YR); E=(0,70,85,98,130); th=lambda o:s4([1000*(o.thru&(o.ev>=a)&(o.ev<b)).sum()/len(o) for a,b in zip(E,E[1:])]); print(YR,'through of 1,000 low balls by exit speed (to 70, 85, 98, up): MLB',th(M))
def fitc(d): f=d.own.abs().values; return curve(f,d.s_.values,d.st.values,d.w.values.astype(float))
def use(q,d): z=1/(1+np.exp(-B(d.own.abs().values,d.s_.values)@q)); return 1000*(1-np.average(z,weights=d.w))
for a in A_:
    print('%-5s %s'%(a,th(toss(a,YR))))
    for nm in (False,True):
        D=ourj(oursown(a,near=nm)); r=[]
        for p in (5,6,4): x,y=m[m.pos==p],D[D.pos==p]; q,k=fitc(x),fitc(y); r.append('%s MLB %.0f, ours %.0f; MLB\'s balls by our reach %.0f, our balls by MLB\'s reach %.0f; aside %s v %s'%(PN[p],use(q,x),use(k,y),use(k,x),use(q,y),f5(wq(x.own.abs(),x.w,[.25,.5,.75,.9])),f5(wq(y.own.abs(),y.w,[.25,.5,.75,.9]))))
        print('      got by of 1,000 charged %s: %s'%('nearest' if nm else 'by direction',' | '.join(r)))
