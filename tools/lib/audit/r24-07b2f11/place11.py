# 7b2f11 (664), part 4, mended in 7b2f11b (665): our recorded balls worked out again on paper (nothing played): who could stop each, and where, by a leg rule and a rule for the place. Sizes only, nothing fitted for use.   python3 -I -W ignore place11.py CHECK | PLACE | HOLD | CLOCK
# The mend (its CHECK failed as first written, 213.1 for 197.1 through of 1,000): places every 2.5 ft; a ball in the air is a chance by the seconds to spare (the engine's catchAt, catchSd, turn and back), not a sure stop; past 125 ft whoever gets there first by his OWN legs has it, which the leg rule (BALL.after) doesn't touch.
import sys; A=sys.argv[1:]; W=A[0]; sys.path.insert(0,'../r24-07b2f9b')
if W in ('CHECK','CLOCK'): sys.argv=['x']; sys.path.insert(0,'.'); from lib651 import *; SEEDS=(631,632,633,634)
else: src=open('by11.py').read().split("if A[0]=='BANDS'")[0]; sys.argv=['x','NONE','like2']; KEEP=A[:]; exec(src); A=KEEP; W=A[0]   # by11.py's own A and W overwrite ours
ARM=next((a[4:] for a in A if a.startswith('ARM=')),'like2'); F6=[0,3,6,10,15,20,99]; STEP=2.5; r=np.arange(40,200.1,STEP).astype('f4'); NR=len(r); FAR=float(next((a[4:] for a in A if a.startswith('FAR=')),190)); LAST=int(np.searchsorted(r,170.1))
def getlegs():
    L=[]
    for q in SEEDS: a=np.fromfile('/root/w/s651/%s-%d.f32'%(ARM,q),'f4').reshape(-1,102); g=np.fromfile('/root/w/s651/%s-%d.f32.legs'%(ARM,q),'f4').reshape(-1,52); k=(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); L.append(g[k])
    return np.concatenate(L).astype(float)
def fine(Z):   # a table by 5 ft (40 ..) onto r
    x=(r-40)/5; a=np.floor(x).astype(int); w=(x-a).astype('f4'); b=np.minimum(a+1,Z.shape[1]-1); y=Z[:,a]*(1-w)+np.where(w>0,Z[:,b],0)*w; return y.astype('f4')
o0,T,Dd=ours(ARM,SEEDS); G=getlegs(); n=NB=len(o0); T=np.where(T<0,np.nan,T); Dd=np.where(Dd<-90,np.nan,Dd); T5,D5=T,Dd; T,Dd=fine(T),fine(Dd)
H=np.stack([np.interp(r,np.arange(40,181,10),np.where(h<0,0,h)) for h in G[:,20:35]]).astype('f4'); land=G[:,36]; air=(r[None,:]<land[:,None])
X,Y=r*np.sin(np.radians(Dd)),r*np.cos(np.radians(Dd)); S=np.stack([np.c_[o0['x%d'%p],o0['y%d'%p]] for p in (3,4,5,6)],1).astype('f4'); R0=np.hypot(S[...,0],S[...,1])
def runT(d,v): d=np.maximum(d,0); a=20.; k=v*v/(2*a); return np.where(d<=k,np.sqrt(2*d/a),v/a+(d-k)/v)
def runD(t,v): t=np.maximum(t,0); a=20.; return np.where(t<v/a,a*t*t/2,v*v/(2*a)+v*(t-v/a))
V0={3:(-.1,1.7),4:(0,1.2),5:(-.1,1.7),6:(0,1.2)}
FORM={'today':dict(after=V0,quick=(.22,4.9,.17,.66)),
 'today, no second try':dict(one=1,after=V0,quick=(.22,4.9,.17,.66)),
 'P0':dict(one=1,after={3:(-.1,1.7),4:(.044,1.2),5:(-.026,1.7),6:(.044,1.2)},quick=(.066,5.53,.45,.55),edge={0:(.198,.231,.052)}),
 'Q0':dict(one=1,after={3:(-.1,1.7),4:(.034,1.2),5:(-.043,1.7),6:(.034,1.2)},quick=(.072,5.56,.45,.5),edge={0:(.117,.231,.052),3:(.198,.231,.052)},q1=(.066,5.53,.45,.55),back={4:.031,5:.031,6:.031},k=2.8),
 'N1':dict(one=1,after={3:(-.1,1.7),4:(.015,1.2),5:(.091,1.33),6:(-.004,1.2)},quick=(.066,4.69,.45,.42),edge={0:(.131,.232,.023),3:(.198,.231,.052)},q1=(.066,5.53,.45,.55),back={4:.068,5:.062,6:.068},k=2.64)}
