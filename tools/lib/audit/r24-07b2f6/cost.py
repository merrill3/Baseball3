# 7b2f6c (574), 2: the running cost by the way he went, and his hands, sized by making OUR table of outs match MLB's: outs of 100 by way, feet run and seconds left (nobody on, third short second, chops left out). Our own tossed plays keep what they are; only the seconds his throw to first starts are moved, and the race to first is run again. Control: a cost put into half of our plays must come back.
#   python3 -W ignore cost.py ARM-3 [BOOT=20] [HANDS=0]
import sys; NB=int(next((a[5:] for a in sys.argv if a[:5]=='BOOT='),0)); import pandas as pd; _r=pd.read_pickle; pd.read_pickle=lambda p,*a,**k:_r('/root/w/jback.pkl' if p=='/root/w/j.pkl' else p,*a,**k)
from lib66 import *; from margin import add; from scipy.optimize import minimize
RB=np.array([0,10,18,27,45.]); LB=np.array([-1,.5,.75,1.,1.25,1.55,2.,4.]); NR,NL=len(RB)-1,len(LB)-1; NC=4*NR*NL; W=('in','first','third','back')
def ways(d): x0,y0=d.deep*np.sin(np.radians(d.ds)),d.deep*np.cos(np.radians(d.ds)); x1,y1=d.pd*np.sin(np.radians(d.dp)),d.pd*np.cos(np.radians(d.dp)); u=(np.degrees(np.arctan2(x1-x0,y1-y0))-np.degrees(np.arctan2(-x0,-y0))+180)%360-180; return np.where(u.abs()<=45,0,np.where(u.abs()>=135,3,np.where(u<0,1,2)))
def prep(d,own):
    d=add(d); d=d[(d.b==0)&(d.ev>=50)&(d.la>=-30)&(d.err==0)&(d.w>0)&(d.ran<45)&(d.left>-1)&(d.left<4)].copy(); d['k']=ways(d); d['cell']=(d.k*NR+np.digitize(d.ran,RB)-1)*NL+np.digitize(d.left,LB)-1
    if own:   # the true run and way, from where he stood and where he had it (no cells); the true race
        rx,ry=d.x-d.sx,d.yy-d.sy; d['tr']=np.maximum(np.hypot(rx,ry)-8,0); u=np.degrees(np.arctan2(rx*-d.sy+ry*d.sx,-rx*d.sx-ry*d.sy)); d['tk']=np.where(u.abs()<=45,0,np.where(u.abs()>=135,3,np.where(u<0,1,2))); d['race']=(d.m>0)&(d.air==1)
    return d
m=prep(mlbplays(),0); g=prep(ourplays(ARM[0]),1); print(YR,'plays MLB %d ours %d; of ours with a race to first %.2f'%(len(m),len(g),g.race.mean()))
PS=__import__('json').loads(__import__('subprocess').run(['node','-e',"const B=require('/root/w/c68/tools/lib/load.js').loadCore();console.log(B.tune.BALL.playSd)"],capture_output=True,text=True).stdout)
x0,y0=63.64,63.64; AM=g.pos.map(AR_:={4:78,5:84,6:83.5}); far=np.hypot(g.x-x0,g.yy-y0); u=((far-100)/200).clip(0,1); fl=.05+far/(AM*1.46667*(.9-.22*u))
# the seconds he was safe or out by, from the engine's own numbers: tb (sp) the batter at first, go the throw's start
mg=(g.sp-g.m-fl).values; chk=pd.DataFrame(dict(m=mg,h=g.hit.values))[g.race.values]; print('check, hits of 100 by our own margin -.3 -.1 0 .1 .3:',[round(100*chk.h[(chk.m>a)&(chk.m<=b)].mean()) for a,b in ((-.4,-.2),(-.2,-.05),(-.05,.05),(.05,.2),(.2,.4))])
def table(p,o,cell,w,n=NC): return np.bincount(cell,o*w,n),np.bincount(cell,w,n)
def ours(x,z):   # outs with the costs x (hundredths of a second a foot: in first third back; hands s by 2B 3B SS; slope of nothing)
    d=(x[z['tk']]/100-.0165)*z['tr']-x[4+z['p']]; q=1/(1+np.exp(np.clip(-(z['m']-d)/PS,-40,40))); return np.where(z['race'],q,1-z['h'])*(1-(x[7]/100 if len(x)>7 else 0))
Z=lambda d,mg:dict(tk=d.tk.values,tr=d.tr.values,p=d.pos.values.astype(int)-4,m=mg,h=d.hit.values.astype(float),race=d.race.values,cell=(d.cell.values+NC*(d.pos.values.astype(int)-4)),w=np.ones(len(d)))
def loss(x,z,M,pri):
    q=ours(x,z); a,n=table(None,q,z['cell'],z['w'],3*NC); mo,mn=M; ok=(n>=20)&(mn>=1); po=(a[ok]+.5)/(n[ok]+1); k,t=mo[ok],mn[ok]; pm=np.clip(k/t,1e-9,1-1e-9); return 2*(k*np.log(pm/po)+(t-k)*np.log((1-pm)/(1-po))).sum()+pri*((x[3]-1.65)/3)**2
