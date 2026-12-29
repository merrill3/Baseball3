# 7b2h8, part 4: the sheet's table (hits; who; feet) for this step's arms, 2024-25 and 2026.   python3 -I -W ignore facts8.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
D={n:(real() if n=='MLB' else toss(n+'-v')) for n in ['MLB']+sys.argv[1:]}
for Y in ((2024,2025),(2026,)):
    for lo in (-30,-45):
        print('\n%s under %d | hits of 100, 30 40 50 60 70 80-95 mph | pitcher | catcher | third | feet, middle: pitcher; catcher'%(Y,lo))
        for n,d in D.items():
            d=d[d.y.isin(Y)&(d.la<lo)]; z=[d[d.band==k] for k in range(6)]; md=lambda p:f0([x.r_[x.pos==p].median() if (x.pos==p).sum()>=30 else np.nan for x in z]); sh=lambda p:f0([100*(x.pos==p).mean() for x in z]); print('%-5s %s | %s | %s | %s | %s; %s'%(n,f0([100*x.hit.mean() for x in z]),sh(1),sh(2),sh(5),md(1),md(2)))
