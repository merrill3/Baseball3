#!/usr/bin/env python3
"""The body as a small data file: python body.py DATA   (needs numpy and scipy)
DATA is MakeHuman's own data folder (mpfb2, public domain, CC0 1.0), as packed in the Python package anny 0.6.2: anny/data/mpfb2.
Writes body-data.js: one sculpted body in close-fitting clothes (MakeHuman's own "tights" layer, which has no bare-skin detail), its limbs brought to the motion's lengths,
which bones carry each point, and dials that change the build. Ours: right, forward, up, in inches on a 74-inch player, from the middle of the hip joints. F is the player's left."""
import sys,gzip,json,base64,zlib,numpy as np,scipy.sparse as sp
from scipy.spatial import ConvexHull
R=sys.argv[1].rstrip('/')+'/'; V=[];FC=[];g=''
for l in open(R+'3dobjs/base.obj'):
    s=l.split()
    if s and s[0]=='v':V.append([float(x) for x in s[1:4]])
    elif s and s[0]=='g':g=s[1]
    elif s and s[0]=='f':FC.append((g,[int(x.split('/')[0])-1 for x in s[1:]]))
V=np.array(V)
def T(*names):
    d=np.zeros_like(V)
    for p in names:
        for l in gzip.open(R+'targets/'+p+'.target.gz','rt'):
            s=l.split()
            if len(s)==4 and s[0][0]!='#': d[int(s[0])]+=[float(x) for x in s[1:]]
    return d
U=lambda m,w:T('macrodetails/universal-male-young-%smuscle-%sweight'%(m,w))
both=lambda f:(f%'l',f%'r')
strong,normal,big,thin=U('max','average'),U('average','average'),U('max','max'),U('average','min')
base=V+sum(T('macrodetails/%s-male-young'%k) for k in('african','asian','caucasian'))/3+.68*strong+.14*normal+.18*big
DIALS=dict(big=big-strong,thin=thin-normal,belly=T('stomach/stomach-pregnant-incr')*.6,seat=T('buttocks/buttocks-volume-incr'),hips=T('hip/hip-scale-horiz-incr'),shoulders=T(*both('arms/%s-upperarm-shoulder-muscle-incr'),*both('arms/%s-upperarm-muscle-incr')),thighs=T(*both('legs/%s-upperleg-scale-horiz-incr')),legs=T(*both('legs/%s-upperleg-muscle-incr'),*both('legs/%s-lowerleg-muscle-incr')))
S=3.937*1.075; to=lambda P:np.stack([-P[...,0],P[...,2],P[...,1]],-1)*S      # tenths of a metre to inches, and up to a 74-inch player
quads=[f for n,f in FC if n=='helper-tights']; ids=np.unique(sum(quads,[])); new=np.full(len(V),-1); new[ids]=range(len(ids)); Q=np.array([[new[i] for i in f] for f in quads])
G=['to']+[a+s for s in 'FB' for a in('th','sk','cl','ua','fa')]
def group(n):
    b,s=n.split('.')[0],{'L':'F','R':'B'}.get(n[-1] if '.' in n else '','')
    for k,starts in(('th',('upperleg',)),('sk',('lowerleg','foot','toe')),('ua',('upperarm',)),('fa',('lowerarm','wrist','finger','metacarpal')),('cl',('clavicle','shoulder'))):
        if b.startswith(starts): return k+s
    return 'to'
w=np.zeros((len(V),len(G)))
for n,l in json.load(open(R+'rigs/standard/weights.default.json'))['weights'].items():
    for i,x in l: w[i,G.index(group(n))]+=x
