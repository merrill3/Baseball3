# The slice (state.md 507, part 5): MLB's own air balls (2024-26, Denver out) through our flight, curve and all, coming down in the direction Savant gives; distance ours less MLB's by launch and side. One spin, tilted: its upright share lifts, its sideways share bends.
#   SCR=.. python3 slice18.py
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *; from scipy.optimize import least_squares; from multiprocessing import Pool
B=dict(drag=.001706,dragRef=140,dragPow=.542,lift=.001667,sliceLift=.01,hookLift=.0161,hookFrom=13,hookTo=25.6,liftFull=43.3,w=1e9,at=10,tilt=0,sdrag=0)
def fly(ev,la0,p0,q,dt=.06):   # -> radius, direction (pull side +), feet and degrees; midpoint steps
    la=np.radians(la0); v=ev*5280/3600; vr=v*np.cos(la); vh=v*np.sin(la); psi=np.radians(p0); x=np.zeros(len(ev)); y=x.copy(); h=x+3.; R=x.copy(); A=x.copy(); on=np.ones(len(ev),bool)
    t=(p0-q['at'])/q['w']; c=1/np.sqrt(1+t*t); back=np.minimum(1,la0/q['liftFull'])*np.maximum(0,1-q['sliceLift']*np.maximum(0,-p0)); hook=q['hookLift']*np.maximum(0,p0+q['hookFrom'])*np.maximum(0,1-la0/q['hookTo'])
    L=q['lift']*(back-hook)*(c if q['tilt'] else 1); T=q['lift']*t*c; dr=q['drag']*(1+q['sdrag']*np.abs(t*c))
    def acc(vr,vh): s=np.hypot(vr,vh); k=dr*(q['dragRef']/np.maximum(s,20))**q['dragPow']; return -k*s*vr-L*s*vh,-k*s*vh+L*s*vr-32.174,T*s
    for _ in range(int(9/dt)):
        a,b,w=acc(vr,vh); a,b,w=acc(vr+a*dt/2,vh+b*dt/2); vm=vr+a*dt/2; hm=vh+b*dt/2; pm=psi+w*dt/2; x1=x+vm*np.sin(pm)*dt; y1=y+vm*np.cos(pm)*dt; h1=h+hm*dt; e=on&(h1<=0)
        if e.any(): f=h[e]/(h[e]-h1[e]); X=x[e]+f*(x1[e]-x[e]); Y=y[e]+f*(y1[e]-y[e]); R[e]=np.hypot(X,Y); A[e]=np.degrees(np.arctan2(X,Y)); on&=~e
        if not on.any(): break
        x,y,h=x1,y1,h1; vr=vr+a*dt; vh=vh+b*dt; psi=psi+w*dt
    return R,A
def land(ev,la,p,q):   # the ball that comes down at p: its direction off the bat too
    s=p.copy()
    if q['w']<1e6:
        for _ in range(5): s+=.62*(p-fly(ev,la,s,q,.12)[1])
    return fly(ev,la,s,q)[0],s
SB=[-46,-35,-25,-15,-5,5,15,25,35,46]; LC=[10,15,20,25,30,35,42,50]
def table(d,g): i=np.digitize(d.la,LC)-1; k=np.digitize(d.pull,SB)-1; n=np.bincount(i*9+k,minlength=63); return (np.bincount(i*9+k,g,63)/np.maximum(1,n)).reshape(7,9),n.reshape(7,9)
def get(step=1,ys=(2024,2025,2026)):
    m=mlb(ys); h=pd.read_pickle(f'{S}/home.pkl').drop_duplicates('game_pk').set_index('game_pk').home_team; m=m[(m.game_pk.map(h)!='COL')&(m.la>=10)&(m.la<50)&(m.ev>=80)&(m.pull.abs()<=45)&(m.dist>100)]; return m.sample(frac=1,random_state=5).iloc[::step]
