# The pitch: one plain delivery, joint by joint over time. motion.py hands it on as motion.pitch(t, ...); audit_pitch.py checks it as drawn.
# Frame: as in motion.py. The rubber's front edge is y=0, the plate is far along +y; the mound falls an inch a foot. Seconds from release.
# Where it comes from: landing (-.145) to release from the studies audit_pitch.py lists; before and after, the middle of what three real deliveries share, measured from side-view clips
# (spans in ../log.md, card 5), so nobody's own. By eye, because a side view cannot show it: how far the leg and foot swing out to the side, how far hips and chest turn away in the leg lift, the last steps after +.5 s.
from skeleton import *
PITCH_STYLE=dict(kind='plain',slot=0,reach=0,high=0,rub=0,clock=0,kick=0,load=0,fold=0,sep=0)      # slot: degrees above (+) or below (-) three-quarters; kick: extra leg kick, inches; load: seconds later (+) or sooner (-) that the hands part and the hips sink; fold: degrees more (+) or less (-) bent over at the waist in the load; sep: degrees more (+) or less (-) between hips and chest at landing; high: about inches the ball leaves higher (+) or lower (-), by pushing up on the front leg and a taller trunk; rub: inches further to the throwing side: standing there on the rubber, up to 7 (the ball of the foot at its end), the rest by stepping across (by eye); reach: inches longer stride, and release that much further out; kind: a whole delivery out of KINDS, deliveries.py
def ground(y): return -max(0.,y-6)/12
SQ=1.2                                         # the back foot's ball on the rubber, y
def ball_(ax,ay,az,yaw,p):                     # where the ball of the foot is when the ankle is there (az: inches above where a flat foot has it)
    f=face(yaw); c,s=math.cos(p*D),math.sin(p*D); q=np.array([ax,ay,az+ANK])+f*(BALL*c-ANK*s)-Z*(ANK*c+BALL*s); return q
