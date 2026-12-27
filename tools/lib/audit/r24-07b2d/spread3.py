# Where the spread comes from: MLB's by launch (spread2.py's cells) told as spin before the lift levels off, spin after it, drag, the day's air and Savant's whole degrees; fitted on 2024-25, read on 2026.   python3 spread3.py
from lib7d import *; from scipy.optimize import least_squares
def cells(Y,q=Q0):
    d,N=mlb(Y,la=(12,51),ev=79); d=d[~d.home_team.eq('COL')&d.dist.notna()&(d.dist>120)&(d.p.abs()<40)].reset_index(drop=True); d=aim(d,q); n=len(d); fen=np.interp(d.p.abs(),[0,12,25,38,45],[403,388,370,348,331]); y=lambda o:np.where(d.out>0,o.r5,o.r); z=np.zeros((n,4)); base=y(fly(d,q,far=True)); r=fly(d,q,far=True).r.values-fen; E=[]
    for j in (0,1,2,3): a=z.copy(); a[:,j]=1; b=-a; E.append((y(fly(d,q,far=True,Z=a))-y(fly(d,q,far=True,Z=b)))/2)
    a=z.copy(); a[:,0]=1; ql=dict(q,sd=1e-9,ls=.1); E.append((y(fly(d,ql,far=True,Z=a))-y(fly(d,ql,far=True,Z=-a)))/2); u=d.copy(); u['la']+=.5; v=d.copy(); v['la']-=.5; E.append(y(fly(u,q,far=True))-y(fly(v,q,far=True)))
    u=d.copy(); u['ev']+=.5; v=d.copy(); v['ev']-=.5; E.append(y(fly(u,q,far=True))-y(fly(v,q,far=True)))
    o=[]
    for lo,hi,x in ((80,90,-30),(90,98,-30),(98,106,-22)):
        for a in range(14,50,4):
            k=(d.ev.between(lo,hi)&(d.la>=a)&(d.la<a+4)&(r<x)).values
            if k.sum()<250: continue
            Q=d[k]; Z=(Q.ev-95)/10; l=(Q.la-28)/10; p=Q.p/30; A=(Q.aa-9)/10; X=np.c_[np.ones(len(Q)),Z,l,p,A,Z*Z,l*l,p*p,Z*l,Z*p,l*p,l**3,p**3,Z*l*l,A*p,A*l,A*A,p**4,l*p*p,Q.out]; e=Q.dist.values-X@np.linalg.lstsq(X,Q.dist.values,rcond=None)[0]; o.append((lo,a,k.sum(),(np.quantile(e,.84)-np.quantile(e,.16))/2,*[np.nanmedian(e_[k]) for e_ in E]))
    return np.array(o)
def var(C,s,c,k,air,L,la,ev): a,b,g,h,li,dl,dv=C[:,4:].T; return (s*a+L*li)**2+(c*b)**2+(k*g)**2+(air*h)**2+((.408**2+la**2)*dl**2)+(ev*dv)**2
if __name__=='__main__':
    C=cells((2024,2025)); H=cells((2026,)); T=lambda a:' '.join('%5.1f'%x for x in a); print('feet a unit of each draw (spin, side, drag, air, a tenth of the lift, a degree of launch, a mph), by launch at 90-98'); [print('  %d'%r[1],T(r[4:])) for r in C if r[0]==90]
    F=dict(today=([],lambda x:(1,1,1,1,0,0,0)),drag=([1.],lambda x:(1,1,x[0],1,0,0,0)),spin_drag=([1.,1.],lambda x:(x[0],1,x[1],1,0,0,0)),lift=([1.,1.,1.],lambda x:(x[0],1,x[1],1,x[2],0,0)),lift_air=([1.,1.,1.,1.],lambda x:(x[0],1,x[1],x[3],x[2],0,0)),launch=([1.,1.,1.],lambda x:(x[0],1,x[1],1,0,x[2],0)),both=([1.,1.,1.,.5],lambda x:(x[0],1,x[1],1,x[2],x[3],0)))
    for n,(x0,g) in F.items():
        f=lambda x,C=C:(np.sqrt(var(C,*g(x)))-C[:,3])/(C[:,3]/np.sqrt(C[:,2])*1.0+.25); x=least_squares(f,x0).x if x0 else []
        print('%-10s misfit %.0f of %d, 2026 %.0f |'%(n,(f(x)**2).sum(),len(C),(f(x,H)**2).sum()),np.round(g(x),3),'| less MLB at 90-98 by launch',T((np.sqrt(var(C,*g(x)))-C[:,3])[C[:,0]==90]))
