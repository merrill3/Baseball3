# 7b2r6: one fit of all the clock's numbers: tag-ups home and to third, and two-out singles first to third and second to home. MLB's plays, and our own.   from joint import *
#   numbers: home turn pick S U plate third (as the levers: S = clock.clean with the reader's own .068 in it, U = clock.luck) | S3 U3 one3 (third's own seen, unseen, more asked with one out: not in the game) | jq tt: the runner on first's start and ask with two out, held at the built .15 .18
import sys,os,pickle,subprocess; Q6=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[Q6+'/../r24-07b2r5p',Q6+'/../r24-07b2r5c']; os.environ.setdefault('OMP_NUM_THREADS','1')
from reader import *
from statistics import NormalDist
ZH_={3:(.613,1.282),4:(.674,-.202)}   # by outs before the catch
N0=dict(home=.53,turn=.45,pick=.33,S=.34,U=.34,plate=.23,third=.15,S3=.068,U3=0.,one3=0.); FREE=('home','turn','pick','S','U','plate','third'); SH=.75; ER=.23; DC=np.hypot(.2,.12)
GAP=lambda la:np.interp(la,[20,25,30,35,40,50],[7,5,4,4,3,3])
def flygeo(d):   # x y_ v L occ pos arm to outs inn diff tried out id -> m0 (no turn, no home), ramp
    d=d.reset_index(drop=True).copy(); g=np.where(d.occ==0,0,np.where(d.occ==1,1,2)); s=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,d.L,d.pos)]; r=np.array([z[0] for z in s]); b=np.radians([z[1] for z in s]); gx,gy=d.x-r*np.sin(b),d.y_-r*np.cos(b); bx=np.where(d.to==3,BS[3][0],0); by=np.where(d.to==3,BS[3][1],0); hx,hy=bx-d.x,by-d.y_
    D=np.hypot(hx,hy); ang=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*D),-1,1))); d['D']=D; d['ang']=ang; d['ramp']=np.clip((ang-30)/90,0,1); d['m0']=d.pos.map(XF).values+thrown(D.values,d.arm.values)+.12-(.1+runT(np.full(len(d),90.),d.v.values,np.zeros(len(d)),dict(P0,tau=.74))); return d
def atglove(d):   # MLB's catches moved in: Savant's distance less 602's feet where the two agree within 25 ft, else the mark less the feet
    m_=pd.read_pickle('/root/w9/m.pkl').drop_duplicates('ab').set_index('ab').hit_distance_sc; h=d.ab.map(m_).values; R0=np.hypot(d.x,d.y_).values; gp=GAP(d.la.values); g=np.where(np.isfinite(h)&(np.abs(R0-h)<25),h-gp,R0-gp); d=d.copy(); d['x']*=g/R0; d['y_']*=g/R0; return d
FC=['ab','kind','x','y_','v','L','occ','pos','arm','to','outs','inn','diff','tried','out','la','y']
def mlbfly(glove=False):
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[q.kind.isin(['f3h','f2t'])&~((q.kind=='f2t')&(q.occ.astype(int)&4>0))].drop_duplicates(['ab','frm']).copy(); q['y_']=q.yy; q['inn']=q.inning; q['occ']=q.occ.astype(int); d=q[FC]; return flygeo(atglove(d) if glove else d)
def ourfly(arm,S,D): d=both.ours(arm,S,D); d=d[d.kind.isin(['f3h','f2t'])&(d.outs<2)&(d.spare==d.pos)].copy(); d['x']=d.px; d['y_']=d.py; d['ab']=d.seed*1000000+d.play; d['y']=d.seed; d['pos']=d.pos.astype(int); return flygeo(d[FC])
r=pickle.load(open('/root/w9/r84.pkl','rb'))
def hitgeo(x): # a row a toss: m0 (clock without turn, pick and home; quick in it), ramp, m2 of the batter
    x=x.copy(); x['w']=1-x.pc; x['m2']=m2_(x); P=dict(P0,one=True,ramp=(30.,120.,0.),tau=.74,eff=1.,turn=.33,rel=0.); x['m0']=np.where(x.kind=='s13',.15,0.); 
    for k in ('s13','s2h'): i=(x.kind==k).values; x.loc[i,'m0']+=spare(x[i],P)
    x['ramp']=np.clip((x.ang-30)/90,0,1); return x[['ab','id','kind','outs','la','y','tried','out','w','m0','ramp','m2','v','pos','arm','airm']]
def mlbhit(f=lambda q:q.outs==2): q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[q.kind.isin(['s13','s2h'])&(q.full==0)]; return hitgeo(q[f(q)])
def tossed(arm,S,D):   # our own hits of these seasons through the same outfield; kept in /root/w9
    n='j-%s-%s'%(arm,'_'.join(map(str,S))); P='/root/w9/%s.pkl'%n
    if not os.path.exists(P):
        d=both.ours(arm,S,D); rg=np.random.default_rng(7); d=d[d.kind.isin(KD)&((d.steal==0)|(d.outs<2)|(rg.random(len(d))<.38))].copy(); d['ab']=d.seed*1000000+d.play; d['id']=np.arange(len(d)); d['far']=np.hypot(d.px,d.py); d['p']=np.degrees(np.arctan2(d.px,d.py))
        b=d.drop_duplicates('ab'); b.assign(o=b.occ.astype(float),z=27.)[['ev','la','p','L','o','far','z']].values.astype('f4').tofile('/root/w9/%s.f32'%n); subprocess.run(['sh',Q6+'/../r24-07b2r4/toss61.sh',n,Q6+'/../r24-07b2h4/arms/g4.json','12','/root/w9/%s.f32'%n],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,stdin=subprocess.DEVNULL); d.to_pickle(P)
    O=pd.read_pickle(P).rename(columns={'true':'tru'}); return O,O.drop_duplicates('ab').ab.values,n
