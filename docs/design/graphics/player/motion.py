# How the player moves: a swing and a windup as joint positions over time (inches, seconds). numpy, scipy and pillow; no Blender.
#   python motion.py check            the measurements: feet planted, limb lengths, hips before hands, bat and arm speed, release
#   python motion.py sticks OUT.png swing|pitch [side|front|back|top] [every]     stick figures, to look at the motion before the body is on
# Frame: both players start sideways, front (left) side toward +y, facing +x, z up. The batter's pitcher and the pitcher's plate are at +y.
# Turn angles: 0 faces +x, 90 faces +y (counter-clockwise from above). Right-handed; mirror x for a left-hander.
# Swing times count from contact, pitch times from release.
# The swing: measured curves of professional hitters, fitted by fit.py (its header names the study), from 1 s before contact to 0.2 s after.
# The pitch: keys set to the published averages of elite adult pitchers that check() lists; between those moments, and before the leg comes down, by eye.
# By eye too: the swing's last part (after 0.2 s), the bodies' lean, and how far each style dial goes. See ../log.md.
import numpy as np, sys, math, json, os
from limits import L as LIM; import stance
from scipy.interpolate import PchipInterpolator as Pch, Akima1DInterpolator as Aki, RectBivariateSpline
D=math.pi/180
SHIN,THIGH,HIPW,SPINE,NECK,SHW,UARM,FARM,PALM=17.,17.5,3.7,19.5,8.4,7.4,12.,10.5,3.1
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
def body(pc,py,ty,lx,ly,roll,obl=0,true=0):    # pelvis place and turn, chest turn, lean toward +x and +y, front shoulder up, front hip up. true=1: roll is the shoulder line's angle to the ground, whatever the lean (the swing); 0: roll comes on top of the tilt the lean gives it (the pitch, until card 5)
    u=unit([math.tan(lx*D),math.tan(ly*D),1]); sc=pc+u*SPINE; l=lead(ty); l=unit(l-u*(l@u)); f=np.cross(l,u); r=roll*D if not true else math.asin(np.clip(math.sin(roll*D)/math.hypot(l[2],u[2]),-1,1))-math.atan2(l[2],u[2]); l=l*math.cos(r)+u*math.sin(r); h=lead(py)*math.cos(obl*D)+Z*math.sin(obl*D)
    return dict(pc=pc,sc=sc,up=u,sl=l,sf=unit(np.cross(l,np.cross(f,l))),hl=h,hf=face(py),hipF=pc+h*HIPW,hipB=pc-h*HIPW,shF=sc+l*SHW,shB=sc-l*SHW)
def nape(J): return unit(J['up']*.70+Z*.30+J['sf']*.36)      # which way the neck leans: the head sits low and well forward, the chin about level with the top of the shoulders (the owner's stills of five hitters)
def legs(J,F,B,kF,kB):                         # F, B: (ball of foot, yaw, pitch)
    J['footF'],J['footB']=F,B; J['ankF'],J['ankB']=foot(*F),foot(*B); J['miss']=[]
    for s,k in(('F',kF),('B',kB)): J['knee'+s],e=ik(J['hip'+s],J['ank'+s],THIGH,SHIN,k); J['miss'].append(max(0,e))
def anatomy(J,s,b=None):                       # what the forearm and wrist must do to hold the bat (right-handed batter): twist of the forearm from neutral (thumb up the bat, toward the bent elbow's inside),
    e,w,h=J['elb'+s],J['wr'+s],J['hand'+s]; b=J['bat'][1] if b is None else b; f=unit(w-e); sh=J['sh'+s]-e; n=sh-f*(sh@f); th=b-f*(b@f); g=1 if s=='F' else -1     # tilt toward (+, ulnar) or away from the barrel, and palm bend; degrees
    pal=unit(np.cross(unit(h-w),b)); return g*math.degrees(math.atan2(np.cross(n,th)@f,n@th)),math.degrees(math.asin(np.clip(f@b,-1,1))),g*math.degrees(math.asin(np.clip(f@pal,-1,1)))
def strain(J,s,b=None):                         # how many degrees a hand is from the nearest way a real arm could hold the bat: the forearm turns 80 either way (and a nearly straight arm up to 60 more, at the shoulder),
    b=J['bat'][1] if b is None else b; tw,dv,fl=anatomy(J,s,b); st=np.clip((45-(180-math.degrees(math.acos(np.clip(unit(J['sh'+s]-J['elb'+s])@unit(J['wr'+s]-J['elb'+s]),-1,1)))))/25,0,1); T=np.clip(tw,-80-60*st,80+60*st); d=np.clip(dv,-25,72)     # the bat tilts 25 back toward the forearm, or 72 out nearly in line with it (71 and 75 in the owner's stills of two hitters just after contact)
    c=math.sin(d*D)*math.sin(dv*D)+math.cos(d*D)*math.cos(dv*D)*math.cos((tw-T)*D); return math.degrees(math.acos(np.clip(c,-1,1)))
def armik(J,s,hand,pole,grip=None):
    a=J['sh'+s]; e0=unit(a-hand); k=0 if grip is None else .45*math.tanh((e0@grip)/.45); w=hand+(e0 if grip is None else unit(e0-grip*(e0@grip)+grip*k))*PALM;     # the wrist cocks up to about 27 degrees along the bat, and more only as the arm and the bat come into line (just after contact), so the hand never flips over there
    d=w-a; L=np.linalg.norm(d)
    x=(L-(UARM+FARM-.6))/.4; g=min(3.2,.4*(math.log1p(math.exp(x)) if x<30 else x)); a=a+d/L*g; J['sh'+s]=a       # the shoulder blade reaches a little
    J['elb'+s],e=ik(a,w,UARM,FARM,pole); J['wr'+s]=w; J['hand'+s]=hand; J['miss'].append(max(0,e))

# ---------------------------------------------------------------- the swing
def fitted(**end):                             # the measured tracks, each carried on to its last keys (by eye) after 0.2 s
    d=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'swing_fit.json'))); t=d.pop('t'); f=lambda v:v if isinstance(v,list) else [v]
    return {k:tr(*[(a,*f(b)) for a,b in zip(t,v)],*end.get(k,())) for k,v in d.items()}
