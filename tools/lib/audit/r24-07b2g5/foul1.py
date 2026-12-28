# 7b2g5 part 1: what MLB's files hold for a foul; and the shape of touched balls by turn (launch less climb) and depth.   python -W ignore foul1.py
import os,sys; ME8=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ME8+'/../r24-07b2g3'); from sw3 import *
M=mlbs(); X=our(); T_=M[M.c>0]
for y in (2024,2025,2026):
    d=T_[T_.yr==y]; f=d[d.c==1]; g=d[d.c==2]; no=lambda q:100*q.ev.isna().mean(); r=lambda q:q.groupby([q.ev,q.la]).size().sort_values(ascending=False)
    a,b=r(f),r(g); big=a[a>25]; print(y,'fouls',len(f),'no speed or launch %.1f of 100, fair %.1f'%(no(f),no(g)),'| pairs of numbers repeated over 25 times:',len(big),'holding %.1f of 100 fouls'%(100*big.sum()/len(f)),'| most:',[(k,int(v)) for k,v in big.head(6).items()],'| fair the same %.1f'%(100*b[b>25].sum()/len(g)))
    print('    fouls with a direction written: %.2f of 100'%(100*f.hc_x.notna().mean()),'| the ones with none, by depth (17 23 30 38 46):',T([100*f.ev[np.digitize(f.front,[17,23,30,38,46])==i].isna().mean() for i in range(6)],'%.1f'))
x=X[X.c>0]; gl=(x.r==1); print('ours: fouls %d, glanced %.1f of 100 of them, past a line %.1f'%((x.c==1).sum(),100*gl.sum()/(x.c==1).sum(),100*(x.r==2).sum()/(x.c==1).sum()))
print('glanced and past a line, of 100 touched, by depth',T([100*gl[np.digitize(x.front,[17,23,30,38,46])==i].mean() for i in range(6)],'%.1f'),T([100*(x.r==2)[np.digitize(x.front,[17,23,30,38,46])==i].mean() for i in range(6)],'%.1f'),'by height (1.5 1.9 2.4 2.9 3.4)',T([100*gl[np.digitize(x.z,[1.5,1.9,2.4,2.9,3.4])==i].mean() for i in range(6)],'%.1f'),T([100*(x.r==2)[np.digitize(x.z,[1.5,1.9,2.4,2.9,3.4])==i].mean() for i in range(6)],'%.1f'))
print('\nof 100 touched foul, by turn (rows: launch less climb to -45 -30 -20 -10 0 10 20 30 45 60, past) and depth (17 23 30 38 46); share of touched in the row')
UB=[-45,-30,-20,-10,0,10,20,30,45,60]
def grid(d): d=d[d.la.notna()]; u=np.digitize(d.la-d.aa,UB); g=np.digitize(d.front,[17,23,30,38,46]); return np.array([[100*(d.c.values[(u==i)&(g==j)]==1).mean() if ((u==i)&(g==j)).sum()>80 else np.nan for j in range(6)]+[100*(u==i).mean(),100*(d.c.values[u==i]==1).mean()] for i in range(11)])
o=grid(x); gg=x[x.la.notna()].assign(c=np.where(x[x.la.notna()].r==1,1,2)); og=grid(gg)
for y in ((2024,),(2025,),(2026,)):
    m=grid(T_[T_.yr.isin(y)]); print(' ',y[0]); [print('   %4s | MLB %s | ours less %s | ours glanced %s | row share MLB %.1f ours %.1f; foul %.0f %.0f'%('to%d'%UB[i] if i<10 else 'past',T(m[i][:6],'%.0f'),T(o[i][:6]-m[i][:6],'%+.0f'),T(og[i][:6],'%.0f'),m[i][6],o[i][6],m[i][7],o[i][7])) for i in range(11)]
