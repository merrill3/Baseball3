# 7b2g2b 1b: where on the bat MLB's ball is met, asked of the speed kept itself: kept = top - short of the best place ^p - past it ^q - off center; the place a straight line in the words named. Even games fit, odd and 2026 read.   python3 -W ignore bowl.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2g2a'); from g3 import *; M=real((2024,2025,2026)); f=np.radians(M.ad); M['al']=M.off*np.cos(f)+M.front*np.sin(f); m=fair(M); m=m[m.al.between(5,65)&m.front.between(5,60)&m.ad.between(-45,50)&m.ins.between(-2,2)].copy(); m['o']=m.la-m.aa; m=m[m.o.between(-60,60)]
W=dict(al=lambda x:(x.al-37)/10,front=lambda x:(x.front-30)/10,ins=lambda x:x.ins,z=lambda x:x.z-2.4,ad=lambda x:x.ad/10,off=lambda x:(x.off-37)/10,ad2=lambda x:np.maximum(x.ad-15,0)/10,slow=lambda x:(88-x.v)/10,l=lambda x:(~x.R)*1.)
tr=m[(m.yr<2026)&(m.game_pk%2==0)].sample(60000,random_state=1); te=m[(m.yr<2026)&(m.game_pk%2==1)].sample(60000,random_state=2); t6=m[m.yr==2026].sample(60000,random_state=3)
def pred(p,x,ws,X):
    u=X@p[:len(ws)]+p[len(ws)]; q=p[len(ws)+1:]; o=x.o.values/30; a=np.maximum(-u,0); b=np.maximum(u,0); return q[0]-q[1]*a**q[2]-q[3]*b**q[4]-q[5]*np.maximum(o-.2,0)**1.3-q[6]*np.maximum(-o-.1,0)**1.3
def fit(ws,p0):
    X=np.column_stack([W[w](tr).values for w in ws]); y=tr.kp.values; p=np.array(p0+[0,.93,.10,1.6,.10,1.6,.06,.08],float); k=len(ws); lo=np.r_[[-9]*(k+1),.7,0.005,.8,.005,.8,0,0]; hi=np.r_[[9]*(k+1),1.1,2,3,2,3,1,1]; F=lambda p:pred(p,tr,ws,X)-y; f=F(p); mu=.01
    for _ in range(60):
        J=np.column_stack([(F(p+np.eye(len(p))[i]*1e-4)-f)/1e-4 for i in range(len(p))]); A=J.T@J; ok=0
        for _ in range(8):
            q=np.clip(p-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-9),J.T@f),lo,hi); fn=F(q)
            if fn@fn<f@f: ok=1; break
            mu*=6
        if not ok: break
        d=f@f-fn@fn; p,f=q,fn; mu/=5
        if d<1e-6*(f@f): break
    sd=lambda x:(x.kp-pred(p,x,ws,np.column_stack([W[w](x).values for w in ws]))).std(); return p,sd(tr),sd(te),sd(t6)
fr=None
for ws,p0 in ((['al'],[1.]),(['front','ins','z'],[.6,-1,-.1]),(['front','ins','z','ad'],[.6,-1,-.1,0.]),(['front','ins','z','off'],[.3,-1,-.1,.5]),(['al','ins','z'],[1.,-1,-.1]),(['front','ins','z','off','ad'],[.3,-1,-.1,.5,0.]),(['front','ins','z','off','ad','ad2'],[.3,-1,-.1,.5,0.,0.]),(['front','ins','z','off','ad','slow','l'],[.3,-1,-.1,.5,0.,0.,0.])):
    p,a,b,c=fit(ws,p0); k=len(ws); print('%-28s sd left even %.4f odd %.4f 2026 %.4f | tens of inches: '%(' '.join(ws),a,b,c)+' '.join('%s %+.2f'%z for z in zip(ws,p[:k]))+' at %.2f | top %.3f short %.3f^%.2f past %.3f^%.2f over %.3f under %.3f'%tuple(p[k:]),flush=True)
print('all sd',tr.kp.std(),te.kp.std(),t6.kp.std())
DB=[-45,-20,-10,0,10,20,30,50]; AB=[14,24,30,36,42,48,60]; c=te[te.o.between(-8,18)]; print('kept middle near center: rows al',AB,'cols direction',DB); [print('  %d '%a,T([c.kp[c.al.between(a,b)&c.ad.between(s,t)].median() if (c.al.between(a,b)&c.ad.between(s,t)).sum()>40 else np.nan for s,t in zip(DB,DB[1:])],'%.2f')) for a,b in zip(AB,AB[1:])]
SB=[-2,-.8,-.4,0,.4,.8,2]; print('rows ft inside, cols direction',DB); [print('  %.1f '%a,T([c.kp[c.ins.between(a,b)&c.ad.between(s,t)].median() if (c.ins.between(a,b)&c.ad.between(s,t)).sum()>40 else np.nan for s,t in zip(DB,DB[1:])],'%.2f'),'share',T([100*(c.ins.between(a,b)&c.ad.between(s,t)).mean() for s,t in zip(DB,DB[1:])],'%.1f')) for a,b in zip(SB,SB[1:])]
print('direction against front, inside, up, slow: MLB line',np.round(np.linalg.lstsq(np.c_[np.ones(len(tr)),tr.front-30,tr.ins,tr.z-2.4,(88-tr.v)/10],tr.ad,rcond=None)[0],2),'left sd',(tr.ad-np.c_[np.ones(len(tr)),tr.front-30,tr.ins,tr.z-2.4,(88-tr.v)/10]@np.linalg.lstsq(np.c_[np.ones(len(tr)),tr.front-30,tr.ins,tr.z-2.4,(88-tr.v)/10],tr.ad,rcond=None)[0]).std())
