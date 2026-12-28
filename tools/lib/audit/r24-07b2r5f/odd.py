# 7b2r5f: is the tilt (and the run-in) made by a few odd plays far from the price? (1) only catches 220 to 300 ft from home; (2) every fly, with a small share of plays where he goes or stays by a coin (e, fitted: a dropped transfer, a decoy, a throw elsewhere, a bad row).   python3 -W ignore odd.py > out/odd.txt
import two; from two import *
from multiprocessing import Pool
M=frame(); A=M[M.year<2026].reset_index(drop=True); B=M[M.year==2026].reset_index(drop=True); p0=two.probs
def probs(d,p,X,Y):
    G,O=p0(d,p,X,Y); e=p.get('e',0.)
    if e: e=min(max(e,0),.3); r=1/(1+np.exp(np.clip((d.rest.values+d.fl.values/p.get('share',1.)+p['home'])/.07,-60,60))); G,O=(1-e)*G+e*.5,(1-e)*O+e*.5*r
    return G,O
two.probs=probs
K={'flat':((),()),'length':(('len',),()),'share':((),('share',)),'run-in':(('inft',),()),'speed':(('fast',),()),'length + speed':(('len','fast'),()),'length + run-in + speed':(('len','inft','fast'),()),'unseen luck':((),('U',)),'unseen luck + speed':(('fast',),('U',))}
W=lambda d:d[(d.D3>=220)&(d.D3<300)].reset_index(drop=True); DS={('24-25',0):W(A),('2026',0):W(B),('24-25',1):A,('2026',1):B}
def job(a):
    y,c,n,s=a; d=DS[(y,c)]; d=d if s is None else redraw(d,0,s); X,F=K[n]; return read(d,('home','S','a')+F+(('e',) if c else ()),X=X,start=dict(e=.02),hold=dict(e=.02) if c else {})
def coin(): # the held sizes of both lucks
    pass
if __name__=='__main__':
    J=[(y,c,n,s) for y in ('24-25','2026') for c in (0,1) for n in K for s in [None]+(list(range(8)) if y=='24-25' else [])]
    with Pool(4) as p: R=dict(zip(J,p.map(job,J,2)))
    for c,t in ((0,'ONLY CATCHES 220 TO 300 FT FROM HOME'),(1,'EVERY FLY, WITH A SHARE e OF PLAYS BY A COIN')):
        print(t)
        for y in ('24-25','2026'):
            l0=R[(y,c,'flat',None)][1]; print(' %s: %d flies, %d outs, flat %.1f'%(y,len(DS[(y,c)]),DS[(y,c)].o.sum(),l0))
            for n,(X,F) in K.items():
                v,l=R[(y,c,n,None)]; q=['home','S','a']+list(F)+list(X)+(['e'] if c else []); e=lambda k:'' if y=='2026' else ' (%.3f)'%np.std([R[(y,c,n,s)][0][k] for s in range(8)])
                print('   %-24s %s | %+.1f%s'%(n,' '.join('%s %.3f%s'%(k,v[k],e(k)) for k in q),l-l0,'' if y=='24-25' else '; with 24-25\'s numbers %+.1f'%(score(DS[(y,c)],R[('24-25',c,n,None)][0],X)-score(DS[(y,c)],R[('24-25',c,'flat',None)][0]))))
    print('THE ODD TRIES: catches under 220 ft where he went'); x=M[(M.D3<220)&M.went].sort_values('s')
    for _,r in x.iterrows(): print('  %d  %.0f ft, launch %.0f, ran %.0f ft at %.0f degrees, runner %.1f, arm %.0f, outs %d, down %d, seconds over the price %+.2f, out %d'%(r.year,r.D3,r.la,r.ran,r.ang,r.v,r.arm,r.outs,r['diff'],r.s,r.o))
