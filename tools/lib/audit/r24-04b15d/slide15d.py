# Do balls that glance back come off a sliding bat? MLB's fouls the lines don't explain, exit speed over the pitch's at the plate, beside the collision with the push along the bat held to MU x the push out.   SCR=.. python3 slide15d.py
import sys,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-04b15c']
from dir15d import con; from coll import hit
d=con(); d['q']=d.launch_speed/(.915*d.release_speed); SP={'FF':19,'SI':14,'FC':8,'SL':2,'ST':-4,'CU':-17,'CH':10,'FS':7}; EL=[(5,15),(15,25),(25,35),(35,45),(45,55),(55,65),(65,75)]
print('MLB: fouls with exit speed .7 to 1.05 of the pitch, less those the fair balls beside them say the lines took: middle and quarters, by height off the ground')
B=np.arange(.6,1.101,.02)
def pk(x):
    f=np.histogram(x.q[~x.fair],B)[0].astype(float); g=np.histogram(x.q[x.fair],B)[0]; hi=x[(x.q>1.1)]; r=(~hi.fair).sum()/max(1,hi.fair.sum()); e=np.clip(f-r*g,0,None); c=np.cumsum(e)/e.sum(); m=(B[1:]+B[:-1])/2; return np.interp([.25,.5,.75],c,m),e.sum()/len(x)
for t in('FF','SI','SL','CU','CH'):
    x=d[d.t==t]; print('  %s'%t,' | '.join('%2d-%2d %.2f %.2f %.2f'%(a,b,*pk(x[(x.launch_angle>=a)&(x.launch_angle<b)])[0]) for a,b in EL))
print('the collision, same heights, going back (true angle 180 less it); share of the reach (x) in brackets')
for mu in(None,.5,.4,.3,.25,.2,.15,.1):
    for t in('FF','CU'):
        x=d[d.t==t]; X=np.linspace(.02,.9995,6000); L,e,_=hit(np.arcsin(X),x.release_speed.mean()*.915,x.bat_speed.mean(),-x.vaa.mean(),x.attack_angle.mean(),SP[t]*1.0,ES=.00091,E0=.2242,MU=mu); L=np.where(L<-1,L+360,L); f=lambda w:np.argmin(abs(L-w)); print('  MU %-4s %s'%(mu,t),' | '.join('%2d-%2d %.2f (%.2f)'%(a,b,e[f(180-(a+b)/2)]/(x.release_speed.mean()*.915),X[f(180-(a+b)/2)]) for a,b in EL),'| 90 deg at x %.2f'%X[f(90)])
# exit speed kept by launch less the bat, fair and foul in front (85+ share not used): 90th percentile of MLB's exit speed over the centre hit's, against the collision with each MU
E=[-90,-60,-45,-30,-15,0,15,30,45,60,75]; z=d[d.fair|(d.q>1.1)]; z=z[z.t.isin(['FF','SI','FC'])]; c=hit(np.zeros(len(z)),.915*z.release_speed.values,z.bat_speed.values,-z.vaa.values,z.attack_angle.values,14.,ES=.00091,E0=.2242)[1]; r=z.launch_speed.values/c
print('exit speed over a centre hit\'s, 90th percentile, by launch less the bat',E); print('  MLB     ',' '.join('%.2f'%np.nanpercentile(r[(z.u>=a)&(z.u<b)],90) for a,b in zip(E,E[1:])))
for mu in(None,.4,.3,.25,.2,.15,.1):
    X=np.linspace(-.999,.999,8001); L,e,_=hit(np.arcsin(X),.915*94,71.,5.3,9.,14.,ES=.00091,E0=.2242,MU=mu); L=np.where((X<0)&(L>90),L-360,L)-9; c0=e[4000]; print('  MU %-5s'%mu,' '.join('%.2f'%(e[np.argmin(abs(L-(a+b)/2))]/c0) for a,b in zip(E,E[1:])))
