# Part 1.3, the rest: is the opposite crowd in what the bat brings (attack direction, the angle between ball and bat), in the rule's middle, or in its bell? The rule asked with MLB's own balls' bats, and with its slopes changed.   python3 line2.py OURS.f32 ..
import sys; sys.path.insert(0,'../r24-07b2c'); from replay import *; import pandas as pd
o=ours(*sys.argv[1:]); o=o[o.r==2].reset_index(drop=True); m=mlb((2024,2025)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.p.notna()&m.ad.notna()&m.aa.notna()&m.ins.notna()&m.bat_speed.notna()].reset_index(drop=True)
F,A_=np.array(S['field']),np.array(S['air']); LS=[86,92,98,101,104,125]; T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
m['top']=1.2242*m.bat_speed+.2018*m.release_speed
def rule(Q,ds=0,un=1.,sh=0,bat=1.,cap=1e9):
    u=(Q.la-Q.aa).values; lost=np.clip(1-Q.ev.values/Q.top.values,0,.7); ad=Q.ad.values
    mid=S['A']+sh+S['bat']*bat*ad+S['inside']*Q.ins.values-S['topped']*u-(S['under']*un-S['topped'])*soft(u); sd=np.exp(S['sd']+ds+S['lost']*lost+S['turned']*(u*u/1600)/(1+u*u/1600))
    X=np.concatenate([[-90],F,[90]]); Y=np.concatenate([[A_[0]-45],A_,[A_[-1]+45]]); c=lambda p:np.interp(p,X,Y); g=[-45,-30,-15,0,15,30,45]; P=np.stack([ndtr((c(x)-mid)/sd) for x in g]); P=np.diff(P,axis=0); t=P.sum(0); return P/np.maximum(t,1e-9),t,mid,sd
def show(n,Q,**k):
    Q=Q[Q.la.between(20,40)&(Q.ev>=86)]; P,t,mid,sd=rule(Q,**k); e=Q.ev.values; print('%-44s'%n,'past 30 by speed 86 92 98 101 104:',T([100*np.average(P[0][(e>=a)&(e<b)],weights=np.minimum(1,t[(e>=a)&(e<b)])) for a,b in zip(LS,LS[1:])]),'| six parts, 98 up',T([100*np.average(p[e>=98],weights=np.minimum(1,t[e>=98])) for p in P]),'| middle %.1f (its spread %.1f), bell %.1f'%(mid[e>=98].mean(),mid[e>=98].std(),sd[e>=98].mean()))
def real(n,Q): Q=Q[Q.la.between(20,40)&(Q.ev>=86)&(Q.p.abs()<45)]; e=Q.ev; print('%-44s'%n,'past 30 by speed 86 92 98 101 104:',T([100*(Q.p[(e>=a)&(e<b)]<-30).mean() for a,b in zip(LS,LS[1:])]),'| six parts, 98 up',T(100*np.histogram(Q.p[e>=98],[-45,-30,-15,0,15,30,45])[0]/(e>=98).sum()))
real('MLB, as they flew',m); real('ours, as they flew',o); show('the rule on our balls',o); show("the rule on MLB's own balls and bats",m)
for n,k in (("... bell narrower by a tenth",dict(ds=-.1)),("... bell narrower by a fifth",dict(ds=-.2)),("... bell narrower by a third",dict(ds=-.3)),("... met under counts 10 % less",dict(un=.9)),("... met under counts 20 % less",dict(un=.8)),("... middle 1 degree to the pull side",dict(sh=1)),("... attack direction counts 10 % less",dict(bat=.9)),("... fifth narrower, under 10 % less",dict(ds=-.2,un=.9)),("... fifth narrower, direction 10 % less",dict(ds=-.2,bat=.9))): show('MLB'+n,m,**k); show('ours'+n,o,**k)