def fit(z,M):
    best=None
    for s in ([1.65]*4+[0,0,0],[.5,1.5,3,1.65,.2,.2,.2]): r=minimize(lambda y:loss(np.r_[y[:4],y[4:7]/5,y[7]],z,M,1.),np.r_[s[:4],np.array(s[4:])*5.,1.],method='L-BFGS-B',bounds=[(-6,12)]*4+[(-3,5)]*3+[(0,12)],options=dict(eps=.02,maxiter=200)); r.x=np.r_[r.x[:4],r.x[4:7]/5,r.x[7]]; best=r if best is None or r.fun<best.fun else best
    return best
BL=[float(v) for v in next((a[5:] for a in sys.argv if a[:5]=='BLUR='),'0,.15,.3,.45').split(',')]; NZ=np.random.default_rng(9).normal(0,1,len(g))
def blur(b): h=g.copy(); lf=(g.left+b*NZ).clip(-.999,3.999); h['cell']=(h.k*NR+np.digitize(h.ran,RB)-1)*NL+np.digitize(lf,LB)-1; return Z(h,mg)
z=Z(g,mg); mc=(m.cell+NC*(m.pos.astype(int)-4)).values; MT=lambda c,o,w:table(None,o,c,w,3*NC)
sh=lambda x:'in %.2f first %.2f third %.2f back %.2f | hands 2B %+.2f 3B %+.2f SS %+.2f | never %.1f'%(*x[:7],x[7] if len(x)>7 else 0)
M=MT(mc,(m.out*1.).values,m.w.values); R=[]
for b in BL:
    z=blur(b); r=fit(z,M); R.append((r.fun,b,r.x)); print('blur %.2f s: misfit as today %.0f, best %.0f: %s'%(b,loss(np.array([1.65]*4+[0,0,0,0]),z,M,0),r.fun,sh(r.x)))
_,b,best=min(R,key=lambda t:t[0]); z=blur(b)
rg=np.random.default_rng(3); CN=int(next((a[5:] for a in sys.argv if a[:5]=='CTRL='),6))
for tr in ([1.65]*4+[0,0,0,2],[.5,1.7,3.,1.65,.2,.2,.2,3]):   # control: as many of our plays as MLB has, played with these costs, read as if MLB's (same blur); the rest does the fitting
    G=[]
    for _ in range(CN): i=rg.random(len(g))<min(.5,len(m)/len(g)); j=~i; q=ours(np.array(tr),{k:v[i] for k,v in z.items()}); o=(rg.random(i.sum())<q)*1.; G.append(fit({k:v[j] for k,v in z.items()},table(None,o,z['cell'][i],np.ones(i.sum()),3*NC)).x)
    G=np.array(G); print('control, put in %s\n   got, middle   %s\n   its spread    %s'%(sh(tr),sh(np.median(G,0)),sh(G.std(0)))); D3=G[:,2]-G[:,1]; print('   toward third less toward first: put in %.2f, got %.2f (spread %.2f)'%(tr[2]-tr[1],np.median(D3),D3.std()))
if NB:
    B=[]
    for _ in range(NB): c=rg.integers(0,len(m),len(m)); d=rg.integers(0,len(g),len(g)); B.append(fit({k:v[d] for k,v in z.items()},MT(mc[c],(m.out*1.).values[c],m.w.values[c])).x)
    print('spread by plays drawn again, 10 50 90:',' | '.join('%s %.2f %.2f %.2f'%(n,*np.percentile([b[i] for b in B],[10,50,90])) for i,n in enumerate(('in','first','third','back','2B','3B','SS')))); print('third less first, 10 50 90: %.2f %.2f %.2f'%tuple(np.percentile([b[2]-b[1] for b in B],[10,50,90])))

# one number only: c less toward first and c more toward third than today's 1.65 (in and back as today), hands and never free
f1=lambda y:np.r_[1.65,1.65-y[0],1.65+y[0],1.65,y[1:4]/5,y[4]]
def fit1(z,M): return minimize(lambda y:loss(f1(y),z,M,0.),[1.,0,0,0,1.],method='L-BFGS-B',bounds=[(-6,8)]+[(-3,5)]*3+[(0,12)],options=dict(eps=.02,maxiter=100))
for b in BL:
    z=blur(b); r=fit1(z,M); C=[]; H=[]
    for _ in range(int(next((a[4:] for a in sys.argv if a[:4]=='ONE='),0))): c=rg.integers(0,len(m),len(m)); d=rg.integers(0,len(g),len(g)); q=fit1({k:v[d] for k,v in z.items()},MT(mc[c],(m.out*1.).values[c],m.w.values[c])); C.append(q.x[0]); H.append(q.x[1:4]/5)
    G=[]
    for tr in (0.,1.6):
        x=f1(np.array([tr,0,0,0,2.])); i=rg.random(len(g))<len(m)/len(g); j=~i; o=(rg.random(i.sum())<ours(x,{k:v[i] for k,v in z.items()}))*1.; G.append(fit1({k:v[j] for k,v in z.items()},table(None,o,z['cell'][i],np.ones(i.sum()),3*NC)).x[0])
    print('ONE number, blur %.2f: c %.2f (misfit %.0f) hands %s never %.1f'%(b,r.x[0],r.fun,f5(r.x[1:4]/5,'%+.2f'),r.x[4]),'| drawn again 10 50 90: %s; hands 2B 3B SS 10 90 %s'%(f5(np.percentile(C,[10,50,90]),'%.2f'),' '.join('%+.2f %+.2f'%tuple(np.percentile(np.array(H)[:,i],[10,90])) for i in range(3))) if C else '','| control 0 gives %.2f, 1.6 gives %.2f'%tuple(G))
