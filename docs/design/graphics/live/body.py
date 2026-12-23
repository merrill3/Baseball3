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
fit0=fit; fit=lambda P:(lambda r:(drape(r[0]),r[1]))(fit0(P)); q,K=fit(base); tri=np.array([(f[0],f[i],f[i+1]) for f in Q for i in(1,2)])
# bones: KN steps up the spine from pelvis to chest, then for F and B: thigh at the hip, at the knee, shank at the knee, at the ankle, shoulder, upper arm at the shoulder, at the elbow, forearm at the elbow, at the wrist; last the neck
KN=9; ZK=np.linspace(1.5,16.5,KN); B=np.zeros((N,KN+19)); z=np.interp(q[:,2],ZK,np.arange(KN)); i0=np.minimum(KN-2,z.astype(int)); fr=z-i0; r=np.arange(N); B[r,i0]+=w[:,0]*(1-fr); B[r,i0+1]+=w[:,0]*fr
for k,s in enumerate('FB'):
    j=K[s];b=KN+9*k
    for g,a,c,at,lo,hi in(('th','hip','knee',0,.1,.85),('sk','knee','ank',2,.1,.9),('ua','sh','elb',5,.05,.85),('fa','elb','wr',7,.1,.95)):
        t=ss((q-j[a])@(j[c]-j[a])/np.sum((j[c]-j[a])**2),lo,hi); x=w[:,G.index(g+s)]; B[:,b+at]+=x*(1-t); B[:,b+at+1]+=x*t
    B[:,b+4]+=w[:,G.index('cl'+s)]
t=w[:,0]*ss(q[:,2]-.25*np.abs(q[:,0]),19.6,22.6)[:]; B[:,:KN]*=(1-ss(q[:,2]-.25*np.abs(q[:,0]),19.6,22.6))[:,None]; B[:,KN+18]=t      # the neck
M=5; top=np.argsort(-B,1)[:,:M]; W=np.take_along_axis(B,top,1); W/=W.sum(1,keepdims=True); W=np.round(W*255).astype(int); W[:,0]+=255-W.sum(1)
# the feet are inside the shoes: drop them, at the height that cuts the cleanest ring
def edges(t): x,c=np.unique(np.sort(np.r_[t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]],1),axis=0,return_counts=True); return x[c==1]
def cut(t):
    sole=np.zeros(N,bool)
    for s in 'FB': d=K[s]['ank']-K[s]['knee']; sole|=((q-K[s]['knee'])@d/(d@d)>t)&(w[:,G.index('sk'+s)]>.5)
    x=tri[~sole[tri].any(1)]; e=edges(x); e=e[q[e[:,0],2]<-20]; return np.linalg.norm(q[e[:,0]]-q[e[:,1]],axis=1).sum(),t,x
tri=min((cut(t) for t in np.arange(.97,1.05,.01)),key=lambda c:c[0])[2]; keep=np.unique(tri)
x=edges(tri); x=np.unique(x[(q[x[:,0],2]>18)&(np.abs(q[x[:,0],0])<5)]); neck=q[x].mean(0)      # the middle of the collar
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
# left and right are the same: the middle's points first, then the right side's, then the left side's in the same order, which the page fills in itself
mid=keep[np.abs(q[keep,0])<.01]; ri=keep[q[keep,0]>=.01]; le=keep[q[keep,0]<=-.01]; far=((q[ri][:,None]*[-1,1,1]-q[le][None])**2).sum(-1); pair=far.argmin(1); print('mirror off by %.3f in'%far.min(1).max()**.5,len(mid),len(ri),len(le)); assert len(set(pair))==len(le)==len(ri)
U_=np.r_[mid,ri,le[pair]]; H=U_[:len(mid)+len(ri)]; new=np.full(N,-1); new[U_]=range(len(U_)); b64=lambda a:base64.b64encode(a.tobytes()).decode(); k=1/700
out=["// Made by body.py from MakeHuman's sculpted body (public domain, CC0 1.0). p: places, i: triangles, b and w: the %d bones that carry each point and how much, dials: how far each moves a point"%M,
 'window.LIVE.body={n:%d,mid:%d,k:%.8g,per:%d,spine:%s,neck:%s,'%(len(U_),len(mid),k,M,json.dumps([round(float(x),3) for x in ZK]),json.dumps([round(float(x),3) for x in neck])),' J:%s,'%json.dumps({s:{a:[round(float(x),3) for x in v] for a,v in K[s].items()} for s in 'FB'}),
 ' p:"%s",'%b64(np.round(q[H]/k).astype('<i2')),' i:"%s",'%b64(new[tri].astype('<u2')),' b:"%s",w:"%s",'%(b64(top[H].astype('u1')),b64(W[H].astype('u1'))),' dials:{']
for n,d in DIALS.items():
    x=fit(base+d)[0][H]-q[H]; m=np.abs(x).max()/127; out.append('  %s:[%.6g,"%s"],'%(n,m,b64(np.round(x/m).astype('i1')))); print('   dial',n,'moves a point at most %.2f in'%(m*127))
s='\n'.join(out+[' }};'])+'\n'; open('body-data.js','w').write(s); print(len(U_),'points',len(tri),'triangles',len(s),'bytes',len(zlib.compress(s.encode(),9)),'zipped')
