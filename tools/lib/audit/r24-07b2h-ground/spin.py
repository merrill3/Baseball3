# 7b2h (553): the topspin our own bat gives a grounder. (1) the collision's (pitch.js collide: a solid ball's rim gains 2.5 x what its surface is dragged), over pitches, bat speeds and climbs drawn as MLB's; (2) the flight's (BALL.bend: degrees of topspin; what lift it flies on, read as spin by Nathan's fit).   python3 -I spin.py
import numpy as np
r=np.random.default_rng(1); n=4000000; R=.121; RAD=np.pi/180; q,qs,g,fr=.2242,.00091,.2857,.3
vb=.915*r.normal(89.5,5.5,n); va=r.normal(70,7,n); up=r.normal(8,9,n)*RAD; dn=np.clip(r.normal(6.5,2,n),2,14)*RAD; sp=1.25*r.normal(8,8,n)
line=np.arctan2(vb*np.sin(dn)+va*np.sin(up),vb*np.cos(dn)+va*np.cos(up)); t=np.arcsin(r.uniform(-.95,.4,n))+line
c,s=np.cos(t),np.sin(t); bx,bz,ax,az=-vb*np.cos(dn),-vb*np.sin(dn),va*np.cos(up),va*np.sin(up)
bn,bt,an,at=bx*c+bz*s,-bx*s+bz*c,ax*c+az*s,-ax*s+az*c; w=np.maximum(0,an-bn); out=(1+q+qs*(160-np.hypot(ax-bx,az-bz)))*w; sl=np.clip(g*(at-bt-sp),-fr*out,fr*out)
vn,vt=bn+out,bt+sl; ox,oz=vn*c-vt*s,vn*s+vt*c; la=np.arctan2(oz,ox)/RAD; ev=np.hypot(ox,oz); rim=(sp+2.5*sl)*1.4667; rpm=rim/R*60/2/np.pi
aa=up/RAD; back=la-10.89-.5169*(aa-9); G=np.hypot(back,27.68); cl=-.002626*back/G/.00531
print('launch: collision rpm (+ topspin) 10 25 50 75 90 | rim speed over the ball\'s own speed, middle | the flight\'s degrees of topspin, middle; its lift coefficient; rpm at 157, 100 a degree')
for a,b in ((-60,-45),(-45,-30),(-30,-15),(-15,-5),(-5,5),(5,10)):
    m=(la>=a)&(la<b)&(ev>40); print('%4d to %3d: %s | %.2f | %4.0f; %.2f; %5.0f, %5.0f   n %d'%(a,b,' '.join('%5.0f'%v for v in np.percentile(rpm[m],[10,25,50,75,90])),np.median(rim[m]/1.4667/ev[m]),np.median(-back[m]),np.median(cl[m]),np.median(-back[m])*157,np.median(-back[m])*100,m.sum()))
m=(la<5)&(la>-60)&(ev>40); A=np.c_[np.ones(m.sum()),la[m],aa[m],ev[m]]; print('rpm by launch, climb, exit speed:',np.linalg.lstsq(A,rpm[m],rcond=None)[0].round(1),'left over',np.std(rpm[m]-A@np.linalg.lstsq(A,rpm[m],rcond=None)[0]).round(0))
