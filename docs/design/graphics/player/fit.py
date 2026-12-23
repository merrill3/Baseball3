# Fits the swing to measured hitters: reads measured_swing.json, writes swing_fit.json (which motion.py loads).   python fit.py
# measured_swing.json: the average curves of professional (AA) hitters, read off the graphs in appendix E of
# D. Fortenbaugh, "The Biomechanics of the Baseball Swing", University of Miami dissertation, 2011. Every 10 ms, 1 s before contact to 0.2 s after.
# Taken from the curves as they are: hip and chest turn, hip slope, knee bends, the hips' travel, shoulder and elbow angles, bat angles.
# Solved from them: hip height, how high the front foot lifts, where the hands go. Lean comes from the captured skeletons drawn in its appendix B.
# The front foot: the toe touches lightly first and the heel comes down only as the weight does, about 0.17 s before contact (the study's force plates).
# The leg lift, the front foot's path, the lean after contact and the finish follow stills of three big-league hitters the owner supplied (side, behind, catcher's view)
# (movement only; the stills are not kept here), scaled to the plain player. Not measured anywhere: what happens later than 0.2 s after contact, and how high the back heel comes up.
import json,numpy as np,os
from scipy.optimize import least_squares
from scipy.signal import savgol_filter
import motion as M     # (on a first run with no swing_fit.json, motion.py cannot load; keep the one in the folder)
H=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(H+'/measured_swing.json')); T=np.array(R['t'])/1000.; C={k:savgol_filter(v,9,3) for k,v in R.items() if k!='t'}; D=np.pi/180
from scipy.integrate import cumulative_trapezoid as Int
for a,v,at0 in(('pelvRot','pelvVel',77),('trunkRot','trunkVel',75),('batAz','batVel',-7)):    # turns: the study's own speed graphs added up, so the speeds are its speeds; the text's angle at contact pins them
    x=Int(savgol_filter(R[v],5,2),T,initial=0); x+=at0-np.interp(0,T,x); print(f'{a}: adding up its speed graph lands {np.abs(x-C[a]).max():.1f} deg or less from its angle graph'); C[a]=x
keys=lambda *k:M.tr(*k)
lean=keys((-1,24,1),(-.62,24,-3),(-.34,24,-3),(-.17,24,-5),(-.09,24,-9),(-.04,23,-14),(0,21,-20),(.05,18,-24),(.12,14,-28),(.2,11,-29))
bp=keys((-1,0),(-.22,0),(-.12,12),(-.05,30),(0,48),(.08,68),(.2,76)); by=keys((-1,-4),(-.2,-4),(-.1,14),(0,46),(.1,70),(.2,80)); fy=keys((-1,21),(-.62,21),(-.34,27),(-.17,34),(-.09,38),(0,41),(.06,54),(.2,58))
STR=[(-1,2,13,0),(-.78,2,13,0),(-.66,2.6,10,2.8),(-.55,3.3,7,5.7),(-.48,3.9,7.6,6.),(-.38,4.9,12.4,4.2),(-.3,5.7,17,1.8),(-.235,6.3,20,0),(.2,6.3,20,0)]; from scipy.interpolate import PchipInterpolator
ffxy=M.tr(*STR,f=PchipInterpolator)
def bodyat(i,x,z,h=None):
    t=T[i]; y=C['pelvY'][i]/2.54+17.; J=M.body(np.array([x,y,z]),C['pelvRot'][i],C['trunkRot'][i],*lean(t),C['pelvObl'][i]+C['trunkLat'][i],C['pelvObl'][i],1); return J     # trunkLat is the chest's side bend against the pelvis (the study's methods chapter), so the shoulder line's angle to the ground is the hips' plus all of it, near enough while hips and chest face alike
bend=lambda a,b,c:180-np.degrees(np.arccos(np.clip(M.unit(a-b)@M.unit(c-b),-1,1)))
def leg(i,x,z,lift):
    J=bodyat(i,x,z); t=T[i]; f=ffxy(t).copy(); b=np.array([3,-13.5,0.]) if t<.02 else np.array([3-.4*M.step(t,.02,.2),-13.5+2*M.step(t,.02,.2),0]); air=M.step(t,-.78,-.68)*(1-M.step(t,-.33,-.24)); pit=24*M.step(t,-.8,-.62)*(1-M.step(t,-.25,-.12)); M.legs(J,(f,fy(t),pit),(b,by(t),bp(t)),M.face(fy(t)*.5+C['pelvRot'][i]*.5),M.face(by(t)*.5+C['pelvRot'][i]*.5)); J['b'],J['air'],J['pit']=b,air,pit; return J