def margins(form):   # seconds to spare at each place, each man: by the form's legs (and never better than his own), his own, feet short of it; the share of a backhand
    F=FORM[form]; M,OWN,GAP,BK,ONE=[np.empty((NB,4,NR),'f4') for _ in range(5)]; low=(H<=5)&~np.isnan(T)&(r<=170)
    for i,p in enumerate((3,4,5,6)):
        a0,s=F['after'][p]; re,v=G[:,i*4,None].astype('f4'),G[:,i*4+1,None].astype('f4'); dx,dy=X-S[:,i,0,None],Y-S[:,i,1,None]; d=np.hypot(dx,dy); c=dx*S[:,i,1,None]-dy*S[:,i,0,None]; q=(d*R0[:,i,None])**2; sw=np.sqrt(1+(s*s-1)*c*c/np.maximum(q,1e-9)); bs=F.get('back',{}).get(p,0); b=np.clip(-c/r/4,0,1) if bs else np.zeros_like(d)
        own=T-re-runT(d-4.4,v); u=T-re-a0-bs*b; m=np.minimum(u-runT((d-4.4)*sw,v),own); g=np.maximum(np.maximum(0,d-4.4-runD(u,v)/sw),np.maximum(0,d-4.4-runD(T-re,v))); M[:,i]=np.where(low,m,-9); ONE[:,i]=np.where((H<=5)&~np.isnan(T),m,-9); OWN[:,i]=np.where((H<=5)&~np.isnan(T),own,-9); GAP[:,i]=np.where(low,g,99); BK[:,i]=b
    return M,OWN,GAP,BK,(ONE if F.get('one') else OWN)   # the last: whose legs he has past 125 ft (BALL.way.one: the form's; else his own)
def aircatch():   # the best man in the air by his own legs: his chance, who, his seconds after the bat
    ok=air&(H<=np.where(r>=60,10,8.5))&~np.isnan(T)&(land[:,None]>40); m=np.full((n,4),-9.,'f4'); t=np.full((n,4),9.,'f4')
    for i in range(4):
        re,v=G[:,i*4,None],G[:,i*4+1,None]; d=np.hypot(X-S[:,i,0,None],Y-S[:,i,1,None]); ov=np.maximum(0,r[None]-R0[:,i,None]); turn=.008*ov+.3*np.minimum(1,ov/10); k=T-turn-re-runT(d-4.4,v); g=d-4.4-runD(T-turn-re,v); k=np.where(ok&(g<=4),k,-9); a=k.argmax(1); m[:,i]=k[np.arange(n),a]; f=np.where((k>=0).any(1),(k>=0).argmax(1),a); t[:,i]=T[np.arange(n),f]
    i=m.argmax(1); N=np.arange(NB); b=m[N,i]; return np.where(b>-.4,np.where(b>=.35,1,1/(1+np.exp(-(b-.045)/.09))),0.),i,np.nan_to_num(t[N,i],nan=9.),b
