# 7b2g6 link 1's sizing: the off-center words on the turn of every touched ball by where the bat points and the pitch's height; nothing of foul or fair, nothing of direction. MLB's even games of 2024 and 2026; read on 2025 and the odd games.   HOW=shared|edge KEEP=g8|cH|none python -W ignore fit1.py NAME WORDS   (mid,sp,rise,fall,from,tilt,tz,tn,tad,sad)
from g6 import *; from scipy.special import ndtr,ndtri; HOW=os.environ.get('HOW','shared'); KW=os.environ.get('KEEP','g8'); KS=dict(g8=K0[:5],cH=json.load(open(ME6+'/../r24-07b2g5/arms/cH.json'))['SWING.hit.keep']+[0.])
DR=dict({'from':1.0},pow=1.9,mid=1.055); UE=np.array([-60,-50,-40,-30,-20,-10,0,10,20,30,35,40,45,50,55,60]); W0={'mid':0.,'sp':1.,'rise':-.0107,'fall':.1766,'from':42.,'tilt':0.,'tz':0.,'tn':0.,'tad':0.,'sad':0.}; H0={'mid':.05,'sp':.03,'rise':.006,'fall':.03,'from':1.5,'tilt':3.,'tz':2.,'tn':2.,'tad':.1,'sad':.02}
CSD=None
def ready1(x,n=300000,s=1):
    global CSD
    x=x[np.isfinite(x.x)&np.isfinite(x.m)]; x=x.sample(min(n,len(x)),random_state=s).reset_index(drop=True); r=np.random.default_rng(s); D=dict(q=np.clip((ndtr(x.by.values)-ndtr(x.bA.values))/(ndtr(x.bZ.values)-ndtr(x.bA.values)),0,1),roll=r.normal(size=len(x)),rd=r.uniform(-.5,.5,len(x)),ug=r.random(len(x)),out1=x.front0.values+1.6)
    vb,down=.915*x.v.values,-x.vaa.values; up,va=x.climb.values,x.bat0.values; D['line']=np.arctan2(vb*np.sin(down*RAD)+va*np.sin(up*RAD),vb*np.cos(down*RAD)+va*np.cos(up*RAD)); D['col']=(vb,va,down,up,1.25*x.vz.values); D['kg']=x.t.map(KG).values; D['k']=(x.csd.values/CSD0/DR['mid'])**DR['pow']; return x,D
KAIM=['a1','a2','a3','a4','a5']
def off1(x,D,W):   # the off-center place, inches, + the bat over the ball
    o=D['out1']; past=lambda w:w['fall']*np.maximum(0,o-w['from'])-w['rise']*np.clip(o-30,-20,20); m=x.m.values+past(W)-past(W0)-W['mid']-np.array([0.]+[W.get(k,0.) for k in KAIM])[D['kg']]; s=x.s.values*W['sp']*np.exp(W['sad']*(x.ad0.values-6)/10); A=ndtr((-HR-m)/s); Z=ndtr((HR-m)/s); v=m+s*ndtri(np.clip(A+D['q']*(Z-A),1e-9,1-1e-9)); a=abs(v); t=np.minimum(1,(a-1.)/(HR-1.)); return np.where(a>1.,np.sign(v)*(1.+(HR-1.)*D['k']*t/(1+(D['k']-1)*t)),v)
