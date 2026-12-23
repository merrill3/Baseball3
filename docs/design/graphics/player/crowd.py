# A crowd of generated hitters: does every draw from params.py give a swing a body can do?   python crowd.py [part/parts]   (240 hitters in all, the worst listed with the settings behind them)
import sys; sys.path.insert(0,'.'); import motion as M,numpy as np,random
from audit import ss
WHO={}; exec(open('players.py').read()); i,m=map(int,(sys.argv[1] if len(sys.argv)>1 else '0/1').split('/')); A=lambda a,b:np.degrees(np.arccos(np.clip(a@b/np.linalg.norm(a)/np.linalg.norm(b),-1,1))); rows=[]
for k in range(i,240,m):
    r=random.Random(k); st=from_engine(dict(id=f'c{k}',batSpeed=r.gauss(71.7,2.6),swingPath=r.gauss(0,1)))['swing']; w={}
    for t in np.arange(-1.05,.8,.05):
        J=M.swing(t,**st); hi=lambda n,v:w.__setitem__(n,max(w.get(n,0),v)); hi('short',max(J['miss']))
        for s in'FB': hi('elbow',M.ELB(J,s)); hi('wrist',A(J['wr'+s]-J['elb'+s],J['hand'+s]-J['wr'+s])); hi('knee',M.BEND(J,s)); (s=='F' or J['letgo']<.1) and hi('grip',M.strain(J,s))
        t>-.2 and J['letgo']<.9 and hi('arm in ribs',M.overlap(J,M.pace(t,st['batspeed']),st['girth']))
        b=J['bat']; t<-.05 and hi('bat in back',6-ss(b[0]+b[1]*10,b[0]+b[1]*33,J['pc'],J['sc'])); hi('bat in head',6.3-min(np.linalg.norm(b[0]+b[1]*q-J['head']) for q in range(8,33,3)))
    rows.append((w,k,st))
for n,lim in(('short',.8),('elbow',140),('wrist',75),('knee',125),('grip',30),('bat in head',.5),('bat in back',1.5),('arm in ribs',1.5)): v=np.array([r[0][n] for r in rows]); j=v.argmax(); print(f'{n:12} middle {np.median(v):6.1f}  worst {v.max():6.1f}  over {lim}: {(v>lim).sum()} of {len(v)}  worst is c{rows[j][1]}:',{a:round(b,1) for a,b in rows[j][2].items()} if v.max()>lim else '')
