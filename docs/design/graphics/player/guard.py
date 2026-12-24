# The body wins over the dials: guard.hold(settings) gives back the nearest settings a body can do, and what it changed.   python guard.py feet=43 crouch=6 kick=8   (what was asked, what was given)
# Some of it happens inside every pose already: hips no higher than the legs reach, the foot lifted less when the knee would fold too far (stance.py), the bat round the helmet, the elbow out of the ribs (motion.py).
# What is left is taken from the dials, a group at a time and each by as little as it takes. The engine's (bat speed, attack angle, where and in which direction the ball is met) never give way.
import os,sys,math,numpy as np,motion as M
from limits import L as LIM
ORDER=(('wrap','bat'),('high','settle','hold'),('hands','dip','fold','bar'),('kick',),('back','gather','sep','sink','early','out'),('tilt',),('crouch',),('angle','stride'),('feet',))      # looks give way first, the stance last (card 2c)
PLAIN={**{k:M.SWING_STYLE[k] for g in ORDER for k in g},'tilt':32.6}; T=np.concatenate([np.arange(-1.05,-.2,.06),np.arange(-.2,-.005,.03),np.arange(0,.075,.015),np.arange(.08,.121,.04),np.arange(.16,.8,.08)]); _s=np.linspace(0,1,9)[:,None]
def gap(a,b,c,d):                              # shortest distance between two segments
    p=a+(b-a)*_s; e=d-c; k=np.clip((p-c)@e/(e@e),0,1)[:,None]; return math.sqrt((((p-c)-k*e)**2).sum(1).min())
def an(a,b): return math.degrees(math.acos(max(-1.,min(1.,float(a@b)/math.sqrt(float(a@a)*float(b@b))))))
SLACK=dict(reach=.3,wrist=2,elbow=3,knee=3,ankle=6,twist=3,grip=20,near=.5)     # how far past a limit is let be; grip: looked at before hold.py cures it, which it does up to about here
def faults(st):                                # every limit, how far it is passed (1 = by 10 degrees or an inch), summed; and the worst of each kind
    W={}
    def hi(k,v,lim,s,u): x=(v-lim-s)/u; x>W.get(k,0) and W.__setitem__(k,x)
    for t in T:
        J=M.swing(t,raw=3,**st); hd,pc,sc=J['head'],J['pc'],J['sc']; k,b=J['bat']; tip=k+b*33; hi('reach',max(J['miss']),0,SLACK['reach'],1.)
        hi('bat head',5.6-gap(k,tip,hd,hd+M.Z*.1),0,SLACK['near'],1.); hi('bat back',6.5-gap(k+b*10,tip,pc,sc),0,SLACK['near'],1.)
        for s in'FB':
            e,w,h,sh=J['elb'+s],J['wr'+s],J['hand'+s],J['sh'+s]; hi('knee '+s,M.BEND(J,s),LIM['knee'],SLACK['knee'],10); hi('ankle '+s,M.ankle(J,s),LIM['ankle'],SLACK['ankle'],10)
            hi('forearm head '+s,5.2-gap(e,w,hd,hd-M.Z*2),0,SLACK['near'],1.); hi('forearm back '+s,6.2-gap(e,w,pc,sc-J['up']*2),0,SLACK['near'],1.); hi('arm head '+s,5.3-gap(sh+(e-sh)*.5,e,hd,hd-M.Z*2),0,SLACK['near'],1.)
            if s=='F' or J['letgo']<.1: hi('wrist '+s,an(w-e,h-w),LIM['wrist'],SLACK['wrist'],10); hi('elbow '+s,M.ELB(J,s),LIM['elbow'],SLACK['elbow'],10); t>=0 and hi('grip '+s,M.strain(J,s),LIM['grip'],SLACK['grip'],10)
        hi('knees',5.5-float(np.linalg.norm(J['kneeF']-J['kneeB'])),0,SLACK['near'],1.)
        J['letgo']<.1 and hi('forearms',2.6-gap(J['elbF'],J['wrF'],J['elbB'],J['wrB']),0,SLACK['near'],1.); u=J['up']; hi('twist',an(J['sl']-u*(J['sl']@u),J['hl']-u*(J['hl']@u)),LIM['twist'],SLACK['twist'],10)
    return sum(W.values()),W
_H={}
def hold(st,say=False):                        # -> (given settings, {dial: (asked, given)}, what is left over)
    k=tuple(sorted((a,b) for a,b in st.items()))
    if k not in _H:
        q=dict(st); f,W=faults(q)
        for rnd in range(2):                   # once round usually does it; a second time for what two groups share
            for g in ORDER:
                if f<=0: break
                ks=[x for x in g if q.get(x,PLAIN[x]) is not None and abs(q.get(x,PLAIN[x])-PLAIN[x])>1e-3]
                if not ks: continue
                at=lambda s:{**q,**{x:PLAIN[x]+(q[x]-PLAIN[x])*s for x in ks}}; f0,W0=faults(at(0.))
                if f0>f*.93: continue           # this group is not the trouble
                goal=max(f0,0)+.02*f; a,b=0.,1.; best=(0.,f0,W0)      # the least it has to give
                for _ in range(4):
                    m=.5*(a+b); fm,Wm=faults(at(m))
                    if fm<=goal: a=m; best=(m,fm,Wm)
                    else: b=m
                q=at(best[0]); f,W=best[1:]
            if f<=0: break
        if f>0:                                # still something wrong: every look gives way together, as far as it takes
            ks=[x for g in ORDER for x in g if q.get(x,PLAIN[x]) is not None]; r=dict(q); a,b=0.,1.
            at=lambda s:{**r,**{x:PLAIN[x]+(r.get(x,PLAIN[x])-PLAIN[x])*s for x in ks}}; f0,W0=faults(at(0.))
            if f0<f*.93:
                goal=f0+.02*f; q,f,W=at(0.),f0,W0
                for _ in range(4):
                    m=.5*(a+b); fm,Wm=faults(at(m))
                    if fm<=goal: a=m; q,f,W=at(m),fm,Wm
                    else: b=m
        _H[k]=(q,{x:(round(float(st[x]),1),round(float(q[x]),1)) for x in st if x in PLAIN and st[x] is not None and abs(q[x]-st[x])>.05},{a:round(float(b),2) for a,b in W.items()})
    return _H[k]
if __name__=='__main__':
    st={a:float(b) for a,b in(x.split('=') for x in sys.argv[1:])}; q,c,left=hold(st)
    for x in st: print(f'{x}: asked {st[x]:g}, got {q[x]:.3g}')
    print('left over:',left or 'nothing')