def turn1(x,D,W):   # what is read: launch less the tracked climb; and the ball's own turn before the tilt, launch, speed
    xx=np.clip(-off1(x,D,W)/HR,-.9995,.9995)
    if W['T3']: la,di,sp3=swing3(x,D,W,xx); return la+D['rd']-x.aa.values,xx,di,sp3,la
    vb,va,down,up,sp=D['col']; ml,me=collide(np.arcsin(xx)+D['line'],vb,va,down,up,sp); ml=np.where(ml-up>180,ml-360,np.where(ml-up<-180,ml+360,ml))
    if W['tilt']: ti=np.clip(W['tilt']-W['tz']*(x.z.values-2.25)+W['tad']*(x.ad0.values-6),0,75)*np.where(ml-up<0,W['tt'],1.)+W['tn']*D['roll']; la=up+np.arcsin(np.clip(np.sin((ml-up)*RAD)*np.cos(ti*RAD),-1,1))/RAD
    else:
        la=np.clip(ml,-89,89)
        if KW!='none': K=KS[KW]; g=np.where(abs(ml)>=90,1.,glance(K,xx,x.ad0.values)); ro=np.cos((np.clip(33.2-7*(x.z.values-2.25),15,45)+D['roll']*15)*RAD); la=np.where(D['ug']<g,np.arcsin(np.clip(np.sin(ml*RAD)*ro,-1,1))/RAD,la)
    return la+D['rd']-x.aa.values,xx,ml,me,la
def swing3(x,D,W,xx):   # the collision in three dimensions: the bat goes along its climb and direction on a plane that hangs `T3` degrees (Savant's own tilt); the pitch's speed along the bat is kept; its break counts by what of it lies across the bat. Launch, direction (pull +), speed
    ti=np.clip(W['T3']-W['T3z']*(x.z.values-2.25)+W['T3n']*D['roll'],3,70)*RAD; c=x.climb.values*RAD; ad=x.ad0.values*RAD; vb,down=.915*x.v.values,-x.vaa.values*RAD; va=x.bat0.values
    n3=np.cos(ti); n1=-np.tan(c)*n3; n2=-np.sqrt(np.maximum(1e-6,1-n3**2-n1**2)); nn=np.sqrt(n1**2+n2**2+n3**2); n1,n2,n3=n1/nn,n2/nn,n3/nn; v1,v3=np.cos(c),np.sin(c); a1,a2,a3=-v3*n2,v3*n1-v1*n3,v1*n2   # v x n, along the bat
    p1,p2,p3=-vb*np.cos(down)*np.cos(ad),vb*np.cos(down)*np.sin(ad),-vb*np.sin(down); bv,bn,ba=p1*v1+p3*v3,p1*n1+p2*n2+p3*n3,p1*a1+p2*a2+p3*a3; tow=np.where(x.R,-1,1)*x.hx.values*W['T3s']; spin=1.25*(x.vz.values*n3+tow*n2)
    th=np.arcsin(xx)+np.arctan2(-bn,-bv+va); co,si=np.cos(th),np.sin(th); Bn,Bt,An,At=bv*co+bn*si,-bv*si+bn*co,va*co,-va*si; H=dict(q=.2242,qs=.00091,grip=.2857,fric=.3); w=np.maximum(0,An-Bn); out=(1+H['q']+H['qs']*(160-np.hypot(va-bv,bn)))*w; g=H['grip']*(At-Bt-spin); sl=np.clip(g,-H['fric']*out,H['fric']*out); Vn,Vt=Bn+out,Bt+sl; ov,on=Vn*co-Vt*si,Vn*si+Vt*co
    ba=ba*W['bk']; o1,o2,o3=ov*v1+on*n1+ba*a1,on*n2+ba*a2,ov*v3+on*n3+ba*a3; sp=np.sqrt(o1**2+o2**2+o3**2); return np.arcsin(np.clip(o3/sp,-1,1))/RAD,(np.arctan2(o2,o1)+ad)/RAD,sp
