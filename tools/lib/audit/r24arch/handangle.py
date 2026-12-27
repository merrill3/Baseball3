# 4c: is that sideways shift the pitch's crossing angle at the plate? Angle a: degrees toward the batter (+: the ball travels in on the batter). Place moved by k feet a degree, fitted WITHIN the pitcher's own hand (state.md 533a).
#   python3 -I handangle.py LIBDIR DIR@years
import sys; sys.path.insert(0,sys.argv[1]); sys.path.insert(0,'/home/user/Baseball3/tools/lib/audit/r24arch'); import lib4c
from lib4c import *
x,_,y=sys.argv[2].partition('@'); yrs=[int(k) for k in y.split(',')]; c='/tmp/claude-0/s/436410762147/scratchpad/hang-%s.pkl'%'-'.join(map(str,yrs))
def one3(p):
    d=lib4c.one(p)
    if d is None: return None
    r=pd.read_csv(p,sep='\t',usecols=['release_pos_x','pfx_x','plate_x','release_speed','release_extension'],low_memory=False).apply(pd.to_numeric,errors='coerce')
    ext=r.release_extension.fillna(6.4); D0=60.5-ext-17/12; T_=D0/(r.release_speed*1.4667*.955); ax=2*r.pfx_x/(T_*T_)   # pfx is the movement over the flight, feet
    vx=(r.plate_x-r.release_pos_x)/T_+.5*ax*T_; d['a']=(np.degrees(np.arctan(vx/(r.release_speed*1.4667*.915)))*np.where(d.L,1.,-1.)).values
    return d
if __name__=='__main__':
    if os.path.exists(c): D=pd.read_pickle(c)
    else:
        with Pool(4) as P: D=pd.concat([q for f in sys.argv[2].split('@')[0].split(',') for q in P.map(one3,[g for y in yrs for g in sorted(glob.glob(f+'/pitches-%d-*.gz'%y))],chunksize=1) if q is not None],ignore_index=True); D.to_pickle(c)
    D['u']=D.bat.astype('i8')*100+D.y-2000; s=D.groupby('u').L.nunique(); D=D[~D.u.isin(s.index[s==2])&(D.t>=0)&D.z.between(.8,4.2)&D.in_.between(-1.6,1.6)&D.a.notna()&D.a.between(-8,8)]; D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915)
    sys.argv=[sys.argv[0],sys.argv[1],sys.argv[2]]
    OUT=(('misses',lambda q:q.miss.values*100.,lambda q:q.sw.values),('squared up',lambda q:q.sq.values*1.,lambda q:(q.X&q.sq.notna()&(q.bs>50)).values),('exit speed',lambda q:q.ev.values*1.,lambda q:(q.X&q.ev.notna()).values))
    print('crossing angle toward the batter, mean by type, opposite / same: '+' | '.join('%s %s %+.1f/%+.1f'%('L' if L else 'R',T[k],D[(D.L==L)&(D.t==k)&~D.same].a.mean(),D[(D.L==L)&(D.t==k)&D.same].a.mean()) for L in (True,False) for k in range(7)))
    def base(x,z,t,s):
        F=[np.ones_like(x)]+[x**i*z**j for i in range(5) for j in range(4) if i+j]
        for k in range(1,8): i=(t==k)*1.; F+=[i,i*x,i*x*x,i*z,i*z*z]
        return np.stack(F+[(s==1)*1.,(s==2)*1.],1)
    def run(a):
        L,j,h=a; q=D[D.L==L]; q=q[OUT[j][2](q)&(q.same.values==(h=='same') if h!='both' else True)]; v=OUT[j][1](q); g=(q.u.values*2+q.same.values); u=pd.factorize(g)[0]; n=np.bincount(u); t=q.t.values; am=np.where(True,q.a.values,0.)
        dm=lambda M:M-(np.stack([np.bincount(u,M[:,i])/n for i in range(M.shape[1])],1))[u]; y=v-(np.bincount(u,v)/n)[u]; R=[]; ks=np.array([-.05,0,.05,.1,.15])
        for k in ks: F=dm(np.concatenate([base(q.in_.values+k*q.a.values,q.z.values-2.5,t,q.s.values),q.a.values[:,None]],1)); b=np.linalg.lstsq(F.T@F,F.T@y,rcond=1e-9)[0]; e=y-F@b; R.append((e@e,b[-1]))
        r=np.array([z[0] for z in R]); p=np.polyfit(ks,r,2); k0=-p[1]/2/p[0]; return a,k0,np.sqrt(r.min()/len(q)/p[0]),np.polyval(np.polyfit(ks,[z[1] for z in R],2),k0),len(q)
    with Pool(4) as P:
        for (L,j,h),k,se,cc,n in P.imap(run,[(L,j,h) for L in (True,False) for j in range(3) for h in ('same','opposite','both')],chunksize=1): print('%-5s %-11s pitchers %-8s: %+.3f±%.3f ft a degree | left over a degree %+.2f | n %d'%('left' if L else 'right',OUT[j][0],h,k,se,cc,n))
