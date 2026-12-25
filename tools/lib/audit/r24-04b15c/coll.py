# One ball-bat collision: launch, exit speed and spin from how far the ball's centre is over the bat's (state.md 509).
#   hit(th, vb, va, g, p, spin): th = asin(D / R), radians (+ bat under the ball); vb pitch at the plate, va bat, mph; g descent, p attack, degrees; spin: surface speed in mph (+ backspin). Returns launch, exit speed, surface spin after.
#   E0, ES: the bounce back q at 160 mph of closing speed and how much it grows for each mph less (balls bounce better at lower speed); B: the share of the sliding taken away (2/7 = rolls off; more = grips); MU: most push along over push out (None: no slipping).
import numpy as np
def hit(th,vb,va,g,p,spin=0.,E0=.2277,ES=0.,B=2/7,MU=None):
    g,p=np.radians(g),np.radians(p); c,s=np.cos(th),np.sin(th); bx,bz,ax,az=-vb*np.cos(g),-vb*np.sin(g),va*np.cos(p),va*np.sin(p)
    bn,bt=bx*c+bz*s,-bx*s+bz*c; an,at=ax*c+az*s,-ax*s+az*c; w=np.maximum(an-bn,0); q=E0+ES*(160-w); Jn=(1+q)*w; slip=at-bt-spin; Jt=B*slip
    if MU is not None: Jt=np.clip(Jt,-MU*Jn,MU*Jn)
    vn,vt=bn+Jn,bt+Jt; x,z=vn*c-vt*s,vn*s+vt*c; return np.degrees(np.arctan2(z,x)),np.hypot(x,z),spin+2.5*Jt