Q=[]; q0=np.array([-3,33.5,0.])
for i in range(len(T)):                        # hips' place across and up, and the foot's lift, from the two knee bends
    def res(q):
        J=leg(i,*q); return np.r_[(bend(J['hipB'],J['kneeB'],J['ankB'])-C['kneeB'][i])/6,(1-J['air'])*(bend(J['hipF'],J['kneeF'],J['ankF'])-C['kneeF'][i])/6,(q[0]+3)/3,q[2],np.array(J['miss'])*3,(q-q0)*.25]
    q0=least_squares(res,q0).x; Q.append(q0)
Q=savgol_filter(np.array(Q),13,3,axis=0); Q[:,2]=np.maximum(Q[:,2],0)
def dirn(J,az,el):                             # an upper arm from its two angles, in the chest's frame: az from straight ahead toward the pitcher's side, el up from the ribs
    f,l,u=J['sf'],J['sl'],J['up']; u=M.unit(np.cross(f,l)); h=f*np.cos(az*D)+l*np.sin(az*D); return h*np.sin(el*D)-u*np.cos(el*D)
Js=[leg(i,*Q[i]) for i in range(len(T))]; el=C['batEl']*D; az=C['batAz']*D; B=np.c_[np.cos(az)*np.cos(el),np.sin(az)*np.cos(el),np.sin(el)]
EF=np.array([J['shF']+dirn(J,C['shFaz'][i],C['shFel'][i])*M.UARM for i,J in enumerate(Js)]); EB=np.array([J['shB']+dirn(J,C['shBaz'][i],C['shBel'][i])*M.UARM for i,J in enumerate(Js)]); SF=np.array([J['shF'] for J in Js]); SB=np.array([J['shB'] for J in Js]); fore=M.FARM+2.8
dist=lambda fl:np.sqrt(M.UARM**2+fore**2+2*M.UARM*fore*np.cos(fl*D)); dF,dB=dist(C['elbF']),dist(C['elbB'])
def hres(h,i,p,w):                             # the hands' middle at one moment: both arm lengths and both elbow bends, and a light pull to the last place
    a,b=h-B[i]*1.75,h+B[i]*1.75; N=np.linalg.norm; return np.r_[N(a-EF[i])-fore,N(b-EB[i])-fore,N(a-SF[i])-dF[i],N(b-SB[i])-dB[i],(h-p)*w]
h=[]; p=(SF[0]+SB[0])/2+Js[0]['sf']*10-np.array([0,6,0]); w=.05
for i in range(len(T)): p=least_squares(hres,p,args=(i,p,w)).x; w=.25; h.append(p)
raw=np.array(h); h=savgol_filter(raw,11,3,axis=0); r=np.abs([hres(h[i],i,h[i],0)[:4] for i in range(len(T))]).T; print('hand path: how far each arm length misses, inches, mean',r.mean(1).round(2),'worst',r.max(1).round(1),'at ms',(T[r.argmax(1)]*1000).round(),'smoothing moved it at most',np.linalg.norm(h-raw,axis=1).max().round(2))
for k in(-1,-.62,-.34,-.17,-.09,-.04,0,.05,.1,.2): i=int(np.abs(T-k).argmin()); print(f'{k*1000:6.0f}',' hips',Q[i].round(1),' hands',h[i].round(1),' from chest',(h[i]-(SF[i]+SB[i])/2).round(1),' knees',[round(float(bend(Js[i]["hip"+s],Js[i]["knee"+s],Js[i]["ank"+s]))) for s in "FB"],[round(float(C["knee"+s][i])) for s in "FB"])
o=lambda a:np.round(a,2).tolist(); json.dump(dict(t=T.tolist(),pelvis=o(np.c_[Q[:,0],C['pelvY']/2.54+17.,Q[:,1]]),py=o(C['pelvRot']),ty=o(C['trunkRot']),obl=o(C['pelvObl']),roll=o(C['pelvObl']+C['trunkLat']),lean=o([lean(t) for t in T]),ff=o([ffxy(t) for t in T]),fy=o([fy(t) for t in T]),fp=o([J['pit'] for J in Js]),bf=o([J['b'] for J in Js]),by=o([by(t) for t in T]),bp=o([bp(t) for t in T]),hand=o(h),bat=o(np.c_[C['batAz'],C['batEl']]),elbF=o(EF-SF),elbB=o(EB-SB)),open(H+'/swing_fit.json','w'))
