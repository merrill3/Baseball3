# 7b2h7, 1c: the size of the number the level lacks: how fast drag, and lift, grow as the ball slows (the game: both by the 1/8 power, in the code, no lever). Not a candidate: a scratch copy (/root/w/copyP) whose ball.js reads BALL.powD and BALL.powL. lift, drag, the drag's power and the lift's, fitted as level2.py (feet, seconds, the five sides' mean), even games of 2024 and 2026.   H6=/root/w/copyP/tools/lib/audit/r24-07b2h6 python3 -W ignore power.py
import os; p=os.environ['H6']+'/../../../../js/core/ball.js'; s=open(p).read(); a="slow = land ? 1 : Math.sqrt(Math.sqrt(Math.sqrt(dragRef / (s > 20 ? s : 20)))), up = land ? 0 : lift * slow, pull = drag * slow;"
if a in s: open(p,'w').write(s.replace(a,"slow = land ? 1 : dragRef / (s > 20 ? s : 20), up = land ? 0 : lift * Math.pow(slow, B.powL), pull = drag * Math.pow(slow, B.powD);"))
from level2 import *
ev=lambda k: (k=='PD')or(k=='PL')
def run(x): return fl({'BALL.powD':.125+x.get('PD',0),'BALL.powL':.125+x.get('PL',0)},{n:1+a for n,a in x.items() if not ev(n)})
def sp(o):   # 15 cells of launch and speed, feet, in gates of 3; so the slope by speed is asked too
    e=np.clip(o[0].r-D.dist,-90,90); return np.array([e[kD&(D.la0>=u)&(D.la0<v_)&(D.ev0>=x)&(D.ev0<y)].mean()/3 for u,v_ in ((15,25),(25,35),(35,60)) for x,y in ((64,84),(84,95),(95,114))])
V=lambda o:np.r_[v(o),sp(o)]; H={'BALL.lift':-.05,'BALL.drag':.01,'PD':.1,'PL':.1}; o0=run({}); v0=V(o0); J={n:(V(run({n:h}))-v0)/h for n,h in H.items()}; lim={'BALL.lift':.15,'BALL.drag':.1,'PD':.5,'PL':.5}
for free in (['BALL.lift','BALL.drag','PD'],['BALL.lift','BALL.drag','PD','PL']):
    x=np.zeros(len(free)); r=v0; ob=o0; M=np.c_[tuple(J[n] for n in free)]; L=np.array([lim[n] for n in free])
    for it in range(3):
        st=np.clip(np.linalg.lstsq(np.r_[M,np.diag(.25/L)],np.r_[-r,-x*.25/L],rcond=None)[0],-L/2,L/2); o=run(dict(zip(free,x+st))); q=V(o)
        if (q**2).sum()<(r**2).sum()-.01: x,r,ob=x+st,q,o
        else: break
    print('\n==',{n:round(float((.125 if ev(n) else 1)+a),4) for n,a in zip(free,x)},'rms in gates %.2f, worst %.2f (today %.2f, %.2f)'%(np.sqrt((r**2).mean()),abs(r).max(),np.sqrt((v0**2).mean()),abs(v0).max())); gates('odd games',o=ob,odd=True); gates('all games',o=ob); speed('it',ob)
