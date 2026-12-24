# The hands' hold on the bat just after contact: motion.py swing() asks this file how far to swing the two elbows and to turn the bat so that both forearms can really hold it (limits.py grip; motion.py strain).
# Nothing moves before contact but the elbows, so the bat's speed and its way through the ball stay as asked: the bat's own turn starts 4 ms after the ball is gone.
import math,numpy as np
T=np.concatenate([np.arange(-.2,-.05,.02),np.arange(.22,.8001,.02)]); N=np.arange(-.05,.2051,.005); FROM=5.       # degrees of strain let be
WS=np.array([3.,3.,2.,2.]); W0=np.array([55.,45.,60.,60.])      # what a jerk (degrees, second difference over 5 ms) and a turn away from the plain way cost
_C={}
def swivel(J,s,ph):                            # an elbow swung round the line from its shoulder to its wrist: the hand and the bat stay where they are
    a,w,e=J['sh'+s],J['wr'+s],J['elb'+s]; d=w-a; n=d/math.sqrt(d@d); c=a+n*((e-a)@n); p=e-c; r=ph*math.pi/180; return c+p*math.cos(r)+np.array([n[1]*p[2]-n[2]*p[1],n[2]*p[0]-n[0]*p[2],n[0]*p[1]-n[1]*p[0]])*math.sin(r)
_s=np.linspace(0,1,9)[:,None]
def apart(a,b,c,d):                            # the two forearms' distance, inches
    p=a+(b-a)*_s; e=d-c; k=np.clip((p-c)@e/(e@e),0,1)[:,None]; return math.sqrt((((p-c)-k*e)**2).sum(1).min())
def axes(J,b): u=J['up']-b*(J['up']@b); u=u/math.sqrt(u@u); return u,np.cross(b,u)
def turned(b,ax,v):                            # the bat's direction turned v = (up, across) degrees
    x=b+ax[0]*math.tan(v[0]*math.pi/180)+ax[1]*math.tan(v[1]*math.pi/180); return x/math.sqrt(x@x)
def tracks(st,quick=False):              # quick: only the ribs, for the guard, which tries many settings
    k=(quick,*sorted(st.items()))
    if k in _C: return _C[k]
    import motion as M; g=st.get('girth',0.); PB=np.arange(30,-76,-5.); R=np.arange(-.3,.9001,.005); m0=int(round((N[0]+.3)/.005))
    def ribs(ts):                              # at each moment the turn that costs least (overlap past .6 in against degrees of turn), then smoothed so it comes and goes gently
        W=np.zeros(len(ts))
        for i,t in enumerate(ts):
            J=M.swing(t,**st,raw=1); ax=M.ribs(J,J['t']); Js[round(t,3)]=(J,ax)
            if J['letgo']>.9 or M.overlap(J,t,g,None,ax)<=M.OK: continue
            c=np.array([5*max(0,M.overlap(J,t,g,swivel(J,'B',p),ax)-M.OK)**2+(p/M.TURN)**2 for p in PB]); j=int(c.argmin()); d=0.
            if 0<j<len(PB)-1: a,m,e=c[j-1:j+2]; d=.5*(a-e)/max(1e-6,a-2*m+e)
            W[i]=PB[j]-5*d
        return W
    Js={}; ts=np.concatenate([T[:8],N[::4] if quick else N,T[8:]]); w=np.interp(R,ts,ribs(ts)); q=np.exp(-.5*(np.arange(-12,13)*.005/.018)**2); q/=q.sum(); a=np.array([w[max(0,i-4):i+5].min() for i in range(len(w))]); F=np.zeros((len(R),4)); F[:,0]=np.convolve(np.pad(a,12,'edge'),q,'valid')
    # around contact: elbows and bat together, moment by moment but tied to their neighbours (a small least-squares fit; Gauss-Newton)
    n=len(N); base=F[m0:m0+n,0].copy(); X=np.zeros((n,4)); X[:,0]=base; free=np.ones((n,4)); free[N<.002,2:]=0; free[[0,1,-1,-2]]=0; free[:4,1]=0
    def res(i,x):
        J,ax=Js[round(N[i],3)]; Q=dict(J,elbB=swivel(J,'B',x[0]),elbF=swivel(J,'F',x[1])); b=J['bat'][1]; b=turned(b,axes(J,b),x[2:]) if x[2] or x[3] else b; o=[0.,0.]
        if N[i]>-.03: o=[max(0,M.strain(Q,'B',b)-FROM)/M.HOLD*4*(J['letgo']<.02),max(0,M.strain(Q,'F',b)-FROM)/M.HOLD*4]
        o.append(2*max(0,3.-apart(Q['elbF'],Q['wrF'],Q['elbB'],Q['wrB'])) if J['letgo']<.02 and N[i]>0 else 0.)
        return np.array(o+[2.2*max(0,M.overlap(J,N[i],g,Q['elbB'],ax)-M.OK)])
    if not quick and any(res(i,X[i])[:2].max()>0 for i in range(n)):
        c2=np.zeros((n-2,n)); r=np.arange(n-2); c2[r,r]=1; c2[r,r+1]=-2; c2[r,r+2]=1; fr=free.ravel()>0; S=np.zeros((4*n,4*n))
        for j in range(4): S[j::4,j::4]=c2.T@c2/WS[j]**2+np.eye(n)/W0[j]**2
        ref=np.zeros((n,4)); ref[:,0]=base; best=(1e9,X); worst=lambda X:max(res(i,X[i])[:2].max() for i in range(n))
        for up,ac in((0,0),(20,0),(0,16)):     # the bat can pass the line of the front forearm on either side: the plain way first, then a start from each of the other two
            X=ref.copy(); z=np.clip(1-np.abs(N-.036)/.034,0,1); X[:,2]=up*z; X[:,3]=ac*z; X*=np.where(free>0,1,0) if up or ac else 1; X[:,0]=base; last=1e9
            for it in range(12):
                H=S.copy(); gr=S@(X-ref).ravel(); f=.5*(X-ref).ravel()@gr
                for i in range(n):
                    r0=res(i,X[i]); f+=.5*r0@r0
                    if r0.any(): A=np.stack([(res(i,X[i]+2*e)-res(i,X[i]-2*e))/4 for e in np.eye(4)],1); s_=slice(4*i,4*i+4); H[s_,s_]+=A.T@A; gr[s_]+=A.T@r0
                if f<best[0]: best=(f,X.copy())
                if abs(last-f)<.003*f: break
                last=f; d=np.zeros(4*n); d[fr]=np.linalg.solve(H[np.ix_(fr,fr)]+np.eye(fr.sum())*.002,-gr[fr]); X=X+np.clip(d,-8,8).reshape(n,4)*(1 if it<7 else .5)
            if worst(best[1])*M.HOLD/4<2: break
        F[m0:m0+n]=best[1]
    f=M.Aki(R,F,axis=0); _C[k]=lambda t:f(min(.9,max(-.3,t))); return _C[k]
