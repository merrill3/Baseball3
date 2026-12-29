# 7b2f11 (664), part 4: our recorded balls worked out again on paper (nothing played): who could stop each, and where, by a leg rule and a rule for the place. Sizes only, nothing fitted for use.   python3 -I -W ignore place11.py CHECK | PLACE | HOLD
import sys; A=sys.argv[1:]; sys.path.insert(0,'../r24-07b2f9b'); src=open('by11.py').read().split("if A[0]=='BANDS'")[0]; sys.argv=['x','NONE','like2']; exec(src); ARM='like2'; W=A[0]
F6=[0,3,6,10,15,20,99]; r=RR; NR=27   # places 40 .. 170 ft
def getlegs():
    L=[]
    for q in SEEDS: a=np.fromfile('/root/w/s651/%s-%d.f32'%(ARM,q),'f4').reshape(-1,102); g=np.fromfile('/root/w/s651/%s-%d.f32.legs'%(ARM,q),'f4').reshape(-1,52); k=(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); L.append(g[k])
    return np.concatenate(L).astype(float)
o0,T,Dd=ours(ARM,SEEDS); G=getlegs(); n=len(o0); T=T[:,:NR].copy(); Dd=Dd[:,:NR]; r=r[:NR]; bad=T<0; T[bad]=np.nan
H=np.array([np.interp(r,np.arange(40,181,10),np.where(h<0,0,h)) for h in G[:,20:35]]) ; land=G[:,36]; air=(r[None,:]<land[:,None])
X,Y=r*np.sin(np.radians(Dd)),r*np.cos(np.radians(Dd)); S=np.stack([np.c_[o0['x%d'%p],o0['y%d'%p]] for p in (3,4,5,6)],1); R0=np.hypot(S[...,0],S[...,1])
def runT(d,v): d=np.maximum(d,0); a=20.; k=v*v/(2*a); return np.where(d<=k,np.sqrt(2*d/a),v/a+(d-k)/v)
def runD(t,v): t=np.maximum(t,0); a=20.; return np.where(t<v/a,a*t*t/2,v*v/(2*a)+v*(t-v/a))
V0={3:(-.1,1.7),4:(0,1.2),5:(-.1,1.7),6:(0,1.2)}
FORM={'today':dict(after=V0,quick=(.22,4.9,.17,.66)),
 'P0':dict(after={3:(-.1,1.7),4:(.044,1.2),5:(-.026,1.7),6:(.044,1.2)},quick=(.066,5.53,.45,.55),edge={0:(.198,.231,.052)}),
 'Q0':dict(after={3:(-.1,1.7),4:(.034,1.2),5:(-.043,1.7),6:(.034,1.2)},quick=(.072,5.56,.45,.5),edge={0:(.117,.231,.052),3:(.198,.231,.052)},q1=(.066,5.53,.45,.55),back={4:.031,5:.031,6:.031},k=2.8),
 'N1':dict(after={3:(-.1,1.7),4:(.015,1.2),5:(.091,1.33),6:(-.004,1.2)},quick=(.066,4.69,.45,.42),edge={0:(.131,.232,.023),3:(.198,.231,.052)},q1=(.066,5.53,.45,.55),back={4:.068,5:.062,6:.068},k=2.64)}
def margins(form):   # seconds to spare at each place, each man: by the form's legs (and never better than his own), his own, feet short of it; the share of a backhand
    F=FORM[form]; M=[];OWN=[];GAP=[];BK=[]
    for i,p in enumerate((3,4,5,6)):
        a0,s=F['after'][p]; re,v=G[:,i*4,None],G[:,i*4+1,None]; dx,dy=X-S[:,i,0,None],Y-S[:,i,1,None]; d=np.hypot(dx,dy); c=dx*S[:,i,1,None]-dy*S[:,i,0,None]; q=(d*R0[:,i,None])**2; sw=np.sqrt(1+(s*s-1)*c*c/np.maximum(q,1e-9)); b=np.clip(-c/r/4,0,1) if F.get('back',{}).get(p) else np.zeros_like(d); bs=F.get('back',{}).get(p,0)
        own=T-re-runT(d-4.4,v); u=T-re-a0-bs*b; m=np.minimum(u-runT((d-4.4)*sw,v),own); g=np.maximum(np.maximum(0,d-4.4-runD(u,v)/sw),np.maximum(0,d-4.4-runD(T-re,v))); ok=np.where(air,H<=10,H<=5)&~np.isnan(T); M.append(np.where(ok,m,-9)); OWN.append(np.where(ok,own,-9)); GAP.append(np.where(ok,g,99)); BK.append(b)
    return [np.stack(z,1) for z in (M,OWN,GAP,BK)]
