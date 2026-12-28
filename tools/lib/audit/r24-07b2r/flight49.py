# 7b2r, 549b: how long a throw takes by physics alone (drag Cd, lift of backspin Cl, let go 6 ft up; the quickest angle that arrives on the fly at 3 ft, or after one bounce that keeps .7 of its pace), beside ours.   python3 -I flight49.py
import math
def fly(v,a,cd,cl,z=6.,h=0.,x=0.,t=0.,D=None):
    k=.00541; vx,vz=v*math.cos(a),v*math.sin(a); dt=.004
    while True:
        s=math.hypot(vx,vz); vx,vz=vx+dt*k*s*(-cd*vx-cl*vz),vz+dt*(k*s*(-cd*vz+cl*vx)-32.17); x+=vx*dt; z+=vz*dt; t+=dt
        if D and x>=D: return t,z,x,vx,vz
        if z<=h: return t,z,x,vx,vz
def best(mph,D,cd,cl):
    o=9
    for i in range(-10,180):
        t,z,x,vx,vz=fly(mph*1.46667,i*.25*math.pi/180,cd,cl,D=D)
        if x>=D and 1<z<8: o=min(o,t)
        elif x>=.6*D and x<D:   # one bounce
            t2,z2,x2,_,_=fly(.7*math.hypot(vx,.6*vz)/1.,math.atan2(-.45*vz,vx*.8),cd,cl,z=.1,x=x,t=t,D=D)
            if x2>=D and z2<8: o=min(o,t2)
    return o
ours=lambda D,a:.05+D/(a*1.46667*(.9-.22*min(1,max(0,(D-100)/200))))
print('feet | ours | physics: Cd .30 Cl .20, Cd .35 Cl .15, Cd .40 Cl .10 (88 mph)')
for D in (200,230,260,290,320): print('%d | %.2f | '%(D,ours(D,88))+' '.join('%.2f'%best(88,D,a,b) for a,b in ((.30,.20),(.35,.15),(.40,.10))))
