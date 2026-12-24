# The batter's base after MLB's own feet (../tools/feet.py: Baseball Savant 2026, 231 batter-sides, toes and heels 1 s before the pitch, at release and at contact, and where the ball is met).
# motion.py swing() asks this file for the feet, the hips' path and the ball; the turn of hips and chest, the knees' bends and the bat stay the Miami study's.
# early (seconds) is motion.py's: the load and stride run ahead of the swing by that much (+: foot down sooner) and the two meet again as the bat starts.
# Dials: feet (inches between the big toes), angle (degrees open; minus is closed), depth (inches the ball is met ahead of the hips' place in the stance: Savant's own way, its two columns add up to exactly that),
# pull (degrees the bat travels to the pull side at contact; None: MLB's own line with depth), tilt (degrees, the plane of the last 40 ms; None: leave it), stride (inches longer or shorter than MLB's middle for this width).
import numpy as np, math, json, os
from scipy.interpolate import PchipInterpolator as Pch
from limits import L as LIM
D=math.pi/180; step=lambda t,a,b:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1)); face=lambda a:np.array([math.cos(a*D),math.sin(a*D),0.])
MID=3.8                                        # from the ball of the foot back to the middle of the foot
B0=np.array([3,-13.5,0.]); BYAW=-5.
SHARE=.53                                      # hips between the feet at contact, back foot 0, front foot 1: .52 in the Miami study, .58 in the weight shift the owner liked
_m=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'measured_swing.json'))); KT=np.array(_m['t'])/1000
AHEAD=17.0                                     # inches the ball is ahead of the hips at contact for the plain hitter; the body goes to a ball met much nearer or further than that, because the arms are only so long (MLB's back feet slide .2 in further for each inch further out front, r .39)
OVER,DRAG=9.,14.                               # inches the hips come forward, and the back toe after them, in a plain finish: by eye (MLB's feet stop at contact, the study at .2 s)
def pulled(depth): return 2+.708*(depth-30.8)  # MLB 2026, 209 batter-sides: .7 of a degree more to the pull side for each inch further out front (r .56)
def geometry(q):                               # where the feet, the hips and the ball are at the stance, at release and at contact
    w,a=q['feet'],q['angle']*D; ub=np.array([math.sin(BYAW*D),-math.cos(BYAW*D),0]); big=B0+.5*face(BYAW)-1.4*ub      # the big toe is on the inner edge of the shoe
    toe=big+w*np.array([-math.sin(a),math.cos(a),0]); x0=(toe-big)[0]*1.0; fy=1.8-.98*x0; fy=float(np.clip(fy,-15,45)); F0=toe-.5*face(fy)+1.4*np.array([-math.sin(fy*D),math.cos(fy*D),0])
    mb=B0-MID*face(BYAW); mf=F0-MID*face(fy); x0,s0=(mf-mb)[:2]
    far=(39.83+q['stride']-.859*s0)/.873; land=mf[1]+far; bslide=np.array([-4.2,2.+.127*far+.2*(q['depth']-30.8),0]); lyaw=42.8-.17*x0
    F1=np.array([mb[0]+5.7+.174*x0,mf[1]+13.4-.437*s0+q['out'],0]); F2=np.array([mb[0]-.8+1.58+.116*x0,land,0])
    h0=np.array([.5*(mb[0]+mf[0])-1.3,mb[1]+7.73+.189*s0]); f2=F2+MID*face(lyaw); b2=B0+bslide; d=q['depth']-30.8
    hc=b2[1]+SHARE*(f2[1]-b2[1])+q['shift']+.35*d; e=h0[1]+q['depth']-hc-AHEAD; hc+=3.2*math.tanh(max(0,abs(e)-1)*.75/3.2)*(1 if e>0 else -1); return dict(f2=f2,fy=fy,lyaw=lyaw,F0=mf,F1=F1,F2=F2,b2=b2,h0=h0,hc=hc,ball=np.array([31.9,h0[1]+q['depth'],0]),far=far)
