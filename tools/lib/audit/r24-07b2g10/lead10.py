# 7b2g10 part 1's reader: the bat at contact from its markers. Contact = the first step the barrel falls off its own smooth path; everything is read from frames before it. The files' times are 360 a second rounded to whole thousandths, each swing with its own start, found by which start makes the barrel's speed smooth.
# Writes /root/obp/lead.pkl (a row a swing, never committed).   python -I -W ignore lead10.py [test]
import sys,os,pickle,numpy as np,pandas as pd; from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); RAD=np.pi/180; MPH=1000/17.6; TIP=6.; R='/home/user/drivelineresearch/openbiomechanics/baseball_hitting/data/'
unit=lambda v:v/np.linalg.norm(v,axis=-1,keepdims=True)
def clock(P,c):   # times in thousandths, whole numbers, with the start that makes the barrel's speed smoothest over frames c-24 to c-6
    k=np.arange(max(0,c-24),c-5); b=(9e9,0)
    for ph in np.arange(0,1,.04):
        t=np.floor(k/.36+ph+1e-9); v=np.linalg.norm(np.diff(P[k],axis=0),axis=1)/np.diff(t)*MPH; m=(t[1:]+t[:-1])/2; m=m-m.mean(); e=np.std(v-np.polyval(np.polyfit(m,v,3),m))
        if e<b[0]: b=(e,ph)
    return np.floor(np.arange(len(P))/.36+b[1]+1e-9),b[0]
def hitat(P,t,c,drop=4.):   # last frame before the ball, and the moment of contact inside the step after it
    v=np.linalg.norm(np.diff(P,axis=0),axis=1)/np.diff(t)*MPH; m=(t[1:]+t[:-1])/2
    for k in range(c-8,min(c+6,len(v)-2)):   # step k goes from frame k to k+1
        i=np.arange(k-9,k); f=np.polyfit(m[i]-m[k],v[i],2); e=f[-1]-v[k]
        if e>drop and f[-1]-v[k+1]>drop: after=min(v[k+1],v[k]); w=np.clip((v[k]-after)/max(f[-1]-after,1e-6),0,1); return k,t[k]+w*(t[k+1]-t[k]),f[-1]-after
    return None,None,None
def smooth(Y,t,k,t0,ms,deg):   # polynomial over the last ms thousandths before the ball: value and rate (per thousandth) at t0
    i=np.arange(len(t)); i=i[(i<=k)&(t>=t[k]-ms)]; X=np.vander(t[i]-t[k],deg+1,increasing=True); B=np.linalg.lstsq(X,Y[i],rcond=None)[0]; u=np.atleast_1d(t0)-t[k]; V=np.vander(u,deg+1,increasing=True); W=np.zeros_like(V); W[:,1:]=V[:,:-1]*np.arange(1,deg+1); return V@B,W@B,np.sqrt(((X@B-Y[i])**2).mean())
def square(cl,ti):   # hit3's own line along the bat (toward the tip) for a climb and a tilt, pointing taken out: x to the pitcher, y to the pull side, z up
    t,c=ti*RAD,cl*RAD; n3=np.cos(t); n1=-np.tan(c)*n3; n2=-np.sqrt(np.maximum(1e-6,1-n3**2-n1**2)); n=unit(np.stack([n1,n2,n3],-1)); v=np.stack([np.cos(c),0*c,np.sin(c)],-1); return np.cross(n,v)*-1,n
