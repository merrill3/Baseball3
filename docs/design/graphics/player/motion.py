# How the player moves: a swing and a windup as joint positions over time (inches, seconds). numpy, scipy and pillow; no Blender.
#   python motion.py check            the measurements: feet planted, limb lengths, hips before hands, bat and arm speed, release
#   python motion.py sticks OUT.png swing|pitch [side|front|back|top] [every]     stick figures, to look at the motion before the body is on
# Frame: both players start sideways, front (left) side toward +y, facing +x, z up. The batter's pitcher and the pitcher's plate are at +y.
# Turn angles: 0 faces +x, 90 faces +y (counter-clockwise from above). Right-handed; mirror x for a left-hander.
# Swing times count from contact, pitch times from release. The turns follow published motion studies as the batting-practice toy quotes them
# (pelvis 71 and chest 48 degrees at contact, front knee nearly straight); everything else, the whole windup included,
# is from general knowledge: a placeholder until it is fitted to real references (see ../log.md).
import numpy as np, sys, math
from scipy.interpolate import PchipInterpolator as Pch, Akima1DInterpolator as Aki
D=math.pi/180
SHIN,THIGH,HIPW,SPINE,NECK,SHW,UARM,FARM,PALM=17.,17.5,3.7,19.5,9.,7.4,12.,10.5,3.1
ANK=3.4; BALL=5.6                              # ankle height, and how far the ball of the foot is ahead of it
unit=lambda v:np.asarray(v,float)/max(1e-9,np.linalg.norm(v)); Z=np.array([0,0,1.])
def lead(a): return np.array([-math.sin(a*D),math.cos(a*D),0.])
def face(a): return np.array([math.cos(a*D),math.sin(a*D),0.])
def tr(*k,f=Aki):                              # a track through keys (t, value...), smooth, held at both ends
    t=np.array([x[0] for x in k]); v=np.array([x[1:] for x in k],float); g=f(t,v,axis=0); return lambda s:(lambda y:y if len(y)>1 else float(y[0]))(np.asarray(g(np.clip(s,t[0],t[-1]))))
def ik(a,b,l1,l2,pole):                        # the joint between a and b, bending toward pole; also how far out of reach b was
    d=b-a; L=np.linalg.norm(d); n=d/L; m=np.clip(L,abs(l1-l2)+3,l1+l2-.05); x=(l1*l1-l2*l2+m*m)/(2*m); h=math.sqrt(max(0,l1*l1-x*x)); p=pole-n*(pole@n); return a+n*x+unit(p)*h,L-m
def foot(ball,yaw,pitch):                      # ankle from the ball of the foot, where it points and how far the heel is up (degrees)
    f=face(yaw); c,s=math.cos(pitch*D),math.sin(pitch*D); return ball-f*(BALL*c-ANK*s)+Z*(ANK*c+BALL*s)
def body(pc,py,ty,lx,ly,roll):                 # pelvis place and turn, chest turn, lean toward +x and +y, front shoulder up
    u=unit([math.tan(lx*D),math.tan(ly*D),1]); sc=pc+u*SPINE; l=lead(ty); l=unit(l-u*(l@u)); f=np.cross(l,u); r=roll*D; l=l*math.cos(r)+u*math.sin(r); h=lead(py)
    return dict(pc=pc,sc=sc,up=u,sl=l,sf=unit(np.cross(l,np.cross(f,l))),hl=h,hf=face(py),hipF=pc+h*HIPW,hipB=pc-h*HIPW,shF=sc+l*SHW,shB=sc-l*SHW)
def legs(J,F,B,kF,kB):                         # F, B: (ball of foot, yaw, pitch)
    J['footF'],J['footB']=F,B; J['ankF'],J['ankB']=foot(*F),foot(*B); J['miss']=[]
    for s,k in(('F',kF),('B',kB)): J['knee'+s],e=ik(J['hip'+s],J['ank'+s],THIGH,SHIN,k); J['miss'].append(max(0,e))
def armik(J,s,hand,pole,grip=None):
    a=J['sh'+s]; w=hand+unit((a-hand)-(0 if grip is None else grip*((a-hand)@grip)))*PALM; d=w-a; L=np.linalg.norm(d)
    if L>UARM+FARM-.4: g=min(3.2,L-(UARM+FARM-.4)); a=a+d/L*g; J['sh'+s]=a       # the shoulder blade reaches a little
    J['elb'+s],e=ik(a,w,UARM,FARM,pole); J['wr'+s]=w; J['hand'+s]=hand; J['miss'].append(max(0,e))