_C={}
def key(q,ks=('feet','angle','depth','stride','shift','crouch','kick','back','sink','settle','hold','out')): return tuple(q[k] for k in ks)
def base(q):                                   # tracks over the study's own clock
    k=key(q)
    if k in _C: return _C[k]
    import motion as M; S=M.SW; g=geometry(q); F0,F1,F2=g['F0'],g['F1'],g['F2']; far=F2[1]-F0[1]
    # the front foot: up and in toward the plate first, back about where it was as the pitch is let go, then out to where MLB's land. Its height and its moments are the earlier swing's (the owner's stills, the study's force plates)
    lo=F1[1]-.6; K=[(-1.05,F0[0],F0[1]),(-.78,F0[0],F0[1]),(-.6,F0[0]+.6*(F1-F0)[0],lo+.35*(F0[1]-lo)),(-.49,F1[0],lo),(-.40,.55*F1[0]+.45*F2[0],lo+.28*(F2[1]-lo)),(-.30,.15*F1[0]+.85*F2[0],lo+.76*(F2[1]-lo)),(-.235,F2[0],F2[1]),(.8,F2[0],F2[1])]
    ff=Pch([a[0] for a in K],np.array([a[1:] for a in K]),axis=0); yw=Pch([-1.05,-.78,-.42,-.17,0,.06,.2,.34,.8],[g['fy'],g['fy'],.7*g['fy']+4,.25*g['fy']+.75*g['lyaw']-4,g['lyaw'],g['lyaw']+9,g['lyaw']+14,g['lyaw']+18,g['lyaw']+22])
    def front(t): t=min(.8,max(-1.05,t)); y=float(yw(t)); m=ff(t); return np.array([m[0],m[1],S['ff'](t)[2]])+MID*face(y),y
    x=(DRAG*q['settle']-(g['f2'][1]-g['b2'][1]-23))/2; drag=DRAG*q['settle']-2*math.log1p(math.exp(min(30,x)))      # the back foot stops well short of the front one
    late=lambda t,d=0:step(t,.13+q['hold']+d,.56+q['hold']+d)      # the finish: the body rises over the front leg, and the back toe drags along behind it
    back=lambda t:np.array([*(B0+(g['b2']-B0)*step(t,-.14,.03))[:2],0.])+[-.4*step(t,.02,.2),2*step(t,.02,.2)+drag*late(t,.04),0]
    # the back foot: heel about 59 degrees up at contact (its length seen from above halves); it turns less than the earlier swing's (MLB's reads about 0 +-15 toward the plate; 24 keeps the foot inside its limit from the hips)
    by=lambda t:float(np.interp(t,[-1.05,-.2],[BYAW,BYAW]) if t<-.2 else BYAW+29*step(t,-.2,.02)+56*step(t,.0,.22)); bp=lambda t:S['bp'](t)+9*step(t,-.12,0)*(1-step(t,.02,.16))
    p=lambda t:S['pelvis'](t); p0,pl,pc=p(-1.05)[1],p(-.47)[1],p(0)[1]; h0,hc=g['h0'],g['hc']; ld=h0[1]+(pl-p0)*.75
    hy=lambda t:h0[1]+(p(t)[1]-p0)*.75 if t<-.47 else ld+(hc-ld)*(p(t)[1]-pl)/(pc-pl) if t<0 else hc+p(t)[1]-pc+OVER/DRAG*drag*late(t)
    hx=lambda t:p(t)[0]+(h0[0]-p(-1.05)[0])*(1-step(t,-.65,-.25))
    T=np.arange(-1.05,.8001,.025); zs=np.arange(20,38.1,.4); z=[]; zm=[]
    for t in T:                                # how high the hips ride: both knees as near the study's bends as this base lets them, never further than the legs reach
        a,o=S['py'](t),S['obl'](t); h=np.array([-math.sin(a*D),math.cos(a*D),0])*math.cos(o*D)+np.array([0,0,math.sin(o*D)]); c=np.array([hx(t),hy(t),0]); f,y=front(t); af=M.foot(f,y,S['fp'](t)); ab=M.foot(back(t),by(t),bp(t)); z0=p(t)[2]+2.2*q['settle']*late(t)
        def bend(A,s): r=np.linalg.norm((c+h*M.HIPW*s)[None,:]+zs[:,None]*np.array([0,0,1])-A,axis=1); return np.degrees(np.arccos(np.clip((r**2-M.THIGH**2-M.SHIN**2)/(2*M.THIGH*M.SHIN),-1,1))),r
        kf,rf=bend(af,1); kb,rb=bend(ab,-1); air=step(t,-.82,-.7)*(1-step(t,-.3,-.2)); s=step(t,.1,.5); reach=M.THIGH+M.SHIN-.25
        cost=(1-air)*((kf-np.interp(t,KT,_m["kneeF"]))/6)**2+((kb-np.interp(t,KT,_m["kneeB"]))/12)**2+((zs-z0)/(3-1.5*s))**2; i=int(cost.argmin()); z.append(zs[i])
        ok=(rb<reach)&((rf<reach-1.4*(t>-.26)*(1-step(t,-.15,-.05)))|(f[2]>3)); zm.append(zs[ok].max() if ok.any() else zs[0])
    n=np.exp(-.5*(np.arange(-4,5)*.025/.035)**2); n/=n.sum(); sm=lambda v:np.convolve(np.pad(v,4,'edge'),n,'valid'); z=sm(np.array(z)); w=1-step(T,-.3,-.08); z=z-q['crouch']*(.9+.1*w)
    zm=np.array(zm); lim=sm(np.array([zm[max(0,i-2):i+3].min() for i in range(len(zm))])); z=np.minimum(z,lim)-.12*np.log1p(np.exp(-np.abs(z-lim)/.12))       # a soft lower-of-the-two: no kink where the legs run out
    hz=M.Aki(T,z); g['ball'][2]=37.6-.9*q['crouch']+.8*min(0,float(np.interp(0,T,z))+.9*q['crouch']-p(0)[2])      # lower hips meet a lower ball, or the hands would ride up beside the shoulders
    o=dict(g,front=front,back=back,by=by,bp=bp,pelvis=lambda t:np.array([hx(t),hy(t),float(hz(np.clip(t,T[0],T[-1])))])); _C[k]=o; return o