def air(*k): return [(t,*ball_(x,y+SQ,z,w,p)) for t,x,y,z,w,p in k]        # keys of a foot in the air: time, ankle x, forward of the back ankle, up, where the toe points, heel up
FL=[(-.98,.2,12,1.2,2,12),(-.88,1.5,8,8,-4,28),(-.78,6,2.5,18,-10,34),(-.7,11,-.5,26,-14,34),(-.64,12.5,-1.5,28.5,-15,33),(-.58,12.3,-1.8,25.5,-14,30),(-.5,10,.5,14.5,-8,24),(-.44,8,5.5,7.8,0,16),(-.38,6.5,14,4,12,7),(-.32,5,25.8,2.4,26,-1),(-.26,3.6,39.6,1.4,44,-7),(-.2,2.2,52.9,-.8,62,-9)]      # the front leg: up, back under the body, then out late and low
BL=[(-.05,3.5,14.5,4.6,54,50),(0,3.6,18.8,8.2,66,66),(.05,4.2,22.2,12.3,78,80),(.1,5.4,26,16.5,88,90),(.16,7.8,34,18.8,94,92),(.22,11,45.5,17.2,96,84),(.29,13.6,59.5,13.4,95,64),(.36,14.3,70.5,12.2,94,52),(.42,14.6,75.8,7,93,31),(.48,14.4,78.6,2.2,92,12)]        # the back leg: off the rubber, up behind, past the front foot
LB=68.7; BE=(14.,85.)
PI=dict(t0=-1.75,t1=1.1,
 pelvis=tr((-1.75,-.5,7.4,37),(-1.4,-.5,7.2,37),(-1.15,-.7,6,37),(-.95,-1.5,4.6,37.2),(-.8,-2.4,4.9,37.6),(-.68,-3.2,6.6,37.7),(-.6,-3.7,8.2,37.4),(-.5,-4.2,10.8,36.1),(-.4,-4.4,14.6,33),(-.3,-4.1,20.8,28.5),(-.2,-3,31,23.4),(-.145,-2.2,38.8,20.6),(-.1,-1.6,42.8,20.8),(-.05,-1.5,45.4,23.3),(0,-1.4,47.5,26.7),(.05,-1.2,50,29),(.1,-.8,52.2,30),(.2,.4,56.8,30.9),(.3,1.8,61.3,31),(.4,3.2,65,30.5),(.5,4.4,68,29.5),(.65,5.6,71.6,28.6),(.85,6.4,74.6,29.4),(1.1,6.8,75.3,29.9)),
 py=tr((-1.75,0),(-1.1,-1),(-.9,-8),(-.75,-16),(-.62,-20),(-.5,-19),(-.4,-12),(-.3,-1),(-.22,13),(-.175,24.5),(-.145,35.5),(-.12,47),(-.1,60),(-.08,73),(-.05,87),(0,94.5),(.07,98),(.15,105),(.25,117),(.35,127),(.45,130),(.6,126),(.8,114),(1.1,103)),
 ty=tr((-1.75,0),(-1.1,-2),(-0.9,-10),(-0.75,-19),(-0.62,-25),(-0.5,-30),(-0.4,-33),(-0.3,-33.5),(-0.2,-29),(-0.17,-24),(-0.145,-14),(-0.12,1.5),(-0.1,17.5),(-0.08,35.5),(-0.06,52.5),(-0.04,67),(-0.02,79.5),(0,90),(0.03,104),(0.07,118),(0.13,132),(0.22,147),(0.32,152),(0.45,149),(0.6,138),(0.8,121),(1.1,106)),
 lean=tr((-1.75,3,0),(-1.2,3,-.5),(-.95,8,-2),(-.75,16,-3),(-.6,21,-4),(-.5,26,-6.5),(-.4,28,-11),(-.3,25,-15.5),(-.24,19.5,-15),(-.19,11,-11.5),(-.145,1.5,-5),(-.1,-8,5),(-.05,-19,24.5),(0,-26.5,41),(.05,-28,47),(.1,-24.5,47.5),(.17,-19,47),(.25,-13,44.5),(.35,-7,38),(.45,-3,30),(.6,0,20),(.8,1,12),(1.1,1.5,8)),
 roll=tr((-1.75,0),(-1,0),(-.7,3),(-.4,2),(-.2,0),(-.09,0),(0,-4),(.12,-5),(.3,-5),(.6,-1),(1.1,0)),          # the shoulder line off square to the spine, front side up. At release next to none: the lean alone tips it, as in the studies
 ff=tr((-1.75,5,14,ground(14)),(-1.06,5,14,ground(14)),(-1.02,5.2,13.8,ground(14)+.25),*air(*FL),(-.145,1.5,LB,ground(LB)),(1.1,1.5,LB,ground(LB)),f=Pch),
 fy=tr((-1.75,0),(-1.06,0),*[(k[0],k[4]) for k in FL],(-.145,76),(-.1,80),(1.1,80),f=Pch), fp=tr((-1.75,0),(-1.06,0),*[(k[0],k[5]) for k in FL],(-.145,-6),(-.105,0),(1.1,0),f=Pch),
 bf=tr((-1.75,5.2,SQ,0),(-.2,5.2,SQ,0),(-.145,5.1,7,.2),(-.09,4.8,13,.5),*air(*BL),(.54,*BE,ground(BE[1])),(1.1,*BE,ground(BE[1])),f=Pch),
 by=tr((-1.75,0),(-.36,0),(-.28,5),(-.2,18),(-.145,31),(-.09,45),*[(k[0],k[4]) for k in BL],(.53,91),(1.1,90),f=Pch), bp=tr((-1.75,0),(-.36,0),(-.28,5),(-.2,15),(-.145,25),(-.09,39),*[(k[0],k[5]) for k in BL],(.55,0),(1.1,0),f=Pch),
 # hands together: place from the shoulders' middle, along (front, up, front side). They come up with the knee
 set=tr((-1.75,8.5,-14.5,.5),(-1.15,8.5,-14,.5),(-1,8.8,-10.5,.5),(-.85,9.4,-4,.3),(-.72,9.8,.2,0),(-.6,9.8,.2,-.2),(-.5,9.6,-3,-1),(-.43,9.3,-8,-1.5),(-.35,8.5,-14,-3)), split=tr((-1.75,0),(-.54,0),(-.35,1),(1.1,1),f=Pch),
 # throwing arm: up from the ribs, forward, laid back (90 hand up, 180 all the way back), elbow bend
 thr=tr((-.54,24,8,-45,62),(-.45,22,-6,-48,44),(-.375,36,-19,-42,28),(-.315,54,-26,-22,32),(-.26,73,-27,8,48),(-.2,86,-23,34,74),(-.145,93,-17,56,91),(-.115,94,-13,84,96),(-.085,94,-8,128,98),(-.06,94,-3,160,97),(-.045,94,0,172,93),(-.027,95,3,177,84),(-.013,96,7,169,54),(0,97,13,122,27),(.01,95.5,18,52,20.5),(.022,93,22,14,18),(.04,91.5,32,4,18),(.07,86,50,-2,22),(.11,77,70,-3,28),(.16,66,86,-4,34),(.24,53,97,-6,42),(.35,40,90,-8,48),(.5,28,64,-10,56),(.7,18,36,-12,64),(1.1,12,20,-14,70)),
 glv=tr((-.54,46,30,-10,82),(-.46,58,32,-14,64),(-.39,66,28,-20,46),(-.31,72,24,-22,34),(-.23,81,21,-12,38),(-.145,79,20,6,58),(-.09,66,12,22,86),(-.04,50,-2,30,108),(0,36,-12,28,116),(.06,25,-32,4,108),(.15,22,-40,-14,92),(.3,20,-24,-22,84),(.5,21,0,-16,78),(.75,20,10,-6,76),(1.1,18,18,0,78)))