def fit(a):
    n,free,st=a; d=get(14); ev,la,p,y=(d[c].values.astype(float) for c in ('ev','la','pull','dist')); q0=dict(B,**st); sc=dict(drag=.0002,lift=.0003,sliceLift=.01,hookLift=.01,hookFrom=10,hookTo=10,liftFull=10,w=20,sdrag=.2,dragPow=.2)
    def r(x): q=dict(q0,**{k:q0[k]+v*sc[k] for k,v in zip(free,x)}); q['w']=max(8,q['w']); t,c=table(d,land(ev,la,p,q)[0]-y); return (t*np.sqrt(np.minimum(c,300)/300)).ravel()
    s=least_squares(r,np.zeros(len(free)),diff_step=.05,x_scale=1,max_nfev=8) if free else None; q=dict(q0,**({k:q0[k]+v*sc[k] for k,v in zip(free,s.x)} if free else {})); e=get(5); R,s0=land(*(e[c].values.astype(float) for c in ('ev','la','pull')),q); t,c=table(e,R-e.dist.values)
    return n,free,q,t,c,[(R[z]-e.dist.values[z]).mean() for z in ((e.pull<-15).values,(e.pull.abs()<=15).values,(e.pull>15).values)],((t**2*c).sum()/c.sum())**.5,[np.mean(s0[(abs(e.pull-u)<3).values&(abs(e.la-22)<4).values&(e.ev>95).values]) for u in (-40,-30,-15,0,15,30,40)]
W=27.5; J=[('as it is, straight',[],{}),('straight, refitted',['lift','liftFull','sliceLift','hookLift','hookFrom','hookTo'],{}),('curve w 27.5 on top',[],dict(w=W)),('curve 27.5, refitted',['lift','liftFull','sliceLift','hookLift','hookFrom','hookTo'],dict(w=W)),
 ('curve 27.5, one spin: no slice or hook number',['lift','liftFull'],dict(w=W,tilt=1,sliceLift=0,hookLift=0)),('the same, w free',['lift','liftFull','w'],dict(w=W,tilt=1,sliceLift=0,hookLift=0)),('the same, w free, spin drags',['lift','liftFull','w','sdrag','drag'],dict(w=W,tilt=1,sliceLift=0,hookLift=0,sdrag=.1)),('one spin, 27.5, topspin hook kept',['lift','liftFull','hookLift','hookFrom','hookTo'],dict(w=W,tilt=1,sliceLift=0)),('one spin, 27.5, hook kept, spin drags',['lift','liftFull','hookLift','hookFrom','hookTo','sdrag','drag'],dict(w=W,tilt=1,sliceLift=0,sdrag=.1))]
FT=['lift','liftFull','hookLift','hookFrom','hookTo','sdrag','drag']; HO=[('w %g'%w,FT,dict(w=w,tilt=1,sliceLift=0,sdrag=.1,lift=.00186)) for w in (15,20,27.5,38,55,90)]+[('no curve, slice and drag by side',['lift','liftFull','hookLift','hookFrom','hookTo','sliceLift','drag'],{}),('w free',FT+['w'],dict(w=30,tilt=1,sliceLift=0,sdrag=.1))]
def held(a):   # fitted on 2024 and 2025, read on 2026
    n,free,st=a; D0=get; globals()['get']=lambda step: D0(step//2+1,(2024,2025)) if step>9 else D0(3,(2026,)); r=fit(a); globals()['get']=D0; return r
if __name__=='__main__' and len(sys.argv)>1:
    print('fitted on 2024 and 2025, read on 2026: gap by cell (rms), ft; by side; where a ball at 0 (105 mph, 20 degrees) comes down')
    with Pool(4) as P:
        for n,f,q,t,c,g,r,s0 in P.imap(held,HO,chunksize=1): b=fly(np.array([105.]),np.array([20.]),np.array([0.]),q)[1][0]; print('%-34s rms %.2f  %+.1f %+.1f %+.1f  bend %.1f  '%(n,r,*g,b)+' '.join('%s %.4g'%(k,q[k]) for k in ('drag','lift','liftFull','hookLift','hookFrom','hookTo','w','sdrag','sliceLift')),flush=True)
elif __name__=='__main__':
    print('distance, ours less MLB\'s, ft. rows: launch %s; columns: direction from the opposite line to the pull line, edges %s'%(LC,SB))
    with Pool(4) as P:
        for n,f,q,t,c,g,r,s0 in P.imap(fit,J,chunksize=1):
            print('\n%s: gap by cell (rms) %.1f ft; other way %+.1f, middle %+.1f, pulled %+.1f'%(n,r,*g)); print('   '+' '.join('%s %.4g'%(k,q[k]) for k in ('drag','lift','liftFull','sliceLift','hookLift','hookFrom','hookTo','w','sdrag'))); print('   comes down at -40 -30 -15 0 15 30 40 when it left at '+' '.join('%.0f'%x for x in s0))
            for a,z in zip(LC,t): print('   %3d '%a+' '.join('%6.1f'%x for x in z),flush=True)
