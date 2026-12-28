# 7b2g7 part 2: the hung collision on MLB alone. MLB's bat (climb, direction, hang, speed) and launch in; the off-center place that gives that launch is solved for; the ball's direction off the bat out, ball by ball, against where MLB's went (the game's own bend taken off).   python -W ignore mech.py
import os,sys; ME7=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,ME7+'/../r24-07b2g6'); AR7=list(sys.argv); sys.argv=['x']
from fit3 import *; from scipy.optimize import minimize
XG=np.linspace(-.985,.985,80)
def hit3(xx,vb,va,down,up,ad,ti,R,vz,bk=.714):   # fit1's swing3, on plain arrays (degrees in)
    t,c,a,dn=ti*RAD,up*RAD,ad*RAD,down*RAD; n3=np.cos(t); n1=-np.tan(c)*n3; n2=-np.sqrt(np.maximum(1e-6,1-n3**2-n1**2)); nn=np.sqrt(n1**2+n2**2+n3**2); n1,n2,n3=n1/nn,n2/nn,n3/nn; v1,v3=np.cos(c),np.sin(c); a1,a2,a3=-v3*n2,v3*n1-v1*n3,v1*n2
    p1,p2,p3=-vb*np.cos(dn)*np.cos(a),vb*np.cos(dn)*np.sin(a),-vb*np.sin(dn); bv,bn,ba=p1*v1+p3*v3,p1*n1+p2*n2+p3*n3,bk*(p1*a1+p2*a2+p3*a3); spin=1.25*vz*n3
    th=np.arcsin(xx)+np.arctan2(-bn,-bv+va); co,si=np.cos(th),np.sin(th); Bn,Bt,An,At=bv*co+bn*si,-bv*si+bn*co,va*co,-va*si; w=np.maximum(0,An-Bn); out=(1+.2242+.00091*(160-np.hypot(va-bv,bn)))*w; g=.2857*(At-Bt-spin); sl=np.clip(g,-.3*out,.3*out); Vn,Vt=Bn+out,Bt+sl; ov,on=Vn*co-Vt*si,Vn*si+Vt*co; o1,o2,o3=ov*v1+on*n1+ba*a1,on*n2+ba*a2,ov*v3+on*n3+ba*a3; sp=np.sqrt(o1**2+o2**2+o3**2); return np.arcsin(np.clip(o3/sp,-1,1))/RAD,(np.arctan2(o2,o1)+a)/RAD,sp
def solve(q,ti,aa=None,ad=None):   # the place that gives the ball's launch, and the direction it then takes; balls no place gives are left at the nearest
    aa=q.aa.values if aa is None else aa; ad=q.ad.values if ad is None else ad; a=[v[:,None] for v in (.915*q.v.values,q.bat.values,q.down.values,aa,ad,ti,q.R.values,q.vz.values)]; L,Di,_=hit3(XG[None,:],*a); la=q.laj.values[:,None]; e=abs(L-la); i=np.clip(e.argmin(1),1,len(XG)-2); r=np.arange(len(q)); j=np.where((L[r,i]-la[:,0])*(L[r,i+1]-la[:,0])<0,i+1,i-1); w=np.clip((la[:,0]-L[r,i])/np.where(abs(L[r,j]-L[r,i])<1e-6,1e-6,L[r,j]-L[r,i]),0,1); return Di[r,i]+w*(Di[r,j]-Di[r,i]),XG[i]+w*(XG[j]-XG[i]),e.min(1)
GX=ours6('g8'); bend(GX); PV=GX.groupby(['t',np.digitize(GX.z,ZB6)]).agg(down=('vaa',lambda v:-v.mean()),vz=('vz','mean'))
def mlbf(y=(2024,2025,2026),odd=None,n=60000,s=1):
    q=fair(mlb6(y,'shared',odd)); q=q[q.swing_path_tilt.notna()&q.launch_speed.notna()]; q=q.sample(min(n,len(q)),random_state=s).reset_index(drop=True); r=np.random.default_rng(s); q['bat']=q.bat_speed; k=list(zip(q.t,np.digitize(q.z,ZB6))); q['down']=PV.down.reindex(k).values; q['vz']=PV.vz.reindex(k).values; q['laj']=q.la+r.uniform(-.5,.5,len(q)); q['h']=q.swing_path_tilt; q['lost']=np.clip(1-q.launch_speed/(1.23*q.bat+.2116*q.v),0,.7); l=np.digitize(q.laj,LC); q['lo'],q['hi']=CV['lo'][l],CV['hi'][l]; f=np.linspace(-85,85,681); o=np.zeros(len(q))
    for i in range(7): j=l==i; o[j]=np.interp(q.land.values[j],np.maximum.accumulate(f+np.interp(f,PC,CV['t'][i])),f)
    q['off0']=o; return q