ends=(np.isnan(T[:,17]))   # the ball never got 125 ft from home: the infield has it whatever the rule
def work(form,place=None,strict=False,hot=True,MG=None):   # chance an outfielder ends with it; where the first man meets it, how long after the bat, his most seconds to spare
    F=FORM[form]; M,OWN,GAP,BK=MG or margins(form); N=np.arange(n); f=M>=0; k0=(OWN>=0).argmax(2); can=f.any(2); easy=M.max(2)
    if place is None: k=np.where(can,k0,NR-1)   # today's: the earliest place his own legs reach, once the form's legs say he has it
    else:
        kt=np.clip(np.ceil((place-40)/5),0,NR-1).astype(int); on=np.arange(NR)[None,None,:]>=kt[...,None]
        if strict: at=np.take_along_axis(M,kt[...,None],2)[...,0]>=0; can,k=at,kt
        else: g=f&on; can2=g.any(2); k=np.where(can2,g.argmax(2),np.where(can,NR-1-f[:,:,::-1].argmax(2),NR-1)); 
    t=np.where(can,np.take_along_axis(np.nan_to_num(np.broadcast_to(T[:,None,:],M.shape),nan=9.),k[...,None],2)[...,0],99.)
    nearm=np.where((GAP<=4),M,-9)
    if strict and place is not None: nearm=np.where(np.arange(NR)[None,None,:]==kt[...,None],nearm,-9)
    dive=nearm.max(2); pd_=np.where(dive>-.35,1/(1+np.exp(-(dive+.12)/.06)),0.)*(~can); pdm=pd_.max(1)
    i=t.argmin(1); any_=can.any(1); t1=t[N,i]; q=np.array([F.get('q1',F['quick']) if j==0 and 'q1' in F else F['quick'] for j in range(4)])[i]; h=np.minimum(q[:,2],q[:,0]*np.exp(np.clip(-q[:,1]*(t1-1),-50,5)))*hot
    t2=t.copy(); t2[N,i]=99; other=np.where(t2.min(1)<99,1.,np.where(np.arange(4)[None]==i[:,None],0,pd_).max(1)); 
    thru=np.where(any_,h*q[:,3]*(1-other),1-pdm); lost=np.where(any_,h,0)
    E=F.get('edge')
    if E and hot: e=np.array([E.get(p,E[0]) for p in (3,4,5,6)])[i]; kk=F.get('k',1)**BK[N,i,k[N,i]]; edge=np.minimum(.95,kk*e[:,0]*np.exp(-np.maximum(0,easy[N,i]-e[:,2])/e[:,1]))*any_; lost=lost+(1-lost)*edge
    who=(o0.who.values<2)|ends; thru=np.where(who,0,thru); return thru,np.where(any_,r[k[N,i]],np.nan),t1,np.where(any_,easy[N,i],dive.max(1)),lost,i
def ruler():
    out=[]
    U=None
    for s in (1,2,3): z=oursat(ARM,s+9); U=usual(z,False) if U is None else U; z['f'],z['near']=aside_(z,U); out.append(z)
    return out
def mlbs():
    U=usual(None,True); out=[]
    for s in (1,2,3): m=mine(s); m['f'],m['near']=aside_(m,U); out.append(m)
    return out
def place_of():   # MLB's middle (met11.py's rows, outs and errors, nobody on), feet from his start, by man, speed, feet aside -> feet from home for every man and ball
    P=np.load('/root/w/place664.npy'); ev=o0.ev.values; e=np.digitize(ev,[75,85,95]); th=np.where(np.isnan(np.where(bad[:,16],np.nan,Dd[:,16])),dg(o0.x,o0.y),Dd[:,16]); sd=np.abs(aside(S,th)); k=np.digitize(sd,[5,10,15,20]); return np.stack([R0[:,i]+P[i,e,k[:,i]] for i in range(4)],1)
