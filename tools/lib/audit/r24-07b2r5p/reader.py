# 7b2r5p: the reader, with the pick-up's draw shared by the batter (he stopped at first, or it isn't a single) and the runner on first. BT: the batter's own rule at second: goes if m2 + S z + noise > b0 (noise sd bs).   from reader import *
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5n']; _a=sys.argv; sys.argv=['x']
from first import *; sys.argv=_a
PB=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=0.,rel=.33)
def m2_(x):   # the batter's seconds to spare at second on the same toss
    c=x.copy(); c['to']=2; c['kind']='b2'; c['frm']=0; c['v']=c.vb; hx,hy=BS[2][0]-c.x,BS[2][1]-c.yy; c['D']=np.hypot(hx,hy); gx,gy=c.x-c.sx,c.yy-c.sy; c['ang']=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*c.D),-1,1))); return spare(c,dict(PB,turn=.33))
CUT=.4
class D3(D2):   # P(held) = 1-g; P(went, still a single) = g x (the batter stopped at first); the rest isn't a single. No throw at a runner with CUT or more to spare.
    def __init__(s,x,BT=(.14,.35),S=.75,cut=CUT):
        x=x.copy(); x['m2']=x.m2 if 'm2' in x else m2_(x); x['w']=1-x.pc; super().__init__(x); s.cut=cut; s.m2=x.m2.values; s.setb(BT,S); s.W=s.w[:,None]*W2[None]/np.bincount(s.inv,s.w,s.n)[s.inv][:,None]
    def setb(s,BT,S=.75): s.hold=1-F((s.m2[:,None]+S*G2[None]-BT[0])/BT[1])
    def parts(s,d,S,U,E,a,sdp=.2):
        M=MG[:,None]+d+S*G2[None]; qo=(1/(1+np.exp(np.clip((MG[:,None]+U*G2[None])/.07,-60,60))))@W2; Qo=np.where(M<s.cut,np.interp(M,MG,qo),0.); H=np.zeros((3,s.n))
        for j,lab in enumerate(s.gk[1]):
            i=s.gk[0]==j; ask=price(lab[:-1],np.array([int(lab[-1])]),sdp)[0]+a; g=F((M-ask)/E); k=s.k[i]
            for z,c in enumerate((1-g,g*(1-Qo),g*Qo)): H[z]+=np.bincount(s.inv[i],(s.W[i]*(c[k] if z==0 else c[k]*s.hold[i])).sum(1),s.n)
        return H/H.sum(0)