def arm(J,s,a):                                # an arm from its angles, in the chest's own frame
    e,h,x,b=np.asarray(a)*D; u,f=J['up'],J['sf']; o=J['sl']*(1 if s=='F' else -1); o1=o*math.cos(h)+f*math.sin(h); f1=f*math.cos(h)-o*math.sin(h); ua=o1*math.sin(e)-u*math.cos(e); w=o1*math.cos(e)+u*math.sin(e); p=f1*math.cos(x)+w*math.sin(x); return ua,ua*math.cos(b)+p*math.sin(b)
TURN,SOFT=74,14                                # how far the head turns from the chest, degrees; near the end the eyes do the rest
CHIN=tr((-1.75,0),(-.2,0),(-.1,.3),(0,.9),(.12,1),(.3,.9),(.6,.4),(1.1,.1),f=Pch)      # the head comes down and forward as the arm comes through
def head(J,t):
    u,f=J['up'],J['sf']; k=CHIN(t); n=unit(u*.86+f*(.2+.08*k)+Z*(.14+.1*k)); J['neck']=n; J['head']=J['sc']+n*(9-.7*k); to=unit(np.array([0,700,30.])-J['head']); g=lambda v:v-u*(v@u); a=math.degrees(math.atan2(np.cross(g(f),g(to))@u,g(f)@g(to)))
    x=(TURN-abs(a))/SOFT; b=math.copysign(TURN-SOFT*math.log1p(math.exp(np.clip(x,-40,40))),a) if x<40 else a; d=(b-a)*D; J['look']=unit(to*math.cos(d)+np.cross(u,to)*math.sin(d)+u*(u@to)*(1-math.cos(d))-Z*.3*k)      # and the face tips down some 15 degrees, the eyes stay on the plate
def over(J,p,t):                               # how far up a hand at p must go to ride over the lifted knee and thigh, inches, coming and going smoothly
    a,b=J['hipF']*.4+J['kneeF']*.6,J['kneeF']; k=np.clip((p-a)@(b-a)/((b-a)@(b-a)),0,1); q=a+(b-a)*k; near=1-step(math.hypot(*(p-q)[:2]),5,11); x=q[2]+5.6-p[2]; return near*.7*math.log1p(math.exp(np.clip(x/.7,-40,40)))*(1-step(t,-.36,-.26)) if t<-.26 else 0.
def hurry(t,clock,first):                      # with a runner on: the engine's clock (B3.tune.STEAL.delivery, first move to release, seconds). The last .4 s stay as they are; what comes before is played faster, and the leg and hands go up less in the same measure, so the legs are pushed about as hard as with nobody on (Claude's default; see ../log.md). Gives the moment to draw and how much of the lift is left
    r=1+(-first-clock)/(clock-.5); x=max(0.,-.4-t); u=max(first,t-(r-1)*(x*x/.4 if x<.2 else x-.1)); return u,1-(1-min(1,max(.3,1/r**2)))*(1-step(u,-.52,-.4))