def ourhit(arm,S,D,f=lambda q:q.outs==2):
    O,ab,n=tossed(arm,S,D); O=O[O.kind.isin(['s13','s2h'])]; O=O[f(O)]; x=build(O[['ab','id','kind','outs','occ','pos','L','v','vb','arm','tried','out','tru','est','la','p','seed','goal','nb']].assign(occ=O.occ.astype(int),full=0),tosses(ab,n),r); x['y']=x.seed; return hitgeo(x)
MG2=np.linspace(-10,10,1001)
def outby(U): return (1/(1+np.exp(np.clip((MG2[:,None]+U*G2[None])/.07,-60,60))))@W2
class J:
    def __init__(s,F_,X,bt=(.14,.35)):
        s.f=F_; s.f4=(F_.to==4).values; s.fo=F_.outs.values.astype(int); s.far=((F_['diff']<=-3)&(F_.inn>=4)).values*1.; s.ft=F_.tried.values; s.fy=F_.out.values
        X=X.sort_values('id'); s.x=X; s.u,s.inv=np.unique(X.id.values,return_inverse=True); s.n=len(s.u); s.W=X.w.values/np.bincount(s.inv,X.w.values)[s.inv]; s.home=(X.kind=='s2h').values; g=X.groupby('id')[['tried','out','kind']].first(); s.xt,s.xy,s.xh=g.tried.values,g.out.values,(g.kind=='s2h').values; s.hold=1-F((X.m2.values[:,None]+SH*G2[None]-bt[0])/bt[1]); s.np=len(F_)+s.n
    def probs(s,p):   # flies: go, out;   hits: held, safe, out
        f=s.f; h=s.f4; m=f.m0.values+p['turn']*f.ramp.values+np.where(h,p['home'],0.); z=np.where(h,np.where(s.fo==0,.674,-.202),np.where(s.fo==0,.613,1.282)); ask=DC*z+np.where(h,p['plate']+.18*s.far,p['third']+p['one3']*(s.fo==1))
        S=np.where(h,p['S'],p['S3']); M=m[:,None]+S[:,None]*G2[None]; g=F((M-ask[:,None])/ER); o=np.where(h[:,None],np.interp(M,MG2,outby(p['U'])),np.interp(M,MG2,outby(p['U3']))); fl=(g@W2,(g*o)@W2)
        x=s.x; m=x.m0.values+p['turn']*x.ramp.values+p['pick']+np.where(s.home,p['home'],0.); M=m[:,None]+SH*G2[None]; ask=np.where(s.home,DC*-.202,DC*1.282+.18); g=F((M-ask[:,None])/ER); q=np.where(M<.4,np.interp(M,MG2,outby(p['U'])),0.); hh=np.where(s.home[:,None],s.hold,1.); H=[]
        for c in ((1-g)*hh,g*(1-q)*s.hold,g*q*s.hold): H.append(np.bincount(s.inv,s.W*(c@W2),s.n))
        H=np.array(H); return fl,H/H.sum(0)
    def ll(s,p):
        (g,o),H=s.probs(p); L=lambda v:np.log(np.clip(v,1e-6,1)); a=np.where(s.ft==0,L(1-g),np.where(s.fy==1,L(o),L(g-o))); b=np.where(s.xt==0,L(H[0]),np.where(s.xy==1,L(H[2]),L(H[1]))); return np.r_[a,b]
    def rates(s,p):
        (g,o),H=s.probs(p); R={}
        for n,k in (('home none out',s.f4&(s.fo==0)),('home one out',s.f4&(s.fo==1)),('third none out',~s.f4&(s.fo==0)),('third one out',~s.f4&(s.fo==1))): R[n]=(100*s.ft[k].mean(),100*s.fy[k].sum()/s.ft[k].sum(),100*g[k].mean(),100*o[k].sum()/g[k].sum(),k.sum())
        for n,k in (('first to third, two out',~s.xh),('second to home, two out',s.xh)): t=1-H[0][k]; R[n]=(100*s.xt[k].mean(),100*s.xy[k].sum()/s.xt[k].sum(),100*t.mean(),100*H[2][k].sum()/t.sum(),k.sum())
        return R
LO=dict(S=.03,U=.02,S3=.0,U3=.0); 
def solve(j,free=FREE,hold={},it=14,say=False):   # scoring on numeric slopes; errors from the plays' own scores
    p=dict(N0,**hold); 
    if 'S3' in free: p.update(S3=.2,U3=.15)
    l=j.ll(p); L0=l.sum(); C=None; lam=1e-3
    for k in range(it):
        G=np.empty((len(l),len(free)))
        for i,n in enumerate(free): e=.02; q=dict(p); q[n]+=e; a=j.ll(q); q[n]=max(LO.get(n,-9),p[n]-e); d=p[n]+e-q[n]; G[:,i]=(a-j.ll(q))/d
        A=G.T@G; st=np.linalg.solve(A+lam*np.diag(np.diag(A)),G.sum(0)); t=1.
        while t>.02:
            q=dict(p); 
            for n,x in zip(free,st*t): q[n]=max(LO.get(n,-9),q[n]+x)
            l2=j.ll(q); 
            if l2.sum()>L0: break
            t/=2
        else: break
        dl=l2.sum()-L0; p,l,L0=q,l2,l2.sum()
        if dl<.01: break
    C=np.linalg.inv(A); return p,L0,dict(zip(free,np.sqrt(np.diag(C)))),C
fmt=lambda p,e,free:' '.join('%s %.3f (%.3f)'%(n,p[n],e[n]) for n in free)