w=w[ids]; w/=w.sum(1,keepdims=True); N=len(ids)
e=np.unique(np.sort(np.concatenate([np.stack([Q[:,i],Q[:,(i+1)%4]],1) for i in range(4)]),1),axis=0); L=sp.csr_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(N,N)); L=sp.diags(1/np.asarray(L.sum(1)).ravel())@L
for _ in range(4): w=.5*w+.5*(L@w)                                # softer changeovers from one bone to the next
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
LEN=dict(th=17.5,sk=17.,ua=12.,fa=10.5); HIP,SH,SC=3.7,7.4,19.5   # the motion's own lengths
def fit(P):                                                       # a body with its limbs stretched or shortened to those lengths, its joints, and where they were
    P=to(P); cube=lambda n:P[np.unique(sum([f for g,f in FC if g=='joint-'+n],[]))].mean(0); o=(cube('l-upper-leg')+cube('r-upper-leg'))/2; p=P[ids]-o
    J={k:cube(n)-o for k,n in dict(hip='l-upper-leg',knee='l-knee',ank='l-ankle',sh='l-shoulder',elb='l-elbow',wr='l-hand').items()}; J['hip'][0]=-HIP; J['sh']=(J['sh']+(cube('r-shoulder')-o)*[-1,1,1])/2
    up=SC*np.cos(np.arcsin(J['sh'][1]/SC)); q=w[:,[0]]*(p+np.array([0,0,1])*((up-J['sh'][2])*np.clip(p[:,2]/J['sh'][2],0,1))[:,None]); K={}
    def seg(a,b,l,at):
        d=b-a;m=np.linalg.norm(d);d=d/m;return at+(p-a)+((p-a)@d)[:,None]*d*(l/m-1),at+d*l
    for s,m in(('F',1),('B',-1)):
        j={k:v*[m,1,1] for k,v in J.items()}; sh=np.array([-SH*m,j['sh'][1],up])
        a,kn=seg(j['hip'],j['knee'],LEN['th'],j['hip']); b,an=seg(j['knee'],j['ank'],LEN['sk'],kn); c,el=seg(j['sh'],j['elb'],LEN['ua'],sh); d,wr=seg(j['elb'],j['wr'],LEN['fa'],el)
        for k,x in(('th',a),('sk',b),('ua',c),('fa',d),('cl',p+sh-j['sh'])): q=q+w[:,[G.index(k+s)]]*x
        K[s]=dict(hip=j['hip'],knee=kn,ank=an,sh=sh,elb=el,wr=wr)
    return q,K
soft=None
def drape(q):                                                     # cloth spans the seam between the legs and the seat instead of following it in
    global soft
    if soft is None: x,y,z=np.abs(q).T[0],q[:,1],q[:,2]; soft=((1-ss(x,.9,2.6))*ss(z,-6,-3.5)*(1-ss(z,3.,6))*np.maximum(ss(-y,.3,2),.5*ss(-z,0,2)))[:,None]
    q=q.copy()
    for _ in range(14): q+=soft*.6*(L@q-q)
    return q
SX=np.array([3,3.5,4,5,6,7,8,9]); TOP=np.array([3.4,3.05,2.6,1.95,1.6,1.45,1.35,1.0])     # how high the top of the shoulder sits above its joint, at so many inches out from the middle, arms out as here (about .5 more once they hang)
def slope(q):                                                     # every build gets the same gentle slope from neck to shoulder tip: MakeHuman's strong and big bodies pile muscle there
    a,b=q[e[:,0]],q[e[:,1]]; a,b=a*[-1,1,1],b*[-1,1,1]; have=[]
    for x in SX: m=(a[:,0]-x)*(b[:,0]-x)<0; t=(x-a[m,0])/(b[m,0]-a[m,0]); have.append((a[m,2]+(b[m,2]-a[m,2])*t).max()-SC)
    x=np.abs(q[:,0]); r=np.interp(x,np.r_[SX,11],np.r_[np.minimum(1,(TOP+LOW)/(np.array(have)+LOW)),1]); h=q[:,2]-SC+LOW; q=q.copy(); q[:,2]+=np.where(h>0,h*(r-1),0)*ss(h,0,LOW*.7); return q