fitted_raw=lambda:dict(fitted(pelvis=[(.34,-1.6,4,34),(.5,-1.4,3.9,34.1),(.8,-1.6,4.2,34.3)],py=[(.34,100),(.5,104),(.8,106)],ty=[(.32,146),(.45,152),(.58,151),(.8,138)],obl=[(.36,9),(.8,5)],roll=[(.36,8),(.8,3)],lean=[(.34,8,-28),(.5,6,-23),(.8,3,-11)],
 fy=[(.34,62),(.8,66)],by=[(.34,88),(.8,90)],bp=[(.34,76),(.8,72)],hand=[(.28,-13.5,-4,53.5),(.38,-11.5,-11,57),(.5,-10.5,-13.5,57.5),(.65,-11,-13,56),(.8,-11.5,-11.5,54.5)],bat=[(.28,268,14),(.38,284,2),(.5,292,-12),(.65,290,-22),(.8,286,-28)]))
def finished():                                # from contact on, the follow-through solved by finish.py: with both hands on, and with the top hand let go
    raw=fitted_raw(); p=os.environ.get('FIN') or os.path.join(os.path.dirname(os.path.abspath(__file__)),'swing_finish.json')
    if not os.path.exists(p): return raw
    d=json.load(open(p)); T=d['t']; pre=np.arange(-1.05,-.005,.01)
    for w,n in(('two',''),('one','1')):
        for k,v in d[w].items(): raw[k+n]=tr(*[(float(a),*(unit(raw[k](a)) if k[:3]=='elb' else raw[k](a))) for a in pre],*[(a,*b) for a,b in zip(T,v)]) if n=='' else tr(*[(a,*b) for a,b in zip(T,v)])
    return raw
SW=dict(t0=-1.05,t1=.8,**finished())
DIP=tr((-1.05,4),(-.82,3.6),(-.58,-1.6),(-.48,-1.8),(-.26,2.4),(-.17,2),(-.07,0),(.8,0),f=Pch)     # the hands' height through the load, inches: down as the knee lifts, up again as the foot lands (the owner's stills, about half size)
HEAD=tr((-1.05,29),(-.34,28),(-.17,33),(-.093,41),(-.033,49),(0,47),(.05,39),(.1,29),(.2,12),(.35,2),(.62,0))    # the head's turn away from the pitcher, same study
# Every player's own way of doing it: dials added to the plain motion. They fade out as the swing starts, so every swing still meets the ball (a crouched hitter meets it lower, by about half the crouch: at the plain height the hands would ride up beside the shoulders).
SWING_STYLE=dict(bar=0,fold=0,dip=0,crouch=0,feet=30,angle=10,depth=30.8,pull=None,tilt=None,early=0,hands=0,bat=0,wrap=0,kick=0,onehand=0,load=1,gather=1,sep=.4,back=0,stride=0,shift=0,sink=0,toe=20,waggle=1,attack=10.2,batspeed=71.8,girth=0)   # inches lower, wider, front foot away from the plate; hands up; bat flatter (deg), wrapped (deg); extra leg kick (inches); 1 lets the top hand go; load: 0 the Miami study's small average coil, 1 the bigger one measured on pros by Welch 1995 sink: how far the hips drop through contact (a deep finish); waggle: how much the bat and hands move while waiting; toe: degrees the front toe lifts after contact; attack: degrees the barrel rises through the ball (MLB 2025, 209 regulars, Baseball Savant: 10.2 on average, 90% of them 4.7 to 15.7); (as Miami quotes it: hips 28 degrees back; its chest is 52, ours 44); gather: how far the hips, chest and hands wind up before the swing; sep: how far the hips run ahead of the chest (1: about 41 degrees as the front foot lands and 54 at most, as in Morishita's measured college hitter; Welch's professionals 33 at most); back: how far the weight shifts back first, inches (2 to 11 in the owner's stills); stride: inches longer or shorter; shift: inches the body drives onto the front leg through the swing (the study's hitters carry about four fifths of their weight there at contact); the sweet spot's speed at contact, mph (plain: the MLB average in 2025, Statcast; most hitters 67 to 76)
TWO=lambda t:18*step(t,.1,.34)                 # with both hands on, the chest stops this many degrees sooner than when the top hand lets go
PITCH_STYLE=dict(slot=0,kick=0)                                                      # slot: degrees above (+) or below (-) three-quarters; extra leg kick, inches
step=lambda t,a,b:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
LAB=52.3                                       # mph: the sweet spot's speed at the study's own pace (its hitters faced 56 mph pitching)
_g=np.linspace(-1.2,.8,2001); _w=step(_g,-.34,-.17)*(1-step(_g,.12,.3)); _W=np.concatenate([[0],np.cumsum((_w[1:]+_w[:-1])/2*.001)]); _W-=np.interp(0,_g,_W)
SWEET=SW['hand'](0)+(lambda a,e:np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)]))(*(SW['bat'](0)*D))*23
def pace(t,mph): return t+(mph/LAB-1)*float(np.interp(t,_g,_W))     # a faster swing runs the same measured motion quicker from the front foot's landing to the finish
def turn(v,a): c,s=math.cos(a*D),math.sin(a*D); return np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c,v[2]])
def clear(J,h,b):                          # the bat never goes through the helmet or the neck: it slides round them, on the side away from the plate
    hd=J['sc']+nape(J)*NECK+Z*1.1
    for _ in range(4):
        for c,R in((J['sc']-J['sf']*1.,5.6),(.5*(hd+J['sc']),5.6),(hd,7.1)):
            s=(c-h)@b; p=h+b*np.clip(s,3,28)-c; d=np.linalg.norm(p); x=(R-d)/.35; g=.35*(math.log1p(math.exp(x)) if x<30 else x)
            if g>1e-3: p=unit(p); p=p-J['up']*min(0,p@J['up'])*1.9; b=unit(b*max(s,3)+unit(p+np.array([-.6,0,.7]))*g)      # always up and behind, never down into the back
    return b
