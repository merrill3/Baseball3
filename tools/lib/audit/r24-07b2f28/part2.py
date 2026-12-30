# 7b2f28 (697), part 2, ours: what kind of hit on balls he ended with, of 1,000 low balls on MLB's mix.   python3 -I -W ignore part2.py [t6]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib28 import *
m,o=both(*sys.argv[1:]); w=o.w.values; S=w.sum(); P=(o.end==1).values; h=P&o.hit.values; L=o.lost_p.values>0; r=o.kind.values==2
def k(q,cut=True): v=[1000*w[q&(o.y==s).values].sum()/w[(o.y==s).values].sum() for s in SE]; return '%.2f (%s)'%(1000*w[q].sum()/S,' '.join('%.2f'%x for x in v))
K=dict(a_lost_won_without=h&r&L&(o.clean>0).values,c2_lost_beaten_anyway=h&r&L&(o.clean<=0).values,c1_clean_throw_lost=h&r&~L,d_nobody_in_time=h&~r)
print('hits',k(h)); [print('  %-22s'%n,k(q),'%.0f of 100'%(100*w[q].sum()/w[h].sum())) for n,q in K.items()]
print('kinds of his balls by the play mark:',{int(a):round(1000*w[P&(o.kind==a).values].sum()/S,2) for a in np.unique(o.kind[P])},'| errors',k(P&o.err.values),' of them wild throws',k(P&o.err.values&(o.kind==3).values))
print('time lost, all',k(P&L),'of them hits',k(h&L),'outs',k(P&L&~o.hit.values&~o.err.values),'| dropped liner',k(P&(o.drop_p==1).values)); print('got by him first, whoever had it',k((o.by1==1).values),' hits',k((o.by1==1).values&o.hit.values),' to the outfield',k((o.by1==1).values&(o.end>6).values))
print('by speed: '+' | '.join(['had',*K,'time lost','lost, still out','got by him','MLB off him (hits + outs)','MLB other hits']))
q=(m.end==1)&~m.hit&~m.err&m.to1&~m.turn&(m.e!='force_out')
for i in range(7):
    e=(o.es==i).values; print('  %-5s'%ES[i],' | '.join('%.2f'%(1000*w[v&e].sum()/S) for v in (P,*K.values(),P&L,P&L&~o.hit.values&~o.err.values,(o.by1==1).values)),'| %.2f'%(1000*((m.offP|q)&(m.es==i)).mean()),'| %.2f'%(1000*((m.end==1)&m.hit&~m.offP&(m.es==i)).mean()))
s=o[h&r&~L]; print('clean, throw lost: his margin at the base 10 50 90',pct(s.marg),'| his feet',pct(s.feet,f='%.0f'),'| seconds to the ball',pct(s.pt)); s=o[h&L]; print('time lost, hits: seconds lost 10 50 90',pct(s.lost_p),'| margin had he held it',pct(s.clean))