AIR=aircatch()
ENDS_=np.isnan(T5[:,17])   # the ball never got 125 ft from home: the infield has it whatever the rule
Tn=np.nan_to_num(T,nan=9.)
def work(form,place=None,strict=False,hot=True,MG=None):   # chance an outfielder ends with it; where the first man meets it, how long after the bat, his most seconds to spare; the chance it is lost; who
    F=FORM[form]; M,OWN,GAP,BK,PICK=MG or margins(form); N=np.arange(NB); f=M>=0; k0=(OWN>=0).argmax(2); can=f.any(2); easy=M.max(2)
    if place is None: k=np.where(can,k0,LAST-1)   # today's: the earliest place his own legs reach, once the form's legs say he has it
    else:
        kt=np.clip(np.rint((place-40)/STEP),0,LAST-1).astype(int); on=np.arange(NR)[None,None,:]>=kt[...,None]
        if strict: at=np.take_along_axis(M,kt[...,None],2)[...,0]>=0; can,k=at,kt
        else: g=f&on; k=np.where(g.any(2),g.argmax(2),np.where(can,NR-1-f[:,:,::-1].argmax(2),LAST-1))   # there or deeper; if he can't, as deep as he can
    t=np.where(can,Tn[N[:,None],k],99.); q=np.array([F.get('q1',F['quick']) if j==0 and 'q1' in F else F['quick'] for j in range(4)]); H_=lambda j,s:np.minimum(q[j,2],q[j,0]*np.exp(np.clip(-q[j,1]*(s-1),-50,5)))*hot
    nearm=np.where(GAP<=4,M,-9)
    if strict and place is not None: nearm=np.where(np.arange(NR)[None,None,:]==kt[...,None],nearm,-9)
    dive=nearm.max(2); pd_=np.where(dive>-.35,1/(1+np.exp(-(dive+.12)/.06)),0.)*(~can); pdm=pd_[N,dive.argmax(1)]
    i=t.argmin(1); any_=can.any(1); t1=t[N,i]; h=H_(i,t1); past=q[i,3]
    far=((PICK>=0)&(r>=125)&(r<=FAR)).any(2); late=((PICK>=1.5)&(r>=125)&(r<=FAR)).any(2); fa=far.any(1); not_i=lambda Z:(Z&(np.arange(4)[None]!=i[:,None])).any(1)
    other=not_i(can)|not_i(far)|late[N,i]; thruG=np.where(any_,h*past*(~other),(1-pdm)*(~fa)); lost=np.where(any_,h,0)
    E=F.get('edge')
    if E and hot: e=np.array([E.get(p,E[0]) for p in (3,4,5,6)])[i]; kk=F.get('k',1)**BK[N,i,k[N,i]]; edge=np.minimum(.95,kk*e[:,0]*np.exp(-np.maximum(0,easy[N,i]-e[:,2])/e[:,1]))*any_; lost=lost+(1-lost)*edge
    pa,ia,ta,ma=AIR; ha=H_(ia,ta); g1=ha*q[ia,3]; g0=(1-g1)*np.where(pa>.5,(1-ha/np.maximum(1-g1,1e-9)*(1-q[ia,3])),1)*(1-pa); away=g1*(ma>-.4)+np.where(ma>-.4,g0,1); alone=(ma>-.4)&any_&(ia==i)   # he had his chance in the air: he hasn't a second
    thru=away*np.where(alone,(~not_i(far))&(~late[N,i]),thruG)
    thru=np.where((o0.who.values<2)|ENDS_,0,thru); return thru,np.where(any_,r[k[N,i]],np.nan),t1,np.where(any_,easy[N,i],dive.max(1)),lost,i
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
    P=np.load('/root/w/place664.npy'); ev=o0.ev.values; e=np.digitize(ev,[75,85,95]); th=np.where(np.isnan(D5[:,16]),dg(o0.x,o0.y),D5[:,16]); sd=np.abs(aside(S,th)); k=np.digitize(sd,[5,10,15,20]); return np.stack([R0[:,i]+P[i,e,k[:,i]] for i in range(4)],1)