# ---------------------------------------------------------------- the swing
SW=dict(t0=-1.05,t1=.62,
 pelvis=tr((-1.05,-3,-1.5,34),(-.75,-3,-3,34),(-.45,-3.2,-5,33.6),(-.22,-3,-1.5,32.8),(-.12,-3,.4,32.8),(0,-3.2,1.6,34.0),(.12,-3.5,3.2,34.6),(.35,-3.4,5,34.6),(.62,-3.4,5,34.6)),
 py=tr((-1.05,-4),(-.75,-8),(-.45,-18),(-.22,-12),(-.16,-3),(-.11,20),(-.07,44),(-.035,61),(0,71),(.06,83),(.16,95),(.35,101),(.62,102)),
 ty=tr((-1.05,-8),(-.75,-14),(-.45,-28),(-.22,-29),(-.16,-25),(-.11,-12),(-.07,6),(-.035,29),(0,52),(.045,80),(.1,104),(.2,124),(.35,132),(.62,134)),
 lean=tr((-1.05,16,2),(-.45,17,-3),(-.2,18,-4),(-.08,19,-9),(0,17,-14),(.1,11,-14),(.25,4,-10),(.62,2,-8)),
 roll=tr((-1.05,2),(-.45,-6),(-.2,-6),(-.1,6),(0,26),(.08,22),(.2,8),(.62,2)),
 ff=tr((-1.05,2,13.5,0),(-.72,2,13.5,0),(-.62,2.2,12.5,2.5),(-.46,3,11.5,6),(-.32,3.6,17,3),(-.22,4,20,0),(-.2,4,20,0),(.62,4,20,0),f=Pch), fy=tr((-1.05,4),(-.6,0),(-.4,4),(-.21,28),(-.05,30),(.1,48),(.62,58)), fp=tr((-1.05,0),(-.72,0),(-.55,14),(-.4,10),(-.23,6),(-.19,0),(.62,0),f=Pch),
 bf=tr((-1.05,3,-13.5,0),(.05,3,-13.5,0),(.2,2.6,-11.5,0),(.62,2.6,-11.5,0),f=Pch), by=tr((-1.05,-4),(-.2,-4),(-.12,8),(0,46),(.1,72),(.25,84),(.62,86)), bp=tr((-1.05,0),(-.2,0),(-.1,14),(0,36),(.12,52),(.3,60),(.62,60)),
 hand=tr((-1.05,7,-9.5,56),(-.75,6.5,-11,57),(-.45,5,-15,58),(-.2,5,-15.5,57),(-.15,6,-14.5,55),(-.11,8.5,-10.5,51),(-.07,12,-3.5,45),(-.035,14.6,5,40.8),(0,14,14,40.5),(.03,9.8,18.4,43),(.065,2.5,20,46.6),(.11,-3.5,20,50.5),(.18,-11,13,57.5),(.28,-14,6.5,60.5),(.4,-14.5,4.5,60.5),(.62,-14.5,4.5,60)),
 bat=tr((-1.05,-128,58),(-.75,-134,56),(-.45,-146,50),(-.22,-146,46),(-.16,-140,38),(-.11,-126,20),(-.07,-110,3),(-.035,-84,-14),(-.012,-33,-24),(0,0,-25),(.012,33,-22),(.03,75,-12),(.065,108,4),(.11,140,22),(.18,190,40),(.28,248,42),(.4,276,26),(.62,280,20)))
