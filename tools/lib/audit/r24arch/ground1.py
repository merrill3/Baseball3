# The outside answer on the ground's roll, checked: (1) its own numbers, replayed: our ground phase beside the one it recommends, on the rows of the prompt's table; (2) its claim that pitchers and catchers take the shortest soft grounders out of Savant's infield table. Run with python3 -I.
import numpy as np,glob,pandas as pd,sys
G=32.174; K=0.00166; R=0.121
def fly(x,z,vx,vz,dt=0.001):
    t=0
    while z>0 or vz>0:
        v=(vx*vx+vz*vz)**.5; vx-=K*v*vx*dt; vz-=(G+K*v*vz)*dt; x+=vx*dt; z+=vz*dt; t+=dt
        if z<=0: break
    return x,vx,vz,t
def ours(ev,la):
    v=ev*1.4667; a=np.radians(la); x,z,vx,vz,t=0,2.7,v*np.cos(a),v*np.sin(a),0; tr=[]
    while True:
        x,vx,vz,dt=fly(x,z,vx,vz); t+=dt; z=0; tr.append((t,x,vx))
        kept=max(.72,1-1.07*1.33*abs(vz)/max(1,abs(vx))); vz=-vz*.33; vx*=kept
        if vz<4: break
    while vx>0.5:
        a_=17 if x<125 else 10+K*vx*vx; vx-=a_*.005; x+=vx*.005; t+=.005; tr.append((t,x,vx))
    return np.array(tr)
def zone(x): return 'dirt' if x<=13 else 'ig' if x<=100 else 'dirt' if x<=150 else 'og'
P={'dirt':dict(mu=.45,ex=.05,c=.04,a0=3.0,b=.015),'ig':dict(mu=.65,ex=0,c=.12,a0=5.5,b=.05),'og':dict(mu=.70,ex=0,c=.14,a0=6.5,b=.06)}
def ey(zn,vy): return .5 if zn=='dirt' else float(np.clip((.43 if zn=='ig' else .39)-.0015*vy,.30 if zn=='ig' else .28,.43 if zn=='ig' else .39))
def theirs(ev,la,rpm=2250,nospin=False):
    v=ev*1.4667; a=np.radians(la); x,z,vx,vz,t=0,2.7,v*np.cos(a),v*np.sin(a),0; rw=R*rpm*2*np.pi/60; tr=[]; n=0
    while True:
        x,vx,vz,dt=fly(x,z,vx,vz); t+=dt; z=0; zn=zone(x); p=P[zn]; e=ey(zn,abs(vz)); n+=1
        if nospin: rw=0
        slip=vx-rw; grip=(2/7)*(1+p['ex'])*abs(slip); slide=p['mu']*(1+e)*abs(vz); s=np.sign(slip)
        if slide<grip: vx-=s*slide; rw+=s*2.5*slide
        else: d=(2/7)*(1+p['ex'])*slip; vx-=d; rw+=2.5*d
        vx-=p['c']*(1+e)*abs(vz); vz=-vz*e; tr.append((t,x,vx))
        if vz<4: break
    while vx>0.5:
        p=P[zone(x)]; vx-=(p['a0']+p['b']*vx+K*vx*vx)*.005; x+=vx*.005; t+=.005; tr.append((t,x,vx))
    return np.array(tr),n
def at(tr,d):
    i=np.searchsorted(tr[:,1],d); return (tr[i,0],tr[i,2]/1.4667) if i<len(tr) else None
rows=[(55,-22,111,130,70),(55,-10,115,134,85),(65,-22,122,141,95),(65,-10,126,143,115),(75,-22,123,142,120),(75,0,136,154,200),(85,-10,134,153,200)]
print('exit, launch | MLB fielded at (median, 90th) | OURS: stops at (the game said) ; s and mph at the median ; at the 90th || RECOMMENDED: bounces, stops at ; s and mph at the median ; at the 90th || the same with spin forgotten at every bounce: stops at')
f=lambda r:'%.2f s %2.0f mph'%r if r else '   stopped  '
for ev,la,m,h,g in rows:
    o=ours(ev,la); (n,nn)=theirs(ev,la); z,_=theirs(ev,la,nospin=True)
    print('%3d %4d | %d %d | %3.0f (%d) ; %s ; %s || %d, %3.0f ; %s ; %s || %3.0f'%(ev,la,m,h,o[-1,1],g,f(at(o,m)),f(at(o,h)),nn,n[-1,1],f(at(n,m)),f(at(n,h)),z[-1,1]))
print('\nhard grounders into the outfield: seconds to 200 and 250 ft, ours then recommended')
for ev,la in ((80,-5),(95,-5),(105,-5),(110,-3)):
    o=ours(ev,la); n,_=theirs(ev,la); print(ev,la,'| ours',f(at(o,200)),';',f(at(o,250)),'| recommended',f(at(n,200)),';',f(at(n,250)))
# (2) who fields the soft ones
m=pd.read_pickle('/root/w/low.pkl')
for c_ in ('launch_speed','launch_angle','hit_location'): m[c_]=pd.to_numeric(m[c_],errors='coerce')
m=m[m.launch_speed.notna()&~m.events.astype(str).str.contains('bunt')]
print('\nMLB low balls (Savant, the file of 543): who had it first (of 100): pitcher, catcher, an infielder, an outfielder or nobody listed')
for lo,hi in ((40,50),(50,60),(60,70),(70,80),(80,90),(95,120)):
    for a,b in ((-30,-15),(-15,-5)):
        x=m[(m.launch_speed>=lo)&(m.launch_speed<hi)&(m.launch_angle>=a)&(m.launch_angle<b)]; n=len(x)
        if n>300: print(' %d-%d mph, %d to %d deg: n %5d | P %4.1f  C %4.1f  infield %4.1f  outfield %4.1f  none %4.1f'%(lo,hi,a,b,n,100*(x.hit_location==1).mean(),100*(x.hit_location==2).mean(),100*x.hit_location.between(3,6).mean(),100*x.hit_location.between(7,9).mean(),100*x.hit_location.isna().mean()))
