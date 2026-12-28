# 7b2r4 (561): what tells a runner's try: our seconds to spare on the same ball (averaged over the tosses), where the hit is written, the runner's speed beside it. Better in log likelihood than the row above.   python3 -W ignore info.py
from clock import *
q=pd.read_pickle('/root/w9/q.pkl'); q['r']=np.hypot(q.x,q.yy)
def lg(X,t):
    X=np.c_[np.ones(len(X)),X]; b=np.zeros(X.shape[1])
    for _ in range(30): p=1/(1+np.exp(-np.clip(X@b,-30,30))); b+=np.linalg.solve((X*(p*(1-p))[:,None]).T@X+1e-6*np.eye(X.shape[1]),X.T@(t-p))
    p=np.clip(1/(1+np.exp(-np.clip(X@b,-30,30))),1e-9,1-1e-9); return b,(t*np.log(p)+(1-t)*np.log(1-p)).sum()
for k in KIND[:5]:
    x=q[q.kind==k]; g=x.assign(wm=x.w*x.m,wr=x.w*x.r,wt=x.w*x.t).groupby('id'); a=g.agg(m=('wm','sum'),r=('wr','sum'),t=('wt','sum'),tr=('tried','first'),far=('far','first'),la=('la','first'),v=('v','first'),outs=('outs','first'),ev=('ev','first')); o=pd.get_dummies(a.outs).values[:,1:]*1.; y=a.tr.values; s=np.c_[a.m,a.m**2,a.m**3]; b0,l0=lg(np.c_[o,s],y); print('%-26s base ll %.0f (nothing %.0f)'%(NAME[k],l0,lg(o,y)[1]),end='')
    for n,c in (('written feet',np.c_[a.far-a.r,(a.far-a.r)**2/50]),('sprint',a[['v']].values-27),('launch',np.c_[a.la,a.la**2/30]),('exit speed',a[['ev']].values-90)): print(' | %s +%.0f'%(n,lg(np.c_[o,s,c],y)[1]-l0),end='')
    print(); d=a.far-a.r; print('   written less our pick-up, feet:',pc(d,None,f='%.0f'),'; tried by it (under -40, to -10, to 10, to 40, over):',' '.join('%.0f (%d)'%(100*z.tr.mean(),len(z)) for _,z in a.groupby(pd.cut(d,[-999,-40,-10,10,40,999]))))