# Every player's own way of doing it: dials added to the plain motion. They fade out as the swing starts, so every swing still meets the ball.
SWING_STYLE=dict(crouch=0,wide=0,open=0,hands=0,bat=0,wrap=0,kick=0,onehand=0)   # inches lower, wider, front foot away from the plate; hands up; bat flatter (deg), wrapped (deg); extra leg kick (inches); 1 lets the top hand go
PITCH_STYLE=dict(slot=0,kick=0)                                                      # slot: degrees above (+) or below (-) three-quarters; extra leg kick, inches
step=lambda t,a,b:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
def swing(t,**st):
    S=SW; q={**SWING_STYLE,**st}; w=1-step(t,-.3,-.08); wf=1-step(t,-.6,-.24); hp=math.exp(-((t+.47)/.13)**2) if t<-.47 else 1-step(t,-.47,-.23)
    pc=S['pelvis'](t)+[0,0,-q['crouch']*(.35+.65*w)-.10*max(0,q['wide'])*w]+np.array([0,-.12,0])*max(0,q['kick'])*hp; ln=S['lean'](t)+[q['crouch']*1.6*w,0]
    ty=S['ty'](t)+q['open']*1.1*wf; J=body(pc,S['py'](t)+q['open']*1.3*wf,ty,*ln,S['roll'](t)); py=S['py'](t)+q['open']*1.3*wf; ff=S['ff'](t)+np.array([-q['open'],q['wide'],0])*wf+np.array([1.5,-.45*q['kick'],q['kick']])*hp*(q['kick']!=0); kup=np.clip((ff[2]-5)/12,0,1)
    legs(J,(ff,S['fy'](t),S['fp'](t)),(S['bf'](t)-[0,.4*q['wide']*wf*0,0],S['by'](t),S['bp'](t)),unit(face(.5*(S['fy'](t)+py))+(.05+1.5*kup)*Z),unit(face(.5*(S['by'](t)+py))))
    th,el=(S['bat'](t)+np.array([-q['wrap'],-q['bat']])*w)*D; b=np.array([math.cos(th)*math.cos(el),math.sin(th)*math.cos(el),math.sin(el)]); h=S['hand'](t)+np.array([0,0,q['hands']-.75*q['crouch']])*w+np.array([.45*q['crouch'],0,0])*w; J['bat']=(h-b*5.0,b); u,l,f=J['up'],J['sl'],J['sf']
    hi=np.clip((h[2]-J['shF'][2]+2)/8,0,1); armik(J,'F',h-b*1.75,unit(-.75*u-.45*f*(1-1.8*hi)+.35*l),b); g=h+b*1.75; go=q['onehand']*step(t,.07,.24); g=g*(1-go)+(J['shB']+f*13-u*9-l*4)*go; armik(J,'B',g,unit(-.75*u-.85*l-.25*f),b if go<.5 else None); J['letgo']=go
    look=np.array([36,16,31.]) if t>-.05 else np.array([10,300,48.]); w=np.clip((t-.06)/.2,0,1); look=look*(1-w)+np.array([-60,300,130.])*w if t>-.05 else look*(1-(g:=np.clip((t+.25)/.2,0,1)))+np.array([36,16,31.])*g
    neck=unit(u*.75+Z*.45+f*.12); J['head']=J['sc']+neck*NECK; J['look']=unit(look-J['head']); J['neck']=neck; return J