ARMS=(lambda d:dict(t=np.array(d['t'])/1000,**{x+s:d['sh'+s+x] for x in('az','el') for s in'FB'}))(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'measured_swing.json'))))      # its upper arms
ELBOW=(lambda d:{s:tr(*[(a/1000,b) for a,b in zip(d['t'],d['elb'+s])]) for s in 'FB'})(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'measured_swing.json'))))      # the study's elbow bends
LEAN,CHEST,BATAZ,ROLL=9.,2.,2.5,.5            # what meeting the ball at MLB's middle depth asks of the study's pose at contact: degrees less lean back, more chest turn, the bat further round; and the share of a steeper swing the shoulders take (all by eye, checked for reach and joints)
NK=LIM['neck']-2
# ---- the back arm against the trunk
_H=os.path.dirname(os.path.abspath(__file__)); _K=json.load(open(os.path.join(_H,'trunk.json'))); _KR=RectBivariateSpline(_K['z'],_K['a'],_K['plain'],kx=1,ky=1); _KB=RectBivariateSpline(_K['z'],_K['a'],_K['big'],kx=1,ky=1); _MT=json.load(open(os.path.join(_H,'measured_swing.json'))); _MT=(np.array(_MT['t'])/1000,_MT['pelvTilt'])
def ribs(J,t):                                 # where the ribs are: the live body's own rule (body.js solve): three axes, to the back-arm side, to the front, up
    fl=lambda a,n:unit(a-n*(a@n)); tn=lambda a,b,n:math.atan2(np.cross(a,b)@n,a@b); cl=lambda x,a,b:min(b,max(a,x)); rot=lambda v,n,a:v*math.cos(a)+np.cross(n,v)*math.sin(a)+n*(n@v)*(1-math.cos(a))
    rt=-J['hl']; u0=fl(Z,rt); th=-np.interp(t,*_MT)*D; up=u0*math.cos(th)+np.cross(u0,rt)*math.sin(th); a=math.asin(cl(J['sl']@J['up'],-1,1)); own=cl(a*.45,-14*D,14*D); cr=-(fl(J['sl'],J['up'])*math.cos(a-own)+J['up']*math.sin(a-own))
    lean=math.atan2(1.078,19.47); uc=fl(J['up'],cr); ex=cl((tn(fl(up,cr),uc,cr)+lean)*.75,-35*D,35*D); cu=rot(uc,cr,ex+lean); return cr,np.cross(cu,cr),cu
def overlap(J,t,girth=0.,elb=None,ax=None):    # how deep the outer half of the back upper arm and the elbow sit in the trunk, inches, skin to skin
    cr,cf,cu=ax or ribs(J,t); a=J['shB']; e=J['elbB'] if elb is None else elb; m=0.
    for k in(.5,.6,.7,.8,.9,1.):
        q=a+(e-a)*k-J['sc']; x,y,z=q@cr,q@cf+2.078,q@cu+19.47
        if z>4: m=max(m,-1.*max(0,z-17)+float(_KR(min(z,17),np.clip(math.degrees(math.atan2(y,x)),-90,90))[0,0]+girth*_KB(min(z,17),np.clip(math.degrees(math.atan2(y,x)),-90,90))[0,0])-math.hypot(x,y)+3.0-1.1*k+.4*girth/1.8-OFF)
    return m
OFF=.4
def swivel(J,ph):                              # the back elbow swung round the line from shoulder to wrist: the hand and the bat stay where they are
    a,w,e=J['shB'],J['wrB'],J['elbB']; n=unit(w-a); c=a+n*((e-a)@n); p=e-c; return c+p*math.cos(ph*D)+np.cross(n,p)*math.sin(ph*D)
_TK={}
def tuck(st):                                  # how far this hitter's back elbow swings out to stay clear of the ribs, over the whole swing: at each moment the turn that costs least (overlap past .6 in against degrees of turn), then smoothed so it comes and goes gently
    k=tuple(sorted(st.items()))
    if k not in _TK:
        g=st.get('girth',0.); T=np.arange(-.2,.8001,.02); P=np.arange(30,-76,-5.); W=np.zeros(len(T))
        for i,t in enumerate(T):
            J=swing(t,**st,raw=1); ax=ribs(J,J['t'])
            if J['letgo']>.9: continue
            if overlap(J,t,g,None,ax)<=OK and (t<=-.03 or strain(J,'B')<=10): continue      # nothing to cure here
            c=np.array([5*max(0,overlap(J,t,g,swivel(J,p),ax)-OK)**2+(p/TURN)**2+(max(0,strain({**J,'elbB':swivel(J,p)},'B')-10)/HOLD)**2*(t>-.03) for p in P]); j=int(c.argmin()); d=0.
            if 0<j<len(P)-1: a,b,e=c[j-1:j+2]; d=.5*(a-e)/max(1e-6,a-2*b+e)
            W[i]=P[j]-5*d
        R=np.arange(-.3,.9001,.005); w=np.interp(R,T,W); n=int(.02/.005); m=np.array([w[max(0,i-n):i+n+1].min() for i in range(len(w))]); q=np.exp(-.5*(np.arange(-12,13)*.005/.018)**2); m=np.convolve(np.pad(m,12,'edge'),q/q.sum(),'valid'); _TK[k]=Aki(R,m)
    return _TK[k]
