# The skeleton that the swing (motion.py) and the pitch (pitching.py) both hang on: bone lengths, joints, feet, smooth tracks. The two share nothing else.
import math, numpy as np
from scipy.interpolate import PchipInterpolator as Pch, Akima1DInterpolator as Aki
D=math.pi/180
SHIN,THIGH,HIPW,SPINE,NECK,SHW,UARM,FARM,PALM=17.,17.5,3.7,19.5,8.4,7.4,12.,10.5,3.1
ANK=3.4; BALL=5.6                              # ankle height, and how far the ball of the foot is ahead of it
unit=lambda v:np.asarray(v,float)/max(1e-9,np.linalg.norm(v)); Z=np.array([0,0,1.])
def lead(a): return np.array([-math.sin(a*D),math.cos(a*D),0.])
def face(a): return np.array([math.cos(a*D),math.sin(a*D),0.])
def tr(*k,f=Aki):                              # a track through keys (t, value...), smooth, held at both ends
    t=np.array([x[0] for x in k]); v=np.array([x[1:] for x in k],float); g=f(t,v,axis=0); h=lambda s:(lambda y:y if len(y)>1 else float(y[0]))(np.asarray(g(np.clip(s,t[0],t[-1])))); h.x=t; return h
def ik(a,b,l1,l2,pole):                        # the joint between a and b, bending toward pole; also how far out of reach b was
    d=b-a; L=np.linalg.norm(d); n=d/L; m=np.clip(L,abs(l1-l2)+3,l1+l2-.05); x=(l1*l1-l2*l2+m*m)/(2*m); h=math.sqrt(max(0,l1*l1-x*x)); p=pole-n*(pole@n); return a+n*x+unit(p)*h,L-m
def foot(ball,yaw,pitch):                      # ankle from the ball of the foot, where it points and how far the heel is up (degrees)
    f=face(yaw); c,s=math.cos(pitch*D),math.sin(pitch*D); return ball-f*(BALL*c-ANK*s)+Z*(ANK*c+BALL*s)
def body(pc,py,ty,lx,ly,roll,obl=0,true=0):    # pelvis place and turn, chest turn, lean toward +x and +y, front shoulder up, front hip up. true=1: roll is the shoulder line's angle to the ground, whatever the lean (the swing); 0: roll comes on top of the tilt the lean gives it (the pitch, until card 5)
    u=unit([math.tan(lx*D),math.tan(ly*D),1]); sc=pc+u*SPINE; l=lead(ty); l=unit(l-u*(l@u)); f=np.cross(l,u); r=roll*D if not true else math.asin(np.clip(math.sin(roll*D)/math.hypot(l[2],u[2]),-1,1))-math.atan2(l[2],u[2]); l=l*math.cos(r)+u*math.sin(r); h=lead(py)*math.cos(obl*D)+Z*math.sin(obl*D)
    return dict(pc=pc,sc=sc,up=u,sl=l,sf=unit(np.cross(l,np.cross(f,l))),hl=h,hf=face(py),hipF=pc+h*HIPW,hipB=pc-h*HIPW,shF=sc+l*SHW,shB=sc-l*SHW)
def legs(J,F,B,kF,kB):                         # F, B: (ball of foot, yaw, pitch)
    J['footF'],J['footB']=F,B; J['ankF'],J['ankB']=foot(*F),foot(*B); J['miss']=[]
    for s,k in(('F',kF),('B',kB)): J['knee'+s],e=ik(J['hip'+s],J['ank'+s],THIGH,SHIN,k); J['miss'].append(max(0,e))
step=lambda t,a,b:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