# ---------------------------------------------------------------- the windup and pitch. The rubber's front edge is y=0; the mound falls an inch a foot
def ground(y): return -max(0.,y-6)/12
PI=dict(t0=-2.9,t1=1.0,
 pelvis=tr((-2.9,0,-3,37),(-2.6,0,-3.5,37),(-2.3,-.5,-4.5,36.6),(-1.9,-.5,-1.5,36.8),(-1.45,-.8,-1.5,36.9),(-1.05,-1,-1,36.9),(-.8,-1.4,2,35.8),(-.55,-2,12.5,32),(-.35,-2,25.5,28.4),(-.15,-1.5,38.5,24.9),(-.07,-1.5,42.5,25.6),(0,-1.5,45.5,27.2),(.12,-1,48.5,29.2),(.35,-.5,51,30.6),(.65,0,52.5,31),(1,0,53,31.4)),
 py=tr((-2.9,90),(-2.6,89),(-2.3,66),(-1.9,8),(-1.45,-10),(-1.05,-22),(-.8,-22),(-.55,-14),(-.35,-2),(-.2,17),(-.145,33),(-.1,55),(-.05,75),(0,86),(.1,96),(.35,104),(.65,98),(1,92)),
 ty=tr((-2.9,90),(-2.6,89),(-2.3,66),(-1.9,8),(-1.45,-12),(-1.05,-28),(-.8,-30),(-.55,-28),(-.35,-24),(-.2,-17),(-.145,-8),(-.1,16),(-.05,64),(0,103),(.07,130),(.2,150),(.4,152),(.65,128),(1,98)),
 lean=tr((-2.9,0,3),(-2.3,3,2),(-1.9,3,-1),(-1.05,5,-4),(-.7,6,-5),(-.35,5,-6),(-.145,1,1),(-.05,-10,10),(0,-14,20),(.1,-20,44),(.25,-14,56),(.45,-6,54),(.7,0,40),(1,0,30)),
 roll=tr((-2.9,0),(-1.2,0),(-.8,8),(-.45,12),(-.145,4),(-.05,-4),(0,-6),(.2,-14),(.6,-4),(1,0)),
 ff=tr((-2.9,-5.5,3,0),(-2.68,-5.5,3,0),(-2.5,-9,-5,2),(-2.36,-10,-8,0),(-2.28,-10,-8,0),(-2.05,-5,1,7),(-1.7,6,6,20),(-1.4,10,5,28.5),(-1.05,11,3.5,30.5),(-.8,11,8,24),(-.6,9,23,12),(-.42,6,42,3.5),(-.25,2.5,61,-2.2),(-.15,1.5,66,-5.),(1,1.5,66,-5.),f=Pch), fy=tr((-2.9,92),(-2.7,92),(-2.4,115),(-2.0,50),(-1.6,5),(-1.05,-20),(-.7,-5),(-.42,32),(-.2,70),(-.13,80),(1,84)), fp=tr((-2.9,0),(-2.68,0),(-2.5,18),(-2.33,8),(-2.1,20),(-1.6,30),(-1.05,34),(-.7,22),(-.42,-2),(-.22,-14),(-.145,-10),(-.1,0),(1,0),f=Pch),
 bf=tr((-2.9,3.5,3,0),(-2.42,3.5,3,0),(-2.3,4.5,1.5,1.2),(-2.16,5.2,1.2,0),(-.24,5.2,1.2,0),(-.1,5,6,0),(0,4,15,1),(.1,3.5,26,6),(.22,5,40,12),(.36,10,51,9),(.52,14,58,-4.33),(1,14,58,-4.33),f=Pch), by=tr((-2.9,84),(-2.4,84),(-2.16,0),(-.6,0),(-.3,14),(-.145,34),(0,66),(.2,96),(.5,92),(1,90),f=Pch), bp=tr((-2.9,0),(-2.42,0),(-2.3,5),(-2.16,0),(-.5,0),(-.3,20),(-.145,46),(0,72),(.12,88),(.25,78),(.42,24),(.53,0),(1,0),f=Pch),
 # hands together: place from the shoulders' middle, along (front, up, front side)
 set=tr((-2.9,9.5,-9,0),(-2.3,9.5,-8,0),(-1.7,9.5,-8.5,0),(-1.05,9.5,-7,0),(-.8,9.5,-10,-1),(-.6,9,-15,-2)), split=tr((-2.9,0),(-.74,0),(-.5,1),(1,1),f=Pch),
 # throwing arm: raised from the side, forward, turned out (90 hand up, 180 laid back), elbow bend
 thr=tr((-.75,24,0,-40,60),(-.6,18,-14,-50,28),(-.45,42,-26,-40,28),(-.3,72,-26,8,60),(-.2,86,-22,42,86),(-.145,90,-17,70,96),(-.09,93,-9,125,100),(-.045,94,-2,164,92),(-.02,95,-8,177,76),(0,95,12,142,40),(.03,92,37,60,14),(.08,84,58,30,22),(.16,68,92,8,36),(.3,46,108,-8,52),(.55,24,60,-10,72),(1,14,22,-14,86)),
 glv=tr((-.75,24,10,0,70),(-.6,46,22,-10,56),(-.4,80,24,-18,34),(-.25,88,22,-10,34),(-.145,82,20,10,56),(-.06,60,4,30,104),(0,42,-14,38,122),(.1,30,-26,40,124),(.35,28,-22,30,112),(.65,24,6,14,96),(1,18,22,0,92)))
def arm(J,s,a):                                # an arm from its angles, in the chest's own frame
    e,h,x,b=np.asarray(a)*D; u,f=J['up'],J['sf']; o=J['sl']*(1 if s=='F' else -1); o1=o*math.cos(h)+f*math.sin(h); f1=f*math.cos(h)-o*math.sin(h); ua=o1*math.sin(e)-u*math.cos(e); w=o1*math.cos(e)+u*math.sin(e); p=f1*math.cos(x)+w*math.sin(x); return ua,ua*math.cos(b)+p*math.sin(b)