HOLD=9                                        # degrees of grip past its limit that weigh as much as 55 of turn: the elbow goes where the hand can still hold the bat, as well as clear of the ribs
BLADE,B1,TURN,OK=1.2,.5,55,.6                  # inches the shoulder blade slides, the share of it done by contact, what the elbow's turn costs, the overlap let be (cloth and flesh give)
def swing(t,raw=0,**st):
    t0=t; S=SW; q={**SWING_STYLE,**st}; G=stance.base(q); fix=stance.tuned(st); q['bat']=min(q['bat'],11-1.1*max(0,q['crouch']));      # a crouched hitter leans the back into the bat: no room for a very flat one
    t=pace(t,q['batspeed']+fix['fast']); t=t+q['early']*(1-step(t,-.42,-.12)); w=1-step(t,-.3,-.08); wf=1-step(t,-.6,-.24); hp=math.exp(-((t+.47)/.13)**2) if t<-.47 else 1-step(t,-.47,-.23)
    sp=q['load']*q['sep']; g=q['gather']; bump=lambda a,m,b:step(t,a,m)*(1-step(t,m,b)); cc=q['load']*step(t,-.85,-.42)*(1-step(t,-.32,-.02))*(1+.65*(g-1))*(1+.15*sp); ch=q['load']*step(t,-.85,-.45)*(1-step(t,-.33,-.16))*(1+.5*(g-1))+(S['py'](t)-S['py'](t+sp*.1*step(t,-.42,-.27)*(1-step(t,-.26,.03))))/8      # the hips open first (they start before the foot is down) while the chest and hands stay back
    back=q['load']*step(t,-.88,-.54)*(1-step(t,-.52,-.14))
    far=q['depth']-30.8; hit=step(t,-.13,0)*(1-step(t,.04,.26))      # far: how much further out front than MLB's middle this ball is met
    pc=G['pelvis'](t)+[0,q['shift']*.35*step(t,.3,.75),0]+[0,.45*q['waggle']*(1-step(t,-.85,-.55))*math.sin(3.4*(t+.7)),0]+[0,-q['back']*back,-.5*back]+[0,-.35*q['sink']*step(t,-.08,.12),-q['sink']*step(t,-.08,.12)]; ln=S['lean'](t)+[q['crouch']*1.6,(LEAN+.25*far)*hit]
    op=q['angle']-1; ty=S['ty'](t)+op*.45*wf-22*cc-(1-q['onehand'])*TWO(t)+(CHEST+.8*far)*hit; J=body(pc,S['py'](t)+op*.55*wf-8*ch,ty,*ln,S['roll'](t)-7*back-ROLL*fix['roll']*hit,S['obl'](t),1); py=S['py'](t)+op*.55*wf-8*ch; ff,fy=G['front'](t); ff=ff+np.array([.35*q['kick'],-.45*q['kick'],q['kick']])*hp*(q['kick']!=0); kup=np.clip((ff[2]-5)/12,0,1)
    toe=q['toe']*step(t,.03,.24)*(1-step(t,.4,.76)); fw=face(fy); heel=ff-face(G['front'](min(t,.03))[1])*7.6
    if t>.03: ff=heel+fw*7.6*math.cos(toe*D)+Z*7.6*math.sin(toe*D)     # after contact the front leg is a post: the toe comes up over the heel
    fp=S['fp'](t)-toe; early=.03*sp*bump(-.3,-.12,-.01); by,bp=G['by'](t+early),G['bp'](t+early)
    if t<-.2: ff=stance.lift(J['hipF'],foot(ff,fy,fp),ff)
    legs(J,(ff,fy,fp),(G['back'](t),by,bp),unit(face(.5*(fy+py))+(.05+1.5*kup)*Z),unit(face(.5*(by+py))))
    go1=q['onehand']*(t>0); S={**S,**({k:(lambda t,k=k:SW[k](t)*(1-go1)+SW[k+'1'](t)*go1) for k in('hand','bat')} if go1 else {})}
    wg=q['waggle']*(1-step(t,-.85,-.55)); tt=t+.7
    th,el=(S['bat'](t)+np.array([9*math.sin(6.8*tt),-6*math.cos(6.8*tt)])*wg+np.array([-q['wrap']-9*cc/max(w,1e-6)*(w>1e-6),-q['bat']+22*(q['load']>0)*(1-step(t,-.9,-.45))])*w)*D; b=np.array([math.cos(th)*math.cos(el),math.sin(th)*math.cos(el),math.sin(el)]); h=S['hand'](t)+np.array([0,.5*wg*math.sin(3.4*tt),.5*wg*math.sin(6.8*tt)])+[0,0,0]+np.array([0,0,q['hands']-.75*q['crouch']])*w+np.array([.45*q['crouch'],0,0])*w; a=-22*cc*.75*D; o=J['sc']; az=(BATAZ+.45*far)*hit*D; b=turn(b,az/D); a0,e0=S['bat'](0)*D; a0+=(BATAZ+.45*far)*D; ball=G['ball']; sh_=G['pelvis'](0)-S['pelvis'](0); ex=ball-23*np.array([math.cos(a0)*math.cos(e0),math.sin(a0)*math.cos(e0),math.sin(e0)])-S['hand'](0)-sh_; h=h+(G['pelvis'](t)-S['pelvis'](t)+ex*step(t,-.15,.06)/step(0,-.15,.06))*(1-step(t,.02,.2))+(pc-S['pelvis'](t))*step(t,.02,.2); h=h+np.array([0,-q['back']*back,0]); h=o+np.array([(h-o)[0]*math.cos(a)-(h-o)[1]*math.sin(a),(h-o)[0]*math.sin(a)+(h-o)[1]*math.cos(a),(h-o)[2]]); win=1-step(abs(t),.05,.12)
    if win: y=((h+b*23)[1]-ball[1])*win; dz=fix['up']*y; dx=-fix['side']*y; h=h+[.45*dx,0,.45*dz]; b=unit(b*23+[.55*dx,0,.55*dz])      # a steeper or flatter path, or one more to the pull side, through the same ball
    if t<0:                                    # through the load the hands go where both elbows bend as the study's do (dials: bar, fold), whatever the coil
        k=1-step(t,-.11,-.02); P0=body(S['pelvis'](t),S['py'](t),S['ty'](t),*S['lean'](t),S['roll'](t),S['obl'](t),1); fr=lambda Q:np.stack([Q['sl'],Q['sf'],np.cross(Q['sf'],Q['sl'])])
        own=np.array([.45*q['crouch'],-q['back']*back*.3,q['hands']-.2*q['crouch']+q['dip']*DIP(t)])*w+np.array([0,.5*wg*math.sin(3.4*tt),.5*wg*math.sin(6.8*tt)])
        h=h*(1-k)+k*(J['sc']+(fr(P0)@(S['hand'](t)-P0['sc']))@fr(J)+own)      # where the study's hands are, seen from the chest, plus this player's own way
        for _ in range(4*(k>0)):
            G=dict(J,miss=[]); E=[]
            for s,sg,want in(('F',-1,ELBOW['F'](t)-q['bar']*(1-step(t,-.16,-.04))),('B',1,ELBOW['B'](t)+q['fold'])): armik(G,s,h+b*1.75*sg,J['sf'],b); r=G['wr'+s]-G['sh'+s]; d=np.linalg.norm(r); E.append((r/d,math.sqrt(UARM**2+FARM**2+2*UARM*FARM*math.cos(np.clip(want,8,135)*D))-d))
            (n1,e1),(n2,e2)=E; c=n1@n2; m=1-c*c+.02; h=h+k*(n1*(e1-c*e2)+n2*(e2-c*e1))/m*.9
        b=clear(J,h,b)
    tr_=fix['roll']*step(t,-.2,-.045)*(1-step(t,.04,.2))
    if tr_:                                    # tilt: the whole path turned round the line the barrel travels on, through the ball, so the hands ride higher or lower and the meeting point stays
        n=unit([-fix['pull'],1,0]); R=lambda v:v*math.cos(tr_*D)+np.cross(n,v)*math.sin(tr_*D)+n*(n@v)*(1-math.cos(tr_*D)); h=ball+R(h-ball); b=R(b)
    if t>.06:                                  # the finish belongs to the chest: a crouched or shifted hitter ends with the hands and bat where the plain one has them, seen from the chest
        k=step(t,.06,.24); P0=body(S['pelvis'](t),S['py'](t),S['ty'](t)-(1-q['onehand'])*TWO(t),*S['lean'](t),S['roll'](t),S['obl'](t),1); fr=lambda Q:np.stack([Q['sl'],Q['sf'],np.cross(Q['sf'],Q['sl'])]); a1,e1=S['bat'](t)*D
        h=h*(1-k)+k*(J['sc']+(fr(P0)@(S['hand'](t)-P0['sc']))@fr(J)); b=unit(b*(1-k)+k*(fr(P0)@np.array([math.cos(a1)*math.cos(e1),math.sin(a1)*math.cos(e1),math.sin(e1)]))@fr(J))
    if t>-.13: J['shB']=J['shB']+J['sf']*BLADE*(B1*step(t,-.13,0)+(1-B1)*step(t,0,.12))*(1-q['onehand']*step(t,.2,.4))      # the back shoulder blade slides forward as that arm reaches across the chest: the collarbone turns about 10 degrees (14 cadaver shoulders, JSES International 2023, read in a search summary), an inch or so at the shoulder
    if t>0:                                    # after contact neither hand runs away from its shoulder: the arms never snap straight, whatever the build or stance
        for sg,sh,k in((1,J['shB'],1-q['onehand']*step(t,.1,.2)),(-1,J['shF'],1)): r=h+b*1.75*sg-sh; d=np.linalg.norm(r); h=h-r/d*.35*math.log1p(math.exp(min((d-27.3)/.35,30)))*step(t,0,.03)*k
    J['bat']=(h-b*5.0,b); u,l,f=J['up'],J['sl'],J['sf']
    go=q['onehand']*step(t,.13,.27); mix=lambda k:S[k](t)*(1-go1)+S[k+'1'](t)*go1
    ee=step(t,-.12,-.03)                       # the elbows' directions belong to the plain player's arms: carry them over to this player's
    if ee:
        J0=body(S['pelvis'](t),S['py'](t),S['ty'](t)-(1-q['onehand'])*TWO(t),*S['lean'](t),S['roll'](t),S['obl'](t),1); h0=S['hand'](t); a0,e0=S['bat'](t)*D; b0=np.array([math.cos(a0)*math.cos(e0),math.sin(a0)*math.cos(e0),math.sin(e0)])
    def pole(k,s,sg,p):
        if t<-.1: return p
        d0,d1=unit(h0+b0*1.75*sg-J0['sh'+s]),unit(h+b*1.75*sg-J['sh'+s]); v=np.cross(d0,d1); c=d0@d1; x=p-d0*(p@d0); return unit(p*(1-ee)+(x*c+np.cross(v,x)+v*(v@x)/(1+c))*ee)
    def sty(s):                                # before the swing: the study's upper arm, from its two angles in the chest's own frame
        az,el=(np.interp(t,ARMS['t'],ARMS[x+s])*D for x in('az','el')); u_=np.cross(f,l); return (f*math.cos(az)+l*math.sin(az))*math.sin(el)-u_*math.cos(el)
    e_=step(t,-.12,-.03); PF,PB=(unit(sty(s)*(1-e_)+unit(v)*e_) if t<-.03 else v for s,v in(('F',pole('elbF','F',-1,unit(turn(mix('elbF'),-22*cc)))),('B',pole('elbB','B',1,unit(turn(S['elbB'](t),-22*cc))))))
    armik(J,'F',h-b*1.75,PF,b); g=h+b*1.75; g=g*(1-go)+(J['shB']+f*12-u*11-l*3)*go; armik(J,'B',g,unit(PB*(1-go)+unit(-.7*u-.7*l-.2*f)*go),b if go<.5 else None); J['letgo']=go
    if not raw and t0>-.3: J['elbB']=swivel(J,float(tuck(st)(np.clip(t0,-.3,.9))))      # and the elbow stays out of the ribs
    hr=HEAD(t); dn=np.interp(t,[-.35,-.06,.03,.25],[4,34,34,-8]); cy=math.degrees(math.atan2(J['sf'][1],J['sf'][0])); nk=90-hr-cy; look=face(cy+(nk if t>=.05 else NK-.8*math.log1p(math.exp((NK-nk)/.8)) if NK-nk<30 else nk))*math.cos(dn*D)-Z*math.sin(dn*D)
    neck=nape(J); J['head']=J['sc']+neck*NECK; J['look']=unit(look); J['neck']=neck; J['t']=t; return J

