# 7b2r5b, after b9 (nothing played again): what the paper says of each play by outs at the candidate's own numbers; what he asks more; forms with no new number.   python3 -W ignore why.py > out/why.txt
from frames import *
import hits
F_=dict(S=.75,U=.34,E=.23); S0=dict(d=0.,S=.75,U=.34,E=.23,a=0.)
def told(x,a,sdp=.2): return x.rate(0.,F_['S'],F_['U'],F_['E'],a,sdp=sdp)
if __name__=='__main__':
    GR=[('s2h',0),('s2h',1),('s2h',2),('s13',0),('s13',1),('s13',2)]; X={'24-25':M[M.y<2026],'2026':M[M.y==2026],'ours b8':N}; J=[];K=[]
    for g in GR:
        for w in X:
            x=D2(X[w][(X[w].kind==g[0])&(X[w].outs==g[1])]); h=dict(F_,d=0.) if w!='ours b8' else dict(d=0.,S=.2,U=0.,E=.5 if g[1]<2 else .23)
            K+=[(g,w,s) for s in [None]+list(range(8))]; J+=[(x,h,.2,s,S0) for s in [None]+list(range(8))]
    with Pool(4) as p: R=dict(zip(K,p.map(boot,J,2)))
    D={k[:2]:j[0] for k,j in zip(K,J)}
    print('WHAT HE ASKS MORE than b9 has him ask, by outs (seen .75 as read, unseen .34, error .23; nothing missing on the clock)\n  tries and outs of tries: MLB | b9\'s numbers on MLB\'s balls | the flies\' `plate` (.25) at home too | the price struck knowing the unseen luck | b8\'s asks (struck at .5)')
    for g in GR:
        for w in ('24-25','2026'):
            x=D[(g,w)]; hm=g[0]=='s2h'; v=R[(g,w,None)][0]['a']; e=np.std([R[(g,w,s)][0]['a'] for s in range(8)]); f=lambda r:'%3.0f %4.1f'%r
            print('  %s, %d out, %-5s asks %+.2f (%.2f) | %.0f %.1f | %s | %s | %s | %s'%(*g,w,v,e,100*x.t.mean(),100*x.o.sum()/x.t.sum(),f(told(x,0.)),f(told(x,.25 if hm else 0.)),f(told(x,0.,np.hypot(.2,.34))),f(told(x,0.,.5 if g[1]<2 else .2))))
        x=D[(g,'ours b8')]; print('      the control, our b8 read the same way: asks %+.2f (put in %+.2f)'%(R[(g,'ours b8',None)][0]['a'],price(g[0],np.array([g[1]]),.5 if g[1]<2 else .2)[0]-price(g[0],np.array([g[1]]),.2)[0]))
    print('\nSECOND TO HOME under two out, by kind of ball (what he asks more; the starts wait .4, front .65, see .5 are in the clock)')
    for n,c in (('in front of him, on the ground',lambda d:(d.la<10)&((d.occ&1)==0)&(d.dirr<5)),('other grounders',lambda d:(d.la<10)&~(((d.occ&1)==0)&(d.dirr<5))),('in the air',lambda d:d.la>=10)):
        for o in (0,1):
            s='  %-31s %d out: '%(n,o)
            for w in ('24-25','2026'): d=X[w]; x=D2(d[(d.kind=='s2h')&(d.outs==o)&c(d)]); v,_=fit(x,dict(F_,d=0.),x0=S0); s+='%s %+.2f (tries %.0f, b9\'s numbers %.0f) [%d] | '%(w,v['a'],100*x.t.mean(),told(x,0.)[0],x.n)
            print(s)