def lift(hip,ank,ff,limit=None):               # the guard for a folding knee: the foot comes up less, just enough
    import motion as M; k=(limit or LIM['knee'])-4; m=math.sqrt(M.THIGH**2+M.SHIN**2+2*M.THIGH*M.SHIN*math.cos(k*D)); d=hip-ank; L=np.linalg.norm(d); x=(m-L)/.4; g=.4*(math.log1p(math.exp(x)) if x<30 else x); return ff-np.array([0,0,min(g*1.15,max(0,ff[2]))])
# ---- the bat's way through the ball: attack, direction, tilt and speed are asked for in MLB's own terms, so measure the raw swing and correct the difference
_K={}
def way(M,st,raw):                             # speed (mph), attack angle, direction to the pull side, tilt, all measured MLB's way from the drawn bat
    f=lambda t:(lambda b:b[0]+b[1]*28)(M.swing(t,raw=raw,**st)['bat']); v=(f(.001)-f(-.001))/.002; P=np.array([f(t) for t in np.arange(-.04,.0001,.01)]); n=np.linalg.svd(P-P.mean(0))[2][2]
    return np.linalg.norm(v)/17.6,math.degrees(math.atan2(v[2],math.hypot(v[0],v[1]))),math.degrees(math.atan2(-v[0],v[1])),math.degrees(math.acos(min(1,abs(n[2])))),f(0)
ZERO=dict(pull=0.,up=0.,side=0.,roll=0.,fast=0.)
def tuned(st):                                 # the corrections that make this hitter's bat do what was asked
    k=tuple(sorted((a,b) for a,b in st.items() if a not in('girth','waggle','toe')))
    if k not in _K:
        import motion as M; q={**M.SWING_STYLE,**st}; c=dict(ZERO); want=q['pull'] if q['pull'] is not None else pulled(q['depth']); _K[k]=c; c['pull']=math.tan(want*D)
        for i in range(5):
            s,a,d,ti,_=way(M,st,2); c['fast']+=(q['batspeed']-s)*.9; c['up']+=math.tan(q['attack']*D)-math.tan(a*D); c['side']+=math.tan(want*D)-math.tan(d*D)
            if q['tilt'] is not None: c['roll']+=(q['tilt']-ti)*.8
    return _K[k]
