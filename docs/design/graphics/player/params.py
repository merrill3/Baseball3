# Every swing setting in one place: what it does, the plain hitter's value, how much players differ, its limits, and where the numbers come from.
# players.py from_engine() draws from this list, so changing a number here changes every generated hitter.   python params.py > params.md
# (what it does, unit, plain, average, spread, lowest, highest, basis). plain: the plain hitter in motion.py; average and spread: a normal draw, cut at the limits.
import numpy as np
MIAMI='Miami 2011, professional hitters'
MLB='Baseball Savant 2026, 231 batter-sides'
Q=[.01,.1,.5,.9,.99]                          # these five are drawn from MLB's own spread: its 1st, 10th, 50th, 90th and 99th percentile
SPREAD=dict(feet=[17.3,22.9,30.1,37.3,43.],angle=[-5.3,-1.3,9.9,29.7,49.6],depth=[21.6,26.4,30.8,35.8,38.8],tilt=[23.7,28.1,32.6,37.8,40.])
PARAMS=dict(
 bar=('Front elbow in the load: how much straighter than the study\'s 72 degrees of bend','degrees',0,0,12,-12,35,f'average {MIAMI}; its spread is 9 at contact, widened here by judgement'),
 fold=('Back elbow in the load: more (+) or less (-) bent than the study\'s 128','degrees',0,-2,4,-15,5,f'average {MIAMI}; spread by judgement (8 at contact)'),
 gather=('Coil: how far hips and chest wind up (1 = hips 15, chest 27 degrees back)','times',1,1,.3,.3,2,'Miami: 21 and 22; Welch 1995: 28 and 52; spread by judgement'),
 sep=('Hips ahead of the chest at most (.05 = 25 degrees, .4 = 34, .9 = 49)','setting',.4,.4,.2,.05,.9,'Miami 18, Welch\'s professionals 33, Morishita\'s college hitter 54'),
 back=('Extra lean onto the back leg before the stride','inches',0,1,1.5,0,6,'the study\'s own drift back is always in; the extra is from the owner\'s stills'),
 shift=('Extra drive onto the front leg','inches',0,0,.8,-1.5,3,f'0 = {MIAMI}; spread by judgement'),
 stride=('Feet further apart at contact, or closer, than MLB\'s middle for this stance (42 inches between their middles for a 30-inch stance)','inches',0,0,3.1,-7,7,f'{MLB}: what the stance does not explain'),
 kick=('Leg kick higher than plain','inches',0,1,4,0,8,'by eye, from the owner\'s stills'),
 crouch=('Lower stance','inches',0,1,2,-1.2,6,'by eye'),
 feet=('Feet apart in the stance, big toe to big toe','inches',30,30,5.7,17,43,MLB),
 angle=('Stance open (+) or closed (-)','degrees',10,11.9,12.4,-5.3,50,MLB),
 depth=('How far ahead of the hips\' place in the stance the ball is met: an input, ball by ball, once the engine is linked','inches',30.8,30.8,3.7,21.6,38.8,MLB),
 pull=('The bat\'s direction at contact, to the pull side, away from MLB\'s line with depth (2 degrees at 30.8 inches, .7 more for each inch): an input too','degrees',0,0,3.8,-9,9,'Baseball Savant 2026, 209 batter-sides'),
 tilt=('Steepness of the swing\'s plane over the last 40 ms','degrees',32.6,32.6,3.8,23.7,40,'Baseball Savant 2026, 209 batter-sides; tied to attack angle at r .32'),
 hands=('Hands held higher','inches',0,.6,1.9,-1,5,'by eye'),
 dip=('Hands drop and come back up as the leg lifts (1 = about 5 inches in all)','times',0,.3,.4,0,1.2,'the owner\'s stills; the study\'s average has 1.4 inches'),
 bat=('Bat held flatter (+) or more upright (-)','degrees',0,0,8,-20,13,'by eye'),
 wrap=('Bat tipped toward the pitcher behind the head','degrees',0,2,5,-4,11,'by eye'),
 waggle=('Bat waggle while waiting','times',1,1,.4,.2,2,'by eye'),
 toe=('Front toe lifts after contact','degrees',20,20,6,5,35,'the owner\'s stills'),
 sink=('Hips drop through contact (a deep finish)','inches',0,.3,1.3,0,3,'by eye'),
 settle=('How far the body rises over the front leg in the finish (1 = hips 9 inches forward, the back toe dragging 14 behind them)','times',1,1,.4,.1,1.7,'by eye: MLB\'s feet stop at contact and the study at .2 s; the owner\'s stills hold both a deep and a tall finish'),
 hold=('How much later (+) or sooner (-) the body comes up out of the finish','seconds',0,.03,.07,-.08,.18,'by eye, no source'),
 high=('Hands higher (+) or lower (-) in the finish','inches',0,0,2.6,-5,5,'the owner\'s stills of five hitters run from beside the front shoulder to above the helmet'),
 early=('Load and stride start sooner (+) or later (-); the swing itself keeps its time','seconds',0,0,.03,-.12,.12,'judgement, held small: no source times it, and where the foot is as the pitch is let go is the next dial'),
 out=('Front foot further out (+) or drawn further back (-) as the pitch is let go than MLB\'s middle for this stance width','inches',0,0,4.2,-9,9,f'{MLB}: what the width leaves over, 4.6 inches either way, a little of it left to the clock'),
 onehand=('Lets the top hand go in the finish','share of hitters',0,.7,0,0,1,'the owner\'s choice; 12 of 17 professionals in a 2019 study (from a search summary)'),
 attack=('Barrel rises through the ball','degrees',10.2,10.2,3.3,None,None,'from the engine\'s Swing Path; Baseball Savant 2025, 209 regulars'),
 batspeed=('Bat speed','mph',71.8,71.7,2.6,None,None,'from the engine; Statcast 2025'))
