# 7b2f2: ours by launch and exit speed at one direction (38 to 42 degrees, both lines), hits an outfielder has, bases empty: median seconds he has it at, feet from home, feet he ran, ball's seconds at 200 ft, where it would end, feet the first landing, back at second less the batter there, doubles of 100, MLB's.   python3 -W ignore parts.py LOW HIGH
from lib import *; o_=[]; m_=[]
for k,n in (('low',sys.argv[1]),('high',sys.argv[2])): L=mlb(k); O=ours(n,L); O['w']=O.sp; L['w']=L.p; f=lambda d:d[(d.b==0)&d.h.between(1,3)&(d.pos>=7)&(d.w.abs()>=38)&(d.w.abs()<42)]; o_.append(f(O)); m_.append(f(L))
o,m=pd.concat(o_),pd.concat(m_); o['rr']=np.hypot(o.x,o.y_); o['late']=o.back-o.bat; o['hitw']=o.wall>0
for s in (-1,1):
    for ev in ((0,90),(90,100),(100,130)):
        print('\n%s line, %d to %d mph:  launch | had at  feet out  he ran  ball at 125, 200 ft at  would end  spare | doubles ours (balls), MLB (balls) | wall'%('left' if s<0 else 'right',*ev))
        for a,b in ((-25,-5),(-5,0),(0,4),(4,7),(7,10),(10,12),(12,14.01),(14.01,17),(17,20),(20,28)):
            q=o[(np.sign(o.w)==s)&(o.la>=a)&(o.la<b)&(o.ev>=ev[0])&(o.ev<ev[1])]; z=m[(np.sign(m.w)==s)&(m.la>=a)&(m.la<b)&(m.ev>=ev[0])&(m.ev<ev[1])]
            if len(q)>9: e=q[['t','rr','ft','t125','t200','end','late']].median(); print('%4d to %3d | %5.2f %5.0f %5.0f  %5.2f %5.2f %5.0f  %+5.2f | %3.0f (%3d)  %3.0f (%3d) | %2.0f'%(a,b,*e,100*(q.h>1).mean(),len(q),100*(z.h>1).mean() if len(z) else np.nan,len(z),100*q.hitw.mean()))
