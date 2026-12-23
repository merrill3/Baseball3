#!/usr/bin/env python3
"""The head as a small data file: python face.py DATA   (needs numpy)
DATA is MakeHuman's own data folder (mpfb2, public domain, CC0 1.0), as packed in the Python package anny 0.6.2: anny/data/mpfb2.
Writes face-data.js: one sculpted head, and dials that move its points (nothing is stored for a player but a few dial values)."""
import sys,gzip,base64,numpy as np
R=sys.argv[1].rstrip('/')+'/'; V=[];F=[];g=''
for l in open(R+'3dobjs/base.obj'):
    s=l.split()
    if s and s[0]=='v':V.append([float(x) for x in s[1:4]])
    elif s and s[0]=='g':g=s[1]
    elif s and s[0]=='f':F.append((g,[int(x.split('/')[0])-1 for x in s[1:]]))
V=np.array(V)
def T(*names):
    d=np.zeros_like(V)
    for p in names:
        for l in gzip.open(R+'targets/'+p+'.target.gz','rt'):
            s=l.split()
            if len(s)==4 and s[0][0]!='#': d[int(s[0])]+=[float(x) for x in s[1:]]
    return d
eyeL=np.unique(np.concatenate([f for n,f in F if n=='helper-l-eye'])); eyeR=np.unique(np.concatenate([f for n,f in F if n=='helper-r-eye']))
M=['macrodetails/%s-male-young'%k for k in('african','asian','caucasian')]; D=[T(m) for m in M]
base=V+T('macrodetails/universal-male-young-maxmuscle-averageweight')+sum(D)/3
base+=.30*T('expression/units/caucasian/eye-left-slit','expression/units/caucasian/eye-right-slit')   # a little squint, as in the sun
def frame(P): return P[np.r_[eyeL,eyeR]].mean(0)
o=frame(base)
two=lambda s:('cheek/l-'+s,'cheek/r-'+s)
DIALS=dict(a=D[0]-sum(D)/3,b=D[1]-sum(D)/3,fat=T('head/head-fat-incr'),square=T('head/head-square'),long=T('head/head-rectangular'),oval=T('head/head-oval'),chin=T('chin/chin-width-incr','chin/chin-prominent-incr'),jaw=T('chin/chin-bones-incr'),
 cheek=T(*two('cheek-bones-incr')),hollow=T(*two('cheek-volume-decr')),noseW=T('nose/nose-scale-horiz-incr'),noseL=T('nose/nose-scale-vert-incr'),hump=T('nose/nose-hump-incr'),mouthW=T('mouth/mouth-scale-horiz-incr'),brow=T('eyebrows/eyebrows-trans-forward'))
for k in 'ab': DIALS[k]-=DIALS[k][np.r_[eyeL,eyeR]].mean(0)      # each keeps the eyes in place, the body's shift drops out
S=3.937                                                           # tenths of a metre to inches
to=lambda P:np.stack([-P[...,0],P[...,2],P[...,1]],-1)*S          # ours: right, forward, up
B=to(base-o)+[0,2.55,.10]                                         # the eyes' middle, seen from figure.js's head middle
quads=[f for n,f in F if n=='body' and -5.7<B[f][:,2].mean()<1.75]; eyes=[f for n,f in F if n in('helper-l-eye','helper-r-eye')]
def tris(Q): return np.array([(f[0],f[i],f[i+1]) for f in Q for i in range(1,len(f)-1)])
def normals(t):
    N=np.zeros_like(B);c=np.cross(B[t[:,1]]-B[t[:,0]],B[t[:,2]]-B[t[:,0]])
    for i in range(3):np.add.at(N,t[:,i],c)
    return N/np.maximum(1e-9,np.linalg.norm(N,axis=1,keepdims=True))