LOW=3.
fit0=fit; fit=lambda P:(lambda r:(slope(drape(r[0])),r[1]))(fit0(P)); q,K=fit(base); tri=np.array([(f[0],f[i],f[i+1]) for f in Q for i in(1,2)])
# bones: KN steps up the spine from pelvis to chest, then for F and B: thigh at the hip, at the knee, shank at the knee, at the ankle, shoulder, upper arm at the shoulder, at the elbow, forearm at the elbow, at the wrist; last the neck
KN=9; ZK=np.linspace(4,17,KN)      # the belt and all below it go with the pelvis
B=np.zeros((N,KN+19)); z=np.interp(q[:,2],ZK,np.arange(KN)); i0=np.minimum(KN-2,z.astype(int)); fr=z-i0; r=np.arange(N); B[r,i0]+=w[:,0]*(1-fr); B[r,i0+1]+=w[:,0]*fr
for k,s in enumerate('FB'):
    j=K[s];b=KN+9*k
    for g,a,c,at,lo,hi in(('th','hip','knee',0,.1,.85),('sk','knee','ank',2,.1,.9),('ua','sh','elb',5,.05,.85),('fa','elb','wr',7,.1,.95)):
        t=ss((q-j[a])@(j[c]-j[a])/np.sum((j[c]-j[a])**2),lo,hi); x=w[:,G.index(g+s)]; B[:,b+at]+=x*(1-t); B[:,b+at+1]+=x*t
    B[:,b+4]+=w[:,G.index('cl'+s)]
t=w[:,0]*ss(q[:,2]-.25*np.abs(q[:,0]),19.6,22.6)[:]; B[:,:KN]*=(1-ss(q[:,2]-.25*np.abs(q[:,0]),19.6,22.6))[:,None]; B[:,KN+18]=t      # the neck
def edges(t): x,c=np.unique(np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1),axis=0,return_counts=True); return x[c==1]
x=edges(tri); x=np.unique(x[(q[x[:,0],2]>18)&(np.abs(q[x[:,0],0])<5)]); neck=q[x].mean(0)      # the middle of the body's own collar
def girths(q):
    E=np.unique(np.sort(np.r_[tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]],1),axis=0);out={};j=K['F'];z=np.array([0,0,1.])
    def cut(o,d,g):
        s=(q-o)@d;a,b=E[:,0],E[:,1];m=(s[a]*s[b]<0)&g[a]&g[b];t=s[a[m]]/(s[a[m]]-s[b[m]]);X=q[a[m]]+(q[b[m]]-q[a[m]])*t[:,None];return X,ConvexHull(X@np.linalg.svd(np.eye(3)-np.outer(d,d))[0][:,:2]).area
    body=w[:,0]+w[:,3]+w[:,8]>.5
    for n,h in(('chest',14.5),('waist',7),('seat',-.8)): X,c=cut(np.array([0,0,h]),z,body if h>3 else np.ones(N,bool)); out[n]='%.1f wide, %.1f deep, %.1f around'%(*np.ptp(X,0)[:2],c)
    for n,a,b,t,k in(('thigh','hip','knee',.2,1),('above knee','hip','knee',.88,1),('calf','knee','ank',.3,2),('ankle','knee','ank',.93,2),('upper arm','sh','elb',.6,4),('wrist','elb','wr',.95,5)):
        d=j[b]-j[a];d=d/np.linalg.norm(d);g=(q[:,0]<0)&((w[:,k]>.1)|((k==1)&(w[:,0]>0)));out[n]='%.1f'%cut(j[a]+(j[b]-j[a])*t,d,g)[1]
    return out
for n,x in girths(q).items(): print('  ',n,x)
# ---- the clothes: pieces cut out of that body along straight lines, each held off the skin. A point is a blend of the body's points (a row of C), so bones and dials carry over
sd=np.where(q[:,0]<0,0,1); LF=np.zeros(N); AF=np.zeros(N)
for s,m in(('F',q[:,0]<0),('B',q[:,0]>=0)):                      # along the leg: 0 hip, 1 knee, 2 ankle. Along the arm: 0 shoulder, 1 elbow, 2 wrist
    j=K[s]
    for F_,a,b_,c_ in((LF,'hip','knee','ank'),(AF,'sh','elb','wr')):
        u1=(q-j[a])@(j[b_]-j[a])/np.sum((j[b_]-j[a])**2);u2=(q-j[b_])@(j[c_]-j[b_])/np.sum((j[c_]-j[b_])**2);bis=(j[b_]-j[a])/np.linalg.norm(j[b_]-j[a])+(j[c_]-j[b_])/np.linalg.norm(j[c_]-j[b_]);F_[m]=np.where((q-j[b_])@bis>0,1+np.maximum(u2,0),np.minimum(u1,1))[m]
