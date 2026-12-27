# 4c part 1: the exit speed gap (opposite less same, same type, place, hitters) as the swing explains it, one thing after another: pitch speed, bat speed, where along and how far out front, the bat's direction, launch.   python3 -I why.py ruled YEARS
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *; from contact import adj
D=load(sys.argv[1],[int(k) for k in sys.argv[2].split(',')]); D=D[(D.t>=0)&~D.switch&D.X&D.ev.notna()&D.la.notna()&D.bs.notna()&D.ad.notna()&D.ix.notna()&D.z.notna()&D.in_.notna()]
import numpy.linalg as nl
def basis(q,k):
    B=[np.ones(len(q))]; p=lambda x,c,s:[(np.clip((x-c)/s,-3,3))**i for i in (1,2,3)]
    B+=p(q.v.values,88,6)
    if k>0: b=p(q.bs.values,71,6); B+=b
    if k>1: B+=p(q.ix.values,36,6)+p(q.iy.values,30,8)
    if k>2: B+=p(q.ad.values,0,15)+p(q.aa.values,9,9)
    if k>3: l=pd.get_dummies((q.la//6).clip(-8,12).astype(int)).values.astype(float)[:,1:]; B+=list(l.T); B+=list((l*((q.aa.values-9)/9)[:,None]).T)
    return np.stack(B,1)
N=['speed of pitch','+ bat speed','+ along, depth','+ direction, angle','+ launch']
key0=(D.t.values*49+cell(D))*3+D.s.values
for L in (True,False):
    q=D[D.L==L]; w,_=hold(D[(D.L==L)].assign(pa=True)); y=q.ev.values; key=key0[(D.L==L).values]; C=pd.get_dummies(q.t.values*7+np.digitize(q.z.values,ZB)).values.astype(float)[:,1:]
    R=[y]; 
    for k in range(5): X=np.c_[basis(q,k),C]; R.append(y-X@nl.lstsq(X,y,rcond=None)[0])
    for t in [-1]+list(range(7)):
        i=np.ones(len(q),bool) if t<0 else q.t.values==t; r=[adj(q[i],w[i],x[i],key[i]) for x in R]; print('L' if L else 'R','%-4s'%('all' if t<0 else T[t]),'gap %+.2f±%.2f'%r[0],' '.join('| %s %+.2f'%(n,x[0]) for n,x in zip(N,r[1:])))
