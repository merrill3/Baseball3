# 7b2f2: Part 3's rows on MLB's own balls (r24-07b2f2b's levers.py, with BALL.pickTurn in place of the paper causes): each spec "from,to,least,most", or base.   python3 -W ignore rows.py base 30,120,0,.45 ..
import sys; SP=sys.argv[1:]; sys.argv=['x']; from lib48 import *; import lib as Z
L,H=Z.load(),Z.load('ih','hh'); pr=Z.pr
def T(d,b): gx,gy=d.x-d.sx,d.yy-d.sy; hx,hy=BS[b][0]-d.x,BS[b][1]-d.yy; return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1)))
def add(d,S): return 0. if S is None else -(.5-.3*d.charged.values)+S[2]+(S[3]-S[2])*share(T(d,2).values,S[0],S[1])
q=lambda D,a,b,R=None:D[(D.p>=a)&(D.p<b)&(D.b==0)&((D.R==bool(R)) if R is not None else True)]; up=lambda d:100*d.h[d.h>0].gt(1).mean(); r=lambda v,k='%3.0f':' '.join(k%x for x in v)
E8=[(1,-46,-42),(1,-42,-38),(1,38,42),(1,42,46),(0,-46,-42),(0,-42,-38),(0,38,42),(0,42,46)]; G=[(-24,-12),(-12,12),(12,24),(-38,-32),(32,38)]; HB=[(-47,-38),(-24,-12),(12,24),(38,47)]; T3=[(-47,-38),(-24,24),(38,47)]; A5=[(0,60),(60,80),(80,100),(100,120),(120,181)]
M8=np.array([up(q(L,a,b,R)) for R,a,b in E8]); MG=[up(q(L,a,b)) for a,b in G]; MH=[up(q(H,*t)) for t in HB]; tri=lambda d:100*d.h[d.h>0].eq(3).mean()
F=lambda D:D[D.b==1]; r1=lambda a,b:(lambda d:100*((d.h>1)&(d.post_bat_score>d.bat_score)).mean())((lambda d:d[(d.p>=a)&(d.p<b)&(d.h>0)])(F(L)))
two=lambda d,S:pr(d.m2.values+add(d,S),0,0); rate=lambda d,S:100*np.average(two(d,S),weights=1-d.pc.values)
print('MLB                 ',r(M8),'        |',r(MG),'|',r(MH),'| triples',r([tri(q(L,*t)) for t in T3],'%4.1f'),'| first scores',r([r1(*t) for t in T3]))
Q={k:side('sixd',k,lambda d:d) for k in ('b2','s13','s2h','b3','d1h')}; Q={k:d[np.isfinite(clock(d,k))] for k,d in Q.items()}
def grow(k,S,low=None,ours=True):
    d=Q[k]; d=d[d.pp.between(.1,.9)]; d=d[d.low==low] if low is not None else d
    if ours: d=d.assign(g=go(d,k,clock(d,k,S)))
    return d
OUT=[]
for s in SP:
    S=None if s=='base' else tuple(float(x) for x in s.split(',')); o=np.array([rate(q(L,a,b,R),S) for R,a,b in E8]); m=abs(o-M8); d1=[]
    t=[100*np.average(two(d,S)*pr(d.m3.values,0,0,.35),weights=1-d.pc.values) for d in (q(L,*t) for t in T3)]
    for a,b in T3: d=F(L); d=d[(d.p>=a)&(d.p<b)]; d1.append(100*np.average(two(d,S)*pr(d.m4.values,0,0,.12),weights=1-d.pc.values))
    print('%-20s'%s,r(o),'%d %4.1f'%((m<=10).sum(),m.mean()),'|',r([rate(q(L,a,b),S) for a,b in G]),'|',r([rate(q(H,*t),S) for t in HB]),'|        ',r(t,'%4.1f'),'|             ',r(d1))
print('\nseconds late by the angle, second base, MLB\'s balls: low, all | low, lines | low, inside 32 | 14 to 28 ; then the 10th and 90th percentile of the pick-up time given (s)')
for s in SP:
    S=None if s=='base' else tuple(float(x) for x in s.split(',')); print(s)
    for n,D in (('low',L),('low, lines',L[L.a>=38]),('low, inside 32',L[L.a<32]),('14 to 28',H)):
        o=[]
        for u,v in A5: d=D[(D.b==0)&(D.q_ang>=u)&(D.q_ang<v)].copy(); d['m2']=d.m2+add(d,S); z=Z.late(d); o.append('%+5.2f (%.2f)'%z[:2] if z[0]==z[0] else '     .      ')
        print('   %-16s'%n,' | '.join(o))
    d=L[L.b==0]; p=(.5-.3*d.charged.values)+add(d,S); print('   pick-up, s      ',' | '.join('%.2f %.2f %.2f'%tuple(np.percentile(p[(d.q_ang>=u)&(d.q_ang<v)],[10,50,90])) for u,v in A5))
print('\ngrowth with the angle beside Savant\'s estimate (logit, ramp 60 to 120, 50 ft of throw beside it): MLB | ours; and in seconds (late, first to third and second to home, low, by the same five steps)')
for k,lo in (('b2',None),('s13',None),('s13',1),('s2h',1),('b3',None),('d1h',None)):
    c=['lg','lg2']+([] if k in('b2','b3') else ['two'])+['rmp','len']; o=[]; d=grow(k,None,lo,False).drop_duplicates('ab').assign(rmp=lambda x:share(x.A,60,120)); b,e,_=fit(d,c)
    for s in SP: S=None if s=='base' else tuple(float(x) for x in s.split(',')); g=grow(k,S,lo).assign(rmp=lambda x:share(x.A,60,120)); o.append('%+.2f'%fit(g,c,'g')[0]['rmp'])
    tr=[100*np.average(grow(k,None if s=='base' else tuple(float(x) for x in s.split(',')),lo).g) for s in SP]; print('   %-4s %-4s'%(k,'low' if lo else 'all'),'%+.2f (%.2f) |'%(b['rmp'],e['rmp']),' '.join(o),'| they go, of 100:',r(tr,'%.1f'))
for k in ('s13','s2h'):
    for s in SP:
        S=None if s=='base' else tuple(float(x) for x in s.split(',')); D=Q[k][Q[k].low==1]; m=clock(D,k,S); o=[late(D[j],k,m[j],D[j].tr.values)[0] for j in (((D.A>=u)&(D.A<v)).values for u,v in A5)]; print('   %-4s %-20s'%(k,s),' '.join('%+5.2f'%x for x in o),'| of 100 %.0f'%(100*np.average(go(D,k,m),weights=D.w)),'(MLB %.0f)'%(100*np.average(D.tr,weights=D.w)))
