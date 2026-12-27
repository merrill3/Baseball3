# 7b2h part 1.4: the flight fitted again, ball by ball, on MLB 2024-25's carry (what the balls' scatter does to each cell is put in; time in the air by launch is held).   python3 fit.py NAME=free,free[;key:val..] ..   -> out/fit.json
from lib7h import *; from scipy.optimize import least_squares
SC=dict(by=.1,byq=.1,a=.15,k=.15,kop=.2,at=3,W=6,u0=3,sat=.2,m=.4,bdrag=.12,drag=.00004,lift=.0002,cl=10); STD=[(98,28,35,15.4),(98,28,-25,5.2),(98,28,0,10.2)]
SG=lambda la:np.interp(la,[10,14,18,22,26,30,34,40],[21,20,16,12.5,10.8,11,12,13])
def turns(q,aa=True): return [fly(ev,np.array([float(la)]),s,b if aa else 4+.3*la,q)[0,TURN] for ev,la,s,b in STD]
def bias(d,q,s,seed):   # what the scatter adds to the carry read at a place, by launch, speed and direction
    e=again(d,q,M=2,seed=seed,s=s); x=d.iloc[e.i.values].reset_index(drop=True); x['p']=e.p.values; x['la']=x.la0; S=aim(x,q,n=3); r,_=read(fly(x.ev,x.la,S,x.aa,q,ex=x.ex),x.out.values,x.sgl.values); v=(e.D.values-(r-(x.dist-x.D).values)).clip(-70,70); c=np.digitize(e.la0,LB[1:-1])*27+np.digitize(e.ev,EB[1:-1])*9+np.clip(np.digitize(e.p,DB)-1,0,8); return np.bincount(c,e.w*v,189)/np.maximum(np.bincount(c,e.w,189),1)
def fit(name,free,fix,d,TW=1.):
    q0=dict(Q0,**fix); n=len(d); la=d.la0.values; s=[aim(d,q0)]; b0=np.digitize(la,LB[1:-1]); T0=fly(d.ev,la,aim(d,Q0),d.aa,Q0)[:,T_]; nT=np.bincount(b0); c=b0*27+np.digitize(d.ev,EB[1:-1])*9+np.clip(np.digitize(d.p,DB)-1,0,8); sg=SG(la); y=d.dist.values; out,sgl=d.out.values,d.sgl.values
    Q=lambda x:dict(q0,**{k:q0[k]+v*SC[k] for k,v in zip(free,x-5)})
    x=5+np.zeros(len(free))
    for it in range(3):
        q=Q(x); s[0]=aim(d,q); bi=bias(d,q,s[0],it)[c]
        def f(x):
            q=Q(x); u=s[0]
            for _ in range(2): r,p=read(fly(d.ev,la,u,d.aa,q,ex=d.ex),out,sgl); u=np.clip(u+.85*np.nan_to_num(d.p.values-p),-75,85)
            o=fly(d.ev,la,u,d.aa,q,ex=d.ex); r,p=read(o,out,sgl); e=np.nan_to_num(y-r-bi)/sg; z=np.sign(e)*np.sqrt(2*(np.sqrt(1+(e/1.5)**2)-1))*1.5
            return np.r_[z,TW*np.sqrt(nT/8)*np.bincount(b0,np.nan_to_num(o[:,T_]-T0))/nT/.05]
        if not free: break
        S=least_squares(f,x,diff_step=.02,max_nfev=6,x_scale=1.); x=S.x
    q=Q(x); v=f(x); t=turns(q); print((W_ if 'W_' in globals() else '')+' %-10s misfit %.0f (time %.0f) | %s | turns 35 pulled, 25 opposite, center: %s'%(name,(v[:n]**2).sum(),(v[n:]**2).sum(),' '.join('%s %.4g'%(k,q[k]) for k in dict.fromkeys(list(free)+list(fix))),T3(t)),flush=True); return q
if __name__=='__main__':
    W_=os.environ.get('WHO',''); d=mlb((2026,) if W_=='y26' else (2024,2025)); RF=d.home_team.isin(['AZ','HOU','MIA','MIL','SEA','TEX','TOR'])|((d.home_team=='TB')&(d.y==2024)); d=d[{'':d.ev>0,'y26':d.ev>0,'R':d.R,'L':~d.R,'roof':RF,'open':~RF}[W_]]; d=d[d.has&(d.p.abs()<46)]; d=d.sample(min(len(d),int(os.environ.get('N',15000))),random_state=1).reset_index(drop=True); J={}
    for a in sys.argv[1:]:
        n,r=a.split('=',1); p=r.split(';'); J[n]=fit(n,[k for k in p[0].split(',') if k],{k:float(v) for k,v in (z.split(':') for z in p[1:])},d); json.dump(J[n],open('/root/w/fit/%s%s.json'%(n,W_),'w'))