# ---------------------------------------------------------------- the windup and pitch. The rubber's front edge is y=0; the mound falls an inch a foot
def ground(y): return -max(0.,y-6)/12
PI=dict(t0=-2.9,t1=1.0,
 pelvis=tr((-2.9,0,-3,37),(-2.6,0,-3.5,37),(-2.3,-.5,-4.5,36.6),(-1.9,-.5,-1.5,36.8),(-1.45,-.8,-1.5,36.9),(-1.05,-1,-1,36.9),(-.8,-1.4,2,35.8),(-.55,-2,12.5,32),(-.35,-2,25.5,27.6),(-.145,-1.5,38.5,23.5),(-.07,-1.5,42.2,24.6),(0,-1.5,44.5,26.2),(.12,-1,48.5,29.2),(.35,-.5,51,30.6),(.65,0,52.5,31),(1,0,53,31.4)),
 py=tr((-2.9,90),(-2.6,89),(-2.3,66),(-1.9,8),(-1.45,-10),(-1.05,-22),(-.8,-22),(-.55,-14),(-.35,-6),(-.2,7),(-.145,33),(-.105,59),(-.05,79),(0,88),(.1,96),(.35,104),(.65,98),(1,92)),
 ty=tr((-2.9,90),(-2.6,89),(-2.3,66),(-1.9,8),(-1.45,-12),(-1.05,-28),(-.8,-30),(-.55,-28),(-.35,-24),(-.2,-17),(-.145,-15),(-.1,16),(-.05,62),(0,99),(.07,130),(.2,150),(.4,152),(.65,128),(1,98)),
 lean=tr((-2.9,0,3),(-2.3,3,2),(-1.9,3,-1),(-1.05,5,-4),(-.7,6,-5),(-.35,5,-6),(-.145,-1,-1),(-.05,-15,16),(0,-22,34),(.1,-23,52),(.25,-14,56),(.45,-6,54),(.7,0,40),(1,0,30)),
 roll=tr((-2.9,0),(-1.2,0),(-.8,8),(-.45,12),(-.145,4),(-.05,-4),(0,-6),(.2,-14),(.6,-4),(1,0)),
 ff=tr((-2.9,-5.5,3,0),(-2.68,-5.5,3,0),(-2.5,-9,-5,2),(-2.36,-10,-8,0),(-2.28,-10,-8,0),(-2.05,-5,1,7),(-1.7,6,6,20),(-1.4,10,5,28.5),(-1.05,11,3.5,30.5),(-.8,11,8,24),(-.6,9,23,12),(-.42,6,42,3.5),(-.25,2.5,61.5,-2.2),(-.15,1.5,66.5,-5.04),(1,1.5,66.5,-5.04),f=Pch), fy=tr((-2.9,92),(-2.7,92),(-2.4,115),(-2.0,50),(-1.6,5),(-1.05,-20),(-.7,-5),(-.42,32),(-.2,70),(-.13,80),(1,84)), fp=tr((-2.9,0),(-2.68,0),(-2.5,18),(-2.33,8),(-2.1,20),(-1.6,30),(-1.05,34),(-.7,22),(-.42,-2),(-.22,-14),(-.145,-10),(-.1,0),(1,0),f=Pch),
 bf=tr((-2.9,3.5,3,0),(-2.42,3.5,3,0),(-2.3,4.5,1.5,1.2),(-2.16,5.2,1.2,0),(-.3,5.2,1.2,0),(-.145,5,8,.3),(-.06,4.6,14,.6),(0,4,20,1),(.1,3.5,26,6),(.22,5,40,12),(.36,10,51,9),(.52,14,58,-4.33),(1,14,58,-4.33),f=Pch), by=tr((-2.9,84),(-2.4,84),(-2.16,0),(-.6,0),(-.3,14),(-.145,34),(0,66),(.2,96),(.5,92),(1,90),f=Pch), bp=tr((-2.9,0),(-2.42,0),(-2.3,5),(-2.16,0),(-.5,0),(-.3,20),(-.145,46),(0,72),(.12,88),(.25,78),(.42,24),(.53,0),(1,0),f=Pch),
 # hands together: place from the shoulders' middle, along (front, up, front side)
 set=tr((-2.9,9.5,-9,0),(-2.3,9.5,-8,0),(-1.7,9.5,-8.5,0),(-1.05,9.5,-7,0),(-.8,9.5,-10,-1),(-.6,9,-15,-2)), split=tr((-2.9,0),(-.74,0),(-.5,1),(1,1),f=Pch),
 # throwing arm: raised from the side, forward, turned out (90 hand up, 180 laid back), elbow bend
 thr=tr((-.75,24,0,-40,60),(-.6,18,-14,-50,28),(-.45,42,-26,-40,28),(-.3,72,-26,8,60),(-.2,86,-22,40,86),(-.145,93,-17,57,92),(-.09,94,-9,122,98),(-.05,94.3,-1.9,167.4,94.3),(-.03,93.3,1,173.4,76.9),(-.015,92.3,7.2,182.9,63.9),(0,95.3,5.4,139,33.4),(.012,92.5,22.8,58.6,17.7),(.03,92.6,38.8,-3.4,16.1),(.08,84,58,2,24),(.16,68,92,0,36),(.3,46,108,-8,52),(.55,24,60,-10,72),(1,14,22,-14,86)),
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
    J['miss']+= [0,0]; neck=unit(u*.7+Z*.5+f*.1); J['head']=J['sc']+neck*9.;     # the pitcher keeps the earlier, upright neck (card 5 redoes it); nape() is a batter's
    J['look']=unit(np.array([0,700,-0.])-J['head']); J['neck']=neck
    J['ball']=J['handB']+unit(J['handB']-J['wrB'])*2.2 if t<=0 else None; return J
MOVES={'swing':(swing,SW),'pitch':(pitch,PI)}

def speed(fn,t,h=.002): return (fn(t+h)-fn(t-h))/(2*h)
def check():
    MPH=17.6
    for n,(fn,S) in MOVES.items():
        T=np.arange(S['t0'],S['t1']+.001,.01); Js=[fn(t) for t in T]; ms=np.array([J['miss'] for J in Js]); print('\n'+n.upper()); print(' worst limb out of reach, inches (front leg, back leg, front arm, back arm):',ms.max(0).round(2),'at',T[ms.argmax(0)].round(2))
        for s,(a,b) in {'F':(-.16,S['t1']) if n=='swing' else (-.145,S['t1']),'B':(S['t0'],-.12) if n=='swing' else (-2.15,-.24)}.items():
            on=(lambda f:f[0]) if (n,s)!=('swing','F') else (lambda f:f[0]-(face(f[1])*math.cos(f[2]*D)-Z*math.sin(f[2]*D))*7.6 if f[2]<-.5 else None)     # the batter's front foot turns on its heel once the toe is up
            q=np.array([p for t,J in zip(T,Js) if a<=t<=b for p in [on(J['foot'+s])] if p is not None]); print(f' {"front" if s=="F" else "back"} foot planted {a:.2f} to {b:.2f} s: slides {np.ptp(q,axis=0).max():.2f} in')
        fl=ground if n=='pitch' else (lambda y:0.); low=min(min(J['foot'+s][0][2]-fl(J['foot'+s][0][1]) for s in'FB') for J in Js); print(f' lowest foot against the ground: {low:.2f} in')
        F=np.arange(-.3,.3,.002); a=np.array([speed(S['py'],t) for t in F]); b=np.array([speed(S['ty'],t) for t in F]); print(f' hips turn fastest {a.max():.0f} deg/s at {F[a.argmax()]*1000:.0f} ms, chest {b.max():.0f} at {F[b.argmax()]*1000:.0f} ms; most hip-chest gap {max(S["py"](t)-S["ty"](t) for t in F if t<0):.0f} deg')
        kn=lambda t,s:180-math.degrees(math.acos(np.clip(unit(fn(t)['hip'+s]-fn(t)['knee'+s])@unit(fn(t)['ank'+s]-fn(t)['knee'+s]),-1,1))); print(f' front knee bend: {kn(-.15 if n=="pitch" else -.2,"F"):.0f} deg at landing, {kn(0,"F"):.0f} at {"release" if n=="pitch" else "contact"}')
        if n=='swing':
            sw=lambda t:fn(t)['bat'][0]+fn(t)['bat'][1]*28; hd=lambda t:SW['hand'](t); v=np.array([np.linalg.norm(speed(sw,t))/MPH for t in F]); h=np.array([np.linalg.norm(speed(hd,t))/MPH for t in F]); k=speed(sw,0); print(f' barrel {v[np.abs(F).argmin()]:.0f} mph at contact, fastest {v.max():.0f} at {F[v.argmax()]*1000:.0f} ms; hands fastest {h.max():.0f} at {F[h.argmax()]*1000:.0f} ms; barrel path at contact {math.degrees(math.atan2(k[2],math.hypot(k[0],k[1]))):.0f} deg up; it meets the ball at',sw(0).round(1))
        else:
            hv=lambda t:fn(t)['wrB']+unit(fn(t)['handB']-fn(t)['wrB'])*5.3; v=np.array([np.linalg.norm(speed(hv,t))/MPH for t in F]); r=hv(0); s=fn(0)['shB']; print(f' hand {np.linalg.norm(speed(hv,-.002)):.0f} in/s = {v[np.abs(F).argmin()]:.0f} mph at release, fastest {v.max():.0f} at {F[v.argmax()]*1000:.0f} ms; release {r[1]/12:.1f} ft in front of the rubber, {(r[2]+10)/12:.1f} ft above the field, {r[0]/12:.1f} ft to the throwing side; arm slot {math.degrees(math.atan2(r[2]-s[2],r[0]-s[0])):.0f} deg; direction',unit(speed(hv,-.002)).round(2))
# what we do against what was measured: name, ours, measured, one standard deviation (0: none given)
BEND=lambda J,s:180-math.degrees(math.acos(np.clip(unit(J['hip'+s]-J['knee'+s])@unit(J['ank'+s]-J['knee'+s]),-1,1)))
ELB=lambda J,s:180-math.degrees(math.acos(np.clip(unit(J['sh'+s]-J['elb'+s])@unit(J['wr'+s]-J['elb'+s]),-1,1)))
def peak(f,a,b): t=np.arange(a,b,.002); v=np.array([speed(f,x) for x in t]); i=v.argmax(); return v[i],t[i]*1000
def compare():
    J=swing(0); lab=dict(attack=1.6,sep=0,batspeed=LAB); R=[]; a=lambda *r:R.append(r)
    for k,n,m,sd in(('py','hips turned at contact',77,6),('ty','chest turned at contact',75,4)): a(n,SW[k](0),m,sd)
    a('front knee bend at contact',BEND(J,'F'),18,4); a('back elbow bend at contact',ELB(J,'B'),81,8); a('front elbow bend at contact',ELB(J,'F'),57,9); a('bat below level at contact',-SW['bat'](0)[1],30,5); a('front knee bend at landing',BEND(swing(-.22,**lab),'F'),49,12); a('stride, % of height',np.linalg.norm((swing(-.2)['ankF']-swing(-.2)['ankB'])[:2])/74*100,42,0)
    for k,n,m,sd,at,ts in(('py','hips fastest, deg/s',581,70,-70,15),('ty','chest fastest',766,90,-57,14)): v,t=peak(SW[k],-.2,.05); a(n,v,m,sd); a('   at ms',t,at,ts)
    v,t=peak(lambda t:SW['bat'](t)[0],-.2,.05); a('bat turns fastest',v,2435,152); a('   at ms',t,-10,4); table('THE FITTED CURVES (not the swing shown; see below) against professional hitters (Miami 2011)',R)
    L=-.145; J=pitch(L); K=pitch(0); R=[]; a=lambda *r:R.append(r); g=lambda t:PI['thr'](t)
    a('stride at landing, % of height',np.linalg.norm((J['ankF']-pitch(-1)['ankB'])[:2])/74*100,83,4); a('front knee bend at landing',BEND(J,'F'),45,9); a('hips open at landing',PI['py'](L),33,10); a('chest closed at landing',-PI['ty'](L),15,0); a('arm raised at landing',g(L)[0],93,11); a('elbow bend at landing',g(L)[3],90,15); a('arm laid back at landing',g(L)[2],56,22)
    F=np.arange(-.15,.05,.001); x=np.array([g(t)[2] for t in F]); a('most lay-back',x.max(),181,8); e=np.array([g(t)[3] for t in F]); a('elbow opens fastest, deg/s',-np.gradient(e,.001).min(),2450,250); a('arm turns in fastest, deg/s',-np.gradient(x,.001).min(),7500,900)
    a('front knee bend at release',BEND(K,'F'),35,12); a('trunk forward at release',PI['lean'](0)[1],36,7); a('trunk to the side at release',-PI['lean'](0)[0],23,10); a('arm raised at release',g(0)[0],94,8); a('elbow bend at release',g(0)[3],29,12); v,t=peak(PI['py'],-.25,.05); a('hips fastest, deg/s',v,680,93); v2,t2=peak(PI['ty'],-.25,.05); a('chest fastest',v2,911,97); a('chest after hips, ms',t2-t,13,0); table('PITCH against elite pitchers (Fleisig 2010; two later studies for speeds)',R)
def shown():                            # the swing as it is drawn, dials on, against the study's curves from landing to 0.12 s after contact, at the study's own pace: measured from the joints, never from the tracks
    M=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'measured_swing.json'))); T=np.array(M['t'])/1000; m=lambda k,t:np.interp(t,T,M[k]); an=lambda v:math.degrees(math.atan2(v[1],v[0])); up=lambda a,b:math.degrees(math.asin(np.clip(unit(a-b)[2],-1,1)))
    def arm(J,s):                              # an upper arm in the chest's own frame, as the study has it: up from the ribs, and forward or back
        v=unit(J['elb'+s]-J['sh'+s]); l=unit(J['shF']-J['shB']); f=J['sf']; u=np.cross(f,l); return math.degrees(math.acos(np.clip(-v@u,-1,1))),math.degrees(math.atan2(v@l,v@f))
    L=[('hips turned',lambda J:an(J['hf']),lambda t:m('pelvRot',t),6,'sep'),('chest turned',lambda J:an(J['sf']),lambda t:m('trunkRot',t),4,'two hands'),('front hip up',lambda J:up(J['hipF'],J['hipB']),lambda t:m('pelvObl',t),4,''),
     ('FRONT SHOULDER UP',lambda J:up(J['shF'],J['shB']),lambda t:m('pelvObl',t)+m('trunkLat',t),5,''),('front arm from ribs',lambda J:arm(J,'F')[0],lambda t:m('shFel',t),4,'load'),('back arm from ribs',lambda J:arm(J,'B')[0],lambda t:m('shBel',t),7,'load'),
     ('front elbow bend',lambda J:ELB(J,'F'),lambda t:m('elbF',t),9,'load'),('back elbow bend',lambda J:ELB(J,'B'),lambda t:m('elbB',t),8,'load'),('front knee bend',lambda J:BEND(J,'F'),lambda t:m('kneeF',t),6,'shift, stride'),('back knee bend',lambda J:BEND(J,'B'),lambda t:m('kneeB',t),8,'shift'),('barrel above level',lambda J:math.degrees(math.asin(J['bat'][1][2])),lambda t:m('batEl',t),5,'attack')]
    st=dict(batspeed=LAB)
    A=np.arange(-.17,.1201,.01); Js=[swing(t,**st) for t in A]; B=[swing(t,**{**st,**dict(sep=0,shift=0,stride=0,load=0,back=0,attack=1.6,onehand=1,toe=0)}) for t in A]; show=[-.17,-.12,-.08,-.05,-.03,0,.03,.05,.08,.12]
    print('\nTHE SWING SHOWN, dials on, against the study (at its pace): ours/study; ! more than 2 spreads off, * the dial named moves it on purpose'); print(' '*21+''.join(f'{t*1000:>9.0f}' for t in show)+'   worst')
    for n,f,g,sd,why in L:
        o=np.array([f(J) for J in Js]); b=np.array([f(J) for J in B]); s=np.array([g(t) for t in A]); w=lambda x:(x+180)%360-180; d=w(o-s); db=w(b-s); i=np.abs(d).argmax(); r=''
        for t in show: j=int(round((t+.17)/.01)); r+=f'{s[j]+d[j]:4.0f}/{s[j]:<3.0f}'+(' ' if abs(d[j])<=2*sd else '*' if why and abs(db[j])<=2*sd else '!')
        print(f' {n:21}{r}  {d[i]:+.0f} at {A[i]*1000:.0f} ms'+(f' (dials: {why})' if why else ''))
