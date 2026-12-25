# How much of the difference between like balls is the contact's, and what a random part must add (MLB 2026, 95+ mph; the one spin of out/spin.json, published ratios).   SCR=.. python3 spread18.py
import json; from spin18 import *
q=json.load(open(__file__.rsplit('/',1)[0]+'/out/spin.json'))["the same, k .78 as published, p0 10"]; d=load((2025,2026),40000); d=d[(d.ev>=95)&(d.la<32)].iloc[:16000]; ev,la,p,aa,bd=V(d); rng=np.random.default_rng(3); y=d.dist.values
X=np.c_[np.ones(len(d)),(la-15)/10,((la-15)/10)**2,((la-15)/10)**3,p/20,(p/20)**2,(la-15)/10*p/20,(la-15)/10*(p/20)**2,(ev-100)/5,(ev-100)/5*(la-15)/10]
def res(v,w): b,*_=np.linalg.lstsq(X[w],v[w],rcond=None); r=v[w]-X[w]@b; return r[abs(r)<100].std()
G=[('%d to %d'%z,(la>=z[0])&(la<z[1])) for z in((5,10),(10,15),(15,20),(20,25),(25,32))]
F=lambda s,s2: land1(ev,la,p,aa,bd,q,rng.normal(0,1,len(ev))*s if s else 0,rng.normal(0,1,len(ev))*s2 if s2 else 0)[0]
print('feet by which balls of one speed, launch and direction differ'); print('%-52s'%'launch'+''.join('%9s'%n for n,_ in G)); P=lambda n,v:print('%-52s'%n+''.join('%9.1f'%res(v,w) for _,w in G),flush=True)
P('MLB, all causes',y); P('our spin from the contact, no random part',F(0,0))
P('MLB, left once the contact is known',y-F(0,0))
for s in(1.5,2.5,3.5,5): P(f'our spin from the contact and a random {s} degrees',F(s,s))
print('SD of the bat\'s path at one launch %.1f degrees, of its direction at one direction %.1f'%(res(aa,la>0),res(bd,la>0)))
