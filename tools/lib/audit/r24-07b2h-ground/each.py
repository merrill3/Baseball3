# 7b2h (553): every arm on one line: the rows that turn on a number.   python3 -W ignore each.py ARM ..   (tossed arms; 2024 and 2025)
import sys; from met import *; from lib43 import reach,asked,sav
E7=CE[:7]; A_=sav(Y); f=lambda d,lo,hi,c,m=None: 100*c[(d.ev>=lo)&(d.ev<hi)&(True if m is None else m)].mean()
RA={(p,e[0]):reach(A_,p,e) for p in (5,6,4,3) for e in MPH}
def line(n,d,o=None):
    M=[cell(d[d.inf],c).d.median() for c in E7]; global M0; M0=M if o is None else M0; h=d.hit>0; x=d[(d.b.astype(int)%2==1)&(d.outs<2)]; bad=0
    if o is not None:
        for p in (5,6,4,3):
            for e in MPH: a,k=RA[(p,e[0])]; b,j=reach(asked(d),p,e); ok=(k>=50)&(j>=50); bad+=((b-a)[ok].abs()>8).sum()
    print("%-9s %4.0f | %s | %s | %s %3.0f | %4.1f | %4.1f | %3.0f | %s | %s"%(n,np.mean(np.array(M)-M0),' '.join('%4.1f'%f(d,a,b,h,d.inf) for a,b in ((40,60),(60,70),(70,80),(80,90),(90,100),(100,130))),' '.join('%4.1f'%f(d,a,b,d.thru) for a,b in ((80,90),(90,100),(100,130))),' '.join('%4.1f'%f(d,a,b,d.pos==1) for a,b in ((50,60),(60,70))),1000*(d.pos==1).mean(),100*x.dp.mean(),100*h.mean(),1000*(h&~d.thru).mean(),'%4.0f'%(100*cell(d,(90,130,-30,-15)).inf.mean()),bad if o is not None else '.'))
print('arm | feet met less MLB, mean of the seven soft cells | hits of 100 an infielder has: 40 60 70 80 90 100 up | through of 100: 80 90 100 up | pitcher of 100: 50 60 mph; of 1,000 | double plays | hits of 100 low balls | infield hits of 1,000 | infielder has, 90 up -30 to -15 | reach cells past 8 of 88')
line('MLB',q[q.y.isin(Y)]); [line(n,ours(n),1) for n in N]