# how open each point is to the air: 64 lines out of it, each at most REACH inches long
REACH=1.6
def openness(t,ids,N,rays=64):
    i=np.arange(rays)+.5;ph=np.pi*(1+5**.5)*i;z=np.sqrt(1-i/rays);r=np.sqrt(1-z*z);L=np.stack([r*np.cos(ph),r*np.sin(ph),z],1)
    A,E1,E2=(B[t[:,0]],B[t[:,1]]-B[t[:,0]],B[t[:,2]]-B[t[:,0]]);C=B[t].mean(1);out=np.zeros(len(ids))
    for k,v in enumerate(ids):
        n=N[v];a=np.cross(n,[0,0,1.] if abs(n[2])<.9 else [1.,0,0]);a/=np.linalg.norm(a);d=L@np.stack([a,np.cross(n,a),n]);p=B[v]+n*.02
        m=np.linalg.norm(C-p,axis=1)<REACH+.4;h=np.cross(d[:,None],E2[m][None]);q=(h*E1[m]).sum(-1);f=1/np.where(np.abs(q)<1e-9,1e-9,q);s=p-A[m];u=f*(h*s).sum(-1);c=np.cross(s,E1[m]);w=f*(d@c.T);x=f*(E2[m]*c).sum(-1)
        x=np.where((u>=0)&(w>=0)&(u+w<=1)&(x>1e-4),x,9.);x=x.min(1);out[k]=np.minimum(1,x/REACH).mean()
    return out
t=tris(quads+eyes);N=normals(t);U=np.unique(t);ao=np.ones(len(B));ao[U]=openness(t,U,N)
quads=[f for f in quads if max(ao[f])>.10]                        # the inside of the mouth and nose is never seen
t=tris(quads+eyes);U=np.unique(t)
# left and right are the same: the middle's points come first, then the right side's, then the left side's in the same order, which the page fills in itself
mid=U[np.abs(B[U,0])<.004];right=U[B[U,0]>=.004];left=U[B[U,0]<=-.004];far=((B[right][:,None]*[-1,1,1]-B[left][None])**2).sum(-1);pair=far.argmin(1);print('mirror off by',far.min(1).max()**.5,len(mid),len(right),len(left));assert len(set(pair))==len(left)==len(right)
U=np.r_[mid,right,left[pair]];new=np.full(len(B),-1);new[U]=np.arange(len(U));n,mids=len(U),len(mid);H=U[:mids+len(right)]
lip=np.linalg.norm(T('mouth/mouth-upperlip-volume-incr','mouth/mouth-lowerlip-volume-incr'),axis=1);lip=np.clip(lip/.02,0,1)
eye=np.zeros(len(B));ear=np.linalg.norm(T('ears/l-ear-scale-incr','ears/r-ear-scale-incr'),axis=1);ear=(ear>.45*ear.max())&(np.abs(B[:,0])>2.9)&(np.abs(B[:,2]+.65)<1.2);eye[ear]=.4;eye[eyeL]=1;eye[eyeR]=1
for E in(eyeL,eyeR):                                              # the edges of the lids, for lashes: skin that touches the eyeball
    c=B[E].mean(0);r=np.linalg.norm(B[E]-c,axis=1).mean();d=np.linalg.norm(B-c,axis=1)-r;lip=np.where((d<.16)&(eye<.3),np.clip(1-(d-.04)/.12,0,1),lip);print('eye',c.round(2),'radius',r.round(2))
q=B[ear&np.isin(np.arange(len(B)),U)];print('ear',q.min(0).round(2),q.max(0).round(2))
q=B[(lip>.5)&(B[:,2]<-1)];print('lips',q.min(0).round(2),q.max(0).round(2))
b=lambda a:base64.b64encode(a.tobytes()).decode()
out=['// Made by face.py from MakeHuman\'s sculpted head (public domain, CC0 1.0). p: places, i: triangles, open: how open to the air, lip: which points are lip (or the edge of an eyelid, higher up), eye: 1 an eyeball, .4 an ear, dials: how far each dial moves each point','window.LIVE.face={n:%d,mid:%d,k:%g,'%(n,mids,1/3000),' p:"%s",'%b(np.round(B[H]*3000).astype('<i2')),' i:"%s",'%b(new[t].astype('<u2')),' open:"%s",lip:"%s",eye:"%s",'%tuple(b(np.round(x[H]*255).astype('u1')) for x in(ao,lip,eye)),' dials:{']
size={}
for k,d in DIALS.items():
    d=to(d[H]);m=np.abs(d).max()/127;out.append('  %s:[%.6g,"%s"],'%(k,m,b(np.round(d/m).astype('i1'))));size[k]=round(float(m*127),2)
out.append(' }};');s='\n'.join(out)+'\n';open('face-data.js','w').write(s)
import zlib;print(len(U),'points',len(t),'triangles',len(s),'bytes',len(zlib.compress(s.encode(),9)),'zipped; furthest each dial moves a point, in:',size)