KINDS={'plain':{}}                              # deliveries.py fills this: what a kind has of its own. Tracks named as in PI stand in for the plain ones; those named +... are added to them; dials are added to the ones asked for
def pitch(t,**st):
    q={**PITCH_STYLE,**st}; K=KINDS[q['kind']]; S={**PI,**K.get('own',{})}; add=lambda n:K['add'][n](t) if n in K.get('add',{}) else 0.
    for k,v in K.get('dials',{}).items(): q[k]=q[k]+v
    t,lift=hurry(t,q['clock'],S['set'].x[1]) if q['clock'] else (t,1.)
    tl=t-q['load']*step(t,-.78,-.5)*(1-step(t,-.42,-.2)); wf=step(t,-1.1,-.6)*(1-step(t,-.33,-.14)); ws=step(t,-.55,-.2)*(1-step(t,-.14,-.03)); sw=step(t,-.2,-.03)*(1-step(t,.15,.5)); kk=step(t,-1.,-.68)*(1-step(t,-.62,-.44)); sl=q['slot']; far=q['reach']; rub=min(q['rub'],7)+max(q['rub']-7,0)*step(t,-.45,-.145)
    pl=S['pelvis'](t).copy(); pl[2]=S['pelvis'](tl)[2]; pl[0]-=.12*q['fold']*wf; pl[1]+=far*step(t,-.45,-.1); pl[2]-=(.36*max(far,0)+.5*min(1,max(far,0)))*step(t,-.36,-.19)*(1-step(t,-.12,.04)); hs=q['high']*step(t,-.16,-.02)*(1-step(t,0,.12)); pl[2]+=.5*hs; pl=pl+add('pelvis')+np.array([rub,0,0]); py=S['py'](t)+.3*q['sep']*ws+add('py')
    J=body(pl,py,S['ty'](t)-.7*q['sep']*ws+add('ty'),*(S['lean'](t)+np.array([-.75*sl,-.1*abs(sl)])*sw+np.array([q['fold']*wf,-1.3*hs])+add('lean')),S['roll'](t)+add('roll'))
    ff=S['ff'](t); g=ground(ff[1]); ff=np.array([5+(ff[0]-5)*lift**.3 if lift<1 else ff[0],ff[1],g+(ff[2]-g)*lift]); ff=ff+np.array([.75,.1,.9])*q['kick']*kk+np.array([0,1,-1/12])*far*step(t,-.45,-.145)+np.array([rub,0,0]); up=np.clip((ff[2]-3)/14,0,1); rub=min(q['rub'],7)+max(q['rub']-7,0)*step(t,-.235,-.1); bf=S['bf'](t)+np.array([0,1,-step(t,*S.get('down',(.4,.54)))/12])*far*step(t,-.235,-.1)+add('bf')+np.array([rub,0,0])
    legs(J,(ff,S['fy'](t),S['fp'](t)),(bf,S['by'](t),S['bp'](t)),unit(face(S['fy'](t)*.5+py*.5)+Z*1.6*up),unit(face(S['by'](t)*.6+py*.4)))
    u,l,f=J['up'],J['sl'],J['sf']; k=S['split'](tl); a=S['set'](min(tl,-.35)).copy(); a[1]=min(a[1],-11+(a[1]+11)*lift) if lift<1 else a[1]; part=S.get('part',-.54); c=J['sc']+f*a[0]+u*a[1]+l*a[2]; c=c+Z*over(J,c,t)
    for s,sg,key in(('B',-1,'thr'),('F',1,'glv')):
        A=J['sh'+s]; hand=c+(l*1.2+f*1.6 if s=='F' else -l*2-f*.9); w=hand+unit(A-hand+sg*l*4-u*3)*PALM; el,_=ik(A,w,UARM,FARM,unit(-.8*u+sg*.75*l-.2*f)); u1,v1=unit(el-A),unit(w-el); u2,v2=arm(J,s,S[key](max(tl,part))+(np.array([.3*sl*sw,0,0,0])+add('thr') if s=='B' else 0)); U=unit(u1*(1-k)+u2*k); V=unit(v1*(1-k)+v2*k); h1=unit(hand-w)
        J['elb'+s]=A+U*UARM; J['wr'+s]=J['elb'+s]+V*FARM; flick=0 if s=='F' else -.55*step(t,-.16,-.06)*(1-step(t,-.04,.005))+.5*step(t,-.01,.03)*(1-step(t,.02,.09))      # the hand lies back, then snaps over
        J['hand'+s]=J['wr'+s]+unit(h1*(1-k)+k*unit(V+flick*f))*PALM
    up=over(J,J['handF'],t)*step(k,0,.25)                  # the glove, once it is on its own
    if up>.01: A,e=J['shF'],J['elbF']; J['handF']=J['handF']+Z*up; J['elbF'],m=ik(A,J['wrF']+Z*up,UARM,FARM,e-A); J['wrF']=J['elbF']+unit(J['wrF']+Z*up-J['elbF'])*FARM
    J['miss']+=[0,0]; head(J,t); J['ball']=J['handB']+unit(J['handB']-J['wrB'])*2.2 if t<=0 else None; return J
import deliveries                               # the kinds; last, because it is built from the parts above