arm=w[:,[4,5,9,10]].sum(1); AF=np.where(arm+w[:,[3,8]].sum(1)>.05,AF,-1.)
WA=q[:,2]+.06*q[:,1]; NE=q[:,2]+.42*(q[:,1]-1.2)-(.15+.35*ss(q[:,1],-.5,1.5))*np.sqrt(q[:,0]**2+.3)                  # height at the belt, and at the collar (lower in front)
FLD=np.stack([LF,AF,WA,NE,arm],1)
def smooth(p,n):
    for _ in range(n): p=p+.5*(L@p-p)
    return p
def normals(p):
    n=np.zeros_like(p);c=np.cross(p[tri[:,1]]-p[tri[:,0]],p[tri[:,2]]-p[tri[:,0]])
    for i in range(3):np.add.at(n,tri[:,i],c)
    return n/np.maximum(1e-9,np.linalg.norm(n,axis=1,keepdims=True))
class Piece:
    def __init__(s,keep): s.C=np.eye(N); s.t=tri[keep[tri].all(1)&(q[tri,0]>-.01).all(1)]     # the right half; the page makes the left one from it
    def f(s,i): return s.C@FLD[:,i]
    def cut(s,i,at,side=0):                                       # split every triangle that crosses field i = at; side 1 keeps what is above, -1 below, 0 both
        v=s.f(i)-at; v[np.abs(v)<1e-3]=0; made={}; rows=[s.C]; n=len(s.C); out=[]
        def mid_(a,b):
            nonlocal n
            k=(min(a,b),max(a,b))
            if k not in made: a,b=k; x=v[a]/(v[a]-v[b]); rows.append((s.C[a]*(1-x)+s.C[b]*x)[None]); made[k]=n; n+=1
            return made[k]
        for t in s.t:
            g=np.sign(v[t])
            if g.max()<=0 or g.min()>=0: out.append((t,1 if g.max()>0 else -1)); continue
            P=[[],[]]
            for a,b,x,y in zip(t,np.roll(t,-1),g,np.roll(g,-1)):
                if x>=0:P[0].append(a)
                if x<=0:P[1].append(a)
                if x*y<0: m=mid_(a,b);P[0].append(m);P[1].append(m)
            for poly,h in zip(P,(1,-1)): out+=[((poly[0],poly[j],poly[j+1]),h) for j in range(1,len(poly)-1)]
        s.C=np.concatenate(rows); s.t=np.array([t for t,h in out if side in(0,h)]); return s
    def done(s): u=np.unique(s.t); m=np.full(len(s.C),-1); m[u]=range(len(u)); s.C=s.C[u]; s.t=m[s.t]; return s
lo=np.interp; HEM,HIGH,SLV=2.03,1.36,.84; NK=21.7
allv=np.ones(N,bool); leg=q[:,2]<9; top_=(q[:,2]>-6)
pieces=[]
def piece(p,kind,soften,off): p.done(); pieces.append((p,kind,soften,off(p)))
p=Piece(leg&(arm<.5)).cut(2,4.7,-1).cut(0,HEM,-1).cut(0,HIGH)
def off(p):
    u,z=p.f(0),p.f(2); return np.where(z>0,lo(z,[0,3.6,4.7],[.30,.34,.30]),lo(u,[0,.3,.7,1,1.36,1.7,2.03],[.30,.42,.40,.40,.52,.54,.62]))
piece(p,0,8,off)
p=Piece(top_).cut(2,4.75,1).cut(2,5.6).cut(1,SLV,-1).cut(3,NK,-1)
def off(p):
    z,a,n=p.f(2),p.f(1),p.f(3); body=lo(z,[4.75,5.2,5.6,7.4,9,12,16,19],[.52,.58,.62,.74,.76,.60,.48,.40]); return np.where(a>0,np.maximum(lo(a,[0,.3,.84],[.36,.55,1.0]),0),body)*lo(n,[NK-3,NK],[1,.8])
