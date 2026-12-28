# 7b2g2b 1: what MLB's .62 is. al: inches from the body to the ball along the bat's line (Savant's intercept, both axes, turned by the bat's direction). Its line on front, side, height; and which al keeps the most speed, by front, height, side, kind: does the best place on the bat move?   python3 -W ignore where.py [2026]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2g2a'); from g3 import *; M=real(); M=M[(M.game_pk%2==0)|(M.yr==2026)]
f=np.radians(M.ad); M['al']=M.off*np.cos(f)+M.front*np.sin(f); m=fair(M); m=m[m.al.notna()&m.al.between(5,65)&m.front.between(5,60)]
print('fair',len(m),'al 10 25 50 75 90',T(m.al.quantile([.1,.25,.5,.75,.9]),'%.1f'),'| off',T(m.off.quantile([.1,.5,.9]),'%.1f'),'front',T(m.front.quantile([.1,.5,.9]),'%.1f'))
X=np.c_[np.ones(len(m)),m.front-30,m.ins,m.z-2.4]; b=np.linalg.lstsq(X,m.al,rcond=None)[0]; print('al line: 1, front, ft inside, ft up',T(b,'%.3f'),'left sd %.2f'%(m.al-X@b).std())
g=m.groupby(['batter','yr']); w=m.al-g.al.transform('mean'); Xw=np.c_[m.front-g.front.transform('mean'),m.ins-g.ins.transform('mean'),m.z-g.z.transform('mean')]; print('   inside a hitter: front, ins, z',T(np.linalg.lstsq(Xw,w,rcond=None)[0],'%.3f'))
ed=[14,20,24,27,30,33,36,39,42,46,52]; print('\nkept, middle, by al',ed)
def ln(l,x): print('  %-20s %s | share %s'%(l,T([x[x.al.between(a,b)].kp.median() if x.al.between(a,b).sum()>80 else np.nan for a,b in zip(ed,ed[1:])],'%.2f'),T([100*x.al.between(a,b).mean() for a,b in zip(ed,ed[1:])],'%3.0f')))
ln('all',m); [ln('z %.1f'%a,m[m.z.between(a,b)]) for a,b in zip(HT,HT[1:])]; [ln('ins %.1f'%a,m[m.ins.between(a,b)]) for a,b in zip(SD,SD[1:])]; [ln('front %d'%a,m[m.front.between(a,b)]) for a,b in zip([10,20,25,30,35,40,45],[20,25,30,35,40,45,60])]; [ln(NT8[t],m[m.t==t]) for t in range(8)]
# best place: kept = top - loss of (al - best) with best a line in front, ins, z: least squares, a smooth bowl with two arms
from itertools import product
def model(p,x,mode):
    best=p[0]+(p[1]*(x.front-30)+p[2]*x.ins+p[3]*(x.z-2.4) if mode else 0); u=(x.al-best)/10; return p[4]-p[5]*np.maximum(-u,0)**p[6]-p[7]*np.maximum(u,0)**p[8]
def lm(fun,p,n=40):
    p=np.array(p,float); f=fun(p); mu=.01
    for _ in range(n):
        J=np.column_stack([(fun(p+np.eye(len(p))[i]*h)-f)/h for i,h in enumerate(np.maximum(1e-3,abs(p)*1e-3))]); A=J.T@J; s=-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-9),J.T@f); q=p+s; q[[6,8]]=np.clip(q[[6,8]],.6,4); q[[5,7]]=np.clip(q[[5,7]],.001,3); fn=fun(q)
        if (fn**2).sum()<(f**2).sum(): d=(f**2).sum()-(fn**2).sum(); p,f=q,fn; mu/=3; 
        else: mu*=5; d=1
        if mu>1e6 or d<1e-7*(f**2).sum(): break
    return p,f
s=m.sample(min(len(m),70000),random_state=1)
for nm,mode in (('one best place',0),('the best place moves',1)):
    p,f=lm(lambda p:(model(p,s,mode)-s.kp).values,[36,0.1,0.1,.1,.87,.12,1.6,.12,1.6]); print('\n%s: best at %.1f; moves %s (an inch in front, ft inside, ft up); top %.3f; short %.3f ^%.2f, past %.3f ^%.2f; sd left %.4f (all %.4f)'%(nm,p[0],T(p[1:4],'%+.2f'),*p[4:],f.std(),s.kp.std()))
    if mode: r=s.kp-model(p,s,1); [print('   left by %s %s'%(c,T([r[s[c].between(a,b)].mean() for a,b in zip(e,e[1:])],'%+.3f'))) for c,e in (('front',[10,20,25,30,35,40,45,60]),('z',HT),('ins',SD),('t',[-.5,.5,1.5,2.5,3.5,4.5,5.5,6.5,7.5]),('gap',[-3,0,2,5,8,11,18]))]