def measures(p,v,a,path):   # p v a at one moment (pull side +), path the sweet spot over the last 40 thousandths
    sp=np.linalg.norm(v)*MPH; vh=unit(v); lead=np.degrees(np.arcsin(vh@a)); cl=np.degrees(np.arcsin(vh[2])); ad=np.degrees(np.arctan2(v[1],v[0])); U=np.linalg.svd(path-path.mean(0))[2][2]; U=U*np.sign(U[2]); tilt=np.degrees(np.arccos(U[2])); off=np.degrees(np.arcsin(a@U)); hang=np.degrees(np.arcsin(-a[2]))
    c,s=np.cos(ad*RAD),np.sin(ad*RAD); q=np.array([a[0]*c+a[1]*s,-a[0]*s+a[1]*c,a[2]]); w,_=square(np.array(cl),np.array(max(tilt,abs(cl)+.5))); w=w*np.sign(w@q); turn=np.degrees(np.arctan2(q[1],q[0])-np.arctan2(w[1],w[0])); turn=(turn+180)%360-180; iq=q-(q@(_))*_; vv=np.array([np.cos(cl*RAD),0,np.sin(cl*RAD)]); inpl=np.degrees(np.arcsin(unit(iq)@vv))
    return dict(speed=sp,lead=lead,along=sp*np.sin(lead*RAD),climb=cl,ad=ad,tilt=tilt,offplane=off,hang=hang,hangsq=np.degrees(np.arcsin(-w[2])),turn=turn,inplane=inpl,haa=np.degrees(np.arctan2(q[1],q[0])))
TAU=np.arange(0,16)
def swing(P,A,c,ms=45,deg=5):   # P: sweet spot, A: knob-to-tip line, by frame; c the table's contact frame
    t,rough=clock(P,c); k,tc,jolt=hitat(P,t,c)
    if k is None or k<30: return None
    p,v,e=smooth(P,t,k,tc,ms,deg); a,da,_=smooth(A,t,k,tc,ms,deg); a=unit(a); i=(t>=tc-40)&(np.arange(len(t))<=k); pp=np.vstack([P[i],p]); o=measures(p[0],v[0],a[0],pp); o.update(k=k,tc=tc,rough=rough,jolt=jolt,noise=e,px=p[0,0],py=p[0,1],pz=p[0,2],pullv=0.)
    p,v,_=smooth(P,t,k,tc-TAU,45,5); a,_,_=smooth(A,t,k,tc-TAU,45,5); a=unit(a); vh=unit(v); o['Llead']=np.degrees(np.arcsin((vh*a).sum(1))); o['Lcl']=np.degrees(np.arcsin(vh[:,2])); o['Lad']=np.degrees(np.unwrap(np.arctan2(v[:,1],v[:,0]))); o['Lsp']=np.linalg.norm(v,axis=1)*MPH; o['Lhang']=np.degrees(np.arcsin(-a[:,2])); o['Lhaa']=np.degrees(np.unwrap(np.arctan2(a[:,1],a[:,0]))); return o
def fake(lead,n=300,noise=.012,seed=1):   # a rigid bat: the barrel turned about its knob end, the knob moving so that the line leads by `lead` at contact; times rounded, jolt at contact, noise in inches
    r=np.random.default_rng(seed); O=[]
    for _ in range(n):
        ph=r.uniform(); k=np.arange(160); t=np.floor(k/.36+ph); tc=t[120]+r.uniform(0,2.7); w=r.uniform(38,46)/1000*np.array([0,0,1]); sp=r.uniform(62,75)/MPH; cl,ti=r.uniform(-5,20)*RAD,r.uniform(24,42)*RAD; L=lead*RAD
        f=np.array([np.cos(cl),0,np.sin(cl)]); a0,nn=square(np.degrees(np.array(cl)),np.degrees(np.array(ti))); a0=a0*np.sign(-a0[1]) if abs(a0[1])>.1 else a0; a0=a0*np.cos(L)+f*np.sin(L); nn=nn*np.sign((np.cross(nn,a0))@f); v0=sp*f; rl=33.4-TIP; om=nn*r.uniform(.036,.044); vk=v0-np.cross(om,a0*rl); acc=r.normal(0,.0006,3)
        def at(s): th=np.linalg.norm(om)*s; u=unit(om); a=a0*np.cos(th)+np.cross(u,a0)*np.sin(th)+u*(u@a0)*(1-np.cos(th)); return a,vk*s+.5*acc*s*s
        P=np.zeros((160,3)); A=np.zeros((160,3))
        for i in range(160):
            s=t[i]-tc; a,kn=at(min(s,0)); q=kn+a*rl
            if s>0: q=q+.6*v0*s
            X=np.array([kn if s<=0 else q-a*rl,q+a*TIP])+r.normal(0,noise,(2,3)); A[i]=unit(X[1]-X[0]); P[i]=X[1]-A[i]*TIP
        o=swing(P,A,121+r.integers(0,4)); 
        if o: o['terr']=o['tc']-0; o['cl0'],o['ti0']=np.degrees(cl),np.degrees(ti); O.append(o)
    return pd.DataFrame(O)
