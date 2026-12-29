# 7b2h8: the control: 584's arms tossed again against the sheet's rows (out/facts-*.txt): the most any number is off, by arm.   python3 -I -W ignore ctl8.py
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from lib8 import *; import re
for F,Y in (('2024,2025',(2024,2025)),('2026',(2026,))):
    T=open(H+'/../r24-07b2h5a/out/facts-%s.txt'%F).read()
    for lo in (-30,-45):
        for n in 'MLB d0 dB dBn e11 e17 d30'.split():
            m=re.search(r'under %d %s +hits (.*?) ; P (.*?) ; C (.*)'%(lo,n),T); w=np.array([[float(x) if x!='.' else np.nan for x in g.split()] for g in m.groups()])
            d=real(Y) if n=='MLB' else toss(n,Y); d=d[d.la<lo]; z=[d[d.band==k] for k in range(6)]; g=np.array([[100*(x.hit>0).mean() for x in z],[100*(x.pos==1).mean() for x in z],[100*(x.pos==2).mean() for x in z]])
            print(F,lo,'%-4s'%n,'hits',f0(g[0]),'| P',f0(g[1]),'| C',f0(g[2]),'| most off: %.1f; from 40 mph %.1f'%(np.nanmax(abs(g-w)),np.nanmax(abs(g-w)[:,1:])),'| n',' '.join(str(len(x)) for x in z) if n=='MLB' else '')
