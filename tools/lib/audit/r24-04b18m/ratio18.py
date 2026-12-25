# The side-to-back ratio 20 % either way: the bend, and the error on 2026 with the rest refitted; what tracking error could add to the spread.   SCR=.. python3 ratio18.py
from spin18 import *
P0='published ratios, catch at 5 ft, no bat direction'; F=[x for x in ALL if x!='b']; one=[np.array([x]) for x in(105.,20.,0.)]; q0=json.load(open(__file__.rsplit('/',1)[0]+'/out/spin.json'))[P0]; bend=lambda q:fly1(*one,np.array([AA]),np.array([BD]),q)[1][0]
if __name__=='__main__':
    for r in(.8,1,1.2): print('k %.2f, nothing refitted: bend %.1f'%(.78*r,bend(dict(q0,k=.78*r))))
    e=load((2026,),14000); v=V(e); ou=OUT(e)
    with Pool(3) as P:
        for n,q in P.imap(run,[('k %.2f, refitted'%(.78*r),F,dict(PB,hc=5.,b=0.,k=.78*r)) for r in(.8,1,1.2)]): s,c,o=read(e,land1(*v,q,top=ou*5.)[0]); print(n,'bend %.1f; error by cell %.1f ft; single balls %.1f'%(bend(q),c,s))
    d=e[(e.ev>=95)&(e.la<32)]; v=V(d); rng=np.random.default_rng(2); N=lambda s:rng.normal(0,s,len(d)); R=land1(*v,q0)[0]
    for t,de,dl,da in(('exit speed 1 mph',1,0,0),('launch 1 degree',0,1,0),('attack angle 3 degrees',0,0,3),('all three',1,1,3)):
        z=land1(v[0]+N(de),v[1]+N(dl),v[2],v[3]+N(da),v[4],q0)[0]-R; print('error of %-24s feet by launch 5-10 10-15 15-20 20-25 25-32: '%t+' '.join('%.1f'%z[((d.la>=x)&(d.la<y)).values].std() for x,y in((5,10),(10,15),(15,20),(20,25),(25,32))))