LINK=dict(depth=(('feet',-.21),('angle',.12)),stride=(('depth',.2),),tilt=(('path',.32),))      # what goes together among MLB's own hitters (tools/feet.py's 231 batter-sides; tilt with attack angle: 209): narrow or open stances meet the ball a little further out front, and so do longer strides
TYPES=dict(                                    # whole ways of striding, each the average of a tenth of MLB's hitters (23 of the 231 batter-sides; the middle: 46), found by tools/strides.py
 middle=dict(),
 short=dict(feet=38.3,angle=6.8,depth=28.2,out=2.6,stride=-1.5),long=dict(feet=22.3,angle=22.6,depth=33.3,out=2.4,stride=3.7),drawn=dict(feet=31.6,angle=8.8,depth=30.8,out=-7.4,stride=.3),ready=dict(feet=24.6,angle=26.9,depth=32.5,out=7.7,stride=.7))
WANT=dict(short=(-2.1,4.6),long=(5.3,28.0),drawn=(-9.1,13.3),ready=(10.1,23.4))      # inches the front foot is further forward than in the stance: as the pitch is let go, and at contact
def draw(r,path=0.):                           # one hitter's own settings; r: a random.Random of the player's id; path: the engine's Swing Path, in spreads from the average
    import math,stance; o={}; z={'path':path}
    for k,(_,_,_,m,sd,a,b,_) in PARAMS.items():
        if a is None: continue
        if k=='onehand': o[k]=int(r.random()<m); continue
        z[k]=r.gauss(0,1)
    for k,L in LINK.items(): z[k]=sum(c*z[n] for n,c in L)+math.sqrt(1-sum(c*c for _,c in L))*z[k]
    for k,(_,_,_,m,sd,a,b,_) in PARAMS.items():
        if k in o or a is None: continue
        o[k]=float(np.interp(min(.99,max(.01,.5+.5*math.erf(z[k]/math.sqrt(2)))),Q,SPREAD[k])) if k in SPREAD else min(b,max(a,m+sd*z[k]))
    o['pull']+=stance.pulled(o['depth']); return o
if __name__=='__main__':
    f=lambda x:'engine' if x is None else f'{x:g}'
    print('# Swing settings\nMade by `python params.py > params.md`; change the numbers in `params.py`. "Usual" covers about two players in three.\n\n| Setting | What it does | Unit | Plain hitter | Usual | Limits | Basis |\n|---|---|---|---|---|---|---|')
    for k,(w,u,p,m,sd,a,b,s) in PARAMS.items(): us=f'{m:.0%} of hitters' if k=='onehand' else f'{max(m-sd,a if a is not None else -99):.3g} to {min(m+sd,b if b is not None else 999):.3g}'; print(f'| `{k}` | {w} | {u} | {f(p)} | {us} | {"set by the engine" if a is None else f"{f(a)} to {f(b)}"} | {s} |')