def pitch(t,**st):
    S=PI; q={**PITCH_STYLE,**st}; sw=step(t,-.2,-.03)*(1-step(t,.15,.5)); kk=step(t,-1.9,-1.25)*(1-step(t,-.95,-.55)); sl=q['slot']
    J=body(S['pelvis'](t),S['py'](t),S['ty'](t),*(S['lean'](t)+np.array([-.75*sl,-.1*abs(sl)])*sw),S['roll'](t)); py=S['py'](t); ff=S['ff'](t)+np.array([.1,.15,1])*q['kick']*kk; bf=S['bf'](t).copy(); up=np.clip((ff[2]-8)/14,0,1)
    legs(J,(ff,S['fy'](t),S['fp'](t)),(bf,S['by'](t),S['bp'](t)),unit(face(S['fy'](t)*.5+py*.5)+Z*1.6*up),unit(face(S['by'](t)*.6+py*.4)))
    u,l,f=J['up'],J['sl'],J['sf']; k=S['split'](t); a=S['set'](min(t,-.6)); c=J['sc']+f*a[0]+u*a[1]+l*a[2]
    for s,sg,key in(('B',-1,'thr'),('F',1,'glv')):
        A=J['sh'+s]; hand=c+l*sg*1.3; w=hand+unit(A-hand+sg*l*4-u*3)*PALM; el,_=ik(A,w,UARM,FARM,unit(-.8*u+sg*.75*l-.2*f)); u1,v1=unit(el-A),unit(w-el); u2,v2=arm(J,s,S[key](max(t,-.75))+(np.array([.3*sl*sw,0,0,0]) if s=='B' else 0)); U=unit(u1*(1-k)+u2*k); V=unit(v1*(1-k)+v2*k)
        J['elb'+s]=A+U*UARM; J['wr'+s]=J['elb'+s]+V*FARM; flick=0
        J['hand'+s]=J['wr'+s]+unit(V*(1-k)+k*(V+(.0 if s=='F' else 1)*(-.55*f*np.clip((t+.12)/.08,0,1)*np.clip(1-(t+.02)/.03,0,1)+.5*f*np.clip((t+.0)/.04,0,1)*np.clip(1-(t-.1)/.2,0,1)))+(1-k)*0*V)*PALM if k>.02 else hand
    J['miss']+= [0,0]; neck=unit(u*.7+Z*.5+f*.1); J['head']=J['sc']+neck*NECK; J['look']=unit(np.array([0,700,-0.])-J['head']); J['neck']=neck
    J['ball']=J['handB']+unit(J['handB']-J['wrB'])*2.2 if t<=0 else None; return J
MOVES={'swing':(swing,SW),'pitch':(pitch,PI)}

def speed(fn,t,h=.002): return (fn(t+h)-fn(t-h))/(2*h)
def check():
    MPH=17.6
    for n,(fn,S) in MOVES.items():
        T=np.arange(S['t0'],S['t1']+.001,.01); Js=[fn(t) for t in T]; ms=np.array([J['miss'] for J in Js]); print('\n'+n.upper()); print(' worst limb out of reach, inches (front leg, back leg, front arm, back arm):',ms.max(0).round(2),'at',T[ms.argmax(0)].round(2))
        for s,(a,b) in {'F':(-.19,S['t1']) if n=='swing' else (-.145,S['t1']),'B':(S['t0'],.05) if n=='swing' else (-2.15,-.24)}.items():
            q=np.array([J['foot'+s][0] for t,J in zip(T,Js) if a<=t<=b]); print(f' {"front" if s=="F" else "back"} foot planted {a:.2f} to {b:.2f} s: slides {np.ptp(q,axis=0).max():.2f} in')
        fl=ground if n=='pitch' else (lambda y:0.); low=min(min(J['foot'+s][0][2]-fl(J['foot'+s][0][1]) for s in'FB') for J in Js); print(f' lowest foot against the ground: {low:.2f} in')
        F=np.arange(-.3,.3,.002); a=np.array([speed(S['py'],t) for t in F]); b=np.array([speed(S['ty'],t) for t in F]); print(f' hips turn fastest {a.max():.0f} deg/s at {F[a.argmax()]*1000:.0f} ms, chest {b.max():.0f} at {F[b.argmax()]*1000:.0f} ms; most hip-chest gap {max(S["py"](t)-S["ty"](t) for t in F if t<0):.0f} deg')
        kn=lambda t,s:180-math.degrees(math.acos(np.clip(unit(fn(t)['hip'+s]-fn(t)['knee'+s])@unit(fn(t)['ank'+s]-fn(t)['knee'+s]),-1,1))); print(f' front knee bend: {kn(-.15 if n=="pitch" else -.2,"F"):.0f} deg at landing, {kn(0,"F"):.0f} at {"release" if n=="pitch" else "contact"}')
        if n=='swing':
            sw=lambda t:fn(t)['bat'][0]+fn(t)['bat'][1]*28; hd=lambda t:SW['hand'](t); v=np.array([np.linalg.norm(speed(sw,t))/MPH for t in F]); h=np.array([np.linalg.norm(speed(hd,t))/MPH for t in F]); k=speed(sw,0); print(f' barrel {v[np.abs(F).argmin()]:.0f} mph at contact, fastest {v.max():.0f} at {F[v.argmax()]*1000:.0f} ms; hands fastest {h.max():.0f} at {F[h.argmax()]*1000:.0f} ms; barrel path at contact {math.degrees(math.atan2(k[2],math.hypot(k[0],k[1]))):.0f} deg up; it meets the ball at',sw(0).round(1))
        else:
            hv=lambda t:fn(t)['wrB']+unit(fn(t)['handB']-fn(t)['wrB'])*5.3; v=np.array([np.linalg.norm(speed(hv,t))/MPH for t in F]); r=hv(0); s=fn(0)['shB']; print(f' hand {np.linalg.norm(speed(hv,-.002)):.0f} in/s = {v[np.abs(F).argmin()]:.0f} mph at release, fastest {v.max():.0f} at {F[v.argmax()]*1000:.0f} ms; release {r[1]/12:.1f} ft in front of the rubber, {(r[2]+10)/12:.1f} ft above the field, {r[0]/12:.1f} ft to the throwing side; arm slot {math.degrees(math.atan2(r[2]-s[2],r[0]-s[0])):.0f} deg; direction',unit(speed(hv,-.002)).round(2))
