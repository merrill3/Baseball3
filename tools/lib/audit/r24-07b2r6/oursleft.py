# 7b2r6b part 2, our side: first to third under two out in the air, by field: the game's own seconds (hbf, sixteen seasons).   python3 -W ignore oursleft.py > out/ours-left.txt
from cells import *
from joint import thrown,BS
d=O[(O.kind=='s13')&(O.la>=9.5)&(O.outs<2)].copy(); d['L_']=np.hypot(d.px-BS[3][0],d.py-BS[3][1]); d['rel']=d.ready-d.tp; d['fl']=d.ball-d.ready; d['mine']=thrown(d.L_.values,d.arm.values)
print('control: flight by the reader (feet from the recorder, his arm) less the game\'s own, s, by field and feet to third'); 
for p,l in ((7,'left'),(8,'center'),(9,'right')): x=d[d.pos==p]; print('  %-7s '%l+' | '.join('%d-%d: %+.3f sd %.3f [%d]'%(a,b,(z.mine-z.fl).mean(),(z.mine-z.fl).std(),len(z)) for a,b in ((0,150),(150,200),(200,250),(250,400)) for z in [x[x.L_.between(a,b)]] if len(z)>20))
print('field: plays; feet to third; had at; had to away; flight; arrives; runner there; seconds to spare: middle (10, 90)')
for p,l in ((7,'left'),(8,'center'),(9,'right')):
    for n,x in (('all',d[d.pos==p]),('tries',d[(d.pos==p)&(d.tried==1)]),('outs',d[(d.pos==p)&(d.out==1)])): print('  %-7s %-6s %6d; %.0f; %.2f; %.2f; %.2f; %.2f; %.2f; %+.2f (%+.2f, %+.2f); he thought %+.2f'%(l,n,len(x),x.L_.median(),x.tp.median(),x.rel.median(),x.fl.median(),x.ball.median(),x.atnb.median(),x.true.median(),*x.true.quantile([.1,.9]),x.est.median()))
    x=d[(d.pos==p)&(d.tried==1)]; print('           of tries, true seconds to spare under 0: %.1f, 0 to .2: %.1f, .2 to .4: %.1f, .4 up (never thrown at): %.1f'%tuple(100*((x.true>=a)&(x.true<b)).mean() for a,b in ((-9,0),(0,.2),(.2,.4),(.4,99))))
