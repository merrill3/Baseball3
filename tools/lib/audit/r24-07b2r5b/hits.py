# 7b2r5b: hits read on part B's clock with luck in two parts (589's way). MLB's plays and our own through the same outfield, a row a toss.   from hits import *
#   b2-old marks: seen S (both know it), unseen U (after he goes), E his error, d seconds missing on the clock (+: the ball is later), a what he asks more
import sys,os; Q_=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[Q_+'/../r24-07b2r4',Q_+'/../r24-07b2r']; from clock import *; import both
KD=('s13','s2h','d1h'); G2=np.linspace(-3.6,3.6,37); W2=np.exp(-G2*G2/2); W2/=W2.sum(); MG=np.linspace(-9,9,1801); WT=dict(wait=.4,front=.65,see=.5)
def margin(q,home=.53,W=WT):   # seconds to spare on part B's clock, runner by runner; his own start's changes too
    o=np.zeros(len(q)); k=q.kind.values
    for kd in KD:
        i=k==kd; x=q[i]
        if not i.any(): continue
        P=dict(P0,one=True,ramp=(30.,120.,.45),tau=.74,eff=1.,turn=.33,rel=.33+(home if kd=='s2h' else 0)); m=spare(x,P)
        if kd=='s2h': _,_,_,c=start(x,P); m=m-np.where((c==2)|(c==3),W['wait'],np.where(c==4,-W['front'],np.where(c==5,W['see'],0)))
        o[i]=m
    return o
Z3={3:(.613,.613,1.282),4:(1.476,.674,-.202)}; TO3=dict(s13=3,s2h=4,d1h=4)
def price(kd,outs,sd): z=np.array(Z3[TO3[kd]])[np.minimum(2,outs)]; return np.hypot(sd,.12)*z+((outs<2)*.3 if TO3[kd]==3 else 0.)
def build(R,T,r):   # rows a runner (id ab kind outs occ pos L v vb arm tried out ..) and tosses -> a row a toss, weighted by the same hit
    H=R.merge(T,on='ab'); H=H[H.pc<.98].copy(); H['w']=1-H.pc; H['two']=(H.outs==2)*1; H['to']=H.kind.map(TO); H['frm']=H.kind.map(FR); H['fly']=0
    def geo(c): bx=c.to.map(lambda b:BS[b][0]).values; by=c.to.map(lambda b:BS[b][1]).values; hx,hy=bx-c.x,by-c.yy; c['D']=np.hypot(hx,hy); gx,gy=c.x-c.sx,c.yy-c.sy; c['ang']=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*c.D),-1,1))); c['dirr']=np.degrees(np.arctan2(c.x,c.yy)); return c
    H=geo(H); m={}
    for t,n in ((2,'b2'),(3,'b3')): c=H.copy(); c['to']=t; c['kind']=n; c['frm']=0; c['v']=c.vb; m[t]=spare(geo(c),P0)
    a,c=F((m[2]-r['b2'][0])/r['b2'][1]),F((m[3]-r['b3'][0])/r['b3'][1]); H['w']*=np.where(H.kind=='d1h',a*(1-c),1-a)+1e-6; H['w']/=H.groupby('id').w.transform('sum'); return H.reset_index(drop=True)
class D2:   # plays ready for the likelihood; m, ask in one: rows on a grid of (margin less nothing), asks by play group
    def __init__(s,x): s.u,s.inv=np.unique(x.id.values,return_inverse=True); s.n=len(s.u); s.w=x.w.values; s.k=np.clip(((np.clip(x.m.values,-8.99,8.99)+9)/.01).astype(int),0,1800); f=x.groupby('id')[['tried','out','outs','kind']].first().loc[s.u]; s.t,s.o,s.outs,s.kind=f.tried.values,f.out.values,f.outs.values.astype(int),f.kind.values; s.g=np.array([(kd,o) for kd,o in zip(x.kind.values,np.minimum(2,x.outs.values.astype(int)))],dtype=object); s.gk=pd.factorize(pd.Series([a+str(b) for a,b in s.g]))
    def parts(s,d,S,U,E,a,sdp=.2):   # held, safe, out a play
        M=MG[:,None]+d+S*G2[None]; qo=(1/(1+np.exp(np.clip((MG[:,None]+U*G2[None])/.07,-60,60))))@W2 if U>0 else 1/(1+np.exp(np.clip(MG/.07,-60,60))); Qo=np.interp(M,MG,qo); H=np.zeros((3,s.n))
        for j,lab in enumerate(s.gk[1]):
            i=s.gk[0]==j; ask=price(lab[:-1],np.array([int(lab[-1])]),sdp)[0]+a; g=F((M-ask)/E); c=((1-g)@W2,(g*(1-Qo))@W2,(g*Qo)@W2)
            for z in range(3): H[z]+=np.bincount(s.inv[i],s.w[i]*c[z][s.k[i]],s.n)
        return H
    def lls(s,*p,**k): h,sf,o=s.parts(*p,**k); return np.log(np.clip(np.where(s.t==0,h,np.where(s.o==1,o,sf)),1e-6,1))
    def rate(s,*p,**k): h,sf,o=s.parts(*p,**k); return 100*(1-h.mean()),100*o.sum()/(sf+o).sum()
def fit(x,hold={},sdp=.2,wt=None,x0=dict(d=0.,S=.5,U=.3,E=.3,a=0.)):   # -> dict, ll
    n=[k for k in ('d','S','U','E','a') if k not in hold]; w=1. if wt is None else wt
    def f(q):
        p=dict(hold,**dict(zip(n,q)))
        if not(.01<=p['S']<5 and 0<=p['U']<1.5 and .03<p['E']<2 and abs(p['d'])<3 and abs(p['a'])<3): return 1e9
        return -(w*x.lls(p['d'],p['S'],p['U'],p['E'],p['a'],sdp=sdp)).sum()
    q=np.array([x0[k] for k in n])
    for st in (.2,-.1): q,l=nm(f,q,90*len(q),st,.02)
    return dict(hold,**dict(zip(n,q))),-l
def boot(a): x,hold,sdp,s,x0=a; return fit(x,hold,sdp,None if s is None else np.bincount(np.random.default_rng(s).integers(0,x.n,x.n),minlength=x.n).astype(float),x0)
def tosses(ab,name): o=pd.DataFrame(np.fromfile('/root/w9/t/%s.f32'%name,'f4').reshape(-1,24).astype('f8'),columns=CC); o=o[o.who>=0].copy(); o['ab']=ab[o.i.astype(int).values]; return o.drop(columns=['i','z','hr'])
