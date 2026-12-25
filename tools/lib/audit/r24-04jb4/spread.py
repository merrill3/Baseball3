# How much like balls differ: feet by exit speed (MLB's own part: 512's 11.3 12.2 13.6 15.5) and seconds at like distance; the law's part from the spin's own error (sd, degrees), the attack angle and the ball's own drag (ds).   SCR=.. python3 spread.py LAWS.json NAME
from law15 import *
q=json.load(open(sys.argv[1]))[sys.argv[2]]; d,t=D; r=np.random.default_rng(1); MS=np.array([11.3,12.2,13.6,15.5])
def draw(x,sd,ds):
    n=len(x); q1=dict(q); v=[x[k].values.astype(float) for k in('ev','la','p','aa')]; s=start(*v,q); e1,e2,e3=r.normal(0,1,(3,n)); q1['u0']=q['u0']-sd*e1; q1['at']=q['at']-sd*e2; q1['drag']=q['drag']*(1+ds*e3); return fly(v[0],v[1],s,v[3],q1),fly(*[v[0],v[1],s,v[3]],q)
x=d[(d.ev.between(88,112))&d.la.between(20,40)].sample(9000,random_state=2); b=(x.ev//6-14.67).round().astype(int)
aa=6.*q['a']   # attack angle's spread at like balls (512), as degrees of undercut
for sd in(1.5,2.5,3.5):
    for ds in(.03,.055,.08):
        o,o0=draw(x,sd,ds); e=o[1,0]-o0[1,0]; z,_=draw(x,0.,0.); q2=dict(q); q2['u0']=q['u0']-aa*r.normal(0,1,len(x)); v=[x[k].values.astype(float) for k in('ev','la','p','aa')]; f=fly(v[0],v[1],start(*v,q),v[3],q2); a=f[1,0]-o0[1,0]
        g=pd.cut(x.ev,[88,94,100,106,112],labels=False).values; R=[np.sqrt((e[g==i]**2).mean()+(a[g==i]**2).mean()) for i in range(4)]; tt=o[1,2]-o0[1,2]; T=[np.std(tt[g==i]-np.polyval(np.polyfit(e[g==i],tt[g==i],1),e[g==i])) for i in range(4)]
        print('sd %.1f drag %.3f | feet'%(sd,ds),' '.join('%5.1f'%v for v in R),'(MLB',' '.join('%5.1f'%v for v in MS),') | s at like distance',' '.join('%.3f'%v for v in T),'| slope s a 10 ft %.3f'%(10*np.polyfit(e,tt,1)[0]))
y=t[t.ev.between(88,112)&t.la.between(20,40)].copy(); y['z']=tres(y,q); y['x']=model(y,q)[0]-y.dist; k=pd.cut(y.ev,[88,94,100,106,112],labels=False); print('MLB: s at like balls and distance:',' '.join('%.3f'%y.z[k==i].std() for i in range(4)))