def sess(x):
    u=list(x['use']); O=[]
    if not {0,1,2}<=set(u): return O
    T=x['T']; a=T[u.index(0)]; b=(T[u.index(1)]+T[u.index(2)])/2; L=np.linalg.norm(b-a); ax=(b-a)/L; s=(T-a)@ax; d=T-a-s[:,None]*ax; e1=unit(d[u.index(1)]); far=s>24
    q=a+ax*(L-TIP); sg=1 if x['side']=='R' else -1
    # a skin check: the far markers' middle by a circle through them, inches from the line used
    M=np.column_stack([d[far]@e1,d[far]@np.cross(ax,e1)]); z=np.linalg.lstsq(np.column_stack([2*M,np.ones(len(M))]),(M**2).sum(1),rcond=None)[0][:2] if far.sum()>=4 else np.full(2,np.nan)
    for ss,(Q,t,r,n) in zip(x['ss'],x['P']):
        if ss not in CT.index: continue
        P=np.einsum('nij,j->ni',Q,q)+t; A=np.einsum('nij,j->ni',Q,ax); K=P-A*(L-TIP); P[:,1]*=sg; A[:,1]*=sg; c=int(round(CT[ss]*360)); 
        if not np.isfinite(P[c-45:c+8]).all(): O.append(dict(ss=ss,bad='gap')); continue
        o=swing(P,A,c)
        if o is None: O.append(dict(ss=ss,bad='no jolt')); continue
        o.update(ss=ss,session=x['s'],bad='',late=o['k']-c,L=L,skin=np.hypot(*z)); O.append(o)
    return O
if __name__=='__main__':
    if 'test' in sys.argv:
        for L in (-3,0,3,9):
            f=fake(L); print('planted lead %+d: read %.2f, sd %.2f | along the bat %.1f mph | climb off by %.2f sd %.2f, tilt %.2f sd %.2f | off the plane %.2f | turn round the vertical %.2f | in the plane %.2f | the lead 10 thousandths before: %.1f'%(L,f.lead.mean(),f.lead.std(),f.along.mean(),(f.climb-f.cl0).mean(),(f.climb-f.cl0).std(),(f.tilt-f.ti0).mean(),(f.tilt-f.ti0).std(),f.offplane.mean(),f.turn.mean(),f.inplane.mean(),np.mean([x[10] for x in f.Llead])),len(f))
        sys.exit()
    j=pd.read_csv('/root/obp/raw/joint_angles.csv',usecols=['session_swing','contact_time']); CT=j.groupby('session_swing').contact_time.first()
    with Pool(4) as P: O=[o for q in P.map(sess,pickle.load(open('/root/obp/pose.pkl','rb')),chunksize=2) for o in q]
    d=pd.DataFrame(O); print('swings',len(d),d.bad.value_counts().to_dict()); d=d[d.bad==''].reset_index(drop=True); d.to_pickle('/root/obp/lead.pkl')
    print('the last clean frame against the table\'s contact frame:',d.late.value_counts().to_dict()); print('roughness left in the speed, mph, 10 50 90:',d.rough.quantile([.1,.5,.9]).round(2).tolist(),'| miss of the smooth path, inches:',d.noise.quantile([.1,.5,.9]).round(3).tolist(),'| the jolt, mph:',d.jolt.quantile([.1,.5,.9]).round(1).tolist(),'| skin check, inches:',d.groupby('session').skin.first().quantile([.1,.5,.9]).round(2).tolist())