def sticks(out,n,view='side',every=.04,**st):
    from PIL import Image,ImageDraw
    fn,S=MOVES[n]; a,b=((-.24,.36) if n=='swing' else (-1.3,.6)); T=list(np.arange(a,b,every)); T=[S['t0'],S['t0']*.6]+T; W=250; c=8; o=Image.new('RGB',(W*c,-(-len(T)//c)*W),(14,18,34)); d=ImageDraw.Draw(o); K=2.45 if n=='swing' else 1.9
    P={'side':lambda p:(p[1],p[2],p[0]),'back':lambda p:(p[0],p[2],-p[1]),'front':lambda p:(-p[0],p[2],p[1]),'top':lambda p:(p[1],-p[0]+40,p[2])}[view]; cy=(8 if view=='side' else 0) if n=='swing' else (30 if view=='side' else 0)
    for i,t in enumerate(T):
        J=fn(t,**st); ox,oy=W*(i%c)+W/2,W*(i//c)+W*.92-(12 if n=='pitch' else 0); q=lambda p:(ox+(P(p)[0]-cy)*K,oy-P(p)[1]*K); L=[]
        for s,col in(('B',(255,150,70)),('F',(110,200,255))):
            tp=J['foot'+s][0]+face(J['foot'+s][1])*2.5
            for x,y,w in((J['hip'+s],J['knee'+s],9),(J['knee'+s],J['ank'+s],7),(J['ank'+s],J['foot'+s][0],5),(J['foot'+s][0],tp,5),(J['sh'+s],J['elb'+s],7),(J['elb'+s],J['wr'+s],6),(J['wr'+s],J['hand'+s],6)): L.append((P((x+y)/2)[2],x,y,w,col))
        for x,y in((J['hipF'],J['hipB']),(J['pc'],J['sc']),(J['shF'],J['shB']),(J['sc'],J['head'])): L.append((P((x+y)/2)[2],x,y,10,(225,225,230)))
        if 'bat' in J: k,v=J['bat']; L.append((P(k+v*17)[2],k,k+v*33.5,4,(230,190,110)))
        d.line([(ox-W/2,q((0,0,0))[1]),(ox+W/2,q((0,0,0))[1])],fill=(60,70,90))
        for z,x,y,w,col in sorted(L,key=lambda e:e[0]): d.line([q(x),q(y)],fill=col,width=w)
        h=q(J['head']); d.ellipse((h[0]-10,h[1]-12,h[0]+10,h[1]+12),fill=(235,210,180)); e=q(J['head']+J['look']*8); d.line([h,e],fill=(255,80,80),width=3)
        if J.get('ball') is not None: h=q(J['ball']); d.ellipse((h[0]-4,h[1]-4,h[0]+4,h[1]+4),fill=(255,255,255))
        d.text((ox-W/2+6,oy-W*.9),f'{t*1000:.0f} ms',fill=(200,205,220))
    o.save(out)
if __name__=='__main__': check() if sys.argv[1]=='check' else sticks(sys.argv[2],sys.argv[3],*(sys.argv[4:5]),*(map(float,sys.argv[5:6])),**{k:float(v) for k,v in(a.split('=') for a in sys.argv[6:])})   # dials last: crouch=5 kick=12
