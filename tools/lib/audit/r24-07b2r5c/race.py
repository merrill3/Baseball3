# 7b2r5c: is it his asking or our clock? A clock that is long moves goes AND outs; asking more moves goes and takes outs away. Read off MLB's plays (goes and outs together), a reading and not a number for the game.   python3 -W ignore race.py > out/race.txt
#   true seconds = part A's clock + c + luck N(0,S); he sees them with an error of .23 s (ours as played) and goes if over the price + a; the race is run on the true seconds.   c 0, a 0: part A as built. Checked first on made-up runners and on our own seasons.
from lean import *
from multiprocessing import Pool
Z=np.linspace(-4,4,161); WZ=np.exp(-Z*Z/2); WZ/=WZ.sum()
def ll(p,m,ask,go,out,err=.23):
    c,a,S=p
    if not(.02<S<1.2 and abs(c)<1.5 and abs(a)<1.5): return 1e9
    t=(m+c)[:,None]+S*Z[None,:]; g=PHI((t-ask[:,None]-a)/err); sa=1/(1+np.exp(-np.clip(t/.07,-60,60))); G=g@WZ; O=(g*(1-sa))@WZ; n=1-G; s=G-O
    f=lambda x:np.log(np.clip(x,1e-4,1)); return -(f(n)[~go].sum()+f(s)[go&~out].sum()+f(O)[out].sum())
def read(d,S=None):
    A=(d.m.values,d.ask.values,d.went.values.astype(bool),d.o.values.astype(bool))
    if S: q,l=clock.nm(lambda q:ll((q[0],q[1],S),*A),[0.,0.],300,.12,.02); return np.r_[q,S],-l
    q,l=clock.nm(lambda q:ll(q,*A),[0.,0.,.35],400,.12,.02); return q,-l
def job(a):
    n,d,S=a; p,l=read(d,S); r=np.random.default_rng(3); B=np.array([read(d.iloc[r.integers(0,len(d),len(d))],S)[0] for _ in range(16)]); base=-ll((0,0,.02001),d.m.values,d.ask.values,d.went.values.astype(bool),d.o.values.astype(bool)); return '  %-38s clock %+.2f (%.2f) asks %+.2f (%.2f) luck %.2f (%.2f) | %4d flies %3d outs | ll %.1f'%(n,p[0],B[:,0].std(),p[1],B[:,1].std(),p[2],B[:,2].std(),len(d),d.o.sum(),l)
def made(M,c,a,S,seed): r=np.random.default_rng(seed); d=M.copy(); t=d.m.values+c+S*r.standard_normal(len(d)); d['went']=t+.23*r.standard_normal(len(d))>d.ask.values+a; d['o']=d.went&(r.random(len(d))>1/(1+np.exp(-np.clip(t/.07,-60,60)))); return d
if __name__=='__main__':
    M,U=mlb(),ours(); U=U[U.spare==U.pos]; k=lambda f:M[f(M)]
    J=[('TRUE clock -.12 asks 0 luck .34',made(M,-.12,0,.34,1),None),('TRUE clock 0 asks +.12 luck .34',made(M,0,.12,.34,2),None),('TRUE clock 0 asks 0 luck .50',made(M,0,0,.5,3),None),('ours, 549 to 554',U,None),
     ('MLB',M,None),('MLB 2024 and 2025',M[M.year<2026],None),('MLB 2026',M[M.year==2026],None)]+[('MLB, luck held at %.2f'%s,M,s) for s in (.1,.25,.34,.42,.5)]
    J+=[(n,k(f),None) for n,f in (('launch 50 or less (what 561 and 570 read)',lambda d:d.la<=50),('launch over 50 (they left out)',lambda d:d.la>50),('launch 35 to 50',lambda d:d.la.between(35,50)),('launch 35 or less',lambda d:d.la<=35),('ran in (under 45)',lambda d:d.ang<45),('... launch 35 or less',lambda d:(d.ang<45)&(d.la<=35)),('... launch over 35',lambda d:(d.ang<45)&(d.la>35)),('across or back (45 up)',lambda d:d.ang>=45),('across (45 to 120)',lambda d:d.ang.between(45,120)),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9),('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('behind by 3 or more',lambda d:d['diff']<=-3),('not behind by 3',lambda d:d['diff']>-3),('slow (under 27)',lambda d:d.v<27),('27 to 28.3',lambda d:d.v.between(27,28.3)),('fast (28.3 up)',lambda d:d.v>=28.3),('arm under 86',lambda d:d.arm<86),('arm 90 up',lambda d:d.arm>=90),('under 250 ft',lambda d:d.far<250),('250 to 290 ft',lambda d:d.far.between(250,290)))]
    with Pool(4) as p:
        for x in p.imap(job,J): print(x,flush=True)
