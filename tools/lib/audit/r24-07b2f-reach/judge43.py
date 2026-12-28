# 7b2f (543): Part 3's own rows, tossed (MLB's balls through our field) or on played seasons.   python3 -W ignore judge43.py toss|"SEEDS" ARM .. [YEARS=2026]   (the first arm is the base)
from lib43 import *
Y=next((tuple(map(int,a[6:].split(','))) for a in sys.argv if a[:6]=='YEARS='),(2024,2025)); K=[a for a in sys.argv[1:] if a[:6]!='YEARS=']; W=K[0]; N=K[1:]; T_=W=='toss'; m,A=real(Y),sav(Y); lim=6 if T_ else 8
F_={n:toss(n,Y) if T_ else season43(n,W.split()) for n in N}; print('MLB',Y,'|','tossed' if T_ else 'seeds '+W,{n:len(d) for n,d in F_.items()})
def gaps(d,R,on=None):
    a,k=by(S(m if on is None else m[(m.b>0)==on],R)); b,j=by(S(d if on is None else d[(d.b>0)==on],R)); return a,b-a,k
print('through of 100 by 6 degrees, from',s4(D[:-1]))
for R in (True,False):
    a,_,k=gaps(m,R); print(' %s MLB %s'%('RL'[not R],s4(a)))
    for n,d in F_.items():
        _,g,k=gaps(d,R); ok=k>=300; print('   %-6s less MLB %s | past %d: %d, worst %.0f | of 1,000 %.0f (MLB %.0f)'%(n,s4(g,'%+4.0f'),lim,(g[ok].abs()>lim).sum(),g[ok].abs().max(),1000*S(d,R).thru.mean(),1000*S(m,R).thru.mean()))
for on in (False,True):
    print('bases empty' if not on else 'runners on')
    for R in (True,False):
        B=None
        for n,d in F_.items():
            a,g,k=gaps(d,R,on); ok=k>=300; v=g[ok].abs(); B=v if B is None else B; print('   %s %-6s %s | farther out than the base by more than 2: %d, worst %+.0f'%('RL'[not R],n,s4(g,'%+4.0f'),((v-B)>2).sum(),(v-B).max()))
print('who has them, out, of 1,000 (P 1B 2B 3B SS): MLB %s'%s4(who(m))); [print('   %-6s %s | has them, P %.0f (%.0f)'%(n,s4(who(d)),1000*(d.pos==1).mean(),1000*(m.pos==1).mean())) for n,d in F_.items()]
print('hits of 100 by launch %s: MLB %s | all %.1f, infield hits of 1,000 %.0f, errors %.1f'%(s4(LN),s4(hits(m),'%5.1f'),100*m.hit.mean(),1000*((m.hit>0)&~m.thru).mean(),1000*m.err.mean()))
for n,d in F_.items(): h=np.array(hits(d)); print('   %-6s %s | less MLB %s | all %.1f, infield %.0f, errors %.1f'%(n,s4(h,'%5.1f'),s4(h-hits(m),'%+5.1f'),100*d.hit.mean(),1000*((d.hit>0)&~d.thru).mean(),1000*d.err.mean()))
print('reach: outs of 100 by feet from the spot, middles',s4(F[:-1]+2.5))
for p in (5,6,4,3):
    for e in MPH:
        a,k=reach(A,p,e); print('  %s %d up MLB %s'%(PN[p],e[0],s4(a)))
        for n,d in F_.items(): b,j=reach(asked(d),p,e); ok=(k>=50)&(j>=50); print('     %-6s     %s | past 8: %d of %d, worst %.0f'%(n,s4(b-a,'%+4.0f'),((b-a)[ok].abs()>8).sum(),ok.sum(),(b-a)[ok].abs().max()))
