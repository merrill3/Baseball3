# Do the dials do what they say? reach, joints, bat speed, attack angle and the contact point for 16 batters: python dials.py
import sys; sys.path.insert(0,'.'); import motion as M,numpy as np,random
WHO={}; exec(open('players.py').read()); r=random.Random(4)
A=lambda a,b:np.degrees(np.arccos(np.clip(a@b/np.linalg.norm(a)/np.linalg.norm(b),-1,1))); F=lambda st,t:(lambda b:b[0]+b[1]*28)(M.swing(t,**st)['bat'])
def row(n,st):
    miss=np.zeros(4); el=wr=sp=0
    for t in np.arange(-1.05,.8,.03):
        J=M.swing(t,**st); miss=np.maximum(miss,J['miss'])
        if t>.0:
            K=M.swing(t+.002,**st)
            for s in 'FB': el=max(el,M.ELB(J,s)); wr=max(wr,A(J['wr'+s]-J['elb'+s],J['hand'+s]-J['wr'+s])); sp=max(sp,np.linalg.norm(K['elb'+s]-J['elb'+s])/.002)
    v=M.speed(lambda t:F(st,t),0); p=F(st,0); print(f"{n:10} miss {np.round(miss,1)} elbow {el:4.0f} wrist {wr:4.0f} elbow speed {sp:5.0f} | bat {np.linalg.norm(v)/17.6:5.1f} mph, {np.degrees(np.arctan2(v[2],np.hypot(v[0],v[1]))):5.1f} up, ball at {np.round(p,1)}")
row('plain',{}); [row(n,WHO[n]['swing']) for n in('slugger','sparkplug','kicker')]
for i in range(12): row(f'id{i}',from_engine(dict(id=f'p{i}',bats='R',batSpeed=r.gauss(71.7,2.6),swingPath=r.gauss(0,1)))['swing'])
