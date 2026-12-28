# 7b2r6: joint.py's fit with its two named mends: the scatter of where an outfielder stood (tag-ups), and on hits a slope by turn of its own (tH).   from joint2 import *
from joint import *
import joint as J1
FREE2=FREE+('tH',); NS=8; J1.N0['tH']=0.; N0=J1.N0
def scatter():   # the game's own: true start less the rule's spot, by position, hbf 619 to 622
    P='/root/w9/scat.pkl'
    if not os.path.exists(P):
        d=both.ours('hbf',[619,620,621,622],'/root/w/r619'); d=d[d.kind.isin(['f3h','f2t'])&(d.spare==d.pos)]; g=np.where(d.occ==0,0,np.where(d.occ==1,1,2)); z=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,d.L,d.pos)]; r_=np.array([v[0] for v in z]); b=np.radians([v[1] for v in z]); pickle.dump({p:np.column_stack([d.sx-r_*np.sin(b),d.sy-r_*np.cos(b)])[(d.pos==p).values] for p in (7,8,9)},open(P,'wb'))
    return pickle.load(open(P,'rb'))
def ramps(d,seed=3):   # n x NS shares of the turn
    Q_=scatter(); g=np.where(d.occ==0,0,np.where(d.occ==1,1,2)); z=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,d.L,d.pos)]; r_=np.array([v[0] for v in z]); b=np.radians([v[1] for v in z]); R=np.random.default_rng(seed); off=np.zeros((len(d),NS,2))
    for p in (7,8,9): k=(d.pos==p).values; o=Q_[p]-Q_[p].mean(0); off[k]=o[R.integers(len(o),size=(k.sum(),NS))]
    sx=(r_*np.sin(b))[:,None]+off[:,:,0]; sy=(r_*np.cos(b))[:,None]+off[:,:,1]; x,y=d.x.values[:,None],d.y_.values[:,None]; gx,gy=x-sx,y-sy; hx,hy=np.where(d.to==3,BS[3][0],0)[:,None]-x,np.where(d.to==3,BS[3][1],0)[:,None]-y
    a=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1))); return np.clip((a-30)/90,0,1)
class J2(J):
    def __init__(s,F_,X,bt=(.14,.35)): super().__init__(F_,X,bt); s.rp=ramps(F_)
    def probs(s,p):
        f=s.f; h=s.f4; z=np.where(h,np.where(s.fo==0,.674,-.202),np.where(s.fo==0,.613,1.282)); ask=DC*z+np.where(h,p['plate']+.18*s.far,p['third']+p['one3']*(s.fo==1)); S=np.where(h,p['S'],p['S3']); g=0.; o=0.; A,B=outby(p['U']),outby(p['U3'])
        for k in range(NS): M=(f.m0.values+p['turn']*s.rp[:,k]+np.where(h,p['home'],0.))[:,None]+S[:,None]*G2[None]; q=F((M-ask[:,None])/ER); w=np.where(h[:,None],np.interp(M,MG2,A),np.interp(M,MG2,B)); g=g+q@W2/NS; o=o+(q*w)@W2/NS
        x=s.x; m=x.m0.values+(p['turn']+p['tH'])*x.ramp.values+p['pick']+np.where(s.home,p['home'],0.); M=m[:,None]+SH*G2[None]; ask=np.where(s.home,DC*-.202,DC*1.282+.18); q_=F((M-ask[:,None])/ER); q=np.where(M<.4,np.interp(M,MG2,A),0.); hh=np.where(s.home[:,None],s.hold,1.); H=np.array([np.bincount(s.inv,s.W*(c@W2),s.n) for c in ((1-q_)*hh,q_*(1-q)*s.hold,q_*q*s.hold)]); return (g,o),H/H.sum(0)