def like(q,M_,free=0,full=False):   # truncated normal round middle + the given direction; spread s0 + s1*speed lost beyond .1; M_ list of columns, each past the first with its own size
    y,lo,hi=q.off0.values,q.lo.values,q.hi.values; L=np.maximum(q.lost.values-.08,0); X=np.column_stack(M_[1:]) if len(M_)>1 else np.zeros((len(q),0)); base=M_[0]
    def nll(p): m=base+p[0]+X@p[3:]; s=np.exp(p[1])+np.exp(p[2])*L; d=ndtr((hi-m)/s)-ndtr((lo-m)/s); return (.5*((y-m)/s)**2+np.log(s)+np.log(np.maximum(d,1e-9))).mean()
    b=minimize(nll,np.r_[8,2,3.5,np.zeros(X.shape[1])],method='L-BFGS-B'); return (b.fun,b.x,nll) if full else (b.fun,b.x)
def tmean(q,M_,p): m=M_[0]+p[0]+(np.column_stack(M_[1:])@p[3:] if len(M_)>1 else 0); s=np.exp(p[1])+np.exp(p[2])*np.maximum(q.lost.values-.08,0); A,Z=(q.lo.values-m)/s,(q.hi.values-m)/s; f=lambda v:np.exp(-v*v/2)/np.sqrt(2*np.pi); return m+s*(f(A)-f(Z))/np.maximum(ndtr(Z)-ndtr(A),1e-9)
def scr(q,s=3,cell=True):
    r=np.random.default_rng(s); h=q.h.values.copy()
    if not cell: return r.permutation(h)
    c=np.digitize(q.ad,AB)*4+np.digitize(q.z,ZB6)
    for k in np.unique(c): j=np.where(c==k)[0]; h[j]=h[r.permutation(j)]
    return h
if __name__=='__main__':
    for y in (2024,2025,2026):
        q=mlbf((y,),n=40000); z=np.zeros(len(q)); ad=q.ad.values; di,xx,e=solve(q,q.h.values); print(y,'balls %d; launch not reached within 1 degree: %.1f of 100'%(len(q),100*(e>1).mean()))
        forms=[('a middle only',[z]),('where the bat points, sized',[z,ad]),('level bat',[solve(q,z+3)[0]]),('all hung at 32',[solve(q,z+32)[0]]),('average for height and direction',[solve(q,q.groupby([np.digitize(q.ad,AB),np.digitize(q.z,ZB6)]).h.transform('mean').values)[0]]),('scrambled in height and direction',[solve(q,scr(q))[0]]),('scrambled throughout',[solve(q,scr(q,cell=False))[0]]),('each swing its own',[di]),('its own, sideways turn sized',[ad,di-ad]),('its own, turn and pointing sized',[z,ad,di-ad])]
        b0=None
        for n,M_ in forms: f,p=like(q,M_); b0=f if b0 is None else b0; print('   %-36s gain per 1,000 balls %5.0f | r %.3f | middle %+.1f spread %.1f + %.0f x lost'%(n,1000*(b0-f),np.corrcoef(tmean(q,M_,p),q.off0)[0,1],p[0],np.exp(p[1]),np.exp(p[2])),'sizes',T(p[3:],'%.2f'))
        o=[]
        for c in (.4,.55,.7,.85,1.,1.15,1.3): o.append(like(q,[solve(q,np.clip(c*q.h.values,3,75))[0]])[0])
        o=np.array(o); print('   hang asked, times Savant\'s (.4 to 1.3, gain less at 1.00):',T(1000*(o[4]-o),'%+.0f'),'best %.2f'%np.interp(0,*(lambda P:(np.array([-1.,1.]),np.array([-P[1]/2/P[0]]*2)))(np.polyfit((.4,.55,.7,.85,1.,1.15,1.3),o,2))))
