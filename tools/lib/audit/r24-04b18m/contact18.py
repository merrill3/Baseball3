# Does the contact explain why like balls land apart? MLB 2024 to 2026: feet to the landing place given exit speed, launch and direction, then given the bat's path and direction too. Fitted on 2024-25, read on 2026.   SCR=.. python3 contact18.py [hits]
#   under: launch less the bat's attack angle (how far under the ball the bat went). cut: direction less the bat's direction (both + to the pull side).
import sys; sys.path.insert(0,__file__.rsplit('/',2)[0]+'/r24-04b15m'); from lib15 import *
m=mlb([2024,2025,2026]); m=m[m.dist.notna()&m.aa.notna()&m.bd.notna()&m.tilt.notna()&(m.pull.abs()<45)&(m.ev>=85)]; hits=m.events.isin(['single','double','triple','home_run'])
m['under']=m.la-m.aa; m['cut']=m.pull-m.bd
def poly(q,cs,deg):
    X=[np.ones(len(q))]; Z=[((q[c]-MU[c])/SD[c]).values for c in cs]
    def go(i,left,acc):
        if i==len(Z): 
            if acc is not None: X.append(acc)
            return
        for k in range(left+1): go(i+1,left-k,acc if k==0 else (Z[i]**k if acc is None else acc*Z[i]**k))
    go(0,deg,None); return np.stack(X,1)
MU=m.mean(numeric_only=True); SD=m.std(numeric_only=True)
print('spread left, feet, on 2026 (fit on 2024-25)\n%-26s%7s |%8s%8s%8s%8s%8s | feet a degree: under, cut to the pull side of 10 / other side'%('launch','n','ball','+under','+cut','+both','+tilt'))
for a,b in((3,8),(8,12),(12,16),(16,20),(20,25),(25,30),(30,40)):
    for lo,hi in((85,95),(95,120)):
        q=m[(m.la>=a)&(m.la<b)&(m.ev>=lo)&(m.ev<hi)&(hits|(m.la>=25))]; tr,te=q[q.yr<2026],q[q.yr==2026]; base=['ev','la','pull']; o=[]
        for add in([],['under'],['cut'],['under','cut'],['under','cut','tilt']):
            f=lambda z:np.c_[poly(z,base,4),poly(z,add+['pull'],2)[:,1:] if add else np.zeros((len(z),0))]
            B,*_=np.linalg.lstsq(f(tr),tr.dist.values,rcond=None); r=te.dist.values-f(te)@B; r=r[abs(r)<120]; o.append(r.std())
        B0,*_=np.linalg.lstsq(poly(q,base,4),q.dist.values,rcond=None); r=q.dist.values-poly(q,base,4)@B0; k=abs(r)<120; u=q.under.values; c=q.cut.values; pl=q.pull.values
        s=np.polyfit(u[k],r[k],1)[0]; s1,s2=[np.polyfit(c[k&w],r[k&w],1)[0] for w in(pl>10,pl<=10)]
        print('%-26s%7d |'%(f'{a} to {b}, {lo} to {hi}',len(q))+''.join('%8.1f'%x for x in o)+' | %+.2f  %+.2f / %+.2f'%(s,s1,s2))