def shown_pitch():                              # the pitch's drawn joints against its own tracks: does the body do what the keys say?
    print('\nTHE PITCH SHOWN: the shoulder line and upper arms as drawn, against the keys'); U=lambda a,b:math.degrees(math.asin(np.clip(unit(a-b)[2],-1,1)))
    print('   ms  throwing shoulder below glove side   its key (roll)   throwing arm from ribs   its key')
    for t in(-.145,-.1,-.05,0,.05,.1): J=pitch(t); v=unit(J['elbB']-J['shB']); print(f'{t*1000:5.0f}{U(J["shF"],J["shB"]):18.0f}{PI["roll"](t):28.0f}{math.degrees(math.acos(np.clip(-v@J["up"],-1,1))):22.0f}{PI["thr"](t)[0]:16.0f}')
def table(n,R):
    print('\n'+n)
    for k,o,m,sd in R: print(f' {k:34}{o:8.0f} measured {m:6.0f}'+(f' +-{sd:<4.0f}{"" if abs(o-m)<=sd else "  <-- off by %.1f sd"%(abs(o-m)/sd)}' if sd else ''))
def flow():                                     # is there a dead moment between the front toe's touch and the swing? how fast each part moves
    print('\n  ms   hips deg/s  chest deg/s  gap deg  hips forward in/s  hands in/s  heel up deg')
    an=lambda k:(lambda t:math.degrees(math.atan2(*(lambda v:(v[1],v[0]))(swing(t)[k])))); 
    for t in np.arange(-.6,.01,.04): print(f'{t*1000:5.0f}{speed(an("hf"),t):10.0f}{speed(an("sf"),t):13.0f}{an("hf")(t)-an("sf")(t):9.0f}{speed(lambda x:swing(x)["pc"],t)[1]:14.0f}{np.linalg.norm(speed(lambda x:swing(x)["bat"][0],t)):14.0f}{swing(t)["footF"][2]:12.0f}')
def sticks(out,n,view='side',every=.04,**st):
    from PIL import Image,ImageDraw
    fn,S=MOVES[n]; a,b=((-.68,.5) if n=='swing' else (-1.3,.6)); T=list(np.arange(a,b,every)); T=[S['t0'],S['t0']*.6]+T; W=250; c=8; o=Image.new('RGB',(W*c,-(-len(T)//c)*W),(14,18,34)); d=ImageDraw.Draw(o); K=2.45 if n=='swing' else 1.9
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
if __name__=='__main__': (check(),compare(),shown(),shown_pitch(),flow()) if sys.argv[1]=='check' else sticks(sys.argv[2],sys.argv[3],*(sys.argv[4:5]),*(map(float,sys.argv[5:6])),**{k:float(v) for k,v in(a.split('=') for a in sys.argv[6:])})   # dials last: crouch=5 kick=12
