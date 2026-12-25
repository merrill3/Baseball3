# How far an outfielder gets by when: catch rate by time and distance needed, MLB (range.pkl) and tosses (tossof.js). Time: seconds after the pitch leaves the hand (Savant's); ours + .43.   SCR=.. python3 front.py NAME=TOSS.f32 ..
import sys,os,numpy as np,pandas as pd; S=os.environ['SCR']; sys.path.insert(0,S+'/py')
def toss(f):
    a=np.fromfile(f,'<f4').reshape(-1,24); a=a[(a[:,1]==0)]; P=np.stack([a[:,9:11],a[:,11:13],a[:,13:15]],1); L=a[:,6:8]; d=np.hypot(*(P-L[:,None]).transpose(2,0,1)); i=d.argmin(1); s=P[np.arange(len(a)),i]; o=(a[:,22]==1)
    return pd.DataFrame(dict(i=a[:,0].astype(int),ev=a[:,2],la=a[:,3],pos=7+i,d=d.min(1),t=a[:,8]+.43,out=(o&(a[:,16]>=6)).astype(int),outany=o.astype(int),who=a[:,16],lx=L[:,0],ly=L[:,1],sx=s[:,0],sy=s[:,1],hr=a[:,20],wall=a[:,21],code=a[:,15],tc=a[:,19],x=a[:,17],y=a[:,18]))
def side(d):   # degrees between where the fielder must go and straight in: 0 in, 180 back
    u=np.c_[d.lx-d.sx,d.ly-d.sy]; v=-np.c_[d.sx,d.sy]; c=(u*v).sum(1)/np.maximum(np.hypot(*u.T)*np.hypot(*v.T),1e-6); return np.degrees(np.arccos(c.clip(-1,1)))
def d50(q,lo,hi):   # logistic in distance, fitted by Newton: the distance with an even chance, and how sharp (feet)
    q=q[(q.t>=lo)&(q.t<hi)]; m=q.t.mean()
    if len(q)<60 or q.out.nunique()<2: return np.nan,np.nan,len(q),m
    X=np.c_[np.ones(len(q)),(q.d-50)/10]; y=q.out.values; b=np.array([0.,-1.])
    for _ in range(60):
        p=1/(1+np.exp(-(X@b).clip(-30,30))); W=p*(1-p)+1e-6; H=X.T@(X*W[:,None])+np.eye(2)*1e-3; b=b+np.clip(np.linalg.solve(H,X.T@(y-p)),-2,2)
    return 50-10*b[0]/b[1],-10/b[1],len(q),m
if __name__=='__main__':
    r=pd.read_pickle(S+'/m/range.pkl'); r=r[r.wall==0]; A={'MLB':r}; [A.__setitem__(a.split('=')[0],toss(a.split('=')[1])) for a in sys.argv[1:]]
    T=[2.6,3,3.4,3.8,4.2,4.6,5,5.5,6]
    for n,q in A.items():
        if 'hr' in q: q=q[(q.hr==0)&(np.hypot(q.lx,q.ly)<330)]
        q=q.assign(g=side(q)); print(n,len(q),'chances; feet at an even chance (sharpness; balls) by seconds from the release')
        for l,k in(('all',q.d>=0),('in, 0 to 45',q.g<45),('45 to 90',(q.g>=45)&(q.g<90)),('90 to 135',(q.g>=90)&(q.g<135)),('back',q.g>=135)): print('  %-12s'%l,'  '.join('%.2fs %5.1f (%3.1f;%4d)'%(m,a,b,c) for a,b,c,m in(d50(q[k],u,v) for u,v in zip(T,T[1:]))))
