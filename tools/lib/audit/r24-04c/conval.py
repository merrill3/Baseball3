# 4c: what a ball in play is worth by type, opposite less same (hitters held, by type and place): exit speed, launch, wOBA, and how the launch curve moves.   python3 -I conval.py NAME=DIRS ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *; from contact import adj
for a in sys.argv[1:]:
    n,x=a.split('='); x,_,y=x.partition('@'); D=load(x,[int(k) for k in y.split(',')] if y else None); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()]
    for L in (True,False):
        q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.X.values&q.la.notna().values; q=q[i]; w=w[i]; key=q.t.values*49+cell(q); V=[q.w.values*1e3,(q.la<8).values*100.,q.la.between(8,32).values*100.,(q.la>45).values*100.,q.hr.values*100.,np.where(q.la.between(8,32),q.ev,np.nan),np.where(q.la.between(20,40),q.ev,np.nan),np.where(q.la.between(8,32),q.w*1e3,np.nan),np.where(q.la<8,q.w*1e3,np.nan)]
        print(n,'left' if L else 'right','| wOBA; ground, 8 to 32, over 45, homers %; exit speed 8 to 32, 20 to 40; wOBA 8 to 32, ground')
        for t in [-1]+list(range(7)):
            j=np.ones(len(q),bool) if t<0 else q.t.values==t; print('   %-4s'%('all' if t<0 else T[t]),' '.join('%+6.1f±%.1f'%adj(q[j],w[j],v[j].astype(float),key[j]) for v in V))