piece(p,2,7,off)
piece(Piece(leg&(arm<.5)).cut(2,3.65,1).cut(2,5.2,-1),3,8,lambda p:np.full(len(p.C),.62))
piece(Piece((np.abs(q[:,0])<6)&(arm<.15)&top_).cut(3,NK-1.6,1).cut(3,NK-.5).cut(3,NK+.55,-1),4,2,lambda p:lo(p.f(3),[NK-1.6,NK-.5,NK+.2],[-.9,-.5,.1])-.8*(1-ss((p.C@q)[:,1],-.3,1.3)))
piece(Piece(arm>.0).cut(1,SLV-.12,1),5,0,lambda p:lo(p.f(1),[SLV-.06,SLV+.02],[-.45,0]))
piece(Piece(leg&(arm<.5)).cut(0,1.22,1).cut(0,HIGH).cut(0,HEM,-1),6,3,lambda p:lo(p.f(0),[1.22,HIGH-.02,HIGH+.05],[-.6,-.35,.10]))
C=np.concatenate([p.C for p,*_ in pieces]); kind=np.concatenate([np.full(len(p.C),k) for p,k,*_ in pieces]); TR=[];n0=0
for p,*_ in pieces: TR.append(p.t+n0); n0+=len(p.C)
TR=np.concatenate(TR); fl=C@FLD
def dress(q):
    out=[]
    for p,k,s,o in pieces: b_=smooth(q,s); out.append(p.C@b_+(p.C@normals(b_))*o[:,None])
    return np.concatenate(out)
q0=dress(q); kind[(kind==0)&(fl[:,0]>HIGH+.001)]=1
B=C@B; M=5; top=np.argsort(-B,1)[:,:M]; W=np.take_along_axis(B,top,1); W/=W.sum(1,keepdims=True); W=np.round(W*255).astype(int); W[:,0]+=255-W.sum(1)
# the middle's points come first; the page mirrors the rest
x=(C@q)[:,0]; mid=np.where(np.abs(x)<.01)[0]; ri=np.where(np.abs(x)>=.01)[0]; H=np.r_[mid,ri]; new=np.full(len(C),-1); new[H]=range(len(H)); full=len(mid)+2*len(ri); q0[mid,0]=0; t=ri[(kind[ri]==0)&(q0[ri,2]<2)]; q0[t,0]=np.maximum(q0[t,0],.12); b64=lambda a:base64.b64encode(a.tobytes()).decode(); k=1/700
out=["// Made by body.py from MakeHuman's sculpted body (public domain, CC0 1.0). p: places, i: triangles, kind: which piece of clothing, u: how far along the leg or arm, b and w: the %d bones that carry each point and how much, dials: how far each moves a point"%M,
 'window.LIVE.body={n:%d,mid:%d,k:%.8g,per:%d,spine:%s,neck:%s,collar:%g,'%(full,len(mid),k,M,json.dumps([round(float(x),3) for x in ZK]),json.dumps([round(float(x),3) for x in neck]),NK),' J:%s,'%json.dumps({s:{a:[round(float(x),3) for x in v] for a,v in K[s].items()} for s in 'FB'}),
 ' p:"%s",'%b64(np.round(q0[H]/k).astype('<i2')),' i:"%s",'%b64(new[TR].astype('<u2')),' kind:"%s",u:"%s",'%(b64(kind[H].astype('u1')),b64(np.round(np.where(kind[H]==3,0,np.where(np.isin(kind[H],[0,1,6]),fl[H,0],np.where(kind[H]==4,-1,fl[H,1])))*5000).astype('<i2'))),' b:"%s",w:"%s",'%(b64(top[H].astype('u1')),b64(W[H].astype('u1'))),' dials:{']
for n,d in DIALS.items():
    x=dress(fit(base+d)[0])[H]-q0[H]; m=np.abs(x).max()/127; out.append('  %s:[%.6g,"%s"],'%(n,m,b64(np.round(x/m).astype('i1')))); print('   dial',n,'moves a point at most %.2f in'%(m*127))
s='\n'.join(out+[' }};'])+'\n'; open('body-data.js','w').write(s); print({k:int((kind==k).sum()) for k in range(7)},full,'points',2*len(TR),'triangles',len(s),'bytes',len(zlib.compress(s.encode(),9)),'zipped')