W0.update(bk=1.,T3=0.,T3z=6.6,T3n=6.,T3s=1.); H0.update(bk=.1,T3=2.,T3z=1.,T3n=1.5,T3s=.15)
def hist1(u,c,w): h=np.zeros((28,17)); np.add.at(h,(c,np.digitize(u,UE)),w); return h
def hist2(u,k,w): h=np.zeros((6,17)); np.add.at(h,(k,np.digitize(u,UE)),w); return h
def cell1(d): return np.digitize(d.ad,AB)*4+np.digitize(d.z,ZB6)
def res1(O,T1): n=T1.sum(1,keepdims=True); a=T1/n; b=O/O.sum(1,keepdims=True); return ((b-a)/np.sqrt(a+.004)*np.sqrt(n/n.sum())*100).ravel()
W0.update({k:0. for k in ('a1','a2','a3','a4','a5')}); H0.update({k:.05 for k in ('a1','a2','a3','a4','a5')}); W0['tt']=1.; H0['tt']=.1
def vec(WD): return np.array([W0[w] if w not in('tilt','T3') else 32. for w in WD]),np.array([H0[w] for w in WD])
def mk1(v,WD): W=dict(W0); W.update(json.loads(os.environ.get('SET','{}'))); W.update({w:float(q) for w,q in zip(WD,v)}); return W
def gn(F,v,h,it=14):
    f=F(v); mu=.02
    for _ in range(it):
        J=np.column_stack([(F(v+np.eye(len(v))[i]*h[i])-F(v-np.eye(len(v))[i]*h[i]))/2 for i in range(len(v))]); A=J.T@J; ok=0
        for _ in range(7):
            s=np.clip(-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-6),J.T@f),-3,3); n=v+s*h; fn=F(n)
            if fn@fn<f@f: ok=1; break
            mu=mu*5+.01
        if not ok: break
        d=f@f-fn@fn; v,f=n,fn; mu/=4
        if d<.001*(f@f): break
    return v,f
CSD0=json.load(open(ME6+'/csd.json')) if os.path.exists(ME6+'/csd.json') else 1.
EVEN=lambda:pd.concat([mlb6((2024,),HOW,0),mlb6((2026,),HOW,0)])
if __name__=='__main__':
    NM,WD=ARG[1],[w for w in ARG[2].split(',') if w!='-']; x,D=ready1(ours6('g8')); c=cell1(x); E=EVEN(); TT=hist1(E.u.values,cell1(E),E.w.values); ONE=np.ones(len(x))
    if os.environ.get('PUT'): PW=dict(W0,**json.loads(os.environ['PUT'])); x2,D2=ready1(ours6('g8',s0=71),s=2); TT=hist1(turn1(x2,D2,PW)[0],cell1(x2),np.ones(len(x2)))   # a known change put in our own balls, to be read back
    KT=hist2(E.u.values,E.t.map(KG).values,E.w.values)
    def F(v): u=turn1(x,D,mk1(v,WD))[0]; r=res1(hist1(u,c,ONE),TT); return np.concatenate([r,.7*res1(hist2(u,D['kg'],ONE),KT)]) if 'a1' in WD else r
    v,h=vec(WD); f0=F(v)
    v,f=gn(F,v,h) if WD else (v,f0); W=mk1(v,WD); json.dump(W,open(ME6+'/out/w1-%s.json'%NM,'w')); u=turn1(x,D,W)[0]
    if not WD: print('replay less the game\'s own turn, 5 to 95',T(wq(u,ONE)-wq((x.la-x.aa).values,ONE),'%+.2f'))
    R=[('fit',TT)]+[(l,hist1(q.u.values,cell1(q),q.w.values)) for l,q in (('odd',pd.concat([mlb6((2024,),HOW,1),mlb6((2026,),HOW,1)])),('2025',mlb6((2025,),HOW)))]; O=hist1(u,c,ONE)
    print('## %s (%s, %s): left over %s |'%(NM,HOW,KW,' '.join('%s %.0f'%(l,(res1(O,t)**2).sum()) for l,t in R)),{w:round(W[w],4) for w in WD})
    q=mlb6((2025,),HOW)
    for by in ('all','bat points','height','kind'):
        k,m=cuts(x,by),cuts(q,by); print('   less 2025 by %-10s 10 50 90: '%by,' / '.join(T(wq(u[k==i],ONE[k==i],[.1,.5,.9])-wq(q.u.values[m==i],q.w.values[m==i],[.1,.5,.9]),'%+.1f') for i in sorted(set(k))))
